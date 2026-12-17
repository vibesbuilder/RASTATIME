"""
recording_path — Helpers for building per-show recording file paths.

RASTATIME 2026-05-28 — Phase-C5 Teil 2d.  Extracted from the deleted
``engine.ffmpeg_recorder`` module so the Liquidsoap-engine recording
path (PlayoutScheduler._on_show_record_start) can continue to use the
same path-building rules.

Format::

    <recording-folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3

Dates + times are rendered in the system's local timezone so operator-
visible filenames match wall-clock time on the studio computer.

RASTATIME 2026-12-17 (§23.169) - the name itself comes from the template
under Settings -> Local Machine -> Show Recording (rendered by the API,
``build_named_output_path``); the format above is the default and the
fallback whenever the API gives no usable name.  The day folder stays.
``free_path`` never lets a recording overwrite an existing file.
"""

from __future__ import annotations

import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Optional

# NTFS-illegal characters in a filename: <>:"/\|?*  plus the ASCII
# control range (which Windows also rejects).  Everything else
# — including Umlauts and spaces — is kept verbatim per design
# decision 2026-05-17.
_FILENAME_FORBIDDEN = re.compile(r'[<>:"/\\|?*\x00-\x1F]')


def sanitize_show_name(name: str) -> str:
    """
    Strip NTFS-illegal characters from a show name for use in a
    filename.  Umlauts and spaces are kept.  Empty input returns
    "untitled" so the filename still has a meaningful body.
    """
    cleaned = _FILENAME_FORBIDDEN.sub("_", (name or "").strip())
    # RASTATIME 2026-12-17 - "$(" opens a metadata placeholder in
    # Liquidsoap's output.file name (probe: "$(title)" vanished); "%" is kept
    cleaned = cleaned.replace("$(", "_(")
    # Collapse runs of underscores so "C++/C#" → "C__C_" → "C_C_"
    cleaned = re.sub(r"_+", "_", cleaned).strip("_ ")
    return cleaned or "untitled"


def build_output_path(
    recording_folder: Path,
    show_starts_at: datetime,
    show_name: str,
    extension: str = "mp3",
) -> Path:
    """
    Compose the output path:

        <recording-folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3

    Date and time are derived from ``show_starts_at`` and rendered in
    the **system's local timezone** so operator-visible filenames
    match wall-clock time on the studio computer.  Pythons
    ``datetime.astimezone()`` consults the system TZ at call time, so
    DST switches (Europe/Berlin: CET <-> CEST) are handled
    transparently: a show scheduled at 13:00 local time produces
    ``13-00-00`` in the filename in both summer (UTC+2) and winter
    (UTC+1).  The show-name is sanitized; spaces and Umlauts are kept.

    The scheduler hands us a naive UTC datetime (Pydantic strips
    tzinfo in ``event_isoparse``), so we re-attach UTC before
    converting.  If a non-naive datetime is passed it is converted
    as-is.

    Example (operator in Europe/Berlin, May / DST = UTC+2):
        recording_folder = C:/rastatime/recordings
        show_starts_at   = datetime(2026, 5, 17, 11, 0)  # naive UTC = 13:00 local
        show_name        = "Müllers Frühstück"
        -> C:/rastatime/recordings/2026-05-17/2026-05-17 13-00-00 - Müllers Frühstück.mp3
    """
    local_dt = local_start(show_starts_at)
    day_str = local_dt.strftime("%Y-%m-%d")
    # RASTATIME 2026-10-19 - seconds in the name (operator): shifted shows start
    # off the minute, and the repeat feature cuts excerpts by time
    time_str = local_dt.strftime("%H-%M-%S")
    name = sanitize_show_name(show_name)
    # RASTATIME 2026-10-18 - extension follows the rendered encoder
    # (Settings -> Local Machine -> Show Recording), mp3 when unknown
    ext = "".join(ch for ch in str(extension or "").lower() if ch.isalnum()) or "mp3"
    filename = f"{day_str} {time_str} - {name}.{ext}"
    return recording_folder / day_str / filename


def local_start(show_starts_at: datetime) -> datetime:
    """The show start in the system's local time zone (naive input = UTC)."""
    if show_starts_at.tzinfo is None:
        show_starts_at = show_starts_at.replace(tzinfo=UTC)
    return show_starts_at.astimezone()  # system local tz


#: the API caps its names at 150 characters; anything longer is not its work
_STEM_MAX = 200


def usable_stem(stem) -> bool:
    """A file name (without extension) from the API that may be written as it is."""
    if not isinstance(stem, str):
        return False
    return (
        0 < len(stem) <= _STEM_MAX
        and stem == stem.strip()
        and not stem.endswith(".")
        and stem not in (".", "..")
        and not _FILENAME_FORBIDDEN.search(stem)
        and "$(" not in stem
    )


def build_named_output_path(
    recording_folder: Path,
    show_starts_at: datetime,
    stem: str,
    extension: str = "mp3",
) -> Path:
    """
    RASTATIME 2026-12-17 (§23.169) - ``<folder>/<YYYY-MM-DD>/<stem>.<ext>``
    with the name the API rendered from the operator's template; the day
    folder as in :func:`build_output_path`.  ValueError for an unusable name
    (the caller then falls back to the default name).
    """
    if not usable_stem(stem):
        raise ValueError(f"unusable recording name: {stem!r}")
    day_str = local_start(show_starts_at).strftime("%Y-%m-%d")
    ext = "".join(ch for ch in str(extension or "").lower() if ch.isalnum()) or "mp3"
    return recording_folder / day_str / f"{stem}.{ext}"


def free_path(path: Path, keep: Optional[Path] = None) -> Path:
    """
    RASTATIME 2026-12-17 (§23.169) - ``path``, or ``<stem> (2)<ext>``,
    ``(3)``, ... when a file of that name exists: a template without the time
    gives two episodes on one day the same name, and Liquidsoap's output.file
    would overwrite the first.  ``keep`` is the recording open right now - a
    second start for the same file must not split it.
    """
    if keep is not None and path == keep:
        return path
    candidate = path
    for number in range(2, 100):
        if not candidate.exists() or (keep is not None and candidate == keep):
            return candidate
        candidate = path.with_name(f"{path.stem} ({number}){path.suffix}")
    return candidate
