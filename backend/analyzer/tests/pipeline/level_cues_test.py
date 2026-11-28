"""
RASTATIME 2026-11-28 - cue points at the on-air level in the import
(rastatime_shared.cue_levels, BACKLOG dead air 2026-11-27 option C-a).
"""

from pathlib import Path
from queue import Queue

import pytest
from rastatime_analyzer.pipeline import Pipeline, PipelineOptions
from rastatime_analyzer.pipeline._ffmpeg import compute_silences, compute_silences_and_levels
from rastatime_analyzer.pipeline.analyze_cuepoint import (
    LEVELS_KEY,
    analyze_cuepoint,
    analyze_duration,
    apply_level_cues,
)
from rastatime_analyzer.pipeline.pipeline import (
    LevelCueSettings,
    TrackTypeOption,
    import_gain_db,
)

from ._synth import ffmpeg, requires_ffmpeg


def fade_file(
    path: Path, loud_s: float = 10.0, quiet_s: float = 8.0, quiet_amp: float = 0.0012
) -> Path:
    """
    A 440 Hz tone: ``loud_s`` at amplitude 0.1 (RMS about -23 dBFS), then
    ``quiet_s`` at ``quiet_amp`` (0.0012: RMS about -61 dBFS, peak about
    -58 dBFS - above the silence detection's -60 dB, under the -50 dB on air).
    """
    total = loud_s + quiet_s
    tone = f"if(lt(t,{loud_s}),0.1,{quiet_amp})*sin(2*PI*440*t)"
    ffmpeg(
        *("-f", "lavfi"),
        # one expression per channel: a mono source upmixed to stereo would be 3 dB quieter
        *("-i", f"aevalsrc=exprs='{tone}|{tone}':channel_layout=stereo:s=44100:d={total}"),
        *("-c:a", "pcm_s16le"),
        path,
    )
    return path


@requires_ffmpeg
def test_one_decode_gives_silences_and_levels(tmp_path: Path):
    src = fade_file(tmp_path / "fade.wav")
    silences, levels = compute_silences_and_levels(src)
    assert silences == compute_silences(src)
    assert len(levels) == pytest.approx(180, abs=1)
    assert levels[50] == pytest.approx(-23.0, abs=0.5)
    assert levels[150] == pytest.approx(-61.4, abs=0.8)


@requires_ffmpeg
def test_failed_level_run_falls_back_to_the_silences(tmp_path: Path, monkeypatch):
    from rastatime_analyzer.pipeline import _ffmpeg

    src = fade_file(tmp_path / "fade.wav")
    monkeypatch.setattr(_ffmpeg, "measure_filter_graph", lambda: "[0:a]nosuchfilter[out]")
    silences, levels = compute_silences_and_levels(src)
    assert levels == []
    assert silences == compute_silences(src)


@requires_ffmpeg
@pytest.mark.parametrize(
    "gain,cueout",
    [
        (0.0, 11.0),  # the quiet 8 s go: last loud window ends at 10.0 s, + 1 s
        (10.0, 11.0),  # -51 dB on air: still under -50
        (12.0, 18.0),  # -49 dB on air: loud enough, nothing moves
    ],
)
def test_apply_level_cues(tmp_path: Path, gain, cueout):
    src = str(fade_file(tmp_path / "fade.wav"))
    metadata = analyze_duration(src, {})
    metadata = analyze_cuepoint(src, metadata, levels=True)
    assert float(metadata["cueout"]) == pytest.approx(18.0, abs=0.05)  # the silence detection
    metadata = apply_level_cues(src, metadata, gain)
    assert float(metadata["cueout"]) == pytest.approx(cueout, abs=0.05)
    assert float(metadata["cuein"]) == pytest.approx(0.0, abs=0.05)
    assert LEVELS_KEY not in metadata


