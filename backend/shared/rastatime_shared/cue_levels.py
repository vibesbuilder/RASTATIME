"""
RASTATIME 2026-11-28 - cue points at the on-air level (BACKLOG dead air
2026-11-27, option C-a).

The silence detection (ffmpeg ``silencedetect`` at -60 dB PEAK) puts the cue
out where a file becomes digitally quiet.  A long fade-out stays above that
for many seconds while its RMS level - after the per-track gain - is already
below the dead-air detector's -50 dB (``blank.detect``, 8 s): the 3 s track
crossfade cannot hide it, the listener hears nothing and the detector raises
a short alarm (7 times between 2026-11-18 and 2026-11-28, each fixed with a
hand-set cue out).

This rule moves the cue points onto the on-air level, measured in advance:
the playout never decides by level on air (the timeline needs every row to
play its full length, lesson of 2026-10-01).  On top of the silence
detection's cue points ("base"):

* cue out = end of the last 100 ms window whose RMS + gain reaches -50 dB,
  plus 1 s;
* cue in  = start of the first such window, minus 0.5 s;
* only when the point moves by more than 3 s (a shorter quiet tail or head
  is covered by the 3 s crossfade) and by no more than 30 s at the end /
  15 s at the top (a longer quiet passage may be meant: it is left alone
  and reported);
* a file with no window at that level keeps its base cue points.

The gain is the one the playout applies (``file_gain_db`` in the playout's
``player/schedule.py``): a track type with the loudness analysis off plays
with its fixed gain, EBU R128 is target - integrated loudness (a boost
capped by the true peak), ReplayGain is the ReplayGain value + modifier.

The legacy app has the same rule in PHP (``Application_Model_CuePoints``);
both are checked against ``backend/shared/tests/cue_level_cases.json``
(``frontend/legacy/scripts/cue_levels_check.php`` for the PHP side).

Callers measure levels and silences in one ffmpeg pass with
``measure_filter_graph`` and read the output with ``parse_levels``.
"""

from __future__ import annotations

import math
import re
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any, Optional

#: The dead-air detector's threshold (blank.detect in rastatime.liq.template).
THRESHOLD_DB = -50.0
#: RMS window, as in the evaluation (10 windows per second).
WINDOW_S = 0.1
#: Kept after the last loud window / before the first one.
CUE_OUT_MARGIN_S = 1.0
CUE_IN_MARGIN_S = 0.5
#: A move up to this is not worth it: the 3 s track crossfade covers it.
MIN_MOVE_S = 3.0
#: A longer quiet tail / head is left alone and reported (may be meant).
MAX_TRIM_OUT_S = 30.0
MAX_TRIM_IN_S = 15.0
#: Shorter than this between cue in and cue out: keep the base cue points.
MIN_CLIP_S = 1.0
#: The resampling rate of the level branch (100 ms = 2205 samples).
LEVEL_RATE = 22050

#: ReplayGain's reference loudness (the playout's REPLAYGAIN_REFERENCE_LUFS).
REPLAYGAIN_REFERENCE_LUFS = -18.0

#: The silence detection all import paths share (-60 dB peak, 0.3 s).
SILENCE_FILTER = "highpass=frequency=80,silencedetect=noise=-60dB:duration=0.3"

_EPS = 1e-6

_LEVEL_RE = re.compile(r"pts_time:(-?[0-9.]+)[^\n]*\n[^\n]*lavfi\.astats\.Overall\.RMS_level=(\S+)")


def level_filter() -> str:
    """The level branch: RMS (both channels, full-scale square = 0 dB) per 100 ms."""
    samples = int(round(LEVEL_RATE * WINDOW_S))
    return (
        f"aresample={LEVEL_RATE},asetnsamples=n={samples}:p=0,"
        "astats=metadata=1:reset=1:measure_perchannel=none:measure_overall=RMS_level,"
        "ametadata=mode=print:key=lavfi.astats.Overall.RMS_level"
    )


def measure_filter_graph(loudness: bool = False) -> str:
    """
    ``-filter_complex`` for one decode: silences and levels (and, with
    ``loudness``, an EBU R128 summary).  The silence branch is the mapped
    output ``[out]``; the others end in ``anullsink``.  Everything is
    reported on stderr.
    """
    branches = 3 if loudness else 2
    labels = "[s][l][r]" if loudness else "[s][l]"
    graph = f"[0:a]asplit={branches}{labels};[s]{SILENCE_FILTER}[out];[l]{level_filter()},anullsink"
    if loudness:
        graph += ";[r]ebur128=peak=true,anullsink"
    return graph


def _db(raw: str) -> float:
    try:
        value = float(raw)
    except ValueError:
        return -math.inf
    if math.isnan(value):
        return -math.inf
    return value


