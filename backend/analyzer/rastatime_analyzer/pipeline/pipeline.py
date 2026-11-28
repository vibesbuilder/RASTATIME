import logging
import os
from enum import Enum
from queue import Queue
from typing import Any, Optional, Protocol

from pydantic import BaseModel
from rastatime_shared.cue_levels import on_air_gain_db
from rastatime_shared.track_types import match_track_type

from .analyze_cuepoint import (
    LEVELS_KEY,
    UnreadableFileError,
    analyze_cuepoint,
    analyze_duration,
    apply_level_cues,
)
from .analyze_loudness import analyze_loudness
from .analyze_metadata import analyze_metadata
from .analyze_playability import UnplayableFileError, analyze_playability
from .analyze_replaygain import analyze_replaygain
from .check_liquidsoap import check_liquidsoap_decode
from .convert_format import convert_format, discard_converted, remove_original
from .organise_file import organise_file
from .repair_container import repair_container

logger = logging.getLogger(__name__)


class Step(Protocol):
    @staticmethod
    def __call__(filename: str, metadata: dict[str, Any]): ...


class PipelineStatus(int, Enum):
    SUCCEED = 0
    PENDING = 1
    FAILED = 2


class TrackTypeOption(BaseModel):
    """One visible track type as the legacy app sends it (2026-11-09)."""

    id: int
    code: str
    name: Optional[str] = None
    analyze_cue_points: bool = False
    # RASTATIME 2026-11-13 - False: the type plays with a fixed gain, the
    # import measures neither ReplayGain nor EBU R128 (legacy migration 0083)
    analyze_loudness: bool = True
    # RASTATIME 2026-11-28 - that fixed gain (dB), for the on-air level cue rule
    fixed_gain_db: Optional[float] = None


class LevelCueSettings(BaseModel):
    """
    RASTATIME 2026-11-28 - Settings -> Streams -> Loudness Normalization as
    the legacy app sends it with every import message: the on-air level cue
    rule needs the gain the playout will apply to the new file.
    """

    mode: str = "r128"
    target_lufs: float = -23.0
    true_peak_dbtp: float = -1.0
    replay_gain_offset: float = 0.0


#: The playout clamps a track type's fixed gain to this (track_type_gain.py).
FIXED_GAIN_LIMIT_DB = 30.0


class PipelineOptions(BaseModel):
    analyze_cue_points: bool = False
    # RASTATIME 2026-11-13 - loudness analysis per track type: False when the
    # type chosen on upload has it switched off (it plays with a fixed gain
    # instead).  True when the message does not carry it, so an old message
    # measures as before.
    analyze_loudness: bool = True
    # RASTATIME 2026-10-14 - Settings -> Local Machine "convert_lossless_to_mp3"
    # (the legacy app sends it with every import message).  False when the
    # message does not carry it, so an old message behaves as before.
    convert_lossless: bool = False
    # RASTATIME 2026-11-09 - the visible track types: a "Media Type" tag
    # (ID3 TMED) that names one of them makes it the track's type, and that
    # type decides the cue point analysis instead of analyze_cue_points
    # (which belongs to the type chosen on upload).  Empty when the message
    # does not carry them: the tag is then ignored, as before.
    track_types: list[TrackTypeOption] = []
    # RASTATIME 2026-11-28 - the fixed gain of the type chosen on upload (when
    # its loudness analysis is off) and the loudness settings: with them the
    # cue points move onto the on-air level (rastatime_shared.cue_levels).
    # None when the message does not carry them: the cue points come from the
    # silence detection alone, as before.
    fixed_gain_db: Optional[float] = None
    level_cues: Optional[LevelCueSettings] = None


def import_gain_db(
    options: PipelineOptions,
    tagged_type: Optional[TrackTypeOption],
    measure_loudness: bool,
    metadata: dict[str, Any],
) -> Optional[float]:
    """
    RASTATIME 2026-11-28 - the gain the playout will apply to the new file
    (its ``file_gain_db``): the fixed gain of the file's track type when that
    type's loudness analysis is off, else from the measurements just made.
    None without loudness settings in the message.
    """
    settings = options.level_cues
    if settings is None:
        return None
    fixed = None
    if not measure_loudness:
        raw = tagged_type.fixed_gain_db if tagged_type is not None else options.fixed_gain_db
        fixed = max(-FIXED_GAIN_LIMIT_DB, min(FIXED_GAIN_LIMIT_DB, float(raw or 0.0)))
    return on_air_gain_db(
        settings.mode,
        target_lufs=settings.target_lufs,
        true_peak_ceiling_dbtp=settings.true_peak_dbtp,
        replay_gain_offset=settings.replay_gain_offset,
        loudness_lufs=metadata.get("loudness_lufs"),
        true_peak_dbtp=metadata.get("true_peak_dbtp"),
        replay_gain=metadata.get("replay_gain"),
        fixed_gain_db=fixed,
    )


