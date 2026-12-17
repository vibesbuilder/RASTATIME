"""
RASTATIME 2026-11-14 - copy finished recordings to a second folder.

Settings -> Local Machine -> Show Recording -> "Copy finished recordings
to": the folder (usually on a network drive) where the show makers pick up
their recordings.  Since 2026-12-06 (§23.150) the 24/7 recording has its
own "Copy finished hours to", and both may delete the original once the
copy is verified.  ``manage.py recording_copy`` - fired every two minutes
by the Windows task RASTATIME-RecordingCopy, which runs under an account
that may write there (the services run as SYSTEM and may not) - copies
every recording that

  * was finished after the setting was switched on (``..._since``),
  * is not being written any more (no other process has it open, and its
    last write is a few seconds old; a 24/7 hour only after the hour),
  * has not been copied before (ledger), so a file a show maker moved away
    from the target is not put back,

into the target: show recordings flat, the 24/7 hours (audio parts and the
``.cues.json`` sidecar) in their ``YYYY-MM-DD`` day folder.  First as
``<name>.part``, read back and compared by SHA-256, then renamed, so nobody
picks up half a file.  Nothing is ever deleted or overwritten at the
target; a name that is taken by a different file gets " (2)".

"Delete the original after the copy" (off by default) removes a file from
the recording folder only when its copy was verified at copy time, the
file has not changed since, its last write is at least
``DELETE_GRACE_SECONDS`` old and the job's own condition holds (a show
recording: its library import has finished when "Copy Show Recordings into
Library" is on: a library row holds its content - MD5 of the original,
remembered in the ledger - or, for older files, the episode at the time in
its file name has its library file).  Copies made before 2026-12-06 carry
no checksum and are never deleted.

The result of every run is stored as JSON in ``cc_pref`` (status line of
the settings page).  The functions below take plain paths and dicts, so
they are testable without a database; only the ``*_from_settings``
functions touch the settings.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Optional

from rastatime_shared import recording_segments

SOURCE_KEY = "local_recording_folder"
TARGET_KEY = "local_recording_copy_folder"
SINCE_KEY = "local_recording_copy_since"
STATE_KEY = "local_recording_copy_state"
DELETE_KEY = "local_recording_copy_delete_original"
LIBRARY_KEY = "local_recording_copy_to_library"
#: catch-up export to RASTAREWIND (23.151): while it is on, a 24/7 original
#: waits for its upload (rastatime_worker.rewind_export, cc_rewind_upload)
REWIND_ENABLED_KEY = "rewind_export_enabled"
REWIND_WINDOW_KEY = "rewind_export_window_days"
REWIND_TABLE = "cc_rewind_upload"

AUDIO_EXTENSIONS = frozenset({".mp3", ".m4a", ".aac", ".ogg", ".opus"})
CUES_SUFFIX = ".cues.json"
#: Liquidsoap's start-up sentinel and aborted recordings are tiny.
MIN_BYTES = 64 * 1024
#: A file whose last write is younger than this may still be flushed.
SETTLE_SECONDS = 15.0
#: A 24/7 piece counts as finished this long after its end (the recorder
#: rotates at the boundary, the cue writer writes the piece's last marks).
HOUR_MARGIN_SECONDS = 90.0
#: An original is deleted at the earliest this long after its last write.
DELETE_GRACE_SECONDS = 600.0
PART_SUFFIX = ".part"
COPY_CHUNK = 1024 * 1024
MAX_MESSAGE = 300

#: "<YYYY-MM-DD HH-MM>[.N].<ext>" / "...cues.json" of the 24/7 recorder -
#: a piece of 60, 30, 15 or 10 minutes named after its start (§23.170;
#: full hours = "<HH>-00" as before)
HOUR_NAME = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2}) (\d{2})-(\d{2})(?:\.\d+)?\.(?:cues\.json|mp3|m4a|aac|ogg|opus)$",
    re.IGNORECASE,
)
DAY_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}$")
#: "<YYYY-MM-DD HH-MM-SS> - <show>.<ext>" of the per-show recorder
SHOW_STAMP = re.compile(r"^(\d{4})-(\d{2})-(\d{2}) (\d{2})-(\d{2})-(\d{2})\b")


@dataclass(frozen=True)
class Job:
    """One copy job: its settings keys and the layout of its recordings."""

    label: str  # prefix of the log lines ("" for the show recordings)
    source_key: str
    target_key: str
    since_key: str
    state_key: str
    delete_key: str
    hourly: bool  # 24/7 layout: day folders kept, cue sidecars, hour must be over
    lookback_days: Optional[float]  # older files are left out and forgotten


SHOW_JOB = Job("", SOURCE_KEY, TARGET_KEY, SINCE_KEY, STATE_KEY, DELETE_KEY, False, None)
HOURLY_JOB = Job(
    "24/7",
    "local_247_recording_folder",
    "local_247_recording_copy_folder",
    "local_247_recording_copy_since",
    "local_247_recording_copy_state",
    "local_247_recording_copy_delete_original",
    True,
    14.0,
)


def utc_iso(ts: Optional[float] = None) -> str:
    moment = datetime.fromtimestamp(time.time() if ts is None else ts, tz=UTC)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc(value) -> Optional[float]:
    """Epoch seconds of an ISO-8601 UTC text ("...Z"), None when unreadable."""
    text = str(value or "").strip()
    if not text:
        return None
    try:
        moment = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=UTC)
    return moment.timestamp()


def is_locked(path: Path) -> bool:
    """
    True while another process has the file open for WRITING (Windows):
    an open that shares reading only fails with a sharing violation then.
    Liquidsoap keeps the recording open until the show ends.  Readers (the
    library import, a virus scanner) do not count and are not disturbed by
    the probe.  Elsewhere there is no such test; the settle time alone
    decides.
    """
    if sys.platform != "win32":
        return False
    import ctypes  # noqa: PLC0415
    from ctypes import wintypes  # noqa: PLC0415

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateFileW.restype = wintypes.HANDLE
    kernel32.CreateFileW.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.LPVOID,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.HANDLE,
    ]
    generic_read, share_read, open_existing = 0x80000000, 0x1, 3
    handle = kernel32.CreateFileW(str(path), generic_read, share_read, None, open_existing, 0, None)
    if handle == wintypes.HANDLE(-1).value:
        return True
    kernel32.CloseHandle(wintypes.HANDLE(handle))
    return False


def ledger_key(source: Path, path: Path) -> str:
    return path.relative_to(source).as_posix()


def is_cues(path: Path) -> bool:
    return path.name.lower().endswith(CUES_SUFFIX)


def hour_end(name: str, plan: tuple = ()) -> Optional[datetime]:
    """
    Local wall-clock end of the 24/7 piece a file belongs to (naive), None
    for other names.  The length is the one the plan gives for the start of
    the piece (§23.170, ``rastatime_shared.recording_segments``; no plan =
    a full hour).
    """
    match = HOUR_NAME.match(name)
    if not match:
        return None
    year, month, day, hour, minute = (int(x) for x in match.groups())
    try:
        return recording_segments.wall_end(datetime(year, month, day, hour, minute), plan)
    except (ValueError, OverflowError, OSError):
        return None


def hour_finished(name: str, local_now: datetime, plan: tuple = ()) -> bool:
    end = hour_end(name, plan)
    return end is not None and local_now >= end + timedelta(seconds=HOUR_MARGIN_SECONDS)


def read_plan() -> tuple:
    """The stored plan of the 24/7 piece length (§23.170); () = full hours."""
    from . import root as storage_root  # noqa: PLC0415

    return recording_segments.parse_plan(
        storage_root.read_setting(recording_segments.PLAN_KEY) or ""
    )


def local_now_of(now: float) -> datetime:
    """The machine's local wall clock (naive) - the recorder names its files by it."""
    return datetime.fromtimestamp(now)


