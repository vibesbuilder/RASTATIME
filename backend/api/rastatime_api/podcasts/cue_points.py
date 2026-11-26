"""
RASTATIME 2026-11-26 - cue points for a podcast episode the API downloads.

``download_episode`` writes the file and its ``cc_files`` row without the
analyzer, so an episode used to keep cue in 0 / cue out = length: on
2026-11-26 a repeat played the 65 s of digital silence at the end of an
episode and raised a dead-air alert.  This module measures the cue points
before the row is written - nothing can schedule the file yet, so there are
no schedule rows to bring along (the analyzer's callback, ``/rest/media``,
would not propagate a later change into them).

Same detection as the analyzer (``analyzer/pipeline/_ffmpeg.py``
``compute_silences`` + ``analyze_cuepoint``) and the Library button
(``Application_Model_CuePoints::detect``): ffmpeg ``highpass=frequency=80,
silencedetect=noise=-60dB:duration=0.3``; only a silence at the very top
moves the cue in, only a silence that reaches the end moves the cue out.

A missing ffmpeg, a failed run or a timeout returns ``None``: the caller
keeps cue in 0 / cue out = length as before, the download never fails here.
"""

import logging
import math
import os
import re
import shutil
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger(__name__)

#: The analyzer's parameters (analyzer/pipeline/_ffmpeg.py, CuePoints.php).
SILENCE_FILTER = "highpass=frequency=80,silencedetect=noise=-60dB:duration=0.3"
#: A silence counts as head / tail when it touches the start / end this closely.
EDGE_TOLERANCE_S = 0.1
#: A three-hour episode decodes in well under a minute on the studio machine.
FFMPEG_TIMEOUT_S = 180.0
#: Silence at the end longer than this is logged as a warning: an episode
#: with minutes of silence is more likely broken at the source than padded.
LONG_TAIL_WARNING_S = 30.0
#: The install location the legacy app falls back to (CuePoints::ffmpegBinary);
#: the API service has ffmpeg neither in FFMPEG_PATH nor on its PATH.
WINDOWS_FFMPEG = "C:/ffmpeg/bin/ffmpeg.exe"

_SILENCE_RE = re.compile(
    r"\[(?:Parsed_)?silencedetect[^\]]*\] silence_(start|end): (-?\d+(?:\.\d+)?)"
)

Runner = Callable[[list[str]], str]


@dataclass(frozen=True)
class CuePoints:
    cue_in: float
    cue_out: float


def find_ffmpeg() -> Optional[str]:
    """FFMPEG_PATH, then PATH (like the analyzer), then the Windows install location."""
    found = shutil.which(os.environ.get("FFMPEG_PATH") or "ffmpeg")
    if found:
        return found
    return WINDOWS_FFMPEG if os.path.isfile(WINDOWS_FFMPEG) else None


def ffmpeg_command(ffmpeg: str, path: str) -> list[str]:
    null = "NUL" if os.name == "nt" else "/dev/null"
    return [
        ffmpeg,
        "-hide_banner",
        "-nostats",
        "-i",
        path,
        "-vn",
        "-filter",
        SILENCE_FILTER,
        "-f",
        "null",
        null,
    ]


def subprocess_runner(command: list[str]) -> str:
    """ffmpeg below normal priority (the playout shares the machine), no window; stderr."""
    flags = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )
    done = subprocess.run(
        command,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=FFMPEG_TIMEOUT_S,
        creationflags=flags,
        check=False,
    )
    if done.returncode != 0:
        lines = (done.stderr or "").strip().splitlines()
        raise RuntimeError(f"ffmpeg exit {done.returncode}: {lines[-1] if lines else ''}")
    return done.stderr or ""


def parse_silences(output: str) -> list[tuple[float, float]]:
    """silencedetect lines -> [(start, end)]; a silence still open at the end gets inf."""
    silences: list[tuple[float, float]] = []
    start: Optional[float] = None
    for kind, value in _SILENCE_RE.findall(output):
        if kind == "start":
            start = max(0.0, float(value))
        elif start is not None:
            silences.append((start, float(value)))
            start = None
    if start is not None:
        silences.append((start, math.inf))
    return silences


def cues_from_silences(silences: list[tuple[float, float]], length: float) -> CuePoints:
    """The analyzer's rule, clamped to the length like CuePoints::clamp."""
    cue_in, cue_out = 0.0, length
    for start, end in silences:
        if abs(start) <= EDGE_TOLERANCE_S:
            cue_in = max(0.0, min(end, length))
        elif abs(min(end, length) - length) <= EDGE_TOLERANCE_S:
            cue_out = max(0.0, min(start, length))
    if cue_out <= 0:
        cue_out = length
    if cue_in >= cue_out - 0.05:
        # all silence, or a silence across the whole file: keep the file whole
        return CuePoints(0.0, length)
    return CuePoints(cue_in, cue_out)


def measure_cue_points(
    path: str,
    length: float,
    runner: Runner = subprocess_runner,
    ffmpeg: Optional[str] = None,
) -> Optional[CuePoints]:
    """Cue points of ``path`` (``length`` seconds as stored); None when not measurable."""
    if not length or length <= 0:
        return None
    binary = ffmpeg or find_ffmpeg()
    if not binary:
        logger.warning("podcast cue points: ffmpeg not found - %s keeps cue 0 / length", path)
        return None
    try:
        output = runner(ffmpeg_command(binary, path))
    except subprocess.TimeoutExpired:
        logger.warning(
            "podcast cue points: ffmpeg took longer than %.0f s for %s", FFMPEG_TIMEOUT_S, path
        )
        return None
    except (OSError, RuntimeError) as exc:
        logger.warning("podcast cue points: %s for %s", exc, path)
        return None
    cues = cues_from_silences(parse_silences(output), float(length))
    tail = float(length) - cues.cue_out
    if tail > LONG_TAIL_WARNING_S:
        logger.warning(
            "podcast cue points: %s ends with %.0f s of silence (cue out %.1f of %.1f s) - "
            "the episode may be broken at the source",
            path,
            tail,
            cues.cue_out,
            length,
        )
    return cues
