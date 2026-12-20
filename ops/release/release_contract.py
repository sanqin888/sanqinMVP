#!/usr/bin/env python3
"""SanQ Batch A: verify paired GHCR images and discover sealed main releases.

The only network write is the seal subcommand, used by the trusted Actions job.
This script has no Docker pull, deployment, environment edit or database action.
"""

from __future__ import annotations

import argparse
import base64
import binascii
import contextlib
import contextvars
import datetime as dt
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener, urlopen

REPOSITORY = "sanqin888/sanqinMVP"
GITHUB_API = "https://api.github.com"
# Root-managed host configuration, not a Runtime bundle member or CI secret.
VM_PAT_DIRECTORY = "sanq-runtime-auth"
VM_PAT_FILENAME = "github-token"
VM_PAT_MAX_BYTES = 256
VM_PAT_OWNER_UID = 0
VM_PAT_OWNER_GID = 0
# Admission floors, not reservations or proofs of future API availability.
VM_INSTALL_MIN_REMAINING = 3000
VM_RELEASE_MIN_REMAINING = 1000
RELEASE_CONTEXT = "sanq/paired-images-published"
SHA_PATTERN = re.compile(r"^[a-f0-9]{40}$")
DIGEST_PATTERN = re.compile(r"^sha256:[a-f0-9]{64}$")
SEALED_DIGEST_PATTERN = re.compile(r"^a:([a-f0-9]{64}) w:([a-f0-9]{64})$")
RUN_URL_PATTERN = re.compile(
    r"^https://github\.com/sanqin888/sanqinMVP/actions/runs/[1-9][0-9]*$"
)
INDEX_MEDIA_TYPES = {
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
}
IMAGE_MEDIA_TYPES = {
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
}


class ReleaseContractError(ValueError):
    """Invalid or incomplete published-release evidence."""


def parse_rfc3339_microseconds(value: str) -> dt.datetime:
    """Parse explicit-zone RFC3339 seconds or 1–6 decimal digits on CPython 3.10+.

    This only normalizes the temporary parser input, never original evidence.
    Callers retain their narrower UTC/field contracts. Docker nanoseconds must
    not be parsed here.
    """
    match = re.fullmatch(
        r"([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2})(?:\.([0-9]{1,6}))?(Z|[+-][0-9]{2}:[0-9]{2})",
        value) if isinstance(value, str) else None
    if match is None:
        raise ReleaseContractError("invalid RFC3339 microsecond timestamp")
    base, fraction, zone = match.groups()
    offset = "+00:00" if zone == "Z" else zone
    if offset == "-00:00" or int(offset[1:3]) >= 24 or int(offset[4:]) >= 60:
        raise ReleaseContractError("invalid RFC3339 timezone offset")
    try:
        return dt.datetime.fromisoformat(
            base + "." + (fraction or "").ljust(6, "0") + offset)
    except ValueError:
        raise ReleaseContractError("invalid RFC3339 microsecond timestamp") from None


# Per-call transport budget, never a global task permit. Cleanup calls outside
# this scope retain their original independent transport and manager deadlines.
_SOURCE_BUDGET = contextvars.ContextVar("release_source_budget", default=())
_SOURCE_BLOB_LIMIT = 2048
_SOURCE_BLOB_BYTES = 32 * 1024 * 1024
_SOURCE_BLOB_MAX = 2 * 1024 * 1024


def _source_timeout():
    remaining = min((check() for check in _SOURCE_BUDGET.get()), default=15)
    if remaining <= 0:
        raise ReleaseContractError("GitHub source observation deadline exhausted")
    return min(15, remaining)


@contextlib.contextmanager
def source_request_budget(remaining):
    """Nest existing stage deadlines, not new authority or a cleanup deadline."""
    token = _SOURCE_BUDGET.set((*_SOURCE_BUDGET.get(), remaining))
    try:
        _source_timeout()
        yield
        _source_timeout()
    finally:
        _SOURCE_BUDGET.reset(token)


def bounded_source_fetch(fetch, remaining):
    def bounded(path):
        with source_request_budget(remaining):
            return fetch(path)
    return bounded