def find_candidates(
    source: Path,
    since: float,
    ledger: dict,
    now: float,
    locked: Callable[[Path], bool] = is_locked,
    hourly: bool = False,
    lookback: Optional[float] = None,
    local_now: Optional[datetime] = None,
    plan: tuple = (),
) -> list[Path]:
    """The finished recordings that have not been copied yet, oldest first."""
    local_now = local_now or local_now_of(now)
    oldest = max(since, now - lookback) if lookback else since
    found: list[tuple[float, Path]] = []
    for root, _dirs, files in os.walk(source):
        for name in files:
            path = Path(root) / name
            cues = hourly and is_cues(path)
            if path.suffix.lower() not in AUDIO_EXTENSIONS and not cues:
                continue
            if hourly and not hour_finished(name, local_now, plan):
                continue
            try:
                stat = path.stat()
            except OSError:
                continue
            if (not cues and stat.st_size < MIN_BYTES) or stat.st_mtime < oldest:
                continue
            if now - stat.st_mtime < SETTLE_SECONDS:
                continue
            if ledger_key(source, path) in ledger:
                continue
            if locked(path):
                continue
            found.append((stat.st_mtime, path))
    if hourly:
        # hour by hour, the sidecar after its audio (it is written during
        # the hour, so it is older): a receiver sees the sidecar last
        def hour_order(item):
            path = item[1]
            return (hour_end(path.name, plan) or datetime.min, is_cues(path), str(path))

        return [path for _mtime, path in sorted(found, key=hour_order)]
    return [path for _mtime, path in sorted(found, key=lambda f: (f[0], str(f[1])))]


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(COPY_CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


class _HashingReader:
    """A file object that hashes what is read through it."""

    def __init__(self, handle):
        self._handle = handle
        self.digest = hashlib.sha256()

    def read(self, size=-1):
        data = self._handle.read(size)
        self.digest.update(data)
        return data


def free_target_name(
    target: Path, name: str, size: int, sha256: Optional[Callable[[], str]] = None
) -> tuple[Optional[str], bool]:
    """
    ``(file name to write, already_there)``.  A file of this name and size
    (and, when ``sha256`` is given, the same content) at the target counts
    as copied - nothing is written; a different file of this name is never
    overwritten - the copy gets " (2)", " (3)", ...
    """
    stem, suffix = os.path.splitext(name)
    if name.lower().endswith(CUES_SUFFIX):
        stem, suffix = name[: -len(CUES_SUFFIX)], name[-len(CUES_SUFFIX) :]
    candidate = name
    for number in range(2, 100):
        existing = target / candidate
        if not existing.exists():
            return candidate, False
        try:
            if existing.stat().st_size == size and (
                sha256 is None or sha256_of(existing) == sha256()
            ):
                return None, True
        except OSError:
            pass
        candidate = f"{stem} ({number}){suffix}"
    raise OSError(f"no free name for {name} in {target}")


def copy_one(path: Path, target: Path) -> tuple[str, int, bool, str]:
    """
    Copy one file into ``target``; ``(name at the target, bytes, written,
    sha256)``.  Written as ``<name>.part``, read back and compared by
    SHA-256, renamed when complete.  A file already at the target with the
    same content counts as copied (verified the same way).
    """
    size = path.stat().st_size
    source_sum: list[str] = []

    def source_sha() -> str:
        if not source_sum:
            source_sum.append(sha256_of(path))
        return source_sum[0]

    name, already_there = free_target_name(target, path.name, size, source_sha)
    if already_there:
        return path.name, size, False, source_sha()
    part = target / (name + PART_SUFFIX)
    try:
        if part.exists():
            part.unlink()  # our own leftover of an interrupted run
        with open(path, "rb") as src, open(part, "wb") as dst:
            reader = _HashingReader(src)
            shutil.copyfileobj(reader, dst, COPY_CHUNK)
        written = part.stat().st_size
        if written != size:
            raise OSError(f"copied {written} of {size} bytes")
        digest = reader.digest.hexdigest()
        if sha256_of(part) != digest:
            raise OSError("the copy reads back different from the original")
        try:
            stat = path.stat()
            os.utime(part, (stat.st_atime, stat.st_mtime))
        except OSError:
            pass
        os.replace(part, target / name)
    except OSError:
        try:
            if part.exists():
                part.unlink()
        except OSError:
            pass
        raise
    return name, size, True, digest


def empty_state() -> dict:
    return {
        "version": 1,
        "last_run": None,
        "ok": None,
        "message": "",
        "pending": 0,
        "last_file": None,
        "last_copied_at": None,
        "copied_total": 0,
        "ledger": {},
        # 2026-12-06 - "Delete the original after the copy"
        "deleted_total": 0,
        "last_deleted": None,
        "waiting": 0,
    }


def load_state(raw) -> dict:
    state = empty_state()
    try:
        data = json.loads(raw) if raw else None
    except (TypeError, ValueError):
        data = None
    if isinstance(data, dict):
        for key in state:
            if key in data:
                state[key] = data[key]
    if not isinstance(state["ledger"], dict):
        state["ledger"] = {}
    return state


def _inside(source: Path, path: Path) -> bool:
    try:
        path.resolve().relative_to(source.resolve())
    except (OSError, ValueError):
        return False
    return True


def delete_originals(
    source: Path,
    new: dict,
    now: float,
    log: Callable[[str], None],
    locked: Callable[[Path], bool],
    hourly: bool,
    may_delete: Optional[Callable[[Path], bool]],
    local_now: datetime,
    plan: tuple = (),
) -> list[str]:
    """
    Delete the originals whose copy was verified (see the module doc);
    returns the errors.  ``new["waiting"]`` counts the verified originals
    that stay for now (too fresh, or the job's condition does not hold yet).
    """
    errors: list[str] = []
    waiting = 0
    for key, entry in list(new["ledger"].items()):
        if not isinstance(entry, dict) or not entry.get("verified") or not entry.get("sha256"):
            continue
        path = source / key
        if not _inside(source, path):
            continue
        cues = hourly and is_cues(path)
        if path.suffix.lower() not in AUDIO_EXTENSIONS and not cues:
            continue
        try:
            stat = path.stat()
        except OSError:
            continue
        if (
            stat.st_size != entry.get("size")
            or abs(stat.st_mtime - float(entry.get("mtime", -1))) > 1.0
        ):
            continue  # changed since the copy: never delete
        if now - stat.st_mtime < DELETE_GRACE_SECONDS or (
            hourly and not hour_finished(path.name, local_now, plan)
        ):
            waiting += 1
            continue
        if may_delete is not None and not may_delete(path, entry=entry):
            waiting += 1
            continue
        if locked(path):
            waiting += 1
            continue
        try:
            path.unlink()
        except OSError as exc:
            errors.append(f"{path.name}: original not deleted: {exc}")
            log(f"ERROR {path.name}: original not deleted: {exc}")
            continue
        del new["ledger"][key]
        new["deleted_total"] = int(new.get("deleted_total") or 0) + 1
        new["last_deleted"] = utc_iso(now)
        log(f"deleted the original {key} (copy verified)")
    new["waiting"] = waiting
    return errors


def run(
    source: Optional[str],
    target: Optional[str],
    since: float,
    state: dict,
    now: Optional[float] = None,
    log: Callable[[str], None] = lambda _line: None,
    locked: Callable[[Path], bool] = is_locked,
    hourly: bool = False,
    delete: bool = False,
    may_delete: Optional[Callable[[Path], bool]] = None,
    lookback: Optional[float] = None,
    local_now: Optional[datetime] = None,
    plan: tuple = (),
) -> dict:
    """
    One pass; returns the new state (the old one is not modified).
    ``plan``: the 24/7 piece length (§23.170), () = full hours.
    """
    now = time.time() if now is None else now
    local_now = local_now or local_now_of(now)
    new = load_state(json.dumps(state))
    new["last_run"] = utc_iso(now)
    new["pending"] = 0

    def fail(message: str) -> dict:
        new["ok"] = False
        new["message"] = message[:MAX_MESSAGE]
        log(f"ERROR {message}")
        return new

    if not source or not os.path.isdir(source):
        return fail(f"recording folder not reachable: {source or '(not set)'}")
    if not target or not os.path.isdir(target):
        return fail(f"target folder not reachable: {target or '(not set)'}")
    source_path, target_path = Path(source), Path(target)

    # entries of recordings that are gone from the recording folder, and
    # (24/7) of files older than the look-back window
    for key in list(new["ledger"]):
        entry = new["ledger"][key]
        too_old = (
            lookback is not None
            and isinstance(entry, dict)
            and float(entry.get("mtime", now)) < now - lookback
        )
        if too_old or not (source_path / key).exists():
            del new["ledger"][key]

    todo = find_candidates(
        source_path, since, new["ledger"], now, locked, hourly, lookback, local_now, plan
    )
    errors: list[str] = []
    for index, path in enumerate(todo):
        target_dir = target_path
        if hourly and DAY_NAME.match(path.parent.name) and path.parent != source_path:
            target_dir = target_path / path.parent.name
        try:
            target_dir.mkdir(exist_ok=True)
            stat = path.stat()
            name, size, written, digest = copy_one(path, target_dir)
        except OSError as exc:
            errors.append(f"{path.name}: {exc}")
            log(f"ERROR {path.name}: {exc}")
            new["pending"] = len(todo) - index
            break  # the target is probably gone; the next run tries again
        new["ledger"][ledger_key(source_path, path)] = {
            "at": utc_iso(now),
            "size": size,
            "mtime": stat.st_mtime,
            "sha256": digest,
            "verified": True,
        }
        new["last_file"] = name
        new["last_copied_at"] = utc_iso(now)
        new["copied_total"] = int(new.get("copied_total") or 0) + 1
        log(
            f"copied {name} ({size} bytes)"
            if written
            else f"already at the target, not copied again: {name}"
        )
    if delete:
        errors += delete_originals(
            source_path, new, now, log, locked, hourly, may_delete, local_now, plan
        )
    else:
        new["waiting"] = 0
    new["ok"] = not errors
    new["message"] = errors[0][:MAX_MESSAGE] if errors else ""
    return new


# ---------------------------------------------------------------------------
# with the settings
# ---------------------------------------------------------------------------


def _truthy(value) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "on"}


