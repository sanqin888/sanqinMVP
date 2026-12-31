"""Read-only historical R3 anchors, from reviewed R3 outer source.

Original SHA256 822a09926cd800155302e67420839b6ef6ee94af780ef3352644caee065cd470.
These pins are intentionally not derived from the live files nor from the new
Protection. They describe the original F8/F9 incident and previous Bootstrap.
Do not execute the old source or infer a new pin after drift.
"""
import contextlib
import os
from pathlib import Path
import re
import stat
import subprocess

from sanq_outer_perimeter import need, digest

PREVIOUS = '8c60000e7b3d6ace31ad912217c751cd70f57de2'

OLD_RID = '410f1b04faf65f37cf5014b0d3cfd3ad11a0aac7b9bb2a5fd6343b66938b3a1e'

RID = '2e484d71d00dda823684984475e7df38dcd0877d73ed77b4236db0292adac12e'

OLD_FILES = {'ops/release/install_minimal_executor.py': 'c975678650c282b732a0c42fe7baeb46458765fe9775c784dc17fcf175860631', 'ops/release/release_contract.py': 'a50fced9b19b17d8f2963735180737892dd5e785f518baf999c7721a7276b1cb', 'ops/runtime/build_bundle.py': '5fc9a6dacc4ee86ca4a7d87c58df8dffb333427d90d5050e95dd4d7d65767223', 'ops/runtime/versioned_release_contract.py': '988f2c4c1c158a25dadc53db1a0936f04b0e85bcaf1781c06141b9a68fea3637', 'ops/runtime/runtime_trust.py': '1ce6c7a04dc16b2bf284601ca632359f4dc2fe9765f378fbf594c40400435c30'}

FAILED_IID = '96b54e0815e91a23b0cf9a56c8b9493df920a4a9d2c703eee72e437dd7589abf'

OLD_RETAINED = {'current-runtime-archive.tar.gz': '8bd4d6c3d6ad1a942841c8cd7c81d47067c70f553bc4f445120ed60fe3323c84', 'delivery-kit.tar.gz': '8c6b0ab5a6901b665c651408943d2b3b715913a133ebb954e4fc644847e67652', 'retained.json': '620474d685fe6aac1a8db4261176e00712e5463205711aafe2f92d8219dcec35', 'retaining.json': 'e671b242952f8d6df7805efa0b01d3cde4660392e8d3e7056b1c3615ca46ff45'}

FAILED_TRANSACTION = {'intent.json': 'b49fe0e5b16c7d599bb221bd19a7b3087542e89582ae8d569a04cfc665981050', 'task-originals.json': '9dac2c80cc10360e851e955c5af785c6110c7b19b6103fca69664b137d0a9268', 'writers.json': '0f214554ff10c22c69af6ce5be1895ac25c3c39af6e2451355206cff59e2cd95'}

FAILED_MANAGER = {'ActiveState': 'failed', 'SubState': 'failed', 'ControlPID': '0', 'ExecMainCode': '1', 'ExecMainStatus': '1', 'InvocationID': 'dc4b4b27d6d34f00845a9f2a5ed2e701', 'LoadState': 'loaded', 'MainPID': '0', 'Result': 'exit-code', 'Transient': 'yes'}

FAILED_MANAGER_EXEC = {'ExecStart': 'f6c20726c427a4d21e46ad4a3459ee08f2cb6bd815b8f9dfa29458d3490ef01f', 'ExecStopPost': '584d1f44afb8894b84ef1bab9f47cde903067f1f76d37202b06b22093c6aa31a'}

OBSERVED_MANAGER_EXEC = {'ExecStart': '1a879f7accba3f45919a4bd679e5424c520bde7e318c3bb3b0054be832460b52', 'ExecStopPost': 'b7aa46248be94f52da8c4f507cffefa5fac566c239e9bf41b3fe6949a28977e9'}

STAGE_NONCE = '9adedeaa59d3473a827417efea2f8d0b'

def stamp(st):
    return (st.st_dev, st.st_ino, st.st_uid, st.st_gid, st.st_mode,
            st.st_nlink, st.st_size, st.st_mtime_ns, st.st_ctime_ns)

def directory(path, uid=0, gid=0, private=True):
    st = path.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == uid and st.st_gid == gid
         and (stat.S_IMODE(st.st_mode) == 0o700 if private else not st.st_mode & 0o022),
         "directory metadata differs: " + str(path))
    return st