def immutable_blob_fetch(fetch):
    """One invocation's bounded memory reuse of exact, authenticated Git blobs.

    No tree/commit/ref/status/CI/lineage/contents caching here. Keep original
    encoding and return isolated copies; every consumer still checks its own
    expected size, Git identity and SHA256. No cached error, disk or global state.
    Saturation falls back to a fresh read, never to weaker validation.
    """
    values = {}
    used = 0
    pattern = re.compile(r"/repos/" + re.escape(REPOSITORY) + r"/git/blobs/([a-f0-9]{40})")

    def cached(path):
        nonlocal used
        _source_timeout()
        match = pattern.fullmatch(path)
        if match is not None and path in values:
            result = json.loads(values[path])
        else:
            result = fetch(path)
            if match is not None and type(result) is dict:
                size, encoded = result.get("size"), result.get("content")
                if (result.get("sha") == match[1] and result.get("encoding") == "base64"
                        and type(size) is int and 0 < size <= _SOURCE_BLOB_MAX
                        and isinstance(encoded, str) and len(encoded) <= 2 * _SOURCE_BLOB_MAX):
                    try:
                        raw = base64.b64decode("".join(encoded.split()), validate=True)
                        if (len(raw) == size and hashlib.sha1(
                                b"blob " + str(size).encode() + b"\0" + raw).hexdigest() == match[1]):
                            # Only retain the four fields consumed by the existing
                            # source validators, with the original content encoding.
                            record = json.dumps({key: result[key] for key in
                                ("sha", "size", "encoding", "content")}, ensure_ascii=True).encode()
                            if len(values) < _SOURCE_BLOB_LIMIT and used + len(record) <= _SOURCE_BLOB_BYTES:
                                values[path] = record
                                used += len(record)
                    except (ValueError, binascii.Error):
                        pass  # Original validator rejects malformed bytes.
        _source_timeout()
        return result
    return cached


def require_sha(value: str) -> str:
    if not isinstance(value, str) or not SHA_PATTERN.fullmatch(value):
        raise ReleaseContractError("source SHA must be exactly 40 lowercase hex characters")
    return value


def resolved_state_reason_matches(state: dict[str, Any]) -> bool:
    """Recognize a resolved input, never attest completion of a new task.

    The one historical reconciliation is documented in
    docs/architecture/c5-startup-readiness-race-2026-10-09.md and its exact
    state fields were observed on 2026-12-07. Do not generalize its reason
    to other releases or change the original persisted bytes.
    """
    if state["phase"] == "rolled-back":
        return state["reason"] == "rollback-verified"
    if state["phase"] != "active":
        return False
    if state["reason"] == "readiness-verified":
        return True
    return (
        state["reason"] == "readiness-verified-after-startup-race"
        and state["current"] == "ff5be8d5f3fefe2b30861fe59c1b859e110ce3b8"
        and state["previous"] == "a84b72007e6b4e82c981101e56c897355757c0ff"
        and state["updatedAt"] == "2026-10-10T02:13:24.806537+00:00"
    )


# R6-H: exact historical migration identities independently matched on production
# 2026-12-14. Each tuple is (Git blob SHA1, SQL SHA256, byte count).
# These are not name-only exceptions, general whitespace equivalence or mutable
# database history. See the FI-MAC-1B9 R6-H evidence and convergence review.
_HISTORICAL_MIGRATIONS = (
    ("20260220230352_add_loyalty_account_update_at",
     ("fdce723a203c8569aa06d64210cb0b3196adfc46",
      "7c26172a4ce38470f8495ac48609a71e76affebdc672998258c95ae4d4baa553", 1311),
     ("b15fdc6ca6ba2f831554c9038f4127d9816ab6e3",
      "2be4cd11b8833ac023f949b3b2ea262cdc8498182ca51668df7c2c5af6922acd", 1314),
     "20260303200631_add_payment_total_cents",
     ("977fe5635a370a0aee5794b9dfe0fecd309e3479",
      "ecd3b316d096458832e9d91f0335d251030b2cb57dd0bc2ed9a7c35447098ce5", 243)),
    ("20260403220018_add_uber_item_price_adjustment_percent",
     ("183d432fe57e23fb810ce9b8171e95538ae7b0dd",
      "1c2c6fed81c684cad4a6fd5b226d062883442ae6dc78119d963fb4eadffd9b2e", 194),
     ("3269685ed1be943e5647116d6b8635c529a9fd63",
      "606cb4497b95d91ae7bbacaf45e8118717ea3b2d77dd4a8b68df9d1dadff8ef5", 193),
     "20260403232838_revert_uber_item_price_adjustment_percent",
     ("1984f653786866b8702554c38f53c931466fe63f",
      "b3e2541cdbba79efdfb25d93dd6867164b451573c242513cbdb50920a63ce9ff", 418)),
)