def md5_of(path: Path) -> str:
    digest = hashlib.md5()  # noqa: S324 - the library's content key, not security
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(COPY_CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def library_import_done(path: Path, entry: Optional[dict] = None) -> bool:
    """
    A show recording may go once its library copy exists ("Copy Show
    Recordings into Library" on; the import copies the original at the end
    of the show, without ffmpeg the analyzer copies it later).

    RASTATIME 2026-12-17 (§23.169) - the file name is the operator's choice
    now and need not carry the start time: a library row whose md5 or
    source_md5 (the original's md5 before the tagged copy) is the MD5 of
    this file counts first.  The MD5 is computed once and kept in the
    ledger ``entry`` (the file has not changed since its copy, see
    delete_originals).  Else, as before, the episode that starts at the
    time in the file name must be linked to an imported library file.
    Neither = keep the original.
    """
    from django.db import connection  # noqa: PLC0415

    from . import root as storage_root  # noqa: PLC0415

    if not _truthy(storage_root.read_setting(LIBRARY_KEY)):
        return True
    md5 = str((entry or {}).get("md5") or "")
    if not md5:
        try:
            md5 = md5_of(path)
        except OSError:
            return False
        if entry is not None:
            entry["md5"] = md5
    with connection.cursor() as cur:
        cur.execute(
            "SELECT 1 FROM cc_files WHERE (md5 = %s OR source_md5 = %s)"
            " AND import_status = 0 AND file_exists LIMIT 1",
            [md5, md5],
        )
        if cur.fetchone() is not None:
            return True
    match = SHOW_STAMP.match(path.name)
    if not match:
        return False
    try:
        local = datetime(*(int(x) for x in match.groups()))
        starts = datetime.fromtimestamp(time.mktime(local.timetuple()), tz=UTC)
    except (OverflowError, ValueError):
        return False
    with connection.cursor() as cur:
        cur.execute(
            "SELECT 1 FROM cc_show_instances si JOIN cc_files f ON f.id = si.file_id"
            " WHERE si.starts BETWEEN %s AND %s AND f.import_status = 0 AND f.file_exists"
            " LIMIT 1",
            [
                (starts - timedelta(seconds=2)).replace(tzinfo=None),
                (starts + timedelta(seconds=2)).replace(tzinfo=None),
            ],
        )
        return cur.fetchone() is not None


def rewind_delivered(
    path: Path, today: Optional[date] = None, entry: Optional[dict] = None
) -> bool:
    """
    A 24/7 original may go while the catch-up export (23.151) is on only once
    RASTAREWIND has it - a row in ``cc_rewind_upload`` - or once its day has
    left the export window (today plus the window days before; such an hour
    is never sent).  Export off = no hold; export on without the ledger table
    (migration 0092 missing) = keep.
    """
    from django.db import connection  # noqa: PLC0415

    from . import root as storage_root  # noqa: PLC0415

    if not _truthy(storage_root.read_setting(REWIND_ENABLED_KEY)):
        return True
    match = HOUR_NAME.match(path.name)
    if not match:
        return False
    try:
        day = date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
        days = int(str(storage_root.read_setting(REWIND_WINDOW_KEY) or "7").strip())
    except ValueError:
        days = 7
    days = min(max(days, 1), 60)
    today = today or datetime.fromtimestamp(time.time()).date()
    if day < today - timedelta(days=days):
        return True
    with connection.cursor() as cur:
        cur.execute(
            "SELECT count(*) FROM information_schema.tables"
            " WHERE table_schema = current_schema() AND table_name = %s",
            [REWIND_TABLE],
        )
        if cur.fetchone()[0] != 1:
            return False
        cur.execute(
            f"SELECT 1 FROM {REWIND_TABLE} WHERE path = %s",  # noqa: S608 - constant table name
            [f"{day.isoformat()}/{path.name}"],
        )
        return cur.fetchone() is not None


def run_from_settings(
    log: Callable[[str], None] = lambda _line: None, job: Job = SHOW_JOB
) -> Optional[dict]:
    """
    Read the settings of ``job``, run one pass, store the state.  None when
    the copy is switched off (no target folder set) - nothing is read or
    written beyond the settings then.
    """
    from . import root as storage_root  # noqa: PLC0415

    target = (storage_root.read_setting(job.target_key) or "").strip()
    if not target:
        return None
    source = (storage_root.read_setting(job.source_key) or "").strip()
    since = parse_utc(storage_root.read_setting(job.since_key))
    if since is None:
        # switched on without a start mark: from now on only
        since = time.time()
        storage_root.write_setting(job.since_key, utc_iso(since))
    state = load_state(storage_root.read_setting(job.state_key))
    new = run(
        source,
        target.rstrip("\\/") or target,
        since,
        state,
        log=log,
        hourly=job.hourly,
        delete=_truthy(storage_root.read_setting(job.delete_key)),
        may_delete=rewind_delivered if job.hourly else library_import_done,
        lookback=job.lookback_days * 86400.0 if job.lookback_days else None,
        plan=read_plan() if job.hourly else (),
    )
    storage_root.write_setting(job.state_key, json.dumps(new))
    return new


def run_all(log: Callable[[str], None] = lambda _line: None) -> list[dict]:
    """Both jobs, one after the other; the states of the jobs that are switched on."""
    states = []
    for job in (SHOW_JOB, HOURLY_JOB):
        prefix = f"{job.label}: " if job.label else ""
        try:
            state = run_from_settings(lambda line, p=prefix: log(p + line), job)
        except Exception as exc:  # noqa: BLE001 - one job must not stop the other
            log(f"{prefix}ERROR {type(exc).__name__}: {exc}")
            state = {"ok": False}
        if state is not None:
            states.append(state)
    return states
