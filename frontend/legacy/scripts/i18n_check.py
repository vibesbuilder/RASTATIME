"""Which gettext texts the legacy frontend asks for that a catalog lacks.

RASTATIME 2026-12-15.  The upstream extraction (locale/Makefile) ran
``find ... -name "*.phtml" -o -name "*.php" -type f -print0``: without
parentheses ``find`` printed only the .php files, so every text that lives
only in a template never reached the catalogs - the merge marked such
entries obsolete ("#~") and the interface showed them in English.  There is
no xgettext on the studio machine, so this check reads the code itself:

- ``_('...')``, ``_("...")`` and ``gettext(...)`` with a literal in
  ``application/**/*.php`` and ``*.phtml`` (comment lines skipped);
- the menu labels of ``configs/navigation.php`` (translated when the menu
  is drawn, see the note there);

and compares them with the active, non-fuzzy entries of
``locale/<lang>/LC_MESSAGES/rastatime.po`` that have a translation.  The
JavaScript texts come through ``LocaleController`` (``'x' => _('x')``), so
they are part of the PHP side; a second check lists the ``$.i18n._('...')``
texts of the JS (and of inline template scripts) that the dictionary lacks.

    python frontend/legacy/scripts/i18n_check.py de_DE          # summary; exit 1 if texts are missing
    python frontend/legacy/scripts/i18n_check.py de_DE --list   # each missing text with its file
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LEGACY = Path(__file__).resolve().parent.parent
APP = LEGACY / "application"

_ESCAPES = {"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}
_CALL = re.compile(
    r"""(?<![\w>$:])(?:_|gettext)\(\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")\s*[,)]""",
    re.S,
)
_LABEL = re.compile(r"""'label'\s*=>\s*'((?:[^'\\]|\\.)*)'""")
_COMMENT = re.compile(r"^\s*(//|#|\*|/\*)")


def _po_unquote(s: str) -> str:
    out, i = [], 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            out.append(_ESCAPES.get(s[i + 1], "\\" + s[i + 1]))
            i += 2
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def _php_single(s: str) -> str:
    return s.replace("\\'", "'").replace("\\\\", "\\")


def _php_double(s: str) -> str:
    return _po_unquote(s.replace("\\$", "$"))


def _entries(text: str):
    """The .po split into entries (lists of lines).  A blank line ends an
    entry, and so does a comment or msgid line after a msgstr - an entry
    whose blank line is missing must not swallow the next one (msgfmt reads
    both; a missing blank line in es_ES once hid two entries)."""
    cur: list[str] = []
    seen_msgstr = False
    for ln in text.splitlines():
        if not ln.strip():
            if cur:
                yield cur
            cur, seen_msgstr = [], False
            continue
        s = ln[2:].strip() if ln.startswith("#~") else ln.strip()
        starts_entry = ln.startswith("#") and not ln.startswith("#~ ") and not ln.startswith('#~"')
        if seen_msgstr and (starts_entry or s.startswith("msgid ")):
            yield cur
            cur, seen_msgstr = [], False
        if s.startswith("msgstr"):
            seen_msgstr = True
        cur.append(ln)
    if cur:
        yield cur


def load_catalog(lang: str) -> tuple[dict[str, str], dict[str, str]]:
    """(active, obsolete): msgid -> msgstr; fuzzy entries are left out."""
    path = LEGACY / "locale" / lang / "LC_MESSAGES" / "rastatime.po"
    active: dict[str, str] = {}
    obsolete: dict[str, str] = {}
    for lines in _entries(path.read_text(encoding="utf-8")):
        is_obsolete = any(ln.startswith("#~") for ln in lines)
        fuzzy = any(ln.startswith("#,") and "fuzzy" in ln for ln in lines)
        msgid: list[str] = []
        msgstr: list[str] = []
        cur = None
        for ln in lines:
            s = ln[2:].strip() if ln.startswith("#~") else ln.strip()
            if s.startswith("msgid "):
                cur, s = msgid, s[6:].strip()
            elif s.startswith("msgstr "):
                cur, s = msgstr, s[7:].strip()
            elif not s.startswith('"'):
                continue
            if cur is not None:
                cur.append(_po_unquote(s[1:-1]))
        key = "".join(msgid)
        if not key:
            continue
        if is_obsolete:
            obsolete[key] = "".join(msgstr)
        elif not fuzzy:
            active[key] = "".join(msgstr)
    return active, obsolete


