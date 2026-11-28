import logging
from datetime import timedelta
from math import isclose
from subprocess import CalledProcessError
from typing import Any, Optional

from rastatime_shared.cue_levels import level_cues

from ._ffmpeg import compute_silences, compute_silences_and_levels, probe_duration

logger = logging.getLogger(__name__)

#: RASTATIME 2026-11-28 - the level windows travel from analyze_cuepoint to
#: apply_level_cues under this key; apply_level_cues (and the pipeline
#: before the callback) take it out again - it is no cc_files column.
LEVELS_KEY = "_cue_levels"


class UnreadableFileError(RuntimeError):
    """
    RASTATIME 2026-10-28 - ffprobe could not read the file at all and no
    earlier step found a duration either: not audio, or a container ffmpeg
    rejects.  Raised with the tool's last stderr lines so the Upload page
    can show the cause (before: a KeyError 'length_seconds' two steps later).
    """


def analyze_duration(filepath: str, metadata: dict[str, Any]) -> dict[str, Any]:
    """
    Extracts the file duration using ffmpeg.
    """
    try:
        duration = probe_duration(filepath)

        if "length_seconds" in metadata and not isclose(
            metadata["length_seconds"],
            duration,
            abs_tol=0.1,
        ):
            logger.warning(
                f"existing duration {metadata['length_seconds']} differs "
                f"from the probed duration {duration}."
            )

        metadata["length_seconds"] = duration
        metadata["length"] = str(timedelta(seconds=duration))
        metadata["cuein"] = 0.0
        metadata["cueout"] = duration
    except (CalledProcessError, OSError) as exception:
        if "length_seconds" not in metadata:
            tail = ""
            if isinstance(exception, CalledProcessError):
                err = exception.stderr
                if isinstance(err, bytes):
                    err = err.decode("utf-8", "replace")
                tail = " ".join(str(err or "").strip().splitlines()[-2:])
            if tail:
                text = "ffprobe could not read the file: " + tail
            elif isinstance(exception, CalledProcessError):
                # probe_duration runs with -v quiet, so there is no stderr to quote
                text = (
                    f"ffprobe could not read the file (exit {exception.returncode}) - "
                    "not an audio file, or a damaged container"
                )
            else:
                text = "ffprobe could not read the file: " + str(exception)
            raise UnreadableFileError(text) from exception

    return metadata


def analyze_cuepoint(
    filepath: str, metadata: dict[str, Any], levels: bool = False
) -> dict[str, Any]:
    """
    Extracts the cuein and cueout times using ffmpeg.

    This step must run after the 'analyze_duration' step.

    RASTATIME 2026-11-28 - with ``levels`` the same decode also measures the
    RMS level per 100 ms (kept under LEVELS_KEY for apply_level_cues, which
    runs once the loudness - and so the on-air gain - is known).
    """

    # Duration has been computed in the 'analyze_duration' step
    duration = metadata["length_seconds"]

    try:
        if levels:
            silences, measured = compute_silences_and_levels(filepath)
            metadata[LEVELS_KEY] = measured
        else:
            silences = compute_silences(filepath)

        if len(silences) > 2:
            # Only keep first and last silence
            silences = silences[:: len(silences) - 1]

        for silence in silences:
            # Sanity check
            if silence[0] >= silence[1]:
                raise ValueError(f"silence starts ({silence[0]}) after ending ({silence[1]})")

            # Is this really the first silence ?
            if isclose(
                0.0,
                max(0.0, silence[0]),  # Clamp negative value
                abs_tol=0.1,
            ):
                metadata["cuein"] = max(0.0, silence[1])

            # Is this really the last silence ?
            elif isclose(
                min(silence[1], duration),  # Clamp infinity value
                duration,
                abs_tol=0.1,
            ):
                metadata["cueout"] = min(silence[0], duration)

        metadata["cuein"] = format(metadata["cuein"], "f")
        metadata["cueout"] = format(metadata["cueout"], "f")

    except (CalledProcessError, OSError):
        pass

    return metadata


def apply_level_cues(
    filepath: str, metadata: dict[str, Any], gain_db: Optional[float]
) -> dict[str, Any]:
    """
    RASTATIME 2026-11-28 - the on-air level rule (rastatime_shared.cue_levels,
    BACKLOG dead air 2026-11-27 option C-a) on top of analyze_cuepoint's cue
    points: a long fade-out / fade-in under -50 dB on air is trimmed.
    ``gain_db`` is the gain the playout will apply to the file.  Without
    levels, gain or cue points nothing changes; the levels are always taken
    out of the metadata.
    """
    measured = metadata.pop(LEVELS_KEY, None)
    if not measured or gain_db is None:
        return metadata
    try:
        base_in = float(metadata["cuein"])
        base_out = float(metadata["cueout"])
    except (KeyError, TypeError, ValueError):
        return metadata
    result = level_cues(measured, gain_db, base_in, base_out)
    if "over-cap" in result.note:
        logger.warning(
            "%s: quiet %s longer than the level rule trims (%s, gain %.2f dB) - cue points left at %.3f-%.3f s",
            filepath,
            "tail" if "tail-over-cap" in result.note else "head",
            result.note,
            gain_db,
            base_in,
            base_out,
        )
    if result.cue_in != base_in or result.cue_out != base_out:
        logger.info(
            "%s: cue points at the on-air level %.3f-%.3f s (silence detection %.3f-%.3f s, %s, gain %.2f dB)",
            filepath,
            result.cue_in,
            result.cue_out,
            base_in,
            base_out,
            result.note,
            gain_db,
        )
        metadata["cuein"] = format(result.cue_in, "f")
        metadata["cueout"] = format(result.cue_out, "f")
    return metadata
