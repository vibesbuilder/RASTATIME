"""
RASTATIME 2026-12-06 - export of the 24/7 recording to the catch-up player
RASTAREWIND by SFTP (operator Go for P2; contract
``docs/integration/RASTAREWIND_EXPORT.md``; ARCHITECTURE §23.151).

Every :data:`INTERVAL` seconds :func:`run_once` (in its own thread of
RASTATIME-WORKER, so a long upload never holds up the cba.media jobs)

1. reads the settings (Settings -> Local Machine -> Catch-up Export, cc_pref
   ``rewind_export_*``) - nothing happens while the export is off;
2. lists the finished hours of the 24/7 folder inside the window (today
   plus ``window_days`` full days before, local wall clock like the file
   names): an hour counts once it is over (+90 s), its files are settled and
   no writer has them open - the same tests as the recording copy (§23.150);
3. delivers every hour whose files are not in the ledger
   (``cc_rewind_upload``, legacy migration 0092): one ``sftp.exe`` session
   per hour, each file as ``<name>.part`` then renamed, in the order audio
   parts -> their ``.meta.json`` -> the hour's ``.cues.json`` (reduced to
   the public keys); the ledger is written only after the whole batch
   succeeded, a failed batch is sent again next run;
4. replaces ``rastatime-export.json`` (station, shows, episodes, broadcast
   log of the window) after a run that delivered an hour and at least once
   an hour; since 2026-12-11 (contract revision f, ARCHITECTURE §23.161)
   with ``delivered_until``, the instant before which every recording is on
   the server in full, so the receiver need not wait for the next hour
   when an hour has no cue file;
5. right before the extract, uploads the pictures it names into
   ``images/`` (contract revision d, section 13, ARCHITECTURE §23.159):
   the pictures of shows and the station logo, and the 512-pixel covers of
   played library files - each behind its own switch, both off by default.
   A picture is named by the SHA-256 of its content; only names the last
   delivered extract did not name are sent (``images_delivered.json`` next
   to the key pair).  A picture problem leaves out the picture, never the
   hour or the extract;
6. with the switch "Fetch the listening figures" on, fetches
   ``outbox/stats.json`` in the session of the extract (``-get``, at most
   every 15 minutes; contract revision e, section 14, ARCHITECTURE
   §23.160) and replaces the figures of the days it covers in
   ``cc_rewind_stats_day`` / ``cc_rewind_stats_episode`` (legacy migration
   0094) for Analytics -> Listen Again.  A missing or invalid file never
   fails the delivery;
7. with "Days ahead" above 0, lists the planned episodes from now to the end
   of the last day ahead under ``upcoming`` in the extract, with their shows
   (contract revision h, section 15, ARCHITECTURE §23.181).  The web
   interface keeps the calendar filled that far; where it is not, the list
   ends earlier and ``upcoming.end`` says so.

Every show in the extract carries its show type, code and name (contract
revision i, section 16, ARCHITECTURE §23.182), so that the player can keep
repeats, for example, out of its list of shows.

Never deletes anything on the VPS.  Authentication by key only: the key pair
lives in ``<config dir>/rewind/`` (created from the settings page by the web
server, which runs as SYSTEM like this service; the private key is never
read, logged or shown by RASTATIME - only ``ssh`` reads it).  The VPS host
key is pinned: ``ssh-keyscan`` fetches the keys, only a key whose SHA256
fingerprint equals the configured one is written to ``known_hosts``, and
``sftp`` runs with ``StrictHostKeyChecking=yes`` against that file.

The pure functions (hours, meta, cues, extract, batch text, fingerprints)
take plain values, so they are testable without a database or a server;
:class:`DbLedger` and the ``*_from_db`` helpers touch the database.
"""

from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta, tzinfo
from pathlib import Path
from typing import Any, Optional

from rastatime_shared import recording_segments

logger = logging.getLogger("rastatime_worker.rewind")

PREFIX = "rewind_export_"
TABLE = "cc_rewind_upload"
EXTRACT_NAME = "rastatime-export.json"
SCHEMA_VERSION = 1
PART_SUFFIX = ".part"
META_SUFFIX = ".meta.json"

INTERVAL = 60.0  # seconds between two runs
EXTRACT_EVERY = 3600.0  # the extract is replaced at least this often
WINDOW_DEFAULT = 7
WINDOW_MAX = 60
UPCOMING_MAX = 60  # days ahead; 0 = no list (contract section 15)
SHOW_TYPE_MAX = 64  # characters of a show type's code / name (contract section 16)
PORT_DEFAULT = 22
MAX_MESSAGE = 300

OPENSSH_DIR = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "OpenSSH"
SFTP_EXE = str(OPENSSH_DIR / "sftp.exe")
KEYSCAN_EXE = str(OPENSSH_DIR / "ssh-keyscan.exe")

#: "<YYYY-MM-DD HH-MM>[.N].<ext>" of the 24/7 recorder - a piece of 60, 30,
#: 15 or 10 minutes named after its start (§23.170, contract revision g;
#: full hours = "<HH>-00").  "hour" in this module means such a piece.
HOUR_FILE = re.compile(
    r"^(?P<stamp>(?P<day>\d{4}-\d{2}-\d{2}) \d{2}-\d{2})(?:\.(?P<part>\d+))?"
    r"\.(?P<ext>cues\.json|mp3|aac|ogg|opus|m4a)$",
    re.IGNORECASE,
)
DAY_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}$")
#: characters the sftp batch syntax cannot carry safely (quotes, escapes, globs)
UNSAFE = re.compile(r'["\\*?\[\]\r\n\t]')
CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f]+")
FINGERPRINT = re.compile(r"^SHA256:[A-Za-z0-9+/]{43}=?$")
HOST = re.compile(r"^[A-Za-z0-9.-]{1,253}$")
USER = re.compile(r"^[A-Za-z0-9._-]{1,64}$")

#: what of the studio's cue sidecar goes out (contract section 8)
CUE_TOP_KEYS = (
    "version",
    "recording",
    "hour_start",
    "hour_start_utc",
    "utc_offset",
    "segment_minutes",
    "audio_start",
    "audio_start_offset",
    "parts",
    "marks",
)
CUE_PART_KEYS = ("file", "start", "offset")
#: pictures (contract section 13)
IMAGES_DIR = "images"
IMAGE_MAX_BYTES = 2_097_152
IMAGE_NAME = re.compile(r"^[0-9a-f]{64}\.(?:jpg|png|webp)$")
IMAGES_FILE = "images_delivered.json"
COVER_SUFFIX = "-512.jpg"
IMAGE_BATCH_BYTES = 32 * 1024 * 1024  # one sftp session carries at most this much
IMAGE_BATCH_FILES = 200
ABSOLUTE = re.compile(r"^([A-Za-z]:/|//|/)")
#: listening figures back from RASTAREWIND (contract section 14)
STATS_REMOTE = "outbox/stats.json"
STATS_FORMAT = "rastarewind-stats"
STATS_VERSION = 1
STATS_MIN_GAP = 900.0  # fetched at most every 15 minutes
STATS_MAX_BYTES = 20 * 1024 * 1024
STATS_MAX_DAYS = 400
STATS_DAY_TABLE = "cc_rewind_stats_day"
STATS_EPISODE_TABLE = "cc_rewind_stats_episode"
STATS_STATE_KEY = "rewind_stats_state"
STATS_COUNTS = ("plays", "seconds", "mobile_plays", "listeners", "visitors")
CUE_MARK_KEYS = ("t", "kind", "event", "show", "item", "title", "artist")


class ExportError(Exception):
    """A problem that ends the run; its text goes to the status line."""


# ---------------------------------------------------------------------------
# settings
# ---------------------------------------------------------------------------


def _truthy(value) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "on"}


def _int(value, default: int, low: int, high: int) -> int:
    try:
        number = int(str(value).strip())
    except (TypeError, ValueError):
        return default
    return min(max(number, low), high)


@dataclass(frozen=True)
class Settings:
    enabled: bool = False
    host: str = ""
    port: int = PORT_DEFAULT
    user: str = ""
    inbox: str = ""
    host_key: str = ""
    window_days: int = WINDOW_DEFAULT
    kbit: int = 0
    show_images: bool = False  # pictures of shows and the station logo
    track_covers: bool = False  # covers of played library files
    stats: bool = False  # fetch the listening figures (outbox/stats.json)
    upcoming_days: int = 0  # planned episodes in the extract, 0 = off

    @property
    def destination(self) -> str:
        """Identity of the target: a change starts the ledger afresh."""
        return f"{self.user}@{self.host}:{self.port}/{self.inbox}"

    def problems(self) -> list[str]:
        out = []
        if not HOST.match(self.host):
            out.append("host missing or invalid")
        if not USER.match(self.user):
            out.append("user missing or invalid")
        if not FINGERPRINT.match(self.host_key):
            out.append("host key fingerprint missing or invalid (SHA256:...)")
        if self.inbox and (UNSAFE.search(self.inbox) or ".." in self.inbox.split("/")):
            out.append("inbox folder invalid")
        return out


