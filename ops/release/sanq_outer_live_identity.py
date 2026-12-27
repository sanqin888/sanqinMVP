"""Internal Runtime/Ops protected Docker identity and strict readback types.

Pure shared contract; no filesystem access, host command or authority.
The existing live probe re-exports these unchanged names for its callers.
"""
import dataclasses
import json
import re

from sanq_outer_perimeter import PerimeterRejected, need


VHOSTS = {"api": "sanq-api.conf", "web": "sanq-web.conf"}
ROLES = ("api", "web", "worker", "db")
CONTAINER_ID = re.compile(r"[0-9a-f]{64}\Z")
IMAGE_ID = re.compile(r"sha256:[0-9a-f]{64}\Z")
MAX_DOCKER = 256 * 1024


@dataclasses.dataclass(frozen=True)
class ContainerPin:
    container_id: str
    image_id: str
    started_at: str
    restart_count: int

    def __post_init__(self):
        need(type(self.container_id) is str and CONTAINER_ID.fullmatch(self.container_id),
             "invalid protected Docker container ID")
        need(type(self.image_id) is str and IMAGE_ID.fullmatch(self.image_id),
             "invalid protected Docker image")
        need(type(self.started_at) is str and len(self.started_at) <= 48
             and self.started_at.endswith("Z"), "invalid protected Docker generation")
        need(type(self.restart_count) is int and self.restart_count >= 0,
             "invalid protected restart count")


@dataclasses.dataclass(frozen=True)
class LivePins:
    """Data from independently authenticated current-round Protection evidence.

    The data's signature/parent receipt must be checked OUTSIDE this module.
    This container is only a consistency binding, never an operator approval.
    """
    scope_sha256: str
    originals_sha256: dict
    containers: dict
    clover: ContainerPin
    nginx_main_pid: int
    nginx_invocation_id: str

    def __post_init__(self):
        need(type(self.scope_sha256) is str and CONTAINER_ID.fullmatch(self.scope_sha256),
             "unbound protection scope")
        need(type(self.originals_sha256) is dict and set(self.originals_sha256) == set(VHOSTS),
             "missing original Nginx hashes")
        for value in self.originals_sha256.values():
            need(type(value) is str and CONTAINER_ID.fullmatch(value),
                 "invalid original Nginx hash")
        need(type(self.containers) is dict and set(self.containers) == set(ROLES)
             and all(type(v) is ContainerPin for v in self.containers.values()),
             "incomplete protected container generations")
        need(len({v.container_id for v in self.containers.values()}) == len(ROLES),
             "duplicate protected container identity")
        need(type(self.clover) is ContainerPin
             and self.clover.container_id not in
                 {v.container_id for v in self.containers.values()},
             "missing independent Clover generation")
        need(type(self.nginx_main_pid) is int and self.nginx_main_pid > 1
             and type(self.nginx_invocation_id) is str
             and re.fullmatch(r"[0-9a-f]{32}", self.nginx_invocation_id),
             "invalid Nginx manager generation")


def _docker(raw, pin):
    need(type(raw) is bytes and 0 < len(raw) <= MAX_DOCKER,
         "invalid Docker inspect receipt")
    try:
        value = json.loads(raw)
        need(type(value) is dict and type(value["State"]) is dict
             and type(value["HostConfig"]) is dict,
             "invalid Docker inspect structure")
        state = value["State"]
        need(value["Id"] == pin.container_id and value["Image"] == pin.image_id
             and value["Created"] is not None and type(value["RestartCount"]) is int
             and value["RestartCount"] == pin.restart_count
             and state["StartedAt"] == pin.started_at
             and state["Restarting"] is False and state["Dead"] is False,
             "protected Docker generation or identity changed")
        need(type(state["Running"]) is bool and
             (state["Running"], state["Status"]) in
             ((True, "running"), (False, "exited")),
             "ambiguous Docker runtime state")
        return value
    except (KeyError, TypeError, ValueError) as exc:
        raise PerimeterRejected("invalid or incomplete Docker inspect") from exc


