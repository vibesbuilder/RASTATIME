"""
Legacy frontend: German, French and Spanish interfaces are complete
(German 2026-12-15, French and Spanish the same day).

Upstream's extraction never collected the texts of the .phtml templates, so
about 640 texts showed in English under a German, French or Spanish
interface (smart block options, widgets pages, Auto DJ, Backup, playout
history, ...), and the JS dictionary of LocaleController lacked about 100
texts the JS asks for.  frontend/legacy/scripts/i18n_check.py reads the code
itself; these tests keep the three languages complete:

  1. every gettext text of the legacy PHP / templates / menu has an active
     translation;
  2. every $.i18n._() text of the legacy JS is in the JS dictionary;
  3. translations keep the placeholders of their source text
     (%s / %1$s / %d, DataTables _TOTAL_ ..., {shown} / {total}) - a lost
     %s makes sprintf() throw under PHP 8;
  4. the tracked .mo is the compiled .po (po2mo is deterministic).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
_SCRIPTS = _REPO / "frontend" / "legacy" / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import i18n_check  # noqa: E402
import po2mo  # noqa: E402

LANGS = ("de_DE", "fr_FR", "es_ES")
_PRINTF = re.compile(r"%(?:\d+\$)?[-0-9.]*[sdfF]")
_TOKENS = ("_START_", "_END_", "_TOTAL_", "_MAX_", "_MENU_", "{shown}", "{total}")


@pytest.mark.parametrize("lang", LANGS)
def test_every_legacy_text_has_a_translation(lang):
    missing = i18n_check.missing(lang)
    assert missing == {}, f"{len(missing)} text(s) without {lang}: " + ", ".join(
        f"{v[0]}: {k!r}" for k, v in list(missing.items())[:10]
    )


def test_every_js_text_is_in_the_dictionary():
    missing = i18n_check.js_missing()
    assert missing == {}, f"{len(missing)} JS text(s) not in LocaleController: " + ", ".join(
        f"{v[0]}: {k!r}" for k, v in list(missing.items())[:10]
    )


@pytest.mark.parametrize("lang", LANGS)
def test_translations_keep_their_placeholders(lang):
    active, _ = i18n_check.load_catalog(lang)
    bad = []
    for msgid, msgstr in active.items():
        if not msgstr:
            continue
        if sorted(_PRINTF.findall(msgid)) != sorted(_PRINTF.findall(msgstr)):
            bad.append(msgid)
        elif any(msgid.count(t) != msgstr.count(t) for t in _TOKENS):
            bad.append(msgid)
    assert bad == [], bad[:10]


@pytest.mark.parametrize("lang", LANGS)
def test_mo_is_the_compiled_po(lang, tmp_path):
    lc = _REPO / "frontend" / "legacy" / "locale" / lang / "LC_MESSAGES"
    out = tmp_path / "rastatime.mo"
    po2mo.write_mo(po2mo.parse_po(lc / "rastatime.po"), out)
    assert out.read_bytes() == (lc / "rastatime.mo").read_bytes(), (
        "run frontend/legacy/scripts/po2mo.py --all"
    )