def settings_from(prefs: dict) -> Settings:
    """Settings from the cc_pref values (keys without the prefix)."""
    return Settings(
        enabled=_truthy(prefs.get("enabled")),
        host=str(prefs.get("host") or "").strip(),
        port=_int(prefs.get("port"), PORT_DEFAULT, 1, 65535),
        user=str(prefs.get("user") or "").strip(),
        inbox=str(prefs.get("inbox") or "").strip().rstrip("/"),
        host_key=str(prefs.get("host_key") or "").strip(),
        window_days=_int(prefs.get("window_days"), WINDOW_DEFAULT, 1, WINDOW_MAX),
        kbit=_int(prefs.get("kbit"), 0, 0, 10_000_000),
        show_images=_truthy(prefs.get("show_images")),
        track_covers=_truthy(prefs.get("track_covers")),
        stats=_truthy(prefs.get("stats")),
        upcoming_days=_int(prefs.get("upcoming_days"), 0, 0, UPCOMING_MAX),
    )


def key_dir() -> Path:
    """``<config dir>/rewind`` - next to rastatime.conf, outside git (``.gitignore``)."""
    conf = os.environ.get("RASTATIME_CONFIG_FILEPATH") or r"C:\RASTATIME\config\rastatime.conf"
    return Path(conf).parent / "rewind"


# ---------------------------------------------------------------------------
# the window and the hours
# ---------------------------------------------------------------------------


def window_start_date(today: date, days: int) -> date:
    """First day of the window: today plus ``days`` full days before (contract section 2)."""
    return today - timedelta(days=days)


def upcoming_end(today: date, days: int, tz: tzinfo) -> datetime:
    """
    00:00 station time of the day after the last of ``days`` full days ahead
    (contract section 15) - the mirror image of the window.
    """
    last = today + timedelta(days=days + 1)
    return datetime.combine(last, datetime.min.time()).replace(tzinfo=tz)


@dataclass
class HourGroup:
    day: str  # "2026-12-06" - the day folder
    stamp: str  # "2026-12-06 14-00"
    audio: list[Path] = field(default_factory=list)  # parts in order
    cues: list[Path] = field(default_factory=list)  # one, two in the repeated autumn hour

    def rel(self, path: Path) -> str:
        return f"{self.day}/{path.name}"


def _part_no(path: Path) -> int:
    match = HOUR_FILE.match(path.name)
    return int(match.group("part")) if match and match.group("part") else 1


def find_hours(
    folder: Path,
    first_day: date,
    local_now: datetime,
    now: float,
    locked: Callable[[Path], bool],
    settle: float,
    hour_finished: Callable[[str, datetime], bool],
    held: Optional[set[str]] = None,
) -> list[HourGroup]:
    """
    The finished hours of the window, oldest first (unfinished ones are left
    out whole).  ``held`` (2026-12-11, contract revision f) collects the
    stamps of the hours left out because a file is still running, not
    settled or locked - :func:`delivered_until` must stop before them.
    """
    groups: dict[tuple[str, str], HourGroup] = {}
    blocked: set[tuple[str, str]] = set()
    try:
        days = sorted(p for p in folder.iterdir() if p.is_dir() and DAY_NAME.match(p.name))
    except OSError as exc:
        raise ExportError(f"24/7 folder not readable: {exc}") from exc
    for day_dir in days:
        try:
            if date.fromisoformat(day_dir.name) < first_day:
                continue
        except ValueError:
            continue
        for path in sorted(day_dir.iterdir()):
            match = HOUR_FILE.match(path.name)
            if not match or match.group("day") != day_dir.name:
                continue
            key = (day_dir.name, match.group("stamp"))
            group = groups.setdefault(key, HourGroup(day_dir.name, match.group("stamp")))
            if not hour_finished(path.name, local_now):
                blocked.add(key)
                continue
            try:
                mtime = path.stat().st_mtime
            except OSError:
                blocked.add(key)
                continue
            if now - mtime < settle or locked(path):
                blocked.add(key)
                continue
            if match.group("ext").lower() == "cues.json":
                group.cues.append(path)
            else:
                group.audio.append(path)
    if held is not None:
        held.update(stamp for _day, stamp in blocked)
    out = []
    for key in sorted(groups):
        group = groups[key]
        if key in blocked or not group.audio:
            continue
        group.audio.sort(key=_part_no)
        group.cues.sort(key=_part_no)
        out.append(group)
    return out


def hour_bounds(stamp: str, tz: tzinfo, plan: tuple = ()) -> tuple[datetime, datetime]:
    """
    Start and end instant of the piece ``"YYYY-MM-DD HH-MM"`` (local wall
    clock of the file name); its length is the one ``plan`` gives for its
    start (§23.170; no plan = an hour).  An ambiguous wall time - the
    repeated autumn hour, whose two passes share one stamp - is read as its
    earlier instant; the end of the hour before the spring gap is the
    instant the clock jumped.  So a start is never late.  Returned in UTC
    (an aware local time in the fold never compares equal across zones,
    PEP 495).
    """
    wall = datetime.strptime(stamp, "%Y-%m-%d %H-%M")
    start = wall.replace(tzinfo=tz, fold=0).astimezone(UTC)
    minutes = recording_segments.minutes_at(plan, start.timestamp())
    end = (wall + timedelta(minutes=minutes)).replace(tzinfo=tz, fold=0).astimezone(UTC)
    return start, end


def delivered_until(
    complete: Iterable[str],
    open_hours: Iterable[str],
    tz: tzinfo,
    generated: datetime,
    plan: tuple = (),
) -> Optional[datetime]:
    """
    ``delivered_until`` of the extract (contract revision f, sections 5 and
    7): every recording that ended before it is on the server in full.
    ``complete`` are the stamps of the window's hours whose files are all
    in the ledger, ``open_hours`` the ones that are not (held back, still
    due, or left for the next run).  With an open hour it is the start of
    the earliest one, otherwise the end of the latest complete hour; never
    later than ``generated``; None without any hour (the key is left out).
    """
    starts = [hour_bounds(stamp, tz, plan)[0] for stamp in open_hours]
    if starts:
        until = min(starts)
    else:
        ends = [hour_bounds(stamp, tz, plan)[1] for stamp in complete]
        if not ends:
            return None
        until = max(ends)
    return min(until, generated)


# ---------------------------------------------------------------------------
# meta file, cue file, extract
# ---------------------------------------------------------------------------


def rfc3339(moment: datetime, tz: tzinfo) -> str:
    """RFC 3339 with milliseconds and the station offset; naive = UTC (database)."""
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=UTC)
    return moment.astimezone(tz).isoformat(timespec="milliseconds")


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def build_meta(path: Path, tz: tzinfo, plan: tuple = ()) -> dict:
    """
    The mandatory meta file of an audio part (contract section 6).
    Revision g (§23.170): ``segment_start`` / ``segment_minutes`` - the
    piece the part belongs to, also when the piece has no cue file.
    """
    stat = path.stat()
    created = getattr(stat, "st_birthtime", None) or stat.st_ctime
    meta = {
        "schema_version": SCHEMA_VERSION,
        "file": path.name,
        "size": stat.st_size,
        "sha256": sha256_of(path),
        "created": rfc3339(datetime.fromtimestamp(created, tz=UTC), tz),
        "modified": rfc3339(datetime.fromtimestamp(stat.st_mtime, tz=UTC), tz),
    }
    match = HOUR_FILE.match(path.name)
    if match:
        try:
            start, end = hour_bounds(match.group("stamp"), tz, plan)
        except ValueError:
            return meta
        meta["segment_start"] = rfc3339(start, tz)
        meta["segment_minutes"] = round((end - start).total_seconds() / 60)
    return meta


def filter_cues(raw: Any) -> dict:
    """The studio's cue sidecar reduced to the keys of contract section 8."""
    if not isinstance(raw, dict):
        raise ValueError("the cue file is no JSON object")
    out: dict[str, Any] = {k: raw[k] for k in CUE_TOP_KEYS if k in raw}
    out["parts"] = [
        {k: part[k] for k in CUE_PART_KEYS if k in part}
        for part in raw.get("parts") or []
        if isinstance(part, dict)
    ]
    marks = []
    for mark in raw.get("marks") or []:
        if not isinstance(mark, dict):
            continue
        kept = {k: mark[k] for k in CUE_MARK_KEYS if k in mark}
        if mark.get("kind") == "show" and "name" in mark:
            kept["name"] = mark["name"]
        marks.append(kept)
    out["marks"] = marks
    return out


