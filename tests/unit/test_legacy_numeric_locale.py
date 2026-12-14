"""
Legacy PHP: numbers stay locale-free under a German interface (2026-12-14).

PHP's sprintf("%f") follows the numeric locale.  Application_Model_Locale
set LC_ALL to the interface language, so under German (French, Spanish) the
cue points went to PostgreSQL as "00:00:00,000000"; the interval was refused
and every save of the track editor failed with 500.  Two guards:

  1. Application_Model_CuePoints::formatSeconds() writes a decimal point
     under a comma locale ("%F").
  2. Application_Model_Locale::configureLocalization('de_DE') leaves
     LC_NUMERIC at "C" while the interface language is applied.

Both run the real PHP files with the PHP CLI and skip where no PHP binary or
no German locale is installed (the check needs a locale that writes a comma).
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_MODELS = _REPO / "frontend" / "legacy" / "application" / "models"

# the German locale under the names Windows (UCRT) and Linux (glibc) accept
_GERMAN = "['de-DE', 'de_DE.UTF-8', 'de_DE.utf8', 'de_DE']"

_PREAMBLE = f"""
foreach ({_GERMAN} as $name) {{
    if (setlocale(LC_ALL, $name) !== false && sprintf('%.1f', 1.5) === '1,5') {{
        $german = $name;
        break;
    }}
}}
if (!isset($german)) {{
    echo "SKIP no German locale with a decimal comma";
    exit(0);
}}
"""


def _php() -> str | None:
    found = shutil.which("php")
    if found:
        return found
    for candidate in ("C:/Tools/PHP/php.exe",):
        if Path(candidate).is_file():
            return candidate
    return None


def _run(code: str) -> str:
    php = _php()
    if php is None:
        pytest.skip("no PHP binary")
    proc = subprocess.run(
        [php, "-r", code],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    out = proc.stdout.strip()
    if out.startswith("SKIP"):
        pytest.skip(out[5:])
    return out


def _path(name: str) -> str:
    return (_MODELS / name).as_posix()


def test_cue_points_format_with_a_decimal_point_under_a_german_locale():
    out = _run(
        _PREAMBLE
        + f"require '{_path('CuePoints.php')}';\n"
        + "echo Application_Model_CuePoints::formatSeconds(3723.25), '|',"
        + " Application_Model_CuePoints::formatSeconds(0), '|',"
        + " Application_Model_CuePoints::formatSeconds(303.066667);"
    )
    assert out == "01:02:03.250000|00:00:00.000000|00:05:03.066667"


def test_configure_localization_keeps_lc_numeric_at_c():
    if "gettext" not in _run("echo implode(',', get_loaded_extensions());").split(","):
        pytest.skip("PHP without gettext")
    out = _run(
        _PREAMBLE
        # stand-in for the legacy logger (only used when no variant is accepted)
        + "class Logging { public static function warn($m) { echo 'WARN ', $m, PHP_EOL; } }\n"
        + "setlocale(LC_ALL, 'C');\n"
        + f"require '{_path('Locale.php')}';\n"
        + "Application_Model_Locale::configureLocalization('de_DE');\n"
        + "echo setlocale(LC_TIME, 0) !== 'C' ? 'german' : 'c', '|',"
        + " setlocale(LC_NUMERIC, 0), '|', sprintf('%.1f', 1.5);"
    )
    # the interface language still applies (LC_TIME), the numbers do not
    assert out == "german|C|1.5"
