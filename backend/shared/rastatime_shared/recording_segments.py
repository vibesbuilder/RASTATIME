"""
recording_segments - the split interval of the 24/7 recording (§23.170).

RASTATIME 2026-12-17.  The 24/7 recorder used to start a new file at every
full hour.  Settings -> Local Machine -> 24/7 Recording -> "Split every"
now offers 60, 30, 15 or 10 minutes; a piece is named after its start,
``<YYYY-MM-DD HH-MM>`` (``2026-12-17 14-15``), so 60 minutes keeps the old
names ``<YYYY-MM-DD HH>-00``.

A change never cuts a piece short: it takes effect at the first full hour
at least :data:`LEAD_SECONDS` ahead (all four intervals divide the hour, so
a full hour is a boundary of both), and every change is kept with that
instant in the cc_pref key :data:`PLAN_KEY` - a JSON list
``[{"from": "2026-12-17T15:00:00Z", "minutes": 15}, ...]``.  The recorder
(Liquidsoap), the cue writer, the copy task and the RASTAREWIND export all
read the length of a piece from this plan, so they agree on where a piece
ends even right after a change.  No entry = 60 minutes.

Boundaries are multiples of the interval on the UTC clock (the recorder's
``time()``), the names the station's wall clock - the same for every zone
with a whole-hour offset, like the hourly recorder before.

Pure functions only (no database); the callers read the plan text.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta, tzinfo
from typing import Any, Optional

INTERVALS = (60, 30, 15, 10)
DEFAULT_MINUTES = 60
PLAN_KEY = "local_247_recording_interval_plan"
#: a change takes effect at the first full hour at least this far ahead -
#: the playout pushes it to Liquidsoap with its next refresh (every 120 s)
LEAD_SECONDS = 600
#: changes older than this (and not the one in force) are dropped from the plan
KEEP_SECONDS = 90 * 86400
#: at most this many entries are kept
KEEP_ENTRIES = 50


@dataclass(frozen=True)
class Change:
    """From ``at`` (epoch seconds, a full hour) on, pieces are ``minutes`` long."""

    at: int
    minutes: int


def _epoch_of(text: Any) -> Optional[int]:
    value = str(text or "").strip()
    if not value:
        return None
    try:
        moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=UTC)
    return int(moment.timestamp())


def parse_plan(raw: Any) -> tuple[Change, ...]:
    """
    The plan from its stored text (or an already decoded list).  Unreadable
    text, entries with another interval or an instant that is not a full
    hour are left out; the result is sorted, one entry per instant.
    """
    if isinstance(raw, (str, bytes)):
        try:
            raw = json.loads(raw or "[]")
        except ValueError:
            return ()
    if not isinstance(raw, list):
        return ()
    found: dict[int, int] = {}
    for entry in raw:
        if not isinstance(entry, dict):
            continue
        at = _epoch_of(entry.get("from"))
        try:
            minutes = int(entry.get("minutes"))
        except (TypeError, ValueError):
            continue
        if at is None or at % 3600 or minutes not in INTERVALS:
            continue
        found[at] = minutes
    return tuple(Change(at, found[at]) for at in sorted(found))


def dump_plan(plan: tuple[Change, ...]) -> str:
    """The stored text of a plan (what :func:`parse_plan` reads back)."""
    return json.dumps(
        [
            {
                "from": datetime.fromtimestamp(c.at, tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "minutes": c.minutes,
            }
            for c in plan
        ],
        separators=(",", ":"),
    )


def minutes_at(plan: tuple[Change, ...], epoch: float) -> int:
    """Length in minutes of the piece that contains the instant ``epoch``."""
    minutes = DEFAULT_MINUTES
    for change in plan:
        if change.at <= epoch:
            minutes = change.minutes
        else:
            break
    return minutes


def segment_start(plan: tuple[Change, ...], epoch: float) -> int:
    """Start (epoch) of the piece that contains ``epoch``."""
    length = minutes_at(plan, epoch) * 60
    return int(epoch // length) * length


def pending(plan: tuple[Change, ...], now: float) -> Optional[Change]:
    """The first change that has not taken effect yet, None without one."""
    for change in plan:
        if change.at > now:
            return change
    return None


def desired_minutes(plan: tuple[Change, ...]) -> int:
    """The interval the operator chose last (in force or still pending)."""
    return plan[-1].minutes if plan else DEFAULT_MINUTES


def effective_at(now: float) -> int:
    """The first full hour at least :data:`LEAD_SECONDS` after ``now``."""
    return int(-(-(now + LEAD_SECONDS) // 3600)) * 3600


def with_change(plan: tuple[Change, ...], minutes: int, now: float) -> tuple[Change, ...]:
    """
    The plan after the operator chose ``minutes`` at ``now``: a change that
    has not taken effect yet is replaced; a choice equal to the interval in
    force only drops it.  Old entries go (:data:`KEEP_SECONDS`,
    :data:`KEEP_ENTRIES`), the one in force stays.
    """
    if minutes not in INTERVALS:
        raise ValueError(f"interval must be one of {INTERVALS}, not {minutes!r}")
    kept = [c for c in plan if c.at <= now]
    if minutes_at(tuple(kept), now) != minutes:
        kept.append(Change(effective_at(now), minutes))
    cutoff = now - KEEP_SECONDS
    while len(kept) > 1 and (kept[1].at <= cutoff or len(kept) > KEEP_ENTRIES):
        kept.pop(0)
    return tuple(kept)


def liquidsoap_values(plan: tuple[Change, ...]) -> tuple[float, float, float]:
    """
    ``(minutes before the last change, its minutes, its instant)`` for the
    recorder's interactive variables ``rec247.minutes`` /
    ``rec247.change_minutes`` / ``rec247.change_at`` - the script uses the
    change from its instant on.  The last change, not "the one in force":
    the values (and the rendered script) change only when the operator
    saves, not as time passes.  ``(60, 0, 0)`` without a plan.
    """
    if not plan:
        return float(DEFAULT_MINUTES), 0.0, 0.0
    last = plan[-1]
    return float(minutes_at(plan, last.at - 1)), float(last.minutes), float(last.at)


# -- names -----------------------------------------------------------------


def base_name(wall_start: datetime) -> str:
    """``"YYYY-MM-DD HH-MM"`` of a piece that starts at the wall time ``wall_start``."""
    return wall_start.strftime("%Y-%m-%d %H-%M")


def wall_segment_start(wall: datetime, minutes: int) -> datetime:
    """The wall time ``wall`` rounded down to the start of its piece."""
    return wall.replace(minute=(wall.minute // minutes) * minutes, second=0, microsecond=0)


def wall_epoch(wall: datetime, tz: Optional[tzinfo] = None) -> float:
    """
    The instant of a naive wall time - in ``tz`` or the machine's zone,
    ``fold=0`` (a repeated autumn wall time is its earlier instant; the
    full hour that the spring change skips is the instant the clock
    jumped), like the export's hour bounds before (§23.161).
    """
    if tz is not None:
        return wall.replace(tzinfo=tz, fold=0).timestamp()
    return wall.replace(fold=0).timestamp()


def wall_end(
    wall_start: datetime, plan: tuple[Change, ...], tz: Optional[tzinfo] = None
) -> datetime:
    """Wall-clock end of the piece that starts at ``wall_start`` (naive)."""
    return wall_start + timedelta(minutes=minutes_at(plan, wall_epoch(wall_start, tz)))
