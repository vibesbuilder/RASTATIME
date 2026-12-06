"""
RASTATIME 2026-12-06 - sections (chapters) of an archived episode from the
broadcast log (operator Go 2026-12-06, ARCHITECTURE 23.149).

cba.media takes ``regions`` with the upload: start / end in seconds of the
audio, type ``music`` or ``spokenword``, a licence, title, author.  This
module derives them from ``cc_playout_history`` for the episode's
recording (the recording of the bus starts with the show; on the reference
machine every recording of a month matched its slot within 0.3 s):

* music     - a library file of track type ``music``: licence
  ``copyright``, title and creator of the file.  An overlap with the next
  title (the crossfade) ends the region where the next one begins.
* spokenword - what is left between them, from 20 s on, under the licence
  of the show: jingles, news, ads, teasers and time with nothing in the log.
* nothing   - parts whose content the log does not know: live DJs, line
  inputs and webstreams (history rows without a file), pre-produced show
  files and recordings (track types ``show`` / ``recs``), files deleted
  since and files without a track type.  Calling them "spoken word" under
  the show's licence would claim there is no third-party music in them.

Only when the recording covers the whole show (within 5 s) - otherwise the
log's times do not fit the audio.  One source for both callers: the legacy
"Archive Online" dialog ("Fill from the broadcast log", through
``GET /api/v2/archiving/episodes/<id>/log-regions``) and RASTATIME-WORKER
(automatic upload of an episode nobody edited).
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any

MUSIC = "music"
WORD = "spokenword"
UNKNOWN = "unknown"

#: track type codes (cc_track_types.code) whose files count as music / as
#: station speech; any other code, or none, is unknown
MUSIC_CODES = frozenset({"music"})
WORD_CODES = frozenset({"jngl", "news", "ads", "teasr"})

#: operator 2026-12-06: gaps between music from 20 s on become spoken word
MIN_WORD_SECONDS = 20.0
#: a title shortened to less than this by the next one is left out
MIN_MUSIC_SECONDS = 1.0
#: the recording must match the slot within this many seconds
RECORDING_TOLERANCE_SECONDS = 5.0

TITLE_MAX = 255


@dataclass(frozen=True)
class LogRow:
    """One history row, in seconds from the start of the episode."""

    start: float
    end: float
    kind: str  # MUSIC | WORD | UNKNOWN
    title: str = ""
    author: str = ""


def kind_of(file_id: Any, track_type_code: Any) -> str:
    """What a history row is: a file by its track type, no file = live / line-in / webstream."""
    if file_id is None:
        return UNKNOWN
    code = (track_type_code or "").strip().lower()
    if code in MUSIC_CODES:
        return MUSIC
    if code in WORD_CODES:
        return WORD
    return UNKNOWN


def _merge(intervals: list[tuple[float, float]]) -> list[tuple[float, float]]:
    out: list[tuple[float, float]] = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out


def build_regions(
    rows: Iterable[LogRow],
    length: float,
    word_license: str,
    min_word: float = MIN_WORD_SECONDS,
) -> list[dict[str, Any]]:
    """
    The regions for audio of ``length`` seconds from the log rows (see the
    module doc), sorted by start; empty when nothing qualifies.
    """
    music: list[list[Any]] = []
    unknown: list[tuple[float, float]] = []
    for r in rows:
        s, e = max(0.0, float(r.start)), min(float(length), float(r.end))
        if e <= s:
            continue
        if r.kind == MUSIC:
            music.append([s, e, r])
        elif r.kind == UNKNOWN:
            unknown.append((s, e))
    music.sort(key=lambda m: (m[0], m[1]))
    for a, b in zip(music, music[1:], strict=False):
        if a[1] > b[0]:
            a[1] = b[0]
    music = [m for m in music if m[1] - m[0] >= MIN_MUSIC_SECONDS]

    covered = _merge([(m[0], m[1]) for m in music] + unknown)
    gaps: list[tuple[float, float]] = []
    pos = 0.0
    for s, e in covered:
        if s > pos:
            gaps.append((pos, s))
        pos = max(pos, e)
    if pos < length:
        gaps.append((pos, float(length)))

    regions: list[dict[str, Any]] = [
        {
            "start": round(m[0], 3),
            "end": round(m[1], 3),
            "type": MUSIC,
            "license": "copyright",
            "title": (m[2].title or "").strip()[:TITLE_MAX],
            "author": (m[2].author or "").strip()[:TITLE_MAX],
            "description": "",
        }
        for m in music
    ]
    regions += [
        {
            "start": round(s, 3),
            "end": round(e, 3),
            "type": WORD,
            "license": word_license or "",
            "title": "",
            "author": "",
            "description": "",
        }
        for s, e in gaps
        if e - s >= min_word
    ]
    regions.sort(key=lambda r: (r["start"], r["end"]))
    return regions


def regions_from_log(instance_id: int) -> tuple[list[dict[str, Any]], str]:
    """
    (regions, reason) for an episode from the database; reason is "" when
    the log could be used, else ``no-episode``, ``no-recording`` or
    ``partial-recording`` (and the list is empty).
    """
    from django.db import connection  # noqa: PLC0415 - Django is set up by the caller

    with connection.cursor() as cur:
        cur.execute(
            "SELECT si.starts, si.ends, EXTRACT(EPOCH FROM si.ends - si.starts) AS slot,"
            "       EXTRACT(EPOCH FROM f.length) AS rec, COALESCE(a.license, '') AS license"
            "  FROM cc_show_instances si"
            "  LEFT JOIN cc_files f ON f.id = si.file_id"
            "  LEFT JOIN cc_show_archiving a ON a.show_id = si.show_id"
            " WHERE si.id = %s",
            [instance_id],
        )
        row = cur.fetchone()
        if row is None:
            return [], "no-episode"
        starts, ends, slot, rec, license_ = row
        if rec is None:
            return [], "no-recording"
        if abs(float(rec) - float(slot)) > RECORDING_TOLERANCE_SECONDS:
            return [], "partial-recording"
        cur.execute(
            "SELECT EXTRACT(EPOCH FROM h.starts - %s) AS st,"
            "       EXTRACT(EPOCH FROM COALESCE(h.ends, h.starts) - %s) AS en,"
            "       h.file_id, t.code, f.track_title, f.artist_name"
            "  FROM cc_playout_history h"
            "  LEFT JOIN cc_files f ON f.id = h.file_id"
            "  LEFT JOIN cc_track_types t ON t.id = f.track_type_id"
            " WHERE h.starts < %s AND COALESCE(h.ends, h.starts) > %s"
            " ORDER BY h.starts, h.id",
            [starts, starts, ends, starts],
        )
        rows = [
            LogRow(
                start=float(st),
                end=float(en),
                # a deleted file keeps no type: its row counts as unknown
                kind=kind_of(file_id, code),
                title=title or "",
                author=artist or "",
            )
            for st, en, file_id, code, title, artist in cur.fetchall()
        ]
    return build_regions(rows, float(rec), str(license_)), ""