def read(path, maximum, uid=0, gid=0):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        st = os.fstat(fd)
        need(stat.S_ISREG(st.st_mode) and st.st_uid == uid and st.st_gid == gid
             and st.st_nlink == 1 and stat.S_IMODE(st.st_mode) == 0o600
             and 0 < st.st_size <= maximum, "file metadata differs: " + str(path))
        with os.fdopen(os.dup(fd), "rb") as stream:
            raw = stream.read(maximum + 1)
        need(len(raw) == st.st_size and stamp(st) == stamp(os.fstat(fd)) == stamp(path.lstat()),
             "file changed during read: " + str(path))
        return raw
    finally:
        os.close(fd)

def check_tree(base, version, hashes):
    inventory = {
        base: {version},
        base / version: {"ops"},
        base / version / "ops": {"release", "runtime"},
        base / version / "ops/release": {"install_minimal_executor.py", "release_contract.py"},
        base / version / "ops/runtime": {"build_bundle.py", "versioned_release_contract.py", "runtime_trust.py"},
    }
    for path, names in inventory.items():
        directory(path)
        need(set(os.listdir(path)) == names, "bootstrap inventory differs: " + str(path))
    return {name: digest(read(base / version / name, 2 * 1024 * 1024)) for name in hashes}

def check_bootstrap(base, version, hashes):
    need(check_tree(base, version, hashes) == hashes, "bootstrap source hashes differ")

def manager_only():
    command = ["/usr/bin/systemctl", "list-units", "--all", "--type=service",
               "--no-legend", "--plain", "--no-pager", "sanq-runtime-install-*.service"]
    values = {}
    for line in subprocess.check_output(command, text=True, env=ENV, stdin=subprocess.DEVNULL, timeout=30).splitlines():
        fields = line.split()
        if not fields:
            continue
        unit = fields[0]
        need(re.fullmatch(r"sanq-runtime-install-[0-9a-f]{64}\.service", unit), "unexpected installation unit")
        raw = subprocess.check_output(
            ["/usr/bin/systemctl", "show", "--no-pager",
             "--property=ActiveState,MainPID,ControlPID", unit],
            text=True, env=ENV, stdin=subprocess.DEVNULL, timeout=30)
        props = dict(line.split("=", 1) for line in raw.splitlines() if line)
        need(set(props) == {"ActiveState", "MainPID", "ControlPID"}
             and props["ActiveState"] in {"inactive", "failed"}
             and props["MainPID"] == props["ControlPID"] == "0", "installation unit not idle")
        values[unit] = props
    need("sanq-runtime-install-" + RID + ".service" not in values, "new RID unit already exists")
    old_unit = "sanq-runtime-install-" + OLD_RID + ".service"
    need(old_unit in values, "historical failed installation manager missing")
    need(set(FAILED_MANAGER_EXEC) == set(OBSERVED_MANAGER_EXEC) == {"ExecStart", "ExecStopPost"},
         "manager evidence inventory differs")
    keys = sorted(set(FAILED_MANAGER) | set(OBSERVED_MANAGER_EXEC))
    raw = subprocess.check_output(
        ["/usr/bin/systemctl", "show", "--no-pager", "--property=" + ",".join(keys), old_unit],
        text=True, env=ENV, stdin=subprocess.DEVNULL, timeout=30)
    props = dict(line.split("=", 1) for line in raw.splitlines() if line)
    need(set(props) == set(keys)
         and all(props[k] == v for k, v in FAILED_MANAGER.items())
         and all(digest(props[k].encode()) == v for k, v in OBSERVED_MANAGER_EXEC.items()),
         "historical failed manager identity or exact newly observed display differs")
    return {"units": values, "failedManager": FAILED_MANAGER,
            "archivedFailedManagerExecSha256": FAILED_MANAGER_EXEC,
            "observedFailedManagerExecSha256": OBSERVED_MANAGER_EXEC}

ENV = {"PATH": "/usr/bin:/bin", "HOME": "/root", "LANG": "C", "LC_ALL": "C"}

ANCHOR = Path("/opt/sanq")

STATE = ANCHOR / "deploy-state"

HANDOFF = ANCHOR / ("install-handoff-f8d971c5-" + STAGE_NONCE)

ARCHIVE_TARGET = ANCHOR / ("install-incident-archive-" + FAILED_IID)

def dir_identity(st):
    return (st.st_dev, st.st_ino, st.st_uid, st.st_gid, st.st_mode, st.st_nlink)