def _migration_identity(item):
    return (item["gitBlobSha"], item["sha256"], item["bytes"])


def historical_migration_matches(name, inventory, applied):
    """Pure predicate over already structurally validated, unique mappings.

    No evidence normalization, SQL execution, authority or caller-controlled
    exceptions. The corrective migration must itself be an exact applied row,
    not pending/rolled back or another compatibility exception.
    """
    if name not in inventory or name not in applied:
        return False
    for key, original, modified, followup, correction in _HISTORICAL_MIGRATIONS:
        if key == name:
            return (applied[name] == original[1]
                    and _migration_identity(inventory[name]) == modified
                    and followup in inventory and followup in applied
                    and _migration_identity(inventory[followup]) == correction
                    and applied[followup] == correction[1])
    return False


def verify_historical_migration_objects(inventory, applied, fetch):
    """Reauthenticate only used historical exceptions against fixed Git blobs.

    Caller independently binds the complete image inventory to its exact source
    tree and rejects all other mismatches. Offline plan readers use the same
    pinned predicate; no raw history is rewritten or remote authority inferred.
    """
    for name, original, modified, _, correction in _HISTORICAL_MIGRATIONS:
        if name not in applied or name not in inventory or applied[name] == inventory[name]["sha256"]:
            continue
        if not historical_migration_matches(name, inventory, applied):
            raise ReleaseContractError("unreviewed historical migration mismatch")
        for blob_sha, checksum, size in (original, modified, correction):
            blob = fetch(f"/repos/{REPOSITORY}/git/blobs/{blob_sha}")
            if (type(blob) is not dict or blob.get("sha") != blob_sha
                    or type(blob.get("size")) is not int or blob["size"] != size
                    or blob.get("encoding") != "base64"
                    or not isinstance(blob.get("content"), str)
                    or len(blob["content"]) > 2 * 2097152):
                raise ReleaseContractError("historical migration blob identity differs")
            try:
                raw = base64.b64decode("".join(blob["content"].split()), validate=True)
            except (ValueError, binascii.Error) as exc:
                raise ReleaseContractError("historical migration blob encoding differs") from exc
            if (len(raw) != size or hashlib.sha256(raw).hexdigest() != checksum
                    or hashlib.sha1(b"blob " + str(size).encode() + b"\0" + raw).hexdigest() != blob_sha):
                raise ReleaseContractError("historical migration blob bytes differ")


def require_positive_int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ReleaseContractError(f"{name} must be a positive integer")
    return value


def checked_digest(value: Any) -> str:
    if not isinstance(value, str) or not DIGEST_PATTERN.fullmatch(value):
        raise ReleaseContractError("registry manifest digest is missing or invalid")
    return value


def inspect_image_manifest(
    manifest: Any, image_config: Any, source_sha: str, image_name: str
) -> dict[str, Any]:
    """Validate remote registry evidence, including linux/amd64 availability."""
    if not isinstance(manifest, dict):
        raise ReleaseContractError(f"{image_name}: registry descriptor is not an object")
    digest = checked_digest(manifest.get("digest"))
    media_type = manifest.get("mediaType")
    if media_type in INDEX_MEDIA_TYPES:
        entries = manifest.get("manifests")
        if not isinstance(entries, list) or not any(
            isinstance(entry, dict)
            and isinstance(entry.get("platform"), dict)
            and entry["platform"].get("os") == "linux"
            and entry["platform"].get("architecture") == "amd64"
            and isinstance(entry.get("digest"), str)
            and DIGEST_PATTERN.fullmatch(entry["digest"])
            for entry in entries
        ):
            raise ReleaseContractError(f"{image_name}: no linux/amd64 image in registry index")
    elif media_type in IMAGE_MEDIA_TYPES:
        if not isinstance(image_config, dict) or (
            image_config.get("os") != "linux"
            or image_config.get("architecture") != "amd64"
        ):
            raise ReleaseContractError(f"{image_name}: unverified single-image platform")
    else:
        raise ReleaseContractError(f"{image_name}: unsupported registry manifest media type")

    # Buildx may not expose .Image for an OCI index. If available, enforce
    # the revision label. For a single-image manifest the config is required.
    if isinstance(image_config, dict):
        config = image_config.get("config")
        labels = config.get("Labels") if isinstance(config, dict) else None
        if isinstance(labels, dict) and labels.get("org.opencontainers.image.revision") != source_sha:
            raise ReleaseContractError(f"{image_name}: revision label differs from source SHA")

    return {
        "ref": f"ghcr.io/sanqin888/{image_name}:{source_sha}",
        "digest": digest,
        "requiredPlatform": "linux/amd64",
    }