def _text(value) -> Optional[str]:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def show_type(show: dict) -> Optional[dict]:
    """
    ``shows[].type`` (contract section 16): code and name of the show type,
    each one short line without control characters; None without a type.
    """
    words = {}
    for key, column in (("code", "type_code"), ("name", "type_name")):
        text = " ".join(CONTROL.sub(" ", str(show.get(column) or "")).split())
        if text:
            words[key] = text[:SHOW_TYPE_MAX].rstrip()
    return words or None


def _episode_entry(e: dict, tz: tzinfo) -> dict:
    return {
        "id": int(e["id"]),
        "show_id": int(e["show_id"]),
        "starts": rfc3339(e["starts"], tz),
        "ends": rfc3339(e["ends"], tz),
        "description": _text(e.get("description")),
    }


def with_shows_ahead(rows: dict, ahead: Optional[dict]) -> dict:
    """``rows`` with the shows that only have episodes ahead added to ``shows``."""
    if not ahead:
        return rows
    shows = list(rows.get("shows", []))
    known = {int(s["id"]) for s in shows}
    shows += [s for s in ahead.get("shows", []) if int(s["id"]) not in known]
    return {**rows, "shows": shows}


def extract_document(
    *,
    station_name: str,
    tz_name: str,
    tz: tzinfo,
    window_start: datetime,
    generated: datetime,
    shows: Iterable[dict],
    episodes: Iterable[dict],
    history: Iterable[dict],
    images: Optional[dict] = None,
    until: Optional[datetime] = None,
    ahead: Optional[dict] = None,
) -> dict:
    """
    ``rastatime-export.json`` from plain rows (contract section 7); the
    ``image`` keys (section 13) come from :func:`name_pictures`, ``until``
    is ``delivered_until`` (revision f, :func:`delivered_until`; left out
    when None).  ``ahead`` = ``{"end": instant, "episodes": rows}`` becomes
    ``upcoming`` (section 15; left out when None).
    """
    episode_rows = list(episodes)
    episode_ids = {int(e["id"]) for e in episode_rows}
    images = images or {}
    show_images = images.get("shows") or {}
    history_images = images.get("history") or {}
    head: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generated": rfc3339(generated, tz),
    }
    if until is not None:
        head["delivered_until"] = rfc3339(until, tz)
    head["window"] = {"start": rfc3339(window_start, tz), "end": rfc3339(generated, tz)}
    if ahead is not None:
        head["upcoming"] = {
            "end": rfc3339(ahead["end"], tz),
            # an episode is in one list only (the two queries are not one snapshot)
            "episodes": [
                _episode_entry(e, tz) for e in ahead["episodes"] if int(e["id"]) not in episode_ids
            ],
        }
    return {
        **head,
        "station": {"name": station_name, "timezone": tz_name, "image": images.get("station")},
        "shows": [
            {
                "id": int(s["id"]),
                "name": s.get("name") or "",
                "description": _text(s.get("description")),
                "genre": _text(s.get("genre")),
                "type": show_type(s),
                "url": _text(s.get("url")),
                "color": _text(s.get("color")),
                "background_color": _text(s.get("background_color")),
                "image": show_images.get(int(s["id"])),
            }
            for s in sorted(shows, key=lambda s: int(s["id"]))
        ],
        "episodes": [_episode_entry(e, tz) for e in episode_rows],
        "history": [
            {
                "id": int(h["id"]),
                "starts": rfc3339(h["starts"], tz),
                "ends": rfc3339(h["ends"], tz) if h.get("ends") else None,
                "episode_id": (
                    int(h["instance_id"])
                    if h.get("instance_id") is not None and int(h["instance_id"]) in episode_ids
                    else None
                ),
                "title": _text(h.get("title")),
                "artist": _text(h.get("artist")),
                "album": _text(h.get("album")),
                "composer": _text(h.get("composer")),
                "track_type": _text(h.get("track_type")) if h.get("file_id") else None,
                "source": "library" if h.get("file_id") else "external",
                "image": history_images.get(int(h["id"])) if h.get("file_id") else None,
            }
            for h in history
        ],
    }


# ---------------------------------------------------------------------------
# pictures (contract section 13)
# ---------------------------------------------------------------------------


def image_kind(head: bytes) -> Optional[str]:
    """``jpg`` / ``png`` / ``webp`` from the first bytes of a file, else None."""
    if head[:3] == b"\xff\xd8\xff":
        return "jpg"
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return "webp"
    return None


def picture_name(data: bytes) -> Optional[str]:
    """``<sha256>.<ext>`` of a picture that may go out (format and size), else None."""
    if not data or len(data) > IMAGE_MAX_BYTES:
        return None
    kind = image_kind(data[:16])
    return f"{hashlib.sha256(data).hexdigest()}.{kind}" if kind else None


@dataclass(frozen=True)
class Picture:
    name: str  # "<sha256>.<ext>"
    source: Optional[Path] = None  # a file on disk ...
    data: Optional[bytes] = None  # ... or the bytes (the logo lives in the database)


class PictureIndex:
    """
    Names pictures by their content.  Remembers ``(path, size, mtime) ->
    name`` between runs, so a file is read again only when it changed.
    """

    MAX_ENTRIES = 50_000

    def __init__(self):  # noqa: D107
        self._names: dict[tuple[str, int, int], Optional[str]] = {}

    def of_file(self, path: Optional[Path]) -> Optional[Picture]:
        if path is None:
            return None
        try:
            stat = path.stat()
        except OSError:
            return None
        if not path.is_file() or not 0 < stat.st_size <= IMAGE_MAX_BYTES:
            return None
        key = (str(path), stat.st_size, stat.st_mtime_ns)
        if key not in self._names:
            try:
                name = picture_name(path.read_bytes())
            except OSError:
                return None
            if len(self._names) >= self.MAX_ENTRIES:
                self._names.clear()
            self._names[key] = name
        name = self._names[key]
        return Picture(name, source=path) if name else None

    @staticmethod
    def of_bytes(data: Optional[bytes]) -> Optional[Picture]:
        name = picture_name(data or b"")
        return Picture(name, data=data) if name else None


def storage_path(value: Optional[str], root: str) -> Optional[Path]:
    """Absolute path of a database path (as ``Application_Common_Storage::toAbsolute``)."""
    norm = str(value or "").strip().replace("\\", "/")
    if not norm:
        return None
    if ABSOLUTE.match(norm) and not norm.lower().startswith("/imported/"):
        return Path(norm)
    return Path(root.replace("\\", "/").rstrip("/") + "/" + norm.lstrip("/"))


def logo_bytes(value: Optional[str]) -> Optional[bytes]:
    """The station logo (cc_pref ``logoImage``, base64) as bytes, None when unusable."""
    text = str(value or "").strip()
    if not text:
        return None
    if text.startswith("data:") and "," in text:
        text = text.split(",", 1)[1]
    try:
        return base64.b64decode(text, validate=True)
    except ValueError:
        return None


def name_pictures(
    rows: dict, settings: Settings, index: PictureIndex, resolve: Callable[[str], Optional[Path]]
) -> tuple[dict, dict[str, Picture]]:
    """
    ``({"station": name, "shows": {show id: name}, "history": {history id:
    name}}, {name: picture})`` for the extract, by the two switches.  A
    picture that is missing, too large or of another format is left out.
    """
    images: dict[str, Any] = {"station": None, "shows": {}, "history": {}}
    pictures: dict[str, Picture] = {}

    def keep(picture: Optional[Picture]) -> Optional[str]:
        if picture is None:
            return None
        pictures.setdefault(picture.name, picture)
        return picture.name

    if settings.show_images:
        images["station"] = keep(index.of_bytes(logo_bytes(rows.get("logo"))))
        for show in rows.get("shows", []):
            name = keep(index.of_file(resolve(show.get("image_path"))))
            if name:
                images["shows"][int(show["id"])] = name
    if settings.track_covers:
        covers: dict[str, Optional[str]] = {}
        for entry in rows.get("history", []):
            artwork = str(entry.get("artwork") or "").strip()
            if not entry.get("file_id") or not artwork:
                continue
            if artwork not in covers:
                base = resolve(artwork)
                covers[artwork] = keep(
                    index.of_file(base.with_name(base.name + COVER_SUFFIX) if base else None)
                )
            if covers[artwork]:
                images["history"][int(entry["id"])] = covers[artwork]
    return images, pictures