def dir_read_checked(parent_fd, leaf, private=True):
    fd = os.open(leaf, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent_fd)
    try:
        info = os.fstat(fd)
        actual = os.stat(leaf, dir_fd=parent_fd, follow_symlinks=False)
        need(stat.S_ISDIR(info.st_mode) and info.st_uid == info.st_gid == 0
             and (stat.S_IMODE(info.st_mode) == 0o700 if private else not info.st_mode & 0o022)
             and dir_identity(info) == dir_identity(actual), "directory identity or protection differs")
        return fd
    except BaseException:
        os.close(fd)
        raise

def record_inventory_fd(fd):
    need(set(os.listdir(fd)) == set(FAILED_TRANSACTION), "archived transaction inventory differs")
    result = {}
    for name,expected_hash in sorted(FAILED_TRANSACTION.items()):
        record = os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
        try:
            st = os.fstat(record)
            need(stat.S_ISREG(st.st_mode) and st.st_uid == st.st_gid == 0 and st.st_nlink == 1
                 and stat.S_IMODE(st.st_mode) == 0o600 and 0 < st.st_size <= 16384,
                 "historical transaction original metadata differs: "+name)
            with os.fdopen(os.dup(record),"rb") as reader:
                raw = reader.read(16385)
            need(len(raw) == st.st_size and digest(raw) == expected_hash
                 and stamp(st) == stamp(os.fstat(record))
                 == stamp(os.stat(name,dir_fd=fd,follow_symlinks=False)),
                 "historical transaction original changed: "+name)
            result[name] = {"sha256": expected_hash, "stamp": stamp(st)}
        finally:
            os.close(record)
    need(set(os.listdir(fd)) == set(FAILED_TRANSACTION), "historical transaction inventory changed")
    return result

def open_anchored(stack):
    # Open and retain the trusted root -> opt -> sanq -> deploy-state -> installation-runs.
    anchor = os.open("/",os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    stack.callback(os.close,anchor)
    for name in ("opt","sanq"):
        anchor = dir_read_checked(anchor,name,private=False)
        stack.callback(os.close,anchor)
    state = dir_read_checked(anchor,"deploy-state")
    stack.callback(os.close,state)
    runs = dir_read_checked(state,"installation-runs")
    stack.callback(os.close,runs)
    need(dir_identity(os.fstat(anchor)) == dir_identity(directory(ANCHOR,private=False))
         and dir_identity(os.fstat(state)) == dir_identity(directory(STATE))
         and dir_identity(os.fstat(runs)) == dir_identity(directory(STATE/"installation-runs")),
         "anchored path identity differs")
    return anchor,state,runs

ARCHIVE_INODES={"intent.json":305461,"task-originals.json":305470,"writers.json":305469}

PRIVATE_FILES={"retaining.json","delivery-kit.tar.gz","current-runtime-archive.tar.gz","retained.json"}


class R3History:
    """The old incident and bootstrap must remain exact for this host lineage."""
    def check(self):
        need(os.geteuid() == 0, "root-only historical check")
        for path in (Path("/"), Path("/opt"), ANCHOR):
            directory(path, private=False)
        directory(HANDOFF)
        check_bootstrap(HANDOFF/"previous-bootstrap", PREVIOUS, OLD_FILES)
        with contextlib.ExitStack() as stack:
            anchor, state, runs = open_anchored(stack)
            need(not os.listdir(runs), "active installation namespace not empty")
            archive = dir_read_checked(anchor, ARCHIVE_TARGET.name)
            stack.callback(os.close, archive)
            st = os.fstat(archive)
            need((st.st_dev,st.st_ino) == (66305,305460),
                 "historical incident archive inode differs")
            records = record_inventory_fd(archive)
            need(all(tuple(row["stamp"][:2]) == (66305,ARCHIVE_INODES[name])
                     for name,row in records.items()), "historical transaction inode differs")
            need(dir_identity(st) == dir_identity(ARCHIVE_TARGET.lstat()),
                 "historical incident archive switched")
        retained = STATE/"installations"
        directory(retained)
        folder = retained/OLD_RID
        directory(folder)
        need(set(os.listdir(folder)) == PRIVATE_FILES, "old retained inventory differs")
        need({name:digest(read(folder/name,20*1024*1024)) for name in PRIVATE_FILES}
             == OLD_RETAINED, "old retained originals changed")
        manager_only()
        return True