def tagged_track_type(
    metadata: dict[str, Any], options: PipelineOptions, filepath: str
) -> Optional[TrackTypeOption]:
    """
    The track type the Media Type tag names, or None; logs what it decided.
    Takes the raw tag text out of the metadata (it is no cc_files column);
    convert_format has written it into a converted file before.
    """
    raw = metadata.pop("media_type", None)
    if not raw or not options.track_types:
        return None
    found = match_track_type(raw, options.track_types)
    if found is None:
        logger.info("Media Type tag %r in %s names no track type; ignored", raw, filepath)
        return None
    logger.info(
        "Media Type tag %r in %s: track type %s (cue points %s, loudness %s)",
        raw,
        filepath,
        found.code,
        "analyzed" if found.analyze_cue_points else "not analyzed",
        "measured" if found.analyze_loudness else "not measured",
    )
    return found


class Pipeline:
    """Analyzes and imports an audio file into the Airtime library.

    This currently performs metadata extraction (eg. gets the ID3 tags from an MP3),
    then moves the file to the Airtime music library (stor/imported), and returns
    the results back to the parent process.
    """

    @staticmethod
    def run_analysis(
        queue: Queue,
        audio_file_path: str,
        import_directory: str,
        original_filename: str,
        options: PipelineOptions,
    ):
        """Analyze and import an audio file, and put all extracted metadata into queue.

        Keyword arguments:
            queue: A multiprocessing.queues.Queue which will be used to pass the
                   extracted metadata back to the parent process.
            audio_file_path: Path on disk to the audio file to analyze.
            import_directory: Path to the final Airtime "import" directory where
                              we will move the file.
            original_filename: The original filename of the file, which we'll try to
                               preserve. The file at audio_file_path typically has a
                               temporary randomly generated name, which is why we want
                               to know what the original name was.
        """
        try:
            if not isinstance(queue, Queue):
                raise TypeError("queue must be a Queue.Queue()")
            if not isinstance(audio_file_path, str):
                raise TypeError(
                    "audio_file_path must be unicode. Was of type "
                    + type(audio_file_path).__name__
                    + " instead."
                )
            if not isinstance(import_directory, str):
                raise TypeError(
                    "import_directory must be unicode. Was of type "
                    + type(import_directory).__name__
                    + " instead."
                )
            if not isinstance(original_filename, str):
                raise TypeError(
                    "original_filename must be unicode. Was of type "
                    + type(original_filename).__name__
                    + " instead."
                )

            # Analyze the audio file we were told to analyze:
            # First, we extract the ID3 tags and other metadata:
            metadata = {}
            # RASTATIME 2026-10-28 - a container ffprobe rejects (ID3 block in
            # front of a RIFF header) is repaired into a sibling copy first;
            # the broken original stays until the copy is filed, like a
            # converted file's source.
            source_path = audio_file_path
            audio_file_path, original_filename, metadata = repair_container(
                audio_file_path,
                original_filename,
                metadata,
            )
            repaired_path = audio_file_path if audio_file_path != source_path else None
            metadata = analyze_metadata(audio_file_path, metadata)
            # RASTATIME 2026-10-14 - format normalization: raw ADTS AAC is
            # repacked to M4A, lossless audio transcoded to MP3 320 kbps (when
            # convert_lossless).  It may hand back a new file and file name;
            # every later step measures the file that is filed in the library.
            audio_file_path, original_filename, metadata = convert_format(
                audio_file_path,
                original_filename,
                metadata,
                convert_lossless=options.convert_lossless,
            )
            converted = audio_file_path != source_path
            converted_path = audio_file_path
            remuxed_path: Optional[str] = None
            # RASTATIME 2026-11-09 - a Media Type tag naming a visible track
            # type sets the type (the legacy callback checks the code again)
            # and decides the cue point analysis.
            tagged_type = tagged_track_type(metadata, options, audio_file_path)
            analyze_cues = options.analyze_cue_points
            measure_loudness = options.analyze_loudness
            if tagged_type is not None:
                metadata["track_type_code"] = tagged_type.code
                analyze_cues = tagged_type.analyze_cue_points
                measure_loudness = tagged_type.analyze_loudness
            # RASTATIME 2026-11-28 - the on-air level cue rule needs the
            # loudness settings from the message (see PipelineOptions)
            measure_levels = analyze_cues and options.level_cues is not None
            try:
                metadata = analyze_duration(audio_file_path, metadata)
                if measure_levels:
                    metadata = analyze_cuepoint(audio_file_path, metadata, levels=True)
                elif analyze_cues:
                    metadata = analyze_cuepoint(audio_file_path, metadata)
                # RASTATIME 2026-11-13 - a track type with the loudness
                # analysis off plays with its fixed gain: neither ReplayGain
                # nor EBU R128 is measured, the columns stay empty.
                if measure_loudness:
                    metadata = analyze_replaygain(audio_file_path, metadata)
                    metadata = analyze_loudness(audio_file_path, metadata)
                else:
                    logger.info(
                        "loudness not measured for %s: the track type has the analysis off",
                        audio_file_path,
                    )
                if measure_levels:
                    metadata = apply_level_cues(
                        audio_file_path,
                        metadata,
                        import_gain_db(options, tagged_type, measure_loudness, metadata),
                    )
                metadata = analyze_playability(audio_file_path, metadata)
                # RASTATIME 2026-11-24 - the playout engine must decode it too
                # (its own FFmpeg refused a file the check above passed: dead
                # air 2026-11-23); a remux that helps replaces the file.
                audio_file_path, metadata = check_liquidsoap_decode(audio_file_path, metadata)
                if audio_file_path != converted_path:
                    remuxed_path = audio_file_path

                metadata = organise_file(
                    audio_file_path,
                    import_directory,
                    original_filename,
                    metadata,
                )
            except BaseException:
                # RASTATIME 2026-10-14 - the import failed (or the analyzer
                # is stopping): drop the conversion, keep the original in
                # organize/ exactly as without it.
                if remuxed_path:
                    discard_converted(remuxed_path)
                if converted:
                    discard_converted(converted_path)
                if repaired_path and repaired_path != converted_path:
                    discard_converted(repaired_path)
                raise
            if converted:
                # Operator decision 2026-10-14: the lossless original is not
                # kept - deleted only now that its conversion is filed.
                remove_original(source_path)
                if repaired_path and repaired_path != converted_path:
                    discard_converted(
                        repaired_path
                    )  # the intermediate of a repaired + converted file
            if remuxed_path:
                # RASTATIME 2026-11-24 - the remux is filed: drop what it was
                # made from (a conversion, or the upload itself)
                if converted:
                    discard_converted(converted_path)
                else:
                    remove_original(source_path)

            metadata["import_status"] = PipelineStatus.SUCCEED
            metadata.pop(LEVELS_KEY, None)  # never part of the callback

            # Pass all the file metadata back to the main analyzer process
            queue.put(metadata)
        except UnplayableFileError as exception:
            logger.exception(exception)
            queue.put(Pipeline.failure("The file could not be played: " + str(exception)))
            raise exception
        except Exception as exception:
            logger.exception(exception)
            queue.put(Pipeline.failure(Pipeline.describe(exception)))
            raise exception

    # RASTATIME 2026-10-28 - the reason of a failed import travels to the
    # library row (cc_files.comment) and from there to the Upload page's
    # "Failed" rows; before, every failure read "An error occurred while
    # importing this file" and the real cause was in the analyzer log only.
    REASON_MAX = 300

    @staticmethod
    def describe(exception: BaseException) -> str:
        import subprocess  # noqa: PLC0415

        if isinstance(exception, UnreadableFileError):
            return str(exception)
        if isinstance(exception, subprocess.CalledProcessError):
            tool = os.path.basename(str(exception.cmd[0])) if exception.cmd else "tool"
            err = exception.stderr
            if isinstance(err, bytes):
                err = err.decode("utf-8", "replace")
            tail = " ".join(str(err or "").strip().splitlines()[-2:])
            return f"{tool} could not read the file: {tail}".strip()
        text = str(exception).strip() or exception.__class__.__name__
        return (
            f"{exception.__class__.__name__}: {text}"
            if not text.startswith(exception.__class__.__name__)
            else text
        )

    @staticmethod
    def failure(reason: str) -> dict[str, Any]:
        reason = " ".join(str(reason).split())[: Pipeline.REASON_MAX]
        return {"import_status": PipelineStatus.FAILED, "comments": reason}

    @staticmethod
    def run_loudness(queue: Queue, audio_file_path: str):
        """
        RASTATIME 2026-09-28 - re-measure an ALREADY IMPORTED file (EBU
        R128 only): no metadata extraction, no move, no import status.
        The result carries just the three loudness keys, so the callback
        PUT touches nothing else in cc_files.
        """
        metadata: dict[str, Any] = {}
        try:
            metadata = analyze_loudness(audio_file_path, metadata)
            queue.put(metadata)
        except Exception as exception:
            logger.exception(exception)
            raise exception