# ---------------------------------------------------------------------------
# listening figures (contract section 14)
# ---------------------------------------------------------------------------


def _count(entry: dict, key: str) -> int:
    value = entry.get(key, 0)
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{key} is no count: {value!r}")
    return value


def _stats_day(value: Any, what: str) -> date:
    try:
        return date.fromisoformat(str(value))
    except ValueError as exc:
        raise ValueError(f"{what} is no day: {value!r}") from exc


def _stats_instant(value: Any, what: str) -> datetime:
    try:
        moment = datetime.fromisoformat(str(value or "").replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"{what} is no instant: {value!r}") from exc
    if moment.tzinfo is None:
        raise ValueError(f"{what} has no time zone: {value!r}")
    return moment.astimezone(UTC)


def _iso_z(moment: datetime) -> str:
    return moment.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_stats(raw: bytes) -> dict:
    """
    ``outbox/stats.json`` checked and normalised (contract section 14).
    Raises ValueError with the reason when the file is not to be taken:
    not JSON, another format, an unknown version, days outside
    ``first_day .. last_day``, a count that is no whole number >= 0.
    Unknown keys are ignored; a repeated (day, episode) entry is added up.
    """
    if len(raw) > STATS_MAX_BYTES:
        raise ValueError("larger than 20 MB")
    try:
        doc = json.loads(raw.decode("utf-8"))
    except ValueError as exc:
        raise ValueError(f"no JSON ({exc})") from exc
    if not isinstance(doc, dict) or doc.get("format") != STATS_FORMAT:
        raise ValueError(f"the format is not {STATS_FORMAT}")
    if doc.get("version") != STATS_VERSION or isinstance(doc.get("version"), bool):
        raise ValueError(f"version {doc.get('version')!r} is unknown")
    first = _stats_day(doc.get("first_day"), "first_day")
    last = _stats_day(doc.get("last_day"), "last_day")
    if last < first or (last - first).days > STATS_MAX_DAYS:
        raise ValueError(f"first_day {first} / last_day {last} out of order")
    generated = _stats_instant(doc.get("generated"), "generated")

    days: dict[date, dict] = {}
    for entry in doc.get("days") or []:
        if not isinstance(entry, dict):
            raise ValueError("a days[] entry is no object")
        day = _stats_day(entry.get("day"), "days[].day")
        if not first <= day <= last:
            raise ValueError(f"days[] has {day}, outside first_day .. last_day")
        days[day] = {"day": day, **{k: _count(entry, k) for k in STATS_COUNTS}}

    episodes: dict[tuple[date, int], dict] = {}
    for entry in doc.get("episodes") or []:
        if not isinstance(entry, dict):
            raise ValueError("an episodes[] entry is no object")
        day = _stats_day(entry.get("day"), "episodes[].day")
        if not first <= day <= last:
            raise ValueError(f"episodes[] has {day}, outside first_day .. last_day")
        episode_id, show_id = entry.get("episode_id"), entry.get("show_id")
        if not all(isinstance(v, int) and not isinstance(v, bool) for v in (episode_id, show_id)):
            raise ValueError("an episodes[] entry without episode_id / show_id")
        row = episodes.setdefault(
            (day, episode_id),
            {
                "day": day,
                "episode_id": episode_id,
                "show_id": show_id,
                "starts": _stats_instant(entry.get("starts"), "episodes[].starts"),
                "plays": 0,
                "seconds": 0,
            },
        )
        row["plays"] += _count(entry, "plays")
        row["seconds"] += _count(entry, "seconds")

    hours = doc.get("hours")
    if not (
        isinstance(hours, list)
        and len(hours) == 24
        and all(isinstance(h, int) and not isinstance(h, bool) and h >= 0 for h in hours)
    ):
        hours = None
    try:
        counted_since = (
            _stats_day(doc["counted_since"], "counted_since").isoformat()
            if doc.get("counted_since")
            else None
        )
    except ValueError:
        counted_since = None
    try:
        counted_until = (
            _iso_z(_stats_instant(doc["counted_until"], "counted_until"))
            if doc.get("counted_until")
            else None
        )
    except ValueError:
        counted_until = None
    offset = doc.get("utc_offset")
    rules = doc.get("rules") if isinstance(doc.get("rules"), dict) else {}
    return {
        "first_day": first,
        "last_day": last,
        "days": [days[d] for d in sorted(days)],
        "episodes": sorted(
            episodes.values(), key=lambda r: (r["day"], r["starts"], r["episode_id"])
        ),
        "info": {
            "generated": _iso_z(generated),
            "counted_until": counted_until,
            "counted_since": counted_since,
            "first_day": first.isoformat(),
            "last_day": last.isoformat(),
            "utc_offset": offset
            if isinstance(offset, int) and not isinstance(offset, bool)
            else None,
            "rules": {
                k: rules[k]
                for k in ("play_gap_seconds", "play_min_seconds")
                if isinstance(rules.get(k), int) and not isinstance(rules.get(k), bool)
            },
            "hours": hours,
        },
    }


def content_digest(document: dict) -> str:
    """Checksum of an extract without its time stamps (to see whether it changed)."""
    body = {
        k: v for k, v in document.items() if k not in ("generated", "delivered_until", "window")
    }
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


# ---------------------------------------------------------------------------
# host key pinning
# ---------------------------------------------------------------------------


def fingerprint(key_b64: str) -> str:
    """OpenSSH SHA256 fingerprint of a base64 public key blob."""
    blob = base64.b64decode(key_b64.strip())
    return "SHA256:" + base64.b64encode(hashlib.sha256(blob).digest()).decode().rstrip("=")


def host_pattern(host: str, port: int) -> str:
    return host if port == PORT_DEFAULT else f"[{host}]:{port}"


def pinned_lines(
    keyscan_output: str, host: str, port: int, expected: str
) -> tuple[list[str], list[str]]:
    """
    ``(known_hosts lines whose key has the expected fingerprint, all
    fingerprints seen)`` from ``ssh-keyscan`` output.
    """
    matched, seen = [], []
    want = expected.strip().rstrip("=")
    for line in keyscan_output.splitlines():
        parts = line.strip().split()
        if len(parts) < 3 or parts[0].startswith("#"):
            continue
        try:
            fp = fingerprint(parts[2])
        except (ValueError, TypeError):
            continue
        seen.append(f"{parts[1]} {fp}")
        if fp == want:
            matched.append(f"{host_pattern(host, port)} {parts[1]} {parts[2]}")
    return matched, seen


# ---------------------------------------------------------------------------
# sftp
# ---------------------------------------------------------------------------


def remote_path(inbox: str, rel: str) -> str:
    return f"{inbox}/{rel}" if inbox else rel


def _quoted(path: str) -> str:
    if UNSAFE.search(path):
        raise ExportError(f"a path cannot be sent safely: {path!r}")
    return f'"{path}"'


def batch_text(uploads: list[tuple[Path, str]], inbox: str, mkdirs: Iterable[str] = ()) -> str:
    """
    The sftp batch: ``-mkdir`` of the day folders (an existing one is no
    error), then per file ``put`` to ``.part`` and ``rename``.  Local paths
    with forward slashes (sftp treats a backslash as an escape).
    """
    lines = [f"-mkdir {_quoted(remote_path(inbox, d))}" for d in mkdirs]
    for local, rel in uploads:
        target = remote_path(inbox, rel)
        lines.append(
            f"put {_quoted(str(local).replace(os.sep, '/'))} {_quoted(target + PART_SUFFIX)}"
        )
        lines.append(f"rename {_quoted(target + PART_SUFFIX)} {_quoted(target)}")
    return "\n".join(lines) + "\n"


def sftp_command(
    settings: Settings,
    batch_file: Path,
    key: Path,
    known_hosts: Path,
    sftp: str = SFTP_EXE,
    ssh_program: Optional[str] = None,
) -> list[str]:
    cmd = [sftp, "-b", str(batch_file), "-F", "none"]
    if ssh_program:
        cmd += ["-S", ssh_program]
    cmd += [
        "-i",
        str(key),
        "-P",
        str(settings.port),
        "-o",
        "IdentitiesOnly=yes",
        "-o",
        f"UserKnownHostsFile={known_hosts.as_posix()}",
        "-o",
        "StrictHostKeyChecking=yes",
        "-o",
        "UpdateHostKeys=no",
        "-o",
        "ConnectTimeout=20",
        "-o",
        "ServerAliveInterval=15",
        "-o",
        "ServerAliveCountMax=4",
        "-o",
        "LogLevel=ERROR",
    ]
    if settings.kbit:
        cmd += ["-l", str(settings.kbit)]
    cmd.append(f"{settings.user}@{settings.host}")
    return cmd


