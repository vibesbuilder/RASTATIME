"""
Legacy frontend: the German interface is complete (2026-12-15).

Upstream's extraction never collected the texts of the .phtml templates, so
about 640 texts showed in English under a German interface (smart block
options, widgets pages, Auto DJ, Backup, playout history, ...), and the JS
dictionary of LocaleController lacked about 100 texts the JS asks for.
frontend/legacy/scripts/i18n_check.py reads the code itself; these tests
keep German complete:

  1. every gettext text of the legacy PHP / templates / menu has an active
     German translation;
  2. every $.i18n._() text of the legacy JS is in the JS dictionary;
  3. German translations keep the placeholders of their source text
     (%s / %1$s / %d, DataTables _TOTAL_ ..., {shown} / {total});
  4. the tracked German .mo is the compiled .po (po2mo is deterministic).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

_REPO = Path(__file__).resolve().parents[2]
_SCRIPTS = _REPO / "frontend" / "legacy" / "scripts"
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import i18n_check  # noqa: E402
import po2mo  # noqa: E402

_PRINTF = re.compile(r"%(?:\d+\$)?[-0-9.]*[sdfF]")
_TOKENS = ("_START_", "_END_", "_TOTAL_", "_MAX_", "_MENU_", "{shown}", "{total}")


def test_every_legacy_text_has_a_german_translation():
    missing = i18n_check.missing("de_DE")
    assert missing == {}, f"{len(missing)} text(s) without German: " + ", ".join(
        f"{v[0]}: {k!r}" for k, v in list(missing.items())[:10]
    )


def test_every_js_text_is_in_the_dictionary():
    missing = i18n_check.js_missing()
    assert missing == {}, f"{len(missing)} JS text(s) not in LocaleController: " + ", ".join(
        f"{v[0]}: {k!r}" for k, v in list(missing.items())[:10]
    )


def test_german_translations_keep_their_placeholders():
    active, _ = i18n_check.load_catalog("de_DE")
    bad = []
    for msgid, msgstr in active.items():
        if not msgstr:
            continue
        if sorted(_PRINTF.findall(msgid)) != sorted(_PRINTF.findall(msgstr)):
            bad.append(msgid)
        elif any(msgid.count(t) != msgstr.count(t) for t in _TOKENS):
            bad.append(msgid)
    assert bad == [], bad[:10]


def test_german_mo_is_the_compiled_po(tmp_path):
    lc = _REPO / "frontend" / "legacy" / "locale" / "de_DE" / "LC_MESSAGES"
    out = tmp_path / "rastatime.mo"
    po2mo.write_mo(po2mo.parse_po(lc / "rastatime.po"), out)
    assert out.read_bytes() == (lc / "rastatime.mo").read_bytes(), (
        "run frontend/legacy/scripts/po2mo.py --all"
    )