def test_apply_level_cues_without_gain_or_levels():
    metadata = {
        "cuein": "0.000000",
        "cueout": "18.000000",
        LEVELS_KEY: [-20.0] * 100 + [-70.0] * 80,
    }
    assert apply_level_cues("x", dict(metadata), None)["cueout"] == "18.000000"
    out = apply_level_cues("x", {"cuein": "0.000000", "cueout": "18.000000"}, 0.0)
    assert out == {"cuein": "0.000000", "cueout": "18.000000"}
    trimmed = apply_level_cues("x", dict(metadata), 0.0)
    assert trimmed["cueout"] == "11.000000"
    assert LEVELS_KEY not in trimmed


def test_import_gain():
    settings = LevelCueSettings()
    measured = {"loudness_lufs": -11.8, "true_peak_dbtp": 0.4}
    assert import_gain_db(PipelineOptions(), None, True, measured) is None  # old message
    opts = PipelineOptions(level_cues=settings)
    assert import_gain_db(opts, None, True, measured) == pytest.approx(-11.2)
    # the chosen type plays with a fixed gain
    fixed = PipelineOptions(level_cues=settings, analyze_loudness=False, fixed_gain_db=-4.0)
    assert import_gain_db(fixed, None, False, {}) == pytest.approx(-4.0)
    # a Media Type tag's type decides, and its gain is clamped like the playout's
    spot = TrackTypeOption(id=9, code="spot", analyze_loudness=False, fixed_gain_db=45.0)
    assert import_gain_db(fixed, spot, False, {}) == pytest.approx(30.0)
    # no fixed gain sent: 0 dB, as the API reads a missing value
    assert import_gain_db(PipelineOptions(level_cues=settings), None, False, {}) == pytest.approx(
        0.0
    )
    # off: unity gain
    off = PipelineOptions(level_cues=LevelCueSettings(mode="off"))
    assert import_gain_db(off, None, True, measured) == pytest.approx(0.0)


def test_message_fields():
    opts = PipelineOptions(
        **{
            "analyze_cue_points": True,
            "level_cues": {
                "mode": "r128",
                "target_lufs": -23,
                "true_peak_dbtp": -1,
                "replay_gain_offset": 0,
            },
            "track_types": [
                {"id": 4, "code": "news", "analyze_loudness": False, "fixed_gain_db": -2.5}
            ],
        }
    )
    assert opts.level_cues.target_lufs == -23.0
    assert opts.track_types[0].fixed_gain_db == -2.5
    assert PipelineOptions().level_cues is None


def _import(tmp_path: Path, dest_dir: Path, options: PipelineOptions) -> dict:
    src_dir = tmp_path / "organize"
    src_dir.mkdir()
    src = fade_file(src_dir / "Fade.wav")
    queue = Queue()
    Pipeline.run_analysis(queue, str(src), str(dest_dir), "Fade.wav", options)
    return queue.get()


@requires_ffmpeg
def test_import_moves_the_cue_out(tmp_path: Path, dest_dir: Path):
    metadata = _import(
        tmp_path,
        dest_dir,
        PipelineOptions(analyze_cue_points=True, level_cues=LevelCueSettings()),
    )
    # the tone measures about -23 LUFS: gain about 0 dB, the quiet part stays under -50 dB
    assert float(metadata["cueout"]) == pytest.approx(11.0, abs=0.05)
    assert LEVELS_KEY not in metadata


@requires_ffmpeg
def test_import_without_settings_keeps_the_silence_detection(tmp_path: Path, dest_dir: Path):
    metadata = _import(tmp_path, dest_dir, PipelineOptions(analyze_cue_points=True))
    assert float(metadata["cueout"]) == pytest.approx(18.0, abs=0.05)
    assert LEVELS_KEY not in metadata


@requires_ffmpeg
def test_import_with_a_loud_fixed_gain_keeps_the_tail(tmp_path: Path, dest_dir: Path):
    # a type with the loudness analysis off and +12 dB: the tail is -49 dB on air
    metadata = _import(
        tmp_path,
        dest_dir,
        PipelineOptions(
            analyze_cue_points=True,
            analyze_loudness=False,
            fixed_gain_db=12.0,
            level_cues=LevelCueSettings(),
        ),
    )
    assert float(metadata["cueout"]) == pytest.approx(18.0, abs=0.05)