def transfer_timeout(total_bytes: int, kbit: int) -> float:
    """Generous: three times the time at the limit (or at 1 Mbit/s), plus five minutes."""
    rate = kbit * 1000 if kbit else 1_000_000
    return 300.0 + 3.0 * total_bytes * 8 / rate


def _no_window() -> int:
    return 0x08000000 if sys.platform == "win32" else 0  # CREATE_NO_WINDOW


def last_line(text: str) -> str:
    lines = [line.strip() for line in (text or "").splitlines() if line.strip()]
    return (lines[-1] if lines else "")[:MAX_MESSAGE]


@dataclass
class Transport:
    """Runs sftp / ssh-keyscan; replaceable in tests."""

    sftp: str = SFTP_EXE
    keyscan: str = KEYSCAN_EXE
    ssh_program: Optional[str] = None  # tests: sftp -S <fake server>
    run: Callable[..., subprocess.CompletedProcess] = subprocess.run

    def scan(self, host: str, port: int) -> str:
        result = self.run(
            [self.keyscan, "-p", str(port), "-T", "15", host],
            capture_output=True,
            text=True,
            timeout=60,
            creationflags=_no_window(),
        )
        return result.stdout or ""

    def put(self, settings: Settings, key: Path, known_hosts: Path, batch: str, total: int) -> None:
        with tempfile.TemporaryDirectory(prefix="rt-rewind-") as tmp:
            batch_file = Path(tmp) / "batch.txt"
            batch_file.write_text(batch, encoding="utf-8")
            cmd = sftp_command(settings, batch_file, key, known_hosts, self.sftp, self.ssh_program)
            try:
                result = self.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=transfer_timeout(total, settings.kbit),
                    creationflags=_no_window(),
                )
            except subprocess.TimeoutExpired as exc:
                raise ExportError("the transfer took too long and was stopped") from exc
            except OSError as exc:
                raise ExportError(f"sftp could not be started: {exc}") from exc
        if result.returncode != 0:
            detail = (
                last_line(result.stderr)
                or last_line(result.stdout)
                or f"exit code {result.returncode}"
            )
            raise ExportError(f"sftp: {detail}")


