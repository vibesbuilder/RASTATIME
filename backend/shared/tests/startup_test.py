import io
import re
from datetime import datetime, timedelta, timezone

from rastatime_shared.startup import start_mark_line, write_start_mark

LINE = re.compile(
    r"^=== RASTATIME-API started \d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} [+-]\d{4} "
    r"\(pid \d+, version \d+\.\d+\.\d+\) ===$"
)


def test_the_line_names_service_date_time_pid_and_version() -> None:
    assert LINE.match(start_mark_line("RASTATIME-API"))


def test_the_time_is_local_time_with_its_offset() -> None:
    moment = datetime(2026, 12, 29, 19, 11, 12, tzinfo=timezone(timedelta(hours=1)))
    line = start_mark_line("RASTATIME-API", now=moment)
    local = moment.astimezone()
    assert local.strftime("%Y-%m-%d %H:%M:%S %z") in line


def test_the_line_is_plain_ascii() -> None:
    start_mark_line("RASTATIME-PLAYOUT").encode("ascii")


def test_one_flushed_line_goes_to_the_stream() -> None:
    stream = io.StringIO()
    write_start_mark("RASTATIME-API", stream=stream)
    text = stream.getvalue()
    assert text.endswith("\n")
    assert text.count("\n") == 1
    assert LINE.match(text.strip())


def test_stderr_is_the_default(capsys) -> None:
    write_start_mark("RASTATIME-API")
    captured = capsys.readouterr()
    assert captured.out == ""
    assert LINE.match(captured.err.strip())


def test_a_stream_that_cannot_be_written_does_not_stop_the_start() -> None:
    class Broken:
        def write(self, text):
            raise OSError("disk full")

        def flush(self):
            raise OSError("disk full")

    write_start_mark("RASTATIME-API", stream=Broken())


def test_no_stderr_at_all_does_not_stop_the_start(monkeypatch) -> None:
    monkeypatch.setattr("sys.stderr", None)
    write_start_mark("RASTATIME-API")
