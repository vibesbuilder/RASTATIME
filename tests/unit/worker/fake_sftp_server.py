"""
RASTATIME 2026-12-06 - a minimal SFTP version 3 server on stdin/stdout for
the end-to-end test of the catch-up export (test_rewind_export.py).

The real ``sftp.exe`` starts it through ``sftp -S <wrapper.cmd>`` instead of
``ssh``, so the batch file, the quoting of paths with spaces, ``.part`` +
rename and the exit codes are exercised for real - only the SSH transport
is left out.  It serves the folder given as the first argument as ``/``
(like a chroot inbox), advertises ``posix-rename@openssh.com`` and writes
one JSON line per request to the log file (second argument).  REMOVE and
RMDIR are refused and logged - the export must never delete anything.

    python -I fake_sftp_server.py <root> <log> [fail-on-substring]

With a third argument every OPEN of a path containing it fails (to test a
broken batch).
"""

from __future__ import annotations

import json
import os
import struct
import sys
from pathlib import Path

INIT, VERSION, OPEN, CLOSE, READ, WRITE, LSTAT, FSTAT = 1, 2, 3, 4, 5, 6, 7, 8
SETSTAT, FSETSTAT, OPENDIR, READDIR, REMOVE, MKDIR, RMDIR = 9, 10, 11, 12, 13, 14, 15
REALPATH, STAT, RENAME, EXTENDED = 16, 17, 18, 200
STATUS, HANDLE, DATA, NAME, ATTRS = 101, 102, 103, 104, 105
OK, EOF, NO_SUCH_FILE, PERMISSION_DENIED, FAILURE, OP_UNSUPPORTED = 0, 1, 2, 3, 4, 8
PF_WRITE, PF_CREAT, PF_TRUNC = 0x02, 0x08, 0x10


class Reader:
    def __init__(self, data: bytes):
        self.data, self.pos = data, 0

    def u32(self) -> int:
        (value,) = struct.unpack(">I", self.data[self.pos : self.pos + 4])
        self.pos += 4
        return value

    def u64(self) -> int:
        (value,) = struct.unpack(">Q", self.data[self.pos : self.pos + 8])
        self.pos += 8
        return value

    def string(self) -> bytes:
        size = self.u32()
        value = self.data[self.pos : self.pos + size]
        self.pos += size
        return value

    def attrs(self) -> None:
        flags = self.u32()
        if flags & 0x1:
            self.u64()
        if flags & 0x2:
            self.u32(), self.u32()
        if flags & 0x4:
            self.u32()
        if flags & 0x8:
            self.u32(), self.u32()
        if flags & 0x80000000:
            for _ in range(self.u32()):
                self.string(), self.string()


def s(value: bytes | str) -> bytes:
    raw = value.encode("utf-8") if isinstance(value, str) else value
    return struct.pack(">I", len(raw)) + raw


def attrs_of(path: Path) -> bytes:
    st = path.stat()
    perm = 0o40755 if path.is_dir() else 0o100644
    return struct.pack(">IQII", 0x1 | 0x4 | 0x8, st.st_size, perm, int(st.st_mtime)) + struct.pack(
        ">I", int(st.st_mtime)
    )