def used_msgids() -> dict[str, list[str]]:
    """msgid -> files (relative to frontend/legacy) that ask for it."""
    used: dict[str, list[str]] = {}
    files = sorted(APP.rglob("*.php")) + sorted(APP.rglob("*.phtml"))
    for path in files:
        rel = path.relative_to(LEGACY).as_posix()
        if "/models/airtime/om/" in rel or "/models/airtime/map/" in rel:
            continue
        text = "\n".join(
            "" if _COMMENT.match(line) else line
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines()
        )
        for m in _CALL.finditer(text):
            msgid = _php_single(m.group(1)) if m.group(1) is not None else _php_double(m.group(2))
            if msgid:
                used.setdefault(msgid, [])
                if rel not in used[msgid]:
                    used[msgid].append(rel)
    nav = APP / "configs" / "navigation.php"
    for m in _LABEL.finditer(nav.read_text(encoding="utf-8")):
        used.setdefault(_php_single(m.group(1)), []).append("application/configs/navigation.php")
    return used


def missing(lang: str) -> dict[str, list[str]]:
    active, _ = load_catalog(lang)
    return {k: v for k, v in used_msgids().items() if not active.get(k)}


_JS_CALL = re.compile(
    r"""\$\.i18n\._\(\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")\s*[,)]""", re.S
)
_DICT_KEY = re.compile(r"""^\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")\s*=>\s*_\(""", re.M)
#: JS texts that need no dictionary entry: empty / separator values, the
#: placeholder title of the table base class, the dashboard table demo
JS_ALLOWED = {"", ",", "Make sure to override me", "Artwork"}


def _js_unescape(s: str) -> str:
    return s.replace("\\'", "'").replace('\\"', '"').replace("\\n", "\n").replace("\\\\", "\\")


def js_missing() -> dict[str, list[str]]:
    """$.i18n._('...') texts (legacy JS and inline template scripts) that the
    JS dictionary of LocaleController lacks - they stay English in every
    language."""
    lc = (APP / "controllers" / "LocaleController.php").read_text(encoding="utf-8")
    keys = {
        _php_single(m.group(1)) if m.group(1) is not None else _php_double(m.group(2))
        for m in _DICT_KEY.finditer(lc)
    }
    out: dict[str, list[str]] = {}
    files = sorted((LEGACY / "public" / "js" / "airtime").rglob("*.js")) + sorted(
        APP.rglob("*.phtml")
    )
    for path in files:
        rel = path.relative_to(LEGACY).as_posix()
        for m in _JS_CALL.finditer(path.read_text(encoding="utf-8", errors="replace")):
            text = _js_unescape(m.group(1) if m.group(1) is not None else m.group(2))
            if text not in keys and text not in JS_ALLOWED:
                out.setdefault(text, [])
                if rel not in out[text]:
                    out[text].append(rel)
    return out


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in argv if not a.startswith("--")]
    lang = args[0] if args else "de_DE"
    used = used_msgids()
    gap = missing(lang)
    js_gap = js_missing()
    print(f"{lang}: {len(used)} texts in the code, {len(gap)} without a translation")
    print(f"JS: {len(js_gap)} texts missing from the LocaleController dictionary")
    if "--list" in argv:
        for msgid in sorted(gap, key=lambda k: (gap[k][0], k)):
            print(f"{gap[msgid][0]}: {msgid!r}")
        for text in sorted(js_gap, key=lambda k: (js_gap[k][0], k)):
            print(f"{js_gap[text][0]} (JS): {text!r}")
    return 1 if gap or js_gap else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