def ensure_known_hosts(settings: Settings, path: Path, transport: Transport) -> None:
    """Pin the host key (module doc); reuse the file while host, port and fingerprint stay."""
    header = f"# rastatime {settings.host} {settings.port} {settings.host_key}"
    try:
        if path.read_text(encoding="utf-8").splitlines()[0] == header:
            return
    except (OSError, IndexError):
        pass
    try:
        output = transport.scan(settings.host, settings.port)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ExportError(f"host key could not be fetched: {exc}") from exc
    matched, seen = pinned_lines(output, settings.host, settings.port, settings.host_key)
    if not matched:
        if not seen:
            raise ExportError(
                f"{settings.host}:{settings.port} not reachable (no host key received)"
            )
        raise ExportError(
            "the server's host key does not match the configured fingerprint - received: "
            + ", ".join(seen)
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join([header, *matched]) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# ledger
# ---------------------------------------------------------------------------


class MemoryLedger:
    """The ledger interface; in memory for tests."""

    def __init__(self, rows: Optional[dict[str, dict]] = None):
        self.rows = dict(rows or {})

    def delivered(self, paths: Iterable[str]) -> set[str]:
        return {p for p in paths if p in self.rows}

    def record(self, entries: list[dict]) -> None:
        for entry in entries:
            self.rows[entry["path"]] = entry

    def prune_before(self, first_day: date) -> int:
        cut = first_day.isoformat()
        gone = [p for p in self.rows if p[:10] < cut]
        for p in gone:
            del self.rows[p]
        return len(gone)

    def clear(self) -> None:
        self.rows.clear()


class DbLedger(MemoryLedger):
    """``cc_rewind_upload`` (legacy migration 0092)."""

    def __init__(self):  # noqa: D107 - no rows in memory
        super().__init__()

    @staticmethod
    def _cursor():
        from django.db import connection  # noqa: PLC0415 - Django is set up by the caller

        return connection.cursor()

    def delivered(self, paths: Iterable[str]) -> set[str]:
        wanted = list(paths)
        if not wanted:
            return set()
        with self._cursor() as cur:
            cur.execute(f"SELECT path FROM {TABLE} WHERE path = ANY(%s)", [wanted])
            return {row[0] for row in cur.fetchall()}

    def record(self, entries: list[dict]) -> None:
        with self._cursor() as cur:
            for e in entries:
                cur.execute(
                    f"INSERT INTO {TABLE} (path, kind, size, sha256) VALUES (%s, %s, %s, %s)"
                    " ON CONFLICT (path) DO UPDATE SET kind = EXCLUDED.kind, size = EXCLUDED.size,"
                    " sha256 = EXCLUDED.sha256, uploaded_at = now()",
                    [e["path"], e["kind"], e["size"], e.get("sha256")],
                )

    def prune_before(self, first_day: date) -> int:
        with self._cursor() as cur:
            cur.execute(f"DELETE FROM {TABLE} WHERE path < %s", [first_day.isoformat()])
            return cur.rowcount

    def clear(self) -> None:
        with self._cursor() as cur:
            cur.execute(f"DELETE FROM {TABLE}")


def table_ready() -> bool:
    from django.db import connection  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(
            "SELECT count(*) FROM information_schema.tables"
            " WHERE table_schema = current_schema() AND table_name = %s",
            [TABLE],
        )
        return cur.fetchone()[0] == 1


# ---------------------------------------------------------------------------
# one run
# ---------------------------------------------------------------------------


def empty_state() -> dict:
    return {
        "version": 1,
        "last_run": None,
        "ok": None,
        "message": "",
        "pending": 0,
        "last_hour": None,
        "last_delivered_at": None,
        "delivered_total": 0,
        "last_extract_at": None,
        "destination": "",
        "images_named": 0,
        "images_message": "",
        "stats_checked_at": None,
        "stats_message": "",
        "delivered_until": None,  # of the last delivered extract (revision f)
        "upcoming_episodes": None,  # listed ahead in it (revision h); None = no list
        "upcoming_end": None,
    }


def load_state(raw) -> dict:
    state = empty_state()
    try:
        data = json.loads(raw) if raw else None
    except (TypeError, ValueError):
        data = None
    if isinstance(data, dict):
        state.update({k: data[k] for k in state if k in data})
    return state


def utc_iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


@dataclass
class Context:
    """Everything a run needs from outside; tests build one by hand."""

    settings: Settings
    folder: Optional[Path]
    tz: tzinfo
    tz_name: str
    ledger: MemoryLedger
    transport: Transport
    key: Path
    known_hosts: Path
    load_extract: Callable[[datetime, datetime], dict]  # (window start, now) -> rows
    #: (now, end of the days ahead) -> {"end", "episodes", "shows"}, None = nothing to say
    load_ahead: Optional[Callable[[datetime, datetime], Optional[dict]]] = None
    station_name: str = ""
    locked: Callable[[Path], bool] = lambda _p: False
    settle: float = 15.0
    hour_finished: Optional[Callable[[str, datetime], bool]] = None
    #: the 24/7 piece length (§23.170, ``recording_segments.parse_plan``); () = hours
    plan: tuple = ()
    stop: Optional[threading.Event] = None
    log: Callable[[str], None] = logger.info
    pictures: PictureIndex = field(default_factory=PictureIndex)
    resolve: Callable[[Optional[str]], Optional[Path]] = lambda v: Path(v) if v else None
    #: (parsed file or None, message) -> the message stored; None = no figures here
    save_stats: Optional[Callable[[Optional[dict], str], str]] = None
    #: seconds since the start of the run = clock() - clock() at the start (§23.162)
    clock: Callable[[], float] = time.monotonic


def _hour_finished_default(name: str, local_now: datetime, plan: tuple = ()) -> bool:
    from rastatime_api.storage.recording_copy import hour_finished  # noqa: PLC0415

    return hour_finished(name, local_now, plan)


def plan_hour(group: HourGroup, done: set[str]) -> list[tuple[str, str, Path]]:
    """``(kind, rel, local source)`` still to send for an hour, in contract order."""
    todo: list[tuple[str, str, Path]] = []
    for part in group.audio:
        rel = group.rel(part)
        if rel not in done:
            todo.append(("audio", rel, part))
    for part in group.audio:
        rel = group.rel(part) + META_SUFFIX
        if rel not in done:
            todo.append(("meta", rel, part))
    for cues in group.cues:
        rel = group.rel(cues)
        if rel not in done:
            todo.append(("cues", rel, cues))
    return todo


def deliver_hour(ctx: Context, group: HourGroup, todo: list[tuple[str, str, Path]]) -> int:
    """Send one hour in one sftp session; record the ledger afterwards.  Returns the bytes."""
    entries: list[dict] = []
    uploads: list[tuple[Path, str]] = []
    total = 0
    with tempfile.TemporaryDirectory(prefix="rt-rewind-") as tmp:
        for kind, rel, source in todo:
            if kind == "audio":
                size = source.stat().st_size
                uploads.append((source, rel))
                entries.append({"path": rel, "kind": kind, "size": size, "sha256": None})
                total += size
                continue
            if kind == "meta":
                meta = build_meta(source, ctx.tz, ctx.plan)
                data = json.dumps(meta, ensure_ascii=False, indent=1).encode("utf-8")
                for entry in entries:  # the audio entry gets the checksum of its meta
                    if entry["path"] == group.rel(source):
                        entry["sha256"] = meta["sha256"]
            else:
                try:
                    reduced = filter_cues(json.loads(source.read_text(encoding="utf-8")))
                except (OSError, ValueError) as exc:
                    ctx.log(f"cue file left out ({exc}): {rel}")
                    continue
                data = json.dumps(reduced, ensure_ascii=False, indent=1).encode("utf-8")
            local = Path(tmp) / Path(rel).name
            local.write_bytes(data)
            uploads.append((local, rel))
            entries.append(
                {
                    "path": rel,
                    "kind": kind,
                    "size": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                }
            )
            total += len(data)
        batch = batch_text(uploads, ctx.settings.inbox, mkdirs=[group.day])
        ctx.transport.put(ctx.settings, ctx.key, ctx.known_hosts, batch, total)
    ctx.ledger.record(entries)
    return total


def load_delivered(path: Path, destination: str) -> set[str]:
    """Names of the pictures on the server for this target; empty when unknown."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    if not isinstance(data, dict) or data.get("destination") != destination:
        return set()
    return {n for n in data.get("names") or [] if isinstance(n, str) and IMAGE_NAME.match(n)}


def save_delivered(path: Path, destination: str, names: Iterable[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(
        json.dumps({"destination": destination, "names": sorted(set(names))}), encoding="utf-8"
    )
    os.replace(tmp, path)


def deliver_pictures(
    ctx: Context, pictures: dict[str, Picture], known: set[str]
) -> tuple[set[str], Optional[str], int]:
    """
    Upload the pictures not in ``known`` into ``images/`` - sessions of at
    most :data:`IMAGE_BATCH_BYTES` / :data:`IMAGE_BATCH_FILES`, each picture
    as ``.part`` then renamed.  A name counts as on the server once its
    session succeeded (written to ``images_delivered.json`` at once).
    Returns ``(names on the server, error of a failed session or None,
    pictures sent)``; a picture that cannot be read or changed since it was
    named is left out, a failed session ends the round.
    """
    on_server = set(known)
    todo = [pictures[n] for n in sorted(pictures) if n not in on_server]
    if not todo:
        return on_server, None, 0
    path = ctx.known_hosts.with_name(IMAGES_FILE)
    sent = 0
    with tempfile.TemporaryDirectory(prefix="rt-rewind-") as tmp:
        chunk: list[tuple[Path, str]] = []
        size = 0

        def send() -> None:
            nonlocal chunk, size, sent
            batch = batch_text(chunk, ctx.settings.inbox, mkdirs=[IMAGES_DIR])
            ctx.transport.put(ctx.settings, ctx.key, ctx.known_hosts, batch, size)
            on_server.update(local.name for local, _rel in chunk)
            save_delivered(path, ctx.settings.destination, on_server)
            sent += len(chunk)
            for local, _rel in chunk:
                local.unlink(missing_ok=True)
            chunk, size = [], 0

        try:
            for picture in todo:
                if ctx.stop is not None and ctx.stop.is_set():
                    return on_server, None, sent
                data = picture.data
                if data is None and picture.source is not None:
                    try:
                        data = picture.source.read_bytes()
                    except OSError:
                        continue
                if data is None or picture_name(data) != picture.name:
                    continue  # changed since it was named: the next extract names it anew
                local = Path(tmp) / picture.name
                local.write_bytes(data)
                chunk.append((local, f"{IMAGES_DIR}/{picture.name}"))
                size += len(data)
                if size >= IMAGE_BATCH_BYTES or len(chunk) >= IMAGE_BATCH_FILES:
                    send()
            if chunk:
                send()
        except (ExportError, OSError) as exc:
            return on_server, str(exc), sent
    return on_server, None, sent


def deliver_extract(ctx: Context, document: dict, fetch_stats: bool = False) -> Optional[bytes]:
    """
    Replace the extract; with ``fetch_stats`` the same session ends with
    ``-get outbox/stats.json`` (the leading minus: a missing file is no
    error).  Returns the fetched bytes, None when nothing came.
    """
    data = json.dumps(document, ensure_ascii=False, indent=1).encode("utf-8")
    with tempfile.TemporaryDirectory(prefix="rt-rewind-") as tmp:
        local = Path(tmp) / EXTRACT_NAME
        local.write_bytes(data)
        batch = batch_text([(local, EXTRACT_NAME)], ctx.settings.inbox)
        fetched = Path(tmp) / "fetched" / "stats.json"
        if fetch_stats:
            fetched.parent.mkdir()
            remote = remote_path(ctx.settings.inbox, STATS_REMOTE)
            batch += f"-get {_quoted(remote)} {_quoted(fetched.as_posix())}\n"
        ctx.transport.put(ctx.settings, ctx.key, ctx.known_hosts, batch, len(data))
        if fetch_stats and fetched.is_file() and fetched.stat().st_size <= STATS_MAX_BYTES:
            return fetched.read_bytes()
    return None


def stats_due(state: dict, now: float) -> bool:
    """At most every :data:`STATS_MIN_GAP` seconds (contract 14.2)."""
    try:
        last = datetime.fromisoformat(
            str(state.get("stats_checked_at") or "").replace("Z", "+00:00")
        ).timestamp()
    except ValueError:
        return True
    return now - last >= STATS_MIN_GAP


def take_stats(ctx: Context, raw: Optional[bytes]) -> str:
    """Check and store the fetched file; returns the problem ('' = taken).  Never raises."""
    parsed, message = None, ""
    if raw is None:
        message = f"no {STATS_REMOTE} on the server"
    else:
        try:
            parsed = parse_stats(raw)
        except ValueError as exc:
            message = f"{STATS_REMOTE} not taken: {exc}"[:MAX_MESSAGE]
    try:
        return ctx.save_stats(parsed, message) if ctx.save_stats else message
    except Exception as exc:  # noqa: BLE001 - e.g. the database; the delivery stays OK
        return f"the figures could not be stored: {exc}"[:MAX_MESSAGE]


def run(
    ctx: Context, state: dict, now: Optional[float] = None, local_now: Optional[datetime] = None
) -> dict:
    """One pass; returns the new state (the old one is not modified)."""
    now = time.time() if now is None else now
    started = ctx.clock()
    local_now = local_now or datetime.fromtimestamp(now)
    new = load_state(json.dumps(state))
    new["last_run"] = utc_iso(now)

    def fail(message: str) -> dict:
        new["ok"] = False
        new["message"] = message[:MAX_MESSAGE]
        if state.get("ok") is not False or state.get("message") != new["message"]:
            ctx.log(f"ERROR {message}")  # once per new problem, not every minute
        return new

    def succeed() -> dict:
        if state.get("ok") is False:
            ctx.log("working again")
        new["ok"], new["message"] = True, ""
        return new

    problems = ctx.settings.problems()
    if problems:
        return fail("; ".join(problems))
    if not ctx.key.is_file():
        return fail(
            "no key pair yet - create it under Settings -> Local Machine -> Catch-up Export"
        )
    if not ctx.folder or not ctx.folder.is_dir():
        return fail(f"24/7 folder not reachable: {ctx.folder or '(not set)'}")

    if new["destination"] != ctx.settings.destination:
        if new["destination"]:
            ctx.log("the target changed - every hour of the window is sent to the new one")
        ctx.ledger.clear()
        new.update(
            destination=ctx.settings.destination,
            delivered_total=0,
            last_hour=None,
            last_delivered_at=None,
            last_extract_at=None,
        )

    first_day = window_start_date(local_now.date(), ctx.settings.window_days)
    ctx.ledger.prune_before(first_day)
    held: set[str] = set()
    try:
        groups = find_hours(
            ctx.folder,
            first_day,
            local_now,
            now,
            ctx.locked,
            ctx.settle,
            ctx.hour_finished or (lambda name, wall: _hour_finished_default(name, wall, ctx.plan)),
            held=held,
        )
    except ExportError as exc:
        return fail(str(exc))

    wanted = []
    for group in groups:
        names = [group.rel(p) for p in group.audio]
        names += [n + META_SUFFIX for n in names] + [group.rel(p) for p in group.cues]
        wanted.extend(names)
    done = ctx.ledger.delivered(wanted)
    due = [(g, plan_hour(g, done)) for g in groups]
    due = [(g, todo) for g, todo in due if todo]
    new["pending"] = len(due)

    last_extract = None
    if new.get("last_extract_at"):
        try:
            last_extract = datetime.fromisoformat(
                str(new["last_extract_at"]).replace("Z", "+00:00")
            ).timestamp()
        except ValueError:
            last_extract = None
    extract_due = last_extract is None or now - last_extract >= EXTRACT_EVERY
    if not due and not extract_due:
        return succeed()

    try:
        ensure_known_hosts(ctx.settings, ctx.known_hosts, ctx.transport)
    except ExportError as exc:
        return fail(str(exc))

    delivered = 0
    for index, (group, todo) in enumerate(due):
        if ctx.stop is not None and ctx.stop.is_set():
            break
        try:
            size = deliver_hour(ctx, group, todo)
        except (ExportError, OSError) as exc:
            if "Host key verification failed" in str(exc):
                try:
                    ctx.known_hosts.unlink()
                except OSError:
                    pass
            new["pending"] = len(due) - index
            return fail(f"{group.stamp}: {exc}")
        delivered += 1
        new["pending"] = len(due) - index - 1
        new["last_hour"] = group.stamp
        new["last_delivered_at"] = utc_iso(time.time())
        new["delivered_total"] = int(new.get("delivered_total") or 0) + 1
        ctx.log(f"delivered {group.stamp} ({len(todo)} file(s), {size} bytes)")

    if delivered or extract_due:
        window_start = datetime.combine(first_day, datetime.min.time()).replace(tzinfo=ctx.tz)
        generated = datetime.fromtimestamp(now, tz=UTC)
        images_file = ctx.known_hosts.with_name(IMAGES_FILE)
        want_stats = ctx.settings.stats and ctx.save_stats is not None and stats_due(state, now)
        fetched = None
        # revision f: the hours sent above are on the server; the ones held
        # back or left by a stop are not
        open_hours = held | {g.stamp for g, _todo in due[delivered:]}
        complete = [g.stamp for g in groups if g.stamp not in open_hours]
        until = delivered_until(complete, open_hours, ctx.tz, generated, ctx.plan)
        ahead = None
        try:
            rows = ctx.load_extract(window_start, generated)
            if ctx.settings.upcoming_days and ctx.load_ahead is not None:
                last = upcoming_end(local_now.date(), ctx.settings.upcoming_days, ctx.tz)
                ahead = ctx.load_ahead(generated, last)
                if ahead is None:
                    ctx.log("days ahead left out: the calendar is not filled yet")
                rows = with_shows_ahead(rows, ahead)
            images, pictures = name_pictures(rows, ctx.settings, ctx.pictures, ctx.resolve)
            known = load_delivered(images_file, ctx.settings.destination)
            on_server, picture_error, sent = deliver_pictures(ctx, pictures, known)
            if ctx.stop is not None and ctx.stop.is_set():
                return succeed()  # the extract follows in the next run
            document = extract_document(
                station_name=ctx.station_name,
                tz_name=ctx.tz_name,
                tz=ctx.tz,
                window_start=window_start,
                generated=generated,
                shows=rows.get("shows", []),
                episodes=rows.get("episodes", []),
                history=rows.get("history", []),
                images=images,
                until=until,
                ahead=ahead,
            )
            fetched = deliver_extract(ctx, document, fetch_stats=want_stats)
        except (ExportError, OSError) as exc:
            return fail(f"{EXTRACT_NAME}: {exc}")
        # when the extract is on the server - after the hours of this run, not
        # at its start (§23.162); the hourly extract counts from here as well
        new["last_extract_at"] = utc_iso(now + max(0.0, ctx.clock() - started))
        new["delivered_until"] = _iso_z(until) if until is not None else None
        planned = document.get("upcoming")
        new["upcoming_episodes"] = len(planned["episodes"]) if planned else None
        new["upcoming_end"] = _iso_z(ahead["end"]) if ahead is not None else None
        # what the delivered extract names and the server has (contract section 13)
        keep = on_server & set(pictures)
        if keep != known or images_file.exists():
            try:
                save_delivered(images_file, ctx.settings.destination, keep)
            except OSError as exc:
                picture_error = picture_error or f"{IMAGES_FILE}: {exc}"
        if sent:
            ctx.log(f"pictures: {sent} sent, {len(pictures)} named in the extract")
        message = f"{picture_error}"[:MAX_MESSAGE] if picture_error else ""
        if message and message != state.get("images_message"):
            ctx.log(f"ERROR pictures: {message}")
        new["images_named"] = len(pictures)
        new["images_message"] = message
        if want_stats:
            stats_message = take_stats(ctx, fetched)
            if stats_message and stats_message != state.get("stats_message"):
                ctx.log(f"listening figures: {stats_message}")
            elif not stats_message and fetched is not None:
                ctx.log(f"listening figures fetched ({len(fetched)} bytes)")
            new["stats_checked_at"] = utc_iso(now)
            new["stats_message"] = stats_message
    return succeed()


# ---------------------------------------------------------------------------
# with the database (RASTATIME-WORKER)
# ---------------------------------------------------------------------------


def _prefs() -> dict:
    from django.db import connection  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(
            "SELECT keystr, valstr FROM cc_pref WHERE subjid IS NULL AND (keystr LIKE %s"
            " OR keystr IN ('station_name', 'local_247_recording_folder', %s))",
            [PREFIX + "%", recording_segments.PLAN_KEY],
        )
        return {k: v for k, v in cur.fetchall()}


def _write_state(state: dict) -> None:
    from django.db import connection  # noqa: PLC0415

    value = json.dumps(state)
    with connection.cursor() as cur:
        cur.execute(
            "UPDATE cc_pref SET valstr = %s WHERE keystr = %s AND subjid IS NULL",
            [value, PREFIX + "state"],
        )
        if cur.rowcount == 0:
            cur.execute(
                "INSERT INTO cc_pref (keystr, valstr) VALUES (%s, %s)", [PREFIX + "state", value]
            )


def station_zone() -> tuple[str, tzinfo]:
    from zoneinfo import ZoneInfo  # noqa: PLC0415

    from django.conf import settings  # noqa: PLC0415

    try:
        name = str(settings.CONFIG.general.timezone or "UTC")
    except AttributeError:
        name = "UTC"
    try:
        return name, ZoneInfo(name)
    except Exception:  # noqa: BLE001 - an unknown zone falls back to UTC
        return "UTC", ZoneInfo("UTC")


def _rows(sql: str, params: list) -> list[dict]:
    from django.db import connection  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(sql, params)
        names = [c[0] for c in cur.description]
        return [dict(zip(names, r, strict=True)) for r in cur.fetchall()]


def _shows_of(episodes: list[dict]) -> list[dict]:
    show_ids = sorted({int(e["show_id"]) for e in episodes})
    if not show_ids:
        return []
    return _rows(
        "SELECT s.id, s.name, s.description, s.genre, s.url, s.color, s.background_color,"
        " s.image_path, t.code AS type_code, t.type_name"
        " FROM cc_show s LEFT JOIN cc_show_types t ON t.id = s.show_type_id"
        " WHERE s.id = ANY(%s)",
        [show_ids],
    )


def ahead_until(end: datetime, now: datetime, populated: Optional[str]) -> Optional[datetime]:
    """
    How far the list of planned episodes may go: ``end``, or the instant up
    to which the calendar holds the dates of repeated shows (cc_pref
    ``shows_populated_until``, UTC) when that is earlier; None when it holds
    none past ``now``.
    """
    try:
        filled = datetime.fromisoformat(str(populated or "").strip()).replace(tzinfo=UTC)
    except ValueError:
        return None
    last = min(end, filled)
    return last if last > now else None


def ahead_rows_from_db(now: datetime, end: datetime) -> Optional[dict]:
    """
    The episodes planned from ``now`` on (contract section 15) and their
    shows; the same rule what an episode is as in :func:`extract_rows_from_db`.
    """
    filled = _rows(
        "SELECT valstr FROM cc_pref WHERE keystr = 'shows_populated_until' AND subjid IS NULL", []
    )
    last = ahead_until(end, now, filled[0]["valstr"] if filled else None)
    if last is None:
        return None
    episodes = _rows(
        "SELECT si.id, si.show_id, si.starts, si.ends, si.description FROM cc_show_instances si"
        " JOIN cc_show s ON s.id = si.show_id"
        " WHERE si.starts >= %s AND si.starts < %s AND NOT si.modified_instance"
        " ORDER BY si.starts, si.id",
        [m.astimezone(UTC).replace(tzinfo=None) for m in (now, last)],
    )
    return {"end": last, "episodes": episodes, "shows": _shows_of(episodes)}


def extract_rows_from_db(window_start: datetime, now: datetime) -> dict:
    """Shows, episodes and the broadcast log of the window (public fields only)."""
    start = window_start.astimezone(UTC).replace(tzinfo=None)
    end = now.astimezone(UTC).replace(tzinfo=None)

    episodes = _rows(
        "SELECT si.id, si.show_id, si.starts, si.ends, si.description FROM cc_show_instances si"
        " JOIN cc_show s ON s.id = si.show_id"
        " WHERE si.starts < %s AND si.ends > %s AND NOT si.modified_instance ORDER BY si.starts, si.id",
        [end, start],
    )
    history = _rows(
        "SELECT h.id, h.starts, h.ends, h.instance_id, h.file_id, f.artwork,"
        " COALESCE(NULLIF(f.track_title, ''), mt.value) AS title,"
        " COALESCE(NULLIF(f.artist_name, ''), ma.value) AS artist,"
        " f.album_title AS album,"
        " COALESCE(NULLIF(f.composer, ''), mc.value) AS composer,"
        " t.code AS track_type"
        " FROM cc_playout_history h"
        " LEFT JOIN cc_files f ON f.id = h.file_id"
        " LEFT JOIN cc_track_types t ON t.id = f.track_type_id"
        " LEFT JOIN cc_playout_history_metadata mt ON mt.history_id = h.id AND mt.key = 'track_title'"
        " LEFT JOIN cc_playout_history_metadata ma ON ma.history_id = h.id AND ma.key = 'artist_name'"
        " LEFT JOIN cc_playout_history_metadata mc ON mc.history_id = h.id AND mc.key = 'composer'"
        " WHERE h.starts >= %s AND h.starts < %s ORDER BY h.starts, h.id",
        [start, end],
    )
    logo = _rows("SELECT valstr FROM cc_pref WHERE keystr = 'logoImage' AND subjid IS NULL", [])
    return {
        "shows": _shows_of(episodes),
        "episodes": episodes,
        "history": history,
        "logo": logo[0]["valstr"] if logo else None,
    }


def stats_tables_ready() -> bool:
    from django.db import connection  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(
            "SELECT count(*) FROM information_schema.tables"
            " WHERE table_schema = current_schema() AND table_name IN (%s, %s)",
            [STATS_DAY_TABLE, STATS_EPISODE_TABLE],
        )
        return cur.fetchone()[0] == 2


def save_stats_to_db(parsed: Optional[dict], message: str) -> str:
    """
    Replace the figures of the days the file covers (one transaction) and
    write ``rewind_stats_state``; with ``parsed`` None only the message and
    the time of the check change - the figures stay.  Returns the message
    stored.
    """
    from django.db import connection, transaction  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(
            "SELECT valstr FROM cc_pref WHERE keystr = %s AND subjid IS NULL", [STATS_STATE_KEY]
        )
        row = cur.fetchone()
    try:
        state = json.loads(row[0]) if row and row[0] else {}
    except ValueError:
        state = {}
    if not isinstance(state, dict):
        state = {}
    if parsed is not None and not stats_tables_ready():
        parsed, message = None, "the tables are missing - legacy migration 0094 has to be applied"
    now = utc_iso(time.time())
    with transaction.atomic(), connection.cursor() as cur:
        if parsed is not None:
            span = [parsed["first_day"], parsed["last_day"]]
            cur.execute(f"DELETE FROM {STATS_DAY_TABLE} WHERE day BETWEEN %s AND %s", span)
            cur.execute(f"DELETE FROM {STATS_EPISODE_TABLE} WHERE day BETWEEN %s AND %s", span)
            if parsed["days"]:
                cur.executemany(
                    f"INSERT INTO {STATS_DAY_TABLE} (day, plays, seconds, mobile_plays, listeners,"
                    " visitors) VALUES (%s, %s, %s, %s, %s, %s)",
                    [[d["day"], *(d[k] for k in STATS_COUNTS)] for d in parsed["days"]],
                )
            if parsed["episodes"]:
                cur.executemany(
                    f"INSERT INTO {STATS_EPISODE_TABLE} (day, episode_id, show_id, starts, plays,"
                    " seconds) VALUES (%s, %s, %s, %s, %s, %s)",
                    [
                        [
                            e["day"],
                            e["episode_id"],
                            e["show_id"],
                            e["starts"],
                            e["plays"],
                            e["seconds"],
                        ]
                        for e in parsed["episodes"]
                    ],
                )
            state.update(parsed["info"])
            state["fetched_at"] = now
        state["checked_at"] = now
        state["message"] = message
        value = json.dumps(state)
        cur.execute(
            "UPDATE cc_pref SET valstr = %s WHERE keystr = %s AND subjid IS NULL",
            [value, STATS_STATE_KEY],
        )
        if cur.rowcount == 0:
            cur.execute(
                "INSERT INTO cc_pref (keystr, valstr) VALUES (%s, %s)", [STATS_STATE_KEY, value]
            )
    return message


#: picture names between runs (a cover is read again only when it changed)
_PICTURE_INDEX = PictureIndex()


def context_from_db(stop: Optional[threading.Event] = None) -> Optional[Context]:
    """The context of the live service; None while the export is switched off."""
    prefs = _prefs()
    settings = settings_from(
        {k[len(PREFIX) :]: v for k, v in prefs.items() if k.startswith(PREFIX)}
    )
    if not settings.enabled:
        return None
    from rastatime_api.storage.recording_copy import SETTLE_SECONDS, is_locked  # noqa: PLC0415
    from rastatime_api.storage.root import get_storage_root  # noqa: PLC0415

    root = get_storage_root() if settings.show_images or settings.track_covers else ""
    tz_name, tz = station_zone()
    folder = (prefs.get("local_247_recording_folder") or "").strip()
    keys = key_dir()
    return Context(
        settings=settings,
        folder=Path(folder) if folder else None,
        tz=tz,
        tz_name=tz_name,
        ledger=DbLedger(),
        transport=Transport(),
        key=keys / "id_ed25519",
        known_hosts=keys / "known_hosts",
        load_extract=extract_rows_from_db,
        load_ahead=ahead_rows_from_db,
        station_name=(prefs.get("station_name") or "").strip(),
        locked=is_locked,
        settle=SETTLE_SECONDS,
        stop=stop,
        pictures=_PICTURE_INDEX,
        resolve=lambda value: storage_path(value, root),
        save_stats=save_stats_to_db,
        plan=recording_segments.parse_plan(prefs.get(recording_segments.PLAN_KEY) or ""),
    )


def run_once(stop: Optional[threading.Event] = None) -> Optional[dict]:
    """One pass with the stored settings; None while switched off."""
    prefs_state = None
    ctx = context_from_db(stop)
    if ctx is None:
        return None
    from django.db import connection  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(
            "SELECT valstr FROM cc_pref WHERE keystr = %s AND subjid IS NULL", [PREFIX + "state"]
        )
        row = cur.fetchone()
        prefs_state = row[0] if row else None
    state = load_state(prefs_state)
    if not table_ready():
        new = load_state(json.dumps(state))
        new.update(
            last_run=utc_iso(time.time()),
            ok=False,
            message="the ledger table is missing - legacy migration 0092 has to be applied",
        )
    else:
        new = run(ctx, state)
    _write_state(new)
    return new


def loop(stop: threading.Event, interval: float = INTERVAL) -> None:
    """The export thread of RASTATIME-WORKER."""
    from django.db import close_old_connections  # noqa: PLC0415

    logger.info("Catch-up export thread started (every %d s)", int(interval))
    while not stop.is_set():
        close_old_connections()
        try:
            run_once(stop)
        except Exception:  # noqa: BLE001 - e.g. the database restarted; next round
            logger.exception("Catch-up export run failed")
        finally:
            close_old_connections()
        stop.wait(interval)