def parse_levels(output: str) -> list[float]:
    """
    ffmpeg's stderr -> RMS level (dBFS) per window, index i = the window
    starting at i * 0.1 s.  A window ffmpeg skipped stays at -inf; an empty
    list means the level branch said nothing (old ffmpeg, no audio).
    """
    levels: list[float] = []
    for pts, raw in _LEVEL_RE.findall(output or ""):
        try:
            index = int(round(float(pts) / WINDOW_S))
        except ValueError:
            continue
        if index < 0:
            continue
        if index >= len(levels):
            levels.extend([-math.inf] * (index + 1 - len(levels)))
        levels[index] = _db(raw)
    return levels


_SUMMARY_I_RE = re.compile(r"^\s*I:\s+(-?[0-9]+(?:\.[0-9]+)?)\s+LUFS", re.MULTILINE)
_SUMMARY_PEAK_RE = re.compile(r"^\s*Peak:\s+(-?[0-9]+(?:\.[0-9]+)?)\s+dBFS", re.MULTILINE)
#: A file at or under this has no usable integrated loudness (the analyzer's floor).
LOUDNESS_FLOOR_LUFS = -60.0


def parse_loudness_summary(output: str) -> tuple[Optional[float], Optional[float]]:
    """
    The ebur128 branch's summary -> (integrated loudness LUFS, true peak
    dBTP); (None, None) when there is no single usable summary (none,
    silence, or several - a damaged file re-initialises the filter graph,
    see compute_loudness in the analyzer).
    """
    text = output or ""
    if text.count("Summary:") != 1:
        return None, None
    text = text[text.index("Summary:") :]
    found = _SUMMARY_I_RE.search(text)
    if found is None or float(found.group(1)) <= LOUDNESS_FLOOR_LUFS:
        return None, None
    peak = _SUMMARY_PEAK_RE.search(text)
    return float(found.group(1)), (float(peak.group(1)) if peak else None)


@dataclass(frozen=True)
class LevelCues:
    cue_in: float
    cue_out: float
    #: "", or "+"-joined notes: tail, head, tail-over-cap, head-over-cap,
    #: no-signal, clip-too-short
    note: str = ""


def level_cues(
    levels: Sequence[float],
    gain_db: float,
    base_in: float,
    base_out: float,
) -> LevelCues:
    """The rule of the module docstring; returns the base cue points unchanged when it does not apply."""
    base_in = float(base_in)
    base_out = float(base_out)
    first = max(0, math.ceil(base_in / WINDOW_S - _EPS))
    last = min(len(levels), math.floor(base_out / WINDOW_S + _EPS))  # exclusive
    loud = [i for i in range(first, last) if levels[i] + gain_db >= THRESHOLD_DB]
    if not loud:
        return LevelCues(base_in, base_out, "no-signal")
    notes = []
    cue_in, cue_out = base_in, base_out

    out_candidate = round((loud[-1] + 1) / 10 + CUE_OUT_MARGIN_S, 3)
    trim = base_out - out_candidate
    if trim > MIN_MOVE_S + _EPS:
        if trim > MAX_TRIM_OUT_S + _EPS:
            notes.append("tail-over-cap")
        else:
            cue_out = out_candidate
            notes.append("tail")

    in_candidate = round(loud[0] / 10 - CUE_IN_MARGIN_S, 3)
    lead = in_candidate - base_in
    if lead > MIN_MOVE_S + _EPS:
        if lead > MAX_TRIM_IN_S + _EPS:
            notes.append("head-over-cap")
        else:
            cue_in = in_candidate
            notes.append("head")

    if cue_out - cue_in < MIN_CLIP_S:
        return LevelCues(base_in, base_out, "clip-too-short")
    return LevelCues(cue_in, cue_out, "+".join(notes))


def _number(value: Any) -> Optional[float]:
    if value is None or value == "":
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def on_air_gain_db(
    mode: str,
    *,
    target_lufs: Any = -23.0,
    true_peak_ceiling_dbtp: Any = -1.0,
    replay_gain_offset: Any = 0.0,
    loudness_lufs: Any = None,
    true_peak_dbtp: Any = None,
    replay_gain: Any = None,
    fixed_gain_db: Any = None,
) -> float:
    """
    The playout's per-track gain (``file_gain_db``) for one file: ``mode``
    is Settings -> Streams -> Loudness Normalization (off / replaygain /
    r128); ``fixed_gain_db`` is the track type's fixed gain when its
    loudness analysis is off, else None.
    """
    fixed = _number(fixed_gain_db)
    if fixed is not None and mode in ("r128", "replaygain"):
        return round(fixed, 2)
    rg = _number(replay_gain) or 0.0
    if mode == "r128":
        target = _number(target_lufs)
        target = -23.0 if target is None else target
        ceiling = _number(true_peak_ceiling_dbtp)
        ceiling = -1.0 if ceiling is None else ceiling
        loudness = _number(loudness_lufs)
        if loudness is None:
            return round(rg + (target - REPLAYGAIN_REFERENCE_LUFS), 2)
        gain = target - loudness
        peak = _number(true_peak_dbtp)
        if gain > 0 and peak is not None and peak + gain > ceiling:
            gain = max(0.0, ceiling - peak)
        return round(gain, 2)
    if mode == "replaygain":
        return round(rg + (_number(replay_gain_offset) or 0.0), 2)
    return 0.0