class Server:
    def __init__(self, root: Path, log: Path, fail_on: str = ""):
        self.root = root.resolve()
        self.log_file = open(log, "a", encoding="utf-8")  # noqa: SIM115 - lives as long as the process
        self.fail_on = fail_on
        self.handles: dict[bytes, object] = {}
        self.next_handle = 0
        self.out = sys.stdout.buffer
        self.inp = sys.stdin.buffer

    def log(self, op: str, **kw) -> None:
        self.log_file.write(json.dumps({"op": op, **kw}) + "\n")
        self.log_file.flush()

    def local(self, raw: bytes) -> tuple[str, Path]:
        text = raw.decode("utf-8")
        parts = [p for p in text.replace("\\", "/").split("/") if p not in ("", ".")]
        if ".." in parts:
            raise PermissionError(text)
        return "/" + "/".join(parts), self.root.joinpath(*parts)

    def send(self, kind: int, body: bytes) -> None:
        self.out.write(struct.pack(">IB", len(body) + 1, kind) + body)
        self.out.flush()

    def status(self, rid: int, code: int, message: str = "") -> None:
        self.send(STATUS, struct.pack(">II", rid, code) + s(message) + s(""))

    def read_packet(self) -> tuple[int, Reader] | None:
        head = self.inp.read(4)
        if len(head) < 4:
            return None
        (size,) = struct.unpack(">I", head)
        body = b""
        while len(body) < size:
            chunk = self.inp.read(size - len(body))
            if not chunk:
                return None
            body += chunk
        return body[0], Reader(body[1:])

    def serve(self) -> None:
        while True:
            packet = self.read_packet()
            if packet is None:
                return
            kind, r = packet
            if kind == INIT:
                self.send(VERSION, struct.pack(">I", 3) + s("posix-rename@openssh.com") + s("1"))
                continue
            rid = r.u32()
            try:
                self.handle(kind, rid, r)
            except FileNotFoundError:
                self.status(rid, NO_SUCH_FILE, "No such file")
            except PermissionError:
                self.status(rid, PERMISSION_DENIED, "Permission denied")
            except OSError as exc:
                self.status(rid, FAILURE, str(exc))

    def handle(self, kind: int, rid: int, r: Reader) -> None:  # noqa: C901 - one branch per request type
        if kind == REALPATH:
            path, _ = self.local(r.string())
            self.send(NAME, struct.pack(">II", rid, 1) + s(path) + s(path) + struct.pack(">I", 0))
        elif kind in (STAT, LSTAT):
            path, local = self.local(r.string())
            self.send(ATTRS, struct.pack(">I", rid) + attrs_of(local))
        elif kind == OPEN:
            path, local = self.local(r.string())
            flags = r.u32()
            r.attrs()
            self.log("open", path=path, write=bool(flags & PF_WRITE))
            if self.fail_on and self.fail_on in path:
                raise PermissionError(path)
            mode = (
                "r+b"
                if local.exists() and not flags & PF_TRUNC
                else "wb"
                if flags & PF_WRITE
                else "rb"
            )
            handle = str(self.next_handle).encode()
            self.next_handle += 1
            self.handles[handle] = open(local, mode)  # noqa: SIM115 - closed by CLOSE
            self.send(HANDLE, struct.pack(">I", rid) + s(handle))
        elif kind == WRITE:
            handle, offset, data = r.string(), r.u64(), r.string()
            fh = self.handles[handle]
            fh.seek(offset)
            fh.write(data)
            self.status(rid, OK)
        elif kind == READ:
            handle, offset, size = r.string(), r.u64(), r.u32()
            fh = self.handles[handle]
            fh.seek(offset)
            data = fh.read(size)
            if not data:
                self.status(rid, EOF, "EOF")
            else:
                self.send(DATA, struct.pack(">I", rid) + s(data))
        elif kind == FSTAT:
            handle = r.string()
            st = os.fstat(self.handles[handle].fileno())
            self.send(ATTRS, struct.pack(">IIQ", rid, 0x1, st.st_size))
        elif kind == CLOSE:
            handle = r.string()
            self.handles.pop(handle).close()
            self.status(rid, OK)
        elif kind in (SETSTAT, FSETSTAT):
            self.status(rid, OK)
        elif kind == MKDIR:
            path, local = self.local(r.string())
            self.log("mkdir", path=path)
            local.mkdir()  # an existing folder fails, as on a real server
            self.status(rid, OK)
        elif kind == RENAME:
            old, old_local = self.local(r.string())
            new, new_local = self.local(r.string())
            self.log("rename", old=old, new=new, posix=False)
            if new_local.exists():
                raise OSError("target exists")
            old_local.rename(new_local)
            self.status(rid, OK)
        elif kind == EXTENDED:
            request = r.string().decode()
            if request != "posix-rename@openssh.com":
                self.status(rid, OP_UNSUPPORTED, request)
                return
            old, old_local = self.local(r.string())
            new, new_local = self.local(r.string())
            self.log("rename", old=old, new=new, posix=True)
            os.replace(old_local, new_local)
            self.status(rid, OK)
        elif kind in (REMOVE, RMDIR):
            path, _ = self.local(r.string())
            self.log("violation", kind="remove" if kind == REMOVE else "rmdir", path=path)
            raise PermissionError(path)
        else:
            self.log("unsupported", kind=kind)
            self.status(rid, OP_UNSUPPORTED, f"request {kind}")


if __name__ == "__main__":
    Server(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else "").serve()
