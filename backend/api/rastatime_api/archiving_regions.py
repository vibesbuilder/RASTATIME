"""
RASTATIME 2026-12-06 - sections (chapters) of an archived episode from the
broadcast log (operator Go 2026-12-06, ARCHITECTURE 23.149), kept in step
with the broadcast log since P3 B (ARCHITECTURE 23.153).

cba.media takes ``regions`` with the upload: start / end in seconds of the
audio, type ``music`` or ``spokenword``, a licence, title, author.  This
module derives them from ``cc_playout_history`` for the episode's
recording (the recording of the bus starts with the show, shifted by the
"Record Start" setting; on the reference machine every recording of a month
matched its slot within 0.3 s):

* music     - a library file of track type ``music``, or an entry typed in
  by hand (history editor or the Archive Online dialog, ``by_hand``):
  licence ``copyright``, title and creator.  An overlap with the next title
  (the crossfade) ends the region where the next one begins.
* spokenword - what is left between them, from 20 s on, under the licence
  of the show: jingles, news, ads, teasers and time with nothing in the log.
* nothing   - parts whose content the log does not know: live DJs, line
  inputs and webstreams (history rows written by the playout without a
  file), pre-produced show files and recordings (track types ``show`` /
  ``recs``), files deleted since and files without a track type.  Calling
  them "spoken word" under the show's licence would claim there is no
  third-party music in them.

P3 B (operator Go 2026-12-06, option B): the music sections ARE the history
rows.  The dialog shows them with their times, title and creator from the
log and writes changes back into the log; ``cc_episode_region`` keeps only
the spoken-word sections (``history_id`` NULL) and, per history row, what
the log has no field for (``history_id`` set: hidden = "not a chapter",
licence, description).  :func:`episode_sections` builds that view for the
dialog, :func:`upload_regions` turns it into the regions of the upload.

Only when the recording covers the whole show (within 5 s) - otherwise the
log's times do not fit the audio and the dialog falls back to free sections
as before P3 B.  One source for both callers: the legacy "Archive Online"
dialog (``GET /api/v2/archiving/episodes/<id>/sections`` and ``.../log-regions``)
and RASTATIME-WORKER (the upload).
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import timedelta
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
#: a saved spoken-word section cut around music keeps pieces from this length on
MIN_PIECE_SECONDS = 1.0
#: the recording must match the slot within this many seconds
RECORDING_TOLERANCE_SECONDS = 5.0

TITLE_MAX = 255
DEFAULT_MUSIC_LICENSE = "copyright"

#: where a music section comes from (shown in the dialog)
ORIGIN_LIBRARY = "library"
ORIGIN_HAND = "hand"


@dataclass(frozen=True)
class LogRow:
    """One history row, in seconds from the start of the recording."""

    start: float
    end: float
    kind: str  # MUSIC | WORD | UNKNOWN
    title: str = ""
    author: str = ""
    history_id: int | None = None
    origin: str = ""  # ORIGIN_LIBRARY | ORIGIN_HAND for music rows
    own: bool = False  # the row belongs to this episode (instance_id)


def kind_of(file_id: Any, track_type_code: Any, by_hand: bool = False) -> str:
    """
    What a history row is: a file by its track type; without a file an
    entry typed in by hand is music, one of the playout (live / line-in /
    webstream, a deleted file) unknown.
    """
    if file_id is None:
        return MUSIC if by_hand else UNKNOWN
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


def _clip(r: LogRow, length: float) -> tuple[float, float]:
    return max(0.0, float(r.start)), min(float(length), float(r.end))


def build_regions(
    rows: Iterable[LogRow],
    length: float,
    word_license: str,
    min_word: float = MIN_WORD_SECONDS,
) -> list[dict[str, Any]]:
    """
    The regions for audio of ``length`` seconds from the log rows (see the
    module doc), sorted by start; empty when nothing qualifies.  Music
    regions carry the ``history_id`` of their row (None for test rows).
    """
    music: list[list[Any]] = []
    unknown: list[tuple[float, float]] = []
    for r in rows:
        s, e = _clip(r, length)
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
            "license": DEFAULT_MUSIC_LICENSE,
            "title": (m[2].title or "").strip()[:TITLE_MAX],
            "author": (m[2].author or "").strip()[:TITLE_MAX],
            "description": "",
            "history_id": m[2].history_id,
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
            "history_id": None,
        }
        for s, e in gaps
        if e - s >= min_word
    ]
    regions.sort(key=lambda r: (r["start"], r["end"]))
    return regions


# ---------------------------------------------------------------------------
# P3 B - the dialog's view and the upload (pure functions)
# ---------------------------------------------------------------------------


def merge_sections(
    rows: Iterable[LogRow],
    length: float,
    word_license: str,
    *,
    saved: bool,
    overrides: dict[int, dict[str, Any]],
    free: Iterable[dict[str, Any]],
) -> list[dict[str, Any]]:
    """
    The sections the dialog shows, sorted by start: one per music row of
    the log inside the recording (times from the log - clipped to the
    recording, a visible title shortened where the next visible one begins -
    title and creator from the log, hidden / licence / description from
    ``overrides``), plus the spoken-word sections: the saved ``free`` ones
    when the episode was saved, else the gaps the log leaves (as the upload
    of an unsaved episode would send them).

    Every entry: start, end, type, license, title, author, description,
    history_id (None = a saved free section), hidden, overlapped (a visible
    title the next one leaves less than a second of), raw_start / raw_end
    (the row's own times, unclipped), origin, own.
    """
    rows = list(rows)
    linked: list[dict[str, Any]] = []
    for r in rows:
        if r.kind != MUSIC or r.history_id is None:
            continue
        s, e = _clip(r, length)
        if e <= s:
            continue
        ov = overrides.get(int(r.history_id), {})
        linked.append(
            {
                "start": round(s, 3),
                "end": round(e, 3),
                "type": MUSIC,
                "license": ov.get("license") or DEFAULT_MUSIC_LICENSE,
                "title": (r.title or "").strip()[:TITLE_MAX],
                "author": (r.author or "").strip()[:TITLE_MAX],
                "description": ov.get("description") or "",
                "history_id": int(r.history_id),
                "hidden": bool(ov.get("hidden")),
                "overlapped": False,
                "raw_start": round(float(r.start), 3),
                "raw_end": round(float(r.end), 3),
                "origin": r.origin,
                "own": bool(r.own),
            }
        )
    linked.sort(key=lambda x: (x["start"], x["end"], x["history_id"]))
    visible = [x for x in linked if not x["hidden"]]
    for a, b in zip(visible, visible[1:], strict=False):
        if a["end"] > b["start"]:
            a["end"] = b["start"]
    for x in visible:
        if x["end"] - x["start"] < MIN_MUSIC_SECONDS:
            x["overlapped"] = True

    if saved:
        words = [dict(w) for w in free]
    else:
        words = [w for w in build_regions(rows, length, word_license) if w["type"] == WORD]
    for w in words:
        w.update(
            history_id=None,
            hidden=False,
            overlapped=False,
            raw_start=None,
            raw_end=None,
            origin="",
            own=False,
        )
        w["start"], w["end"] = round(float(w["start"]), 3), round(float(w["end"]), 3)
    out = linked + words
    out.sort(key=lambda x: (x["start"], x["end"]))
    return out


def _subtract(
    s: float, e: float, cuts: list[tuple[float, float]], min_piece: float
) -> list[tuple[float, float]]:
    pieces = [(s, e)]
    for cs, ce in cuts:
        nxt: list[tuple[float, float]] = []
        for ps, pe in pieces:
            if ce <= ps or cs >= pe:
                nxt.append((ps, pe))
                continue
            if cs > ps:
                nxt.append((ps, cs))
            if ce < pe:
                nxt.append((ce, pe))
        pieces = nxt
    return [(ps, pe) for ps, pe in pieces if pe - ps >= min_piece]


def upload_regions(sections: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    The regions of the upload from the dialog's view (:func:`merge_sections`
    or the free sections of an unlinked episode): the visible music
    sections, then every free section cut around them - music the log
    gained after the sections were saved wins over a saved spoken-word
    section - sorted by start, without overlaps.
    """
    sections = list(sections)
    music = [
        x
        for x in sections
        if x.get("history_id") is not None
        and not x.get("hidden")
        and not x.get("overlapped")
        and float(x["end"]) - float(x["start"]) >= MIN_MUSIC_SECONDS
    ]
    cuts = _merge([(float(m["start"]), float(m["end"])) for m in music])
    out: list[dict[str, Any]] = []
    for m in music:
        out.append(_region(m, float(m["start"]), float(m["end"])))
    for x in sections:
        if x.get("history_id") is not None:
            continue
        for s, e in _subtract(float(x["start"]), float(x["end"]), cuts, MIN_PIECE_SECONDS):
            out.append(_region(x, s, e))
    out.sort(key=lambda r: (r["start"], r["end"]))
    return out


def _region(x: dict[str, Any], start: float, end: float) -> dict[str, Any]:
    return {
        "start": round(start, 3),
        "end": round(end, 3),
        "type": x["type"],
        "license": x.get("license") or "",
        "title": (x.get("title") or "").strip()[:TITLE_MAX],
        "author": (x.get("author") or "").strip()[:TITLE_MAX],
        "description": (x.get("description") or "").strip(),
    }


# ---------------------------------------------------------------------------
# database
# ---------------------------------------------------------------------------

#: cc_pref key of "Record Start" (Settings -> Local Machine -> Show Recording)
RECORD_START_KEY = "local_recording_start_offset"


def record_start_offset(cur) -> float:
    """
    "Record Start" in seconds: the recording starts (and ends) this much
    after the show; parsed like the value the playout gets.
    """
    from rastatime_api.core.views.stream import LocalRecordingFolderView  # noqa: PLC0415

    cur.execute(
        "SELECT valstr FROM cc_pref WHERE keystr = %s AND subjid IS NULL LIMIT 1",
        [RECORD_START_KEY],
    )
    row = cur.fetchone()
    return LocalRecordingFolderView.record_start_offset(row[0] if row else None)


def _columns_present(cur, pairs: list[tuple[str, str]]) -> bool:
    cur.execute(
        "SELECT count(*) FROM information_schema.columns WHERE table_schema = current_schema()"
        " AND (" + " OR ".join("(table_name = %s AND column_name = %s)" for _ in pairs) + ")",
        [v for pair in pairs for v in pair],
    )
    return int(cur.fetchone()[0]) == len(pairs)


def regions_ready(cur) -> bool:
    """Migration 0091: the sections table and its columns."""
    return _columns_present(
        cur,
        [
            ("cc_episode_region", "start_sec"),
            ("cc_episode", "regions_saved_at"),
            ("cc_show_archiving", "log_regions"),
            ("cc_cba_upload", "regions_source"),
        ],
    )


def history_link_ready(cur) -> bool:
    """Migration 0093: sections linked to the history rows (P3 B)."""
    return _columns_present(
        cur,
        [
            ("cc_episode_region", "history_id"),
            ("cc_episode_region", "hidden"),
            ("cc_playout_history", "by_hand"),
        ],
    )


def _episode_row(cur, instance_id: int):
    cur.execute(
        "SELECT si.starts, si.ends, EXTRACT(EPOCH FROM si.ends - si.starts) AS slot,"
        "       EXTRACT(EPOCH FROM f.length) AS rec, COALESCE(a.license, '') AS license"
        "  FROM cc_show_instances si"
        "  LEFT JOIN cc_files f ON f.id = si.file_id"
        "  LEFT JOIN cc_show_archiving a ON a.show_id = si.show_id"
        " WHERE si.id = %s",
        [instance_id],
    )
    return cur.fetchone()


def _log_rows(cur, instance_id: int, origin, length: float, linked: bool) -> list[LogRow]:
    """History rows overlapping the recording window, in seconds from ``origin``."""
    window_end = origin + timedelta(seconds=float(length))
    by_hand = "by_hand" if linked else "FALSE"
    # title and creator: of the file, for a row without one (typed in by
    # hand, or a deleted file) from the row's own metadata
    cur.execute(
        "WITH h AS ("
        f"  SELECT id, instance_id, starts, ends, file_id, {by_hand} AS by_hand"
        "     FROM cc_playout_history WHERE starts < %s AND COALESCE(ends, starts) > %s),"
        " m AS ("
        "  SELECT history_id, max(value) FILTER (WHERE key = 'track_title') AS title,"
        "         max(value) FILTER (WHERE key = 'artist_name') AS artist"
        "    FROM cc_playout_history_metadata"
        "   WHERE history_id IN (SELECT id FROM h) AND key IN ('track_title', 'artist_name')"
        "   GROUP BY history_id)"
        " SELECT h.id, h.instance_id, EXTRACT(EPOCH FROM h.starts - %s) AS st,"
        "        EXTRACT(EPOCH FROM COALESCE(h.ends, h.starts) - %s) AS en,"
        "        h.file_id, t.code, h.by_hand,"
        "        CASE WHEN h.file_id IS NULL THEN m.title ELSE f.track_title END AS title,"
        "        CASE WHEN h.file_id IS NULL THEN m.artist ELSE f.artist_name END AS artist"
        "   FROM h"
        "   LEFT JOIN m ON m.history_id = h.id"
        "   LEFT JOIN cc_files f ON f.id = h.file_id"
        "   LEFT JOIN cc_track_types t ON t.id = f.track_type_id"
        "  ORDER BY h.starts, h.id",
        [window_end, origin, origin, origin],
    )
    rows = []
    for hid, inst, st, en, file_id, code, hand, title, artist in cur.fetchall():
        # a deleted file keeps no type: its row counts as unknown
        kind = kind_of(file_id, code, bool(hand))
        rows.append(
            LogRow(
                start=float(st),
                end=float(en),
                kind=kind,
                title=title or "",
                author=artist or "",
                history_id=int(hid),
                origin=(ORIGIN_HAND if file_id is None else ORIGIN_LIBRARY)
                if kind == MUSIC
                else "",
                own=inst is not None and int(inst) == int(instance_id),
            )
        )
    return rows


def regions_from_log(instance_id: int) -> tuple[list[dict[str, Any]], str]:
    """
    (regions, reason) for an episode from the database; reason is "" when
    the log could be used, else ``no-episode``, ``no-recording`` or
    ``partial-recording`` (and the list is empty).
    """
    from django.db import connection  # noqa: PLC0415 - Django is set up by the caller

    with connection.cursor() as cur:
        row = _episode_row(cur, instance_id)
        if row is None:
            return [], "no-episode"
        starts, _ends, slot, rec, license_ = row
        if rec is None:
            return [], "no-recording"
        if abs(float(rec) - float(slot)) > RECORDING_TOLERANCE_SECONDS:
            return [], "partial-recording"
        origin = starts + timedelta(seconds=record_start_offset(cur))
        rows = _log_rows(cur, instance_id, origin, float(rec), history_link_ready(cur))
    return build_regions(rows, float(rec), str(license_)), ""


def episode_sections(instance_id: int) -> dict[str, Any]:
    """
    The sections block of the Archive Online dialog (and of the upload of a
    saved episode).  Keys:

    reason   - "" or no-episode / no-recording / partial-recording /
               not-ready (migration 0091 missing)
    linked   - the music sections are history rows (migration 0093 and the
               recording - or, without one, the slot - matches the log);
               False = free sections as before P3 B
    offset   - "Record Start" in seconds
    starts_utc - the show's start (UTC, "YYYY-MM-DD HH:MM:SS.ffffff"); second
               0 of the recording = starts_utc + offset
    length   - seconds of the recording (of the slot without one)
    saved    - someone saved the sections (cc_episode.regions_saved_at)
    sections - see :func:`merge_sections`; unlinked: the saved free sections
    log_words - the spoken-word sections the log gives ("Fill from the
               broadcast log"); empty when unlinked
    """
    from django.db import connection  # noqa: PLC0415 - Django is set up by the caller

    out: dict[str, Any] = {
        "reason": "",
        "linked": False,
        "offset": 0.0,
        "starts_utc": "",
        "length": 0.0,
        "saved": False,
        "sections": [],
        "log_words": [],
    }
    with connection.cursor() as cur:
        row = _episode_row(cur, instance_id)
        if row is None:
            out["reason"] = "no-episode"
            return out
        if not regions_ready(cur):
            out["reason"] = "not-ready"
            return out
        starts, _ends, slot, rec, license_ = row
        if rec is None:
            out["reason"] = "no-recording"
        elif abs(float(rec) - float(slot)) > RECORDING_TOLERANCE_SECONDS:
            out["reason"] = "partial-recording"
        length = float(rec if rec is not None else slot)
        offset = record_start_offset(cur)
        link_ready = history_link_ready(cur)
        linked = link_ready and out["reason"] != "partial-recording"
        out.update(
            offset=offset,
            starts_utc=starts.strftime("%Y-%m-%d %H:%M:%S.%f"),
            length=round(length, 3),
            linked=linked,
        )

        cur.execute("SELECT regions_saved_at FROM cc_episode WHERE instance_id = %s", [instance_id])
        ep = cur.fetchone()
        saved = bool(ep and ep[0] is not None)
        out["saved"] = saved
        extra = ", history_id, hidden" if link_ready else ", NULL, FALSE"
        cur.execute(
            "SELECT start_sec, end_sec, type, license, title, author, description"
            + extra
            + " FROM cc_episode_region WHERE instance_id = %s ORDER BY position, start_sec, id",
            [instance_id],
        )
        free: list[dict[str, Any]] = []
        overrides: dict[int, dict[str, Any]] = {}
        for st, en, typ, lic, title, author, desc, hid, hidden in cur.fetchall():
            if hid is not None:
                overrides[int(hid)] = {"hidden": bool(hidden), "license": lic, "description": desc}
                continue
            free.append(
                {
                    "start": float(st),
                    "end": float(en),
                    "type": typ,
                    "license": lic or "",
                    "title": title or "",
                    "author": author or "",
                    "description": desc or "",
                }
            )
        if not linked:
            out["sections"] = merge_sections([], length, "", saved=True, overrides={}, free=free)
            return out
        origin = starts + timedelta(seconds=offset)
        rows = _log_rows(cur, instance_id, origin, length, True)
    out["sections"] = merge_sections(
        rows, length, str(license_), saved=saved, overrides=overrides, free=free
    )
    out["log_words"] = [
        {k: v for k, v in w.items() if k != "history_id"}
        for w in build_regions(rows, length, str(license_))
        if w["type"] == WORD
    ]
    return out