def create_release_proof(
    *,
    source_sha: str,
    ci_run_id: int,
    publish_run_id: int,
    manifests: dict[str, Any],
    configs: dict[str, Any],
    generated_at: str,
) -> dict[str, Any]:
    require_sha(source_sha)
    require_positive_int(ci_run_id, "CI run ID")
    require_positive_int(publish_run_id, "publish run ID")
    if not isinstance(generated_at, str) or not generated_at.endswith("Z"):
        raise ReleaseContractError("publication timestamp must be UTC")
    if set(manifests) != {"sanq-api", "sanq-web"} or set(configs) != {"sanq-api", "sanq-web"}:
        raise ReleaseContractError("publication requires both API and Web registry checks")
    images = {
        name: inspect_image_manifest(manifests[name], configs[name], source_sha, name)
        for name in ("sanq-api", "sanq-web")
    }
    return {
        "schemaVersion": 1,
        "sourceBranch": "main",
        "sourceSha": source_sha,
        "ciRunId": ci_run_id,
        "publishRunId": publish_run_id,
        "verifiedAt": generated_at,
        "images": images,
    }


def validate_proof(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or value.get("schemaVersion") != 1:
        raise ReleaseContractError("unsupported release proof schema")
    source_sha = require_sha(value.get("sourceSha", ""))
    if value.get("sourceBranch") != "main":
        raise ReleaseContractError("only main releases may be sealed")
    require_positive_int(value.get("ciRunId"), "CI run ID")
    require_positive_int(value.get("publishRunId"), "publish run ID")
    images = value.get("images")
    if not isinstance(images, dict) or set(images) != {"sanq-api", "sanq-web"}:
        raise ReleaseContractError("a complete release must have API and Web images")
    for name, image in images.items():
        if not isinstance(image, dict) or image.get("ref") != (
            f"ghcr.io/sanqin888/{name}:{source_sha}"
        ):
            raise ReleaseContractError(f"{name}: unexpected image reference")
        checked_digest(image.get("digest"))
        if image.get("requiredPlatform") != "linux/amd64":
            raise ReleaseContractError(f"{name}: unexpected platform")
    return value


def _vm_api_context() -> bool:
    """Only the two fixed deployed source trees use the persistent host PAT."""
    return sys.platform == "linux" and re.fullmatch(
        r"/opt/sanq/(?:runtime|install-bootstrap/[a-f0-9]{40})/ops/release/release_contract\.py",
        str(Path(__file__).absolute()),
    ) is not None


def _pat_directory(info, *, private: bool = False) -> None:
    if (not stat.S_ISDIR(info.st_mode) or info.st_uid != VM_PAT_OWNER_UID
            or info.st_gid != VM_PAT_OWNER_GID or stat.S_IMODE(info.st_mode) & 0o7022
            or (private and stat.S_IMODE(info.st_mode) != 0o700)):
        raise ReleaseContractError("GitHub VM credential directory metadata differs")


def _pat_stamp(info):
    return (info.st_dev, info.st_ino, info.st_uid, info.st_gid, info.st_mode,
            info.st_nlink, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def _read_vm_pat_from(directory: int) -> str:
    """Read the single fixed, private file by FD; never follow links or log bytes."""
    _pat_directory(os.fstat(directory), private=True)
    before_dir = _pat_stamp(os.fstat(directory))
    fd = os.open(VM_PAT_FILENAME, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC,
                 dir_fd=directory)
    try:
        before = os.fstat(fd)
        if (not stat.S_ISREG(before.st_mode) or before.st_uid != VM_PAT_OWNER_UID
                or before.st_gid != VM_PAT_OWNER_GID or stat.S_IMODE(before.st_mode) != 0o600
                or before.st_nlink != 1 or not 0 < before.st_size <= VM_PAT_MAX_BYTES):
            raise ReleaseContractError("GitHub VM credential file metadata differs")
        raw = os.read(fd, VM_PAT_MAX_BYTES + 1)
        if (len(raw) != before.st_size
                or _pat_stamp(before) != _pat_stamp(os.fstat(fd))
                or _pat_stamp(before) != _pat_stamp(os.stat(
                    VM_PAT_FILENAME, dir_fd=directory, follow_symlinks=False))
                or before_dir != _pat_stamp(os.fstat(directory))):
            raise ReleaseContractError("GitHub VM credential changed during read")
        # Fine-grained PAT only; one optional terminal LF, no control bytes.
        if re.fullmatch(rb"github_pat_[A-Za-z0-9_]{20,245}\n?", raw) is None:
            raise ReleaseContractError("GitHub VM credential format differs")
        return raw.decode("ascii").removesuffix("\n")
    finally:
        os.close(fd)


def _read_vm_pat() -> str:
    if not _vm_api_context() or os.geteuid() != 0:
        raise ReleaseContractError("GitHub VM credential requires the fixed root Runtime context")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    try:
        with contextlib.ExitStack() as stack:
            parent = os.open("/", flags)
            stack.callback(os.close, parent)
            _pat_directory(os.fstat(parent))
            held = []
            for name in ("etc", VM_PAT_DIRECTORY):
                child = os.open(name, flags, dir_fd=parent)
                stack.callback(os.close, child)
                _pat_directory(os.fstat(child), private=name == VM_PAT_DIRECTORY)
                held.append((parent, name, child, _pat_stamp(os.fstat(child))))
                parent = child
            token = _read_vm_pat_from(parent)
            for parent, name, child, stamp in held:
                if (stamp != _pat_stamp(os.fstat(child)) or stamp != _pat_stamp(
                        os.stat(name, dir_fd=parent, follow_symlinks=False))):
                    raise ReleaseContractError("GitHub VM credential path changed during read")
            return token
    except OSError:
        raise ReleaseContractError("GitHub VM credential missing or unreadable") from None


class _RejectGitHubRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ReleaseContractError("GitHub VM API redirect refused")


def _github_response(path: str, *, token: str | None = None, payload: Any = None):
    if not path.startswith(f"/repos/{REPOSITORY}/"):
        raise ReleaseContractError("GitHub API path outside the fixed SanQ repository")
    vm = _vm_api_context()
    if vm:
        if payload is not None:
            raise ReleaseContractError("GitHub VM API is read-only")
        # All owner endpoints have literal ASCII paths. Do not let an encoded
        # separator, dot segment, fragment or control escape the repository.
        resource = path.partition("?")[0]
        if (not path.isascii() or any(ord(c) <= 32 or ord(c) == 127 for c in path)
                or "%" in resource or "\\" in resource or "#" in path
                or any(part in ("", ".", "..") for part in resource[1:].split("/"))):
            raise ReleaseContractError("GitHub VM API path is not a literal repository resource")
        # The fixed host file is authoritative; never fall back to inherited
        # environment, an explicit caller token, or anonymous traffic on error.
        token = _read_vm_pat()
    elif payload is None and token is None:
        # Preserve local Mac review and CI environment authentication.
        token = os.environ.get("GITHUB_TOKEN") or None
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "sanq-paired-release-contract/1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(GITHUB_API + path, data=data, headers=headers)
    if token:
        # In particular, never copy the bearer header to a redirected request.
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    try:
        opener = build_opener(ProxyHandler({}), _RejectGitHubRedirect()).open if vm else urlopen
        with opener(request, timeout=_source_timeout()) as response:
            value = json.load(response)
            _source_timeout()
            return value, response.headers
    except HTTPError as exc:
        if exc.code in (403, 429) and (exc.headers or {}).get("X-RateLimit-Remaining") == "0":
            raise ReleaseContractError("GitHub release API primary rate limit exhausted") from None
        if exc.code == 401:
            raise ReleaseContractError("GitHub release API authentication rejected") from None
        raise ReleaseContractError(f"GitHub release API request failed: HTTP {exc.code}") from None
    except (URLError, TimeoutError) as exc:
        # Never log request headers, tokens, URLs or authenticated error bodies.
        raise ReleaseContractError(f"GitHub release API request failed: {type(exc).__name__}") from None


def github_json(path: str, *, token: str | None = None, payload: Any = None) -> Any:
    return _github_response(path, token=token, payload=payload)[0]


def require_vm_api_budget(source_sha: str, *, installation: bool = False) -> dict | None:
    """Fresh authenticated core-quota observation, before a production mutation.

    Local/CI model callers retain their existing transport. No quota reservation,
    retry, sleep, trust substitution or future-availability guarantee.
    """
    source = require_sha(source_sha)
    if not _vm_api_context():
        return None
    minimum = VM_INSTALL_MIN_REMAINING if installation else VM_RELEASE_MIN_REMAINING
    value, headers = _github_response(f"/repos/{REPOSITORY}/commits/{source}")
    if not isinstance(value, dict) or value.get("sha") != source:
        raise ReleaseContractError("GitHub VM API preflight source differs")
    counts = []
    for key in ("X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset"):
        field = headers.get(key)
        if not isinstance(field, str) or re.fullmatch(r"[0-9]{1,12}", field) is None:
            raise ReleaseContractError("GitHub VM API quota evidence missing or malformed")
        counts.append(int(field))
    limit, remaining, reset = counts
    if (headers.get("X-RateLimit-Resource") != "core" or not minimum <= remaining <= limit
            or reset <= 0):
        raise ReleaseContractError("GitHub VM API quota below maintenance admission floor")
    return {"sourceSha": source, "limit": limit, "remaining": remaining,
            "resetEpoch": reset, "minimumRemaining": minimum, "canExecute": False}


def is_sealed_status(status: Any) -> bool:
    if not isinstance(status, dict):
        return False
    creator = status.get("creator")
    return (
        status.get("context") == RELEASE_CONTEXT
        and status.get("state") == "success"
        and isinstance(creator, dict)
        and creator.get("login") == "github-actions[bot]"
        and isinstance(status.get("target_url"), str)
        and RUN_URL_PATTERN.fullmatch(status["target_url"]) is not None
        and isinstance(status.get("description"), str)
        and SEALED_DIGEST_PATTERN.fullmatch(status["description"]) is not None
    )


def sealed_release_for_sha(source_sha: str, fetch=github_json) -> dict[str, Any]:
    """Read the exact previous release seal; never substitute a newer release.

    GitHub statuses are newest-first. A later failed or pending seal of the
    same context overrides prior success, and missing evidence blocks rollback.
    This contract authenticates only the existing GitHub paired-image seal;
    local RepoDigests still need to be checked before any image switch.
    """
    source_sha = require_sha(source_sha)
    statuses = fetch(f"/repos/{REPOSITORY}/commits/{source_sha}/statuses?per_page=100")
    if not isinstance(statuses, list):
        raise ReleaseContractError("invalid historical release status response")
    seal = next(
        (s for s in statuses if isinstance(s, dict) and s.get("context") == RELEASE_CONTEXT),
        None,
    )
    if not is_sealed_status(seal):
        raise ReleaseContractError("previous release lacks a current valid paired-image seal")
    match = SEALED_DIGEST_PATTERN.fullmatch(seal["description"])
    if match is None:
        raise ReleaseContractError("invalid previous release digest seal")
    return {
        "sourceSha": source_sha,
        "publicationUrl": seal["target_url"],
        "images": {
            name: {
                "ref": f"ghcr.io/sanqin888/{name}:{source_sha}",
                "digest": "sha256:" + digest,
            }
            for name, digest in zip(("sanq-api", "sanq-web"), match.groups())
        },
    }


def _verify_lineage(base: str, head: str, fetch) -> None:
    comparison = fetch(f"/repos/{REPOSITORY}/compare/{base}...{head}")
    if (not isinstance(comparison, dict)
        or comparison.get("status") not in ("ahead", "identical")
        or type(comparison.get("behind_by")) is not int
        or comparison["behind_by"] != 0
        or not isinstance(comparison.get("base_commit"), dict)
        or comparison["base_commit"].get("sha") != base
        or not isinstance(comparison.get("merge_base_commit"), dict)
        or comparison["merge_base_commit"].get("sha") != base):
        raise ReleaseContractError("exact candidate is not on the required main lineage")
    if head != "main" and comparison["status"] != (
        "identical" if base == head else "ahead"
    ):
        raise ReleaseContractError("candidate is not a forward release")


def verify_exact_candidate(current_sha: str, target_sha: str, fetch=github_json) -> dict[str, Any]:
    """Read-only exact candidate checks; never discover or substitute latest.

    The paired seal is the existing trusted-workflow boundary. Run metadata and
    main ancestry are additional checks, not an independent artifact signature.
    No compare files/commit-count budget is used to infer runtime compatibility.
    """
    current_sha, target_sha = require_sha(current_sha), require_sha(target_sha)
    candidate = sealed_release_for_sha(target_sha, fetch)

    _verify_lineage(target_sha, "main", fetch)
    _verify_lineage(current_sha, target_sha, fetch)
    publish_id = int(candidate["publicationUrl"].rsplit("/", 1)[1])
    publication = fetch(f"/repos/{REPOSITORY}/actions/runs/{publish_id}")
    if (not isinstance(publication, dict)
        or type(publication.get("id")) is not int or publication["id"] != publish_id
        or publication.get("path") != ".github/workflows/publish-images.yml"
        or publication.get("event") != "workflow_run"
        or publication.get("head_branch") != "main"
        or publication.get("status") != "completed"
        or publication.get("conclusion") != "success"
        or not isinstance(publication.get("repository"), dict)
        or publication["repository"].get("full_name") != REPOSITORY):
        raise ReleaseContractError("exact publication run is not successful and trusted")
    data = fetch(
        f"/repos/{REPOSITORY}/actions/workflows/ci.yml/runs"
        f"?event=push&head_sha={target_sha}&per_page=100"
    )
    if not isinstance(data, dict) or not isinstance(data.get("workflow_runs"), list):
        raise ReleaseContractError("exact main CI evidence missing")
    runs = [
        run for run in data["workflow_runs"]
        if isinstance(run, dict) and run.get("head_sha") == target_sha
        and run.get("head_branch") == "main" and run.get("event") == "push"
        and run.get("path") == ".github/workflows/ci.yml"
    ]
    if not runs:
        raise ReleaseContractError("exact main CI run missing")
    for run in runs:
        require_positive_int(run.get("id"), "CI run ID")
    if len({run["id"] for run in runs}) != len(runs):
        raise ReleaseContractError("duplicate exact main CI run identity")
    latest = max(runs, key=lambda run: run["id"])
    if (latest.get("status") != "completed" or latest.get("conclusion") != "success"
        or not isinstance(latest.get("repository"), dict)
        or latest["repository"].get("full_name") != REPOSITORY):
        raise ReleaseContractError("latest exact main CI is not successful")
    return {**candidate, "ciRunId": latest["id"]}


def verify_exact_rollback(current_sha: str, previous_sha: str, fetch=github_json) -> dict[str, Any]:
    """Authenticate the exact historical target, not its database compatibility."""
    current_sha, previous_sha = require_sha(current_sha), require_sha(previous_sha)
    if current_sha == previous_sha:
        raise ReleaseContractError("rollback target equals current release")
    # Reuse all exact target seal/CI/publication checks. Current app health or
    # a newer failed current CI run is not historical-target authentication.
    candidate = verify_exact_candidate(previous_sha, previous_sha, fetch)
    _verify_lineage(current_sha, "main", fetch)
    _verify_lineage(previous_sha, current_sha, fetch)
    return candidate


def discover_release(fetch=github_json, *, max_commits: int = 20) -> dict[str, Any]:
    """Find the newest sealed main commit; unsealed CI results are not releases."""
    if not 1 <= max_commits <= 100:
        raise ReleaseContractError("max commits must be between 1 and 100")
    commits = fetch(f"/repos/{REPOSITORY}/commits?sha=main&per_page={max_commits}")
    if not isinstance(commits, list):
        raise ReleaseContractError("invalid main commit listing")
    for commit in commits:
        if not isinstance(commit, dict):
            raise ReleaseContractError("invalid main commit item")
        source_sha = require_sha(commit.get("sha", ""))
        statuses = fetch(f"/repos/{REPOSITORY}/commits/{source_sha}/statuses?per_page=100")
        if not isinstance(statuses, list):
            raise ReleaseContractError("invalid GitHub status response")
        # Statuses are newest first; pending/failure supersedes old success.
        seal = next(
            (s for s in statuses if isinstance(s, dict) and s.get("context") == RELEASE_CONTEXT),
            None,
        )
        if seal is not None and is_sealed_status(seal):
            match = SEALED_DIGEST_PATTERN.fullmatch(seal["description"])
            if match is None:
                raise ReleaseContractError("malformed publication digest seal")
            digests = {
                "sanq-api": "sha256:" + match.group(1),
                "sanq-web": "sha256:" + match.group(2),
            }
            return {
                "schemaVersion": 1,
                "sourceSha": source_sha,
                "sourceBranch": "main",
                "publicationUrl": seal["target_url"],
                "sealedAt": seal.get("created_at"),
                "images": {
                    name: {
                        "ref": f"ghcr.io/sanqin888/{name}:{source_sha}",
                        "digest": digests[name],
                    }
                    for name in ("sanq-api", "sanq-web")
                },
            }
    raise ReleaseContractError(
        "no sealed paired-image release found in the inspected main history"
    )


def read_registry_manifest(path: Path) -> dict[str, Any]:
    """Extract the registry manifest digest from the exact received OCI JSON bytes.

    Buildx .Manifest is not guaranteed to include a top-level digest field.
    The registry manifest digest is SHA256 of the raw response bytes, not of
    parsed/reformatted JSON.
    """
    raw = path.read_bytes()
    manifest = json.loads(raw)
    if not isinstance(manifest, dict) or "digest" in manifest:
        raise ReleaseContractError("invalid raw registry manifest payload")
    return {**manifest, "digest": "sha256:" + hashlib.sha256(raw).hexdigest()}


def run_verify(args: argparse.Namespace) -> None:
    proof = create_release_proof(
        source_sha=args.source_sha,
        ci_run_id=args.ci_run_id,
        publish_run_id=args.publish_run_id,
        manifests={
            "sanq-api": read_registry_manifest(args.api_manifest),
            "sanq-web": read_registry_manifest(args.web_manifest),
        },
        configs={
            "sanq-api": json.loads(args.api_image.read_text(encoding="utf-8")),
            "sanq-web": json.loads(args.web_image.read_text(encoding="utf-8")),
        },
        generated_at=dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
    )
    validate_proof(proof)
    args.output.write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")
    print(f"Verified paired GHCR release {proof['sourceSha']}")


def run_seal(args: argparse.Namespace) -> None:
    proof = validate_proof(json.loads(args.proof.read_text(encoding="utf-8")))
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ReleaseContractError("sealing requires a GitHub Actions token")
    if (
        os.environ.get("GITHUB_ACTIONS") != "true"
        or os.environ.get("GITHUB_REPOSITORY") != REPOSITORY
        or os.environ.get("GITHUB_RUN_ID") != str(proof["publishRunId"])
    ):
        raise ReleaseContractError("seal requires the matching GitHub Actions publishing run")
    run_url = f"https://github.com/{REPOSITORY}/actions/runs/{proof['publishRunId']}"
    result = github_json(
        f"/repos/{REPOSITORY}/statuses/{proof['sourceSha']}",
        token=token,
        payload={
            "state": "success",
            "context": RELEASE_CONTEXT,
            # GitHub Status description supports at most 140 characters.
            # Both immutable manifest digests fit in 133 characters for a
            # public, token-free deployer to validate the pulled artifacts.
            "description": (
                "a:" + proof["images"]["sanq-api"]["digest"].removeprefix("sha256:")
                + " w:" + proof["images"]["sanq-web"]["digest"].removeprefix("sha256:")
            ),
            "target_url": run_url,
        },
    )
    if not isinstance(result, dict) or result.get("state") != "success":
        raise ReleaseContractError("release seal was not confirmed by GitHub")
    print(f"Sealed paired-image release {proof['sourceSha']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    verify = sub.add_parser("verify", help="Verify both published GHCR manifest records")
    verify.add_argument("--source-sha", required=True)
    verify.add_argument("--ci-run-id", type=int, required=True)
    verify.add_argument("--publish-run-id", type=int, required=True)
    verify.add_argument("--api-manifest", type=Path, required=True)
    verify.add_argument("--web-manifest", type=Path, required=True)
    verify.add_argument("--api-image", type=Path, required=True)
    verify.add_argument("--web-image", type=Path, required=True)
    verify.add_argument("--output", type=Path, required=True)
    seal = sub.add_parser("seal", help="GitHub Actions only: seal uploaded proof")
    seal.add_argument("--proof", type=Path, required=True)
    discover = sub.add_parser("discover", help="Read-only: newest sealed main SHA")
    discover.add_argument("--max-commits", type=int, default=20)
    discover.add_argument("--pretty", action="store_true")
    preflight = sub.add_parser("api-preflight", help="Root VM read-only authenticated quota observation")
    preflight.add_argument("--source-sha", required=True)
    preflight.add_argument("--operation", choices=("installation", "release"), required=True)
    args = parser.parse_args()
    try:
        if args.command == "verify":
            run_verify(args)
        elif args.command == "seal":
            run_seal(args)
        elif args.command == "api-preflight":
            report = require_vm_api_budget(args.source_sha, installation=args.operation == "installation")
            if report is None:
                raise ReleaseContractError("API preflight requires the fixed VM Runtime or bootstrap")
            print(json.dumps(report, sort_keys=True))
        else:
            candidate = discover_release(fetch=github_json, max_commits=args.max_commits)
            print(json.dumps(candidate, indent=2 if args.pretty else None))
    except (ReleaseContractError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Release contract blocked: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
