"""
RASTATIME 2026-12-29 - every Python service marks its start in its error
log (rastatime_shared.startup).  The error logs carry no dates otherwise;
a service that forgets the mark shows old errors as if they were new.
"""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

ENTRY_POINTS = {
    "RASTATIME-API": "backend/api/rastatime_api/waitress_serve.py",
    "RASTATIME-PLAYOUT": "backend/playout/rastatime_playout/__main__.py",
    "RASTATIME-WORKER": "backend/rastatime_worker/__main__.py",
    "RASTATIME-ANALYZER": "backend/analyzer/rastatime_analyzer/main.py",
}


@pytest.mark.parametrize("service", sorted(ENTRY_POINTS))
def test_the_entry_point_writes_the_start_mark(service: str) -> None:
    source = (ROOT / ENTRY_POINTS[service]).read_text(encoding="utf-8")
    assert f'write_start_mark("{service}")' in source


@pytest.mark.parametrize("service", sorted(ENTRY_POINTS))
def test_the_mark_comes_before_the_first_log_line(service: str) -> None:
    source = (ROOT / ENTRY_POINTS[service]).read_text(encoding="utf-8")
    body = source[source.index(f'write_start_mark("{service}")') :]
    before = source[: source.index(f'write_start_mark("{service}")')]
    # the start of the function that holds the call
    function = before[before.rindex("\ndef ") :]
    assert "logger.info(" not in function
    assert "logger.info(" in body or "setup_logger(" in body


def test_the_operator_guide_explains_the_mark() -> None:
    guide = (ROOT / "docs/operator/RESTART_ORDER.md").read_text(encoding="utf-8")
    assert "=== RASTATIME-API started" in guide
