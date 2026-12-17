"""
RASTATIME 2026-12-17 (operator Go, §23.169) - the file name of a show
recording, put together from blocks.

Settings -> Local Machine -> Show Recording -> "File name" holds a template
(cc_pref ``local_recording_name_template``) such as::

    {YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}

which is also the default and gives the name the recorder always wrote.
Text outside the braces is kept as it is.  The blocks:

    {YYYY} 2027   {YY} 27
    {MM} 03       {M} 3        {MMMM} March   {MMM} Mar
    {DD} 07       {D} 7
    {dddd} Sunday {ddd} Sun
    {hh} 19       {h} 19       (hour 0-23)
    {hh12} 07     {h12} 7      {AM} PM   {am} pm   (12-hour clock)
    {mm} 05       {ss} 00
    {show} {genre} {category} {type}   (the show's values)

Month and weekday names follow cc_pref ``local_recording_name_language``
(en / de / fr / es; the station's default language when unset).  A show
block whose value is empty drops out together with the text before it (the
text after it when no block came before), so ``... - {genre} - {show}``
becomes ``... - <show>`` for a show without a genre.

The PLAYOUT asks ``GET /api/v2/recording-folder?instance_id=..&starts=..``
at the start of a recording and writes ``<folder>/<YYYY-MM-DD>/<name>.<ext>``;
on any error it falls back to the default name (recording_path.py).  The
settings page shows a preview through ``POST /api/v2/recording-name-preview``
(Api-Key; the legacy PHP calls it on 127.0.0.1:8765).

The legacy settings page checks the template with the same block list
(Application_Model_Preference::recordingNameTemplateError); the tests keep
the two lists equal.
"""

from __future__ import annotations

import json
import logging
import re
from datetime import UTC, datetime
from typing import Optional

from django.http import HttpRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from rastatime_api.permissions import check_authorization_header

logger = logging.getLogger(__name__)

TEMPLATE_KEY = "local_recording_name_template"
LANGUAGE_KEY = "local_recording_name_language"
DEFAULT_TEMPLATE = "{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}"
TEMPLATE_MAX = 200
#: the name without extension; the full path must stay well below 260
STEM_MAX = 150

DATE_TOKENS = (
    "YYYY",
    "YY",
    "MM",
    "M",
    "MMMM",
    "MMM",
    "DD",
    "D",
    "dddd",
    "ddd",
    "hh",
    "h",
    "hh12",
    "h12",
    "AM",
    "am",
    "mm",
    "ss",
)
SHOW_TOKENS = ("show", "genre", "category", "type")
TOKENS = frozenset(DATE_TOKENS + SHOW_TOKENS)

LANGUAGES = ("en", "de", "fr", "es")

MONTHS = {
    "en": (
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ),
    "de": (
        "Januar",
        "Februar",
        "März",
        "April",
        "Mai",
        "Juni",
        "Juli",
        "August",
        "September",
        "Oktober",
        "November",
        "Dezember",
    ),
    "fr": (
        "janvier",
        "février",
        "mars",
        "avril",
        "mai",
        "juin",
        "juillet",
        "août",
        "septembre",
        "octobre",
        "novembre",
        "décembre",
    ),
    "es": (
        "enero",
        "febrero",
        "marzo",
        "abril",
        "mayo",
        "junio",
        "julio",
        "agosto",
        "septiembre",
        "octubre",
        "noviembre",
        "diciembre",
    ),
}
# short forms without a dot: a name must not end in one before the extension
MONTHS_SHORT = {
    "en": ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),
    "de": ("Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"),
    "fr": (
        "janv",
        "févr",
        "mars",
        "avr",
        "mai",
        "juin",
        "juil",
        "août",
        "sept",
        "oct",
        "nov",
        "déc",
    ),
    "es": ("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"),
}
# Monday first (datetime.weekday())
WEEKDAYS = {
    "en": ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"),
    "de": ("Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"),
    "fr": ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"),
    "es": ("lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"),
}
WEEKDAYS_SHORT = {
    "en": ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"),
    "de": ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"),
    "fr": ("lun", "mar", "mer", "jeu", "ven", "sam", "dim"),
    "es": ("lun", "mar", "mié", "jue", "vie", "sáb", "dom"),
}

#: the example of the settings page: day and month below ten, an afternoon hour
EXAMPLE_WHEN = datetime(2027, 3, 7, 19, 5, 0)

# NTFS-illegal characters plus the control range (recording_path.py)
_FORBIDDEN = re.compile(r'[<>:"/\\|?*\x00-\x1F]')
_BLOCK = re.compile(r"\{([^{}]*)\}")
_RESERVED = frozenset(
    {"CON", "PRN", "AUX", "NUL"}
    | {f"COM{n}" for n in range(1, 10)}
    | {f"LPT{n}" for n in range(1, 10)}
)


class TemplateError(ValueError):
    """An unusable template; ``code`` names the reason, ``block`` the culprit."""

    def __init__(self, code: str, block: str = ""):
        super().__init__(f"{code}: {block}" if block else code)
        self.code = code
        self.block = block


def parse(template: str) -> tuple[list[str], list[str]]:
    """
    ``(literals, tokens)`` with ``len(literals) == len(tokens) + 1``: the text
    before the first block, between the blocks and after the last one.
    Raises TemplateError: ``too-long``, ``brace`` (a lone ``{`` or ``}``),
    ``unknown-block`` or ``no-block``.
    """
    text = str(template or "")
    if len(text) > TEMPLATE_MAX:
        raise TemplateError("too-long")
    literals: list[str] = []
    tokens: list[str] = []
    pos = 0
    for match in _BLOCK.finditer(text):
        literal = text[pos : match.start()]
        if "{" in literal or "}" in literal:
            raise TemplateError("brace")
        token = match.group(1).strip()
        if token not in TOKENS:
            raise TemplateError("unknown-block", token)
        literals.append(literal)
        tokens.append(token)
        pos = match.end()
    tail = text[pos:]
    if "{" in tail or "}" in tail:
        raise TemplateError("brace")
    if not tokens:
        raise TemplateError("no-block")
    literals.append(tail)
    return literals, tokens


def template_error(template: str) -> Optional[str]:
    """None for a usable template, else the TemplateError code."""
    try:
        parse(template)
    except TemplateError as exc:
        return exc.code
    return None


def clean_text(text: str) -> str:
    """Text of a file name: NTFS-illegal characters become ``_``; ``$(`` would
    be a metadata placeholder of Liquidsoap's output.file and becomes ``_(``."""
    return _FORBIDDEN.sub("_", str(text or "")).replace("$(", "_(")


def clean_value(value) -> str:
    """A show value for a block: cleaned, runs of ``_`` collapsed, trimmed."""
    cleaned = re.sub(r"_+", "_", clean_text(str(value or "").strip()))
    return cleaned.strip("_ ")


def language_of(value) -> str:
    """``en``/``de``/``fr``/``es`` from a setting or a locale such as ``de_DE``."""
    code = str(value or "").strip().lower()[:2]
    return code if code in LANGUAGES else "en"


def _date_value(token: str, when: datetime, language: str) -> str:
    hour12 = when.hour % 12 or 12
    values = {
        "YYYY": f"{when.year:04d}",
        "YY": f"{when.year % 100:02d}",
        "MM": f"{when.month:02d}",
        "M": str(when.month),
        "MMMM": MONTHS[language][when.month - 1],
        "MMM": MONTHS_SHORT[language][when.month - 1],
        "DD": f"{when.day:02d}",
        "D": str(when.day),
        "dddd": WEEKDAYS[language][when.weekday()],
        "ddd": WEEKDAYS_SHORT[language][when.weekday()],
        "hh": f"{when.hour:02d}",
        "h": str(when.hour),
        "hh12": f"{hour12:02d}",
        "h12": str(hour12),
        "AM": "AM" if when.hour < 12 else "PM",
        "am": "am" if when.hour < 12 else "pm",
        "mm": f"{when.minute:02d}",
        "ss": f"{when.second:02d}",
    }
    return values[token]


def render(template: str, when: datetime, fields: dict, language: str = "en") -> str:
    """
    The file name (without extension) for a recording that starts at the
    wall-clock time ``when`` (naive, station time) of a show with ``fields``
    (show, genre, category, type).  Raises TemplateError for a bad template;
    returns "" when nothing is left (only empty show blocks).
    """
    literals, tokens = parse(template)
    language = language_of(language)
    out = [clean_text(literals[0])]
    separator = ""
    have_block = False
    for token, after in zip(tokens, literals[1:], strict=True):
        if token in SHOW_TOKENS:
            value = clean_value(fields.get(token))
        else:
            value = _date_value(token, when, language)
        if not value:
            # the empty block goes with the text before it; when no block
            # came before, with the text after it
            separator = clean_text(after) if have_block else ""
            continue
        out.append(separator + value)
        separator = clean_text(after)
        have_block = True
    out.append(separator)
    return finish("".join(out))


def finish(stem: str) -> str:
    """Trim, cap and guard a file name stem (Windows rules)."""
    stem = stem.strip()
    if len(stem) > STEM_MAX:
        stem = stem[:STEM_MAX]
    # Windows drops trailing dots and spaces silently: the path the playout
    # reports would not exist
    stem = stem.rstrip(" .")
    if stem.split(".")[0].upper() in _RESERVED:
        stem = "_" + stem
    return stem


# ---------------------------------------------------------------------------
# with the database
# ---------------------------------------------------------------------------


def read_settings() -> dict:
    """Template, language and the station locale from cc_pref."""
    from rastatime_api.core.models import Preference  # noqa: PLC0415

    return dict(
        Preference.site.filter(key__in=[TEMPLATE_KEY, LANGUAGE_KEY, "locale"]).values_list(
            "key", "value"
        )
    )


def settings_template(settings: dict) -> str:
    """The stored template, the default when unset or unusable."""
    template = str(settings.get(TEMPLATE_KEY) or "").strip()
    if not template:
        return DEFAULT_TEMPLATE
    error = template_error(template)
    if error:
        logger.warning("recording name: stored template unusable (%s) - default used", error)
        return DEFAULT_TEMPLATE
    return template


def settings_language(settings: dict) -> str:
    """The stored language, else the station's default language."""
    stored = str(settings.get(LANGUAGE_KEY) or "").strip()
    return language_of(stored or settings.get("locale"))


def station_timezone():
    """general.timezone of rastatime.conf (the legacy GetDefaultTimezone()), UTC fallback."""
    from zoneinfo import ZoneInfo  # noqa: PLC0415

    from django.conf import settings  # noqa: PLC0415

    name = getattr(getattr(getattr(settings, "CONFIG", None), "general", None), "timezone", None)
    try:
        return ZoneInfo(name or "UTC")
    except Exception:  # noqa: BLE001 - an unknown zone name falls back to UTC
        return ZoneInfo("UTC")


def episode_fields(instance_id: int) -> Optional[dict]:
    """show / genre / category / type and ``starts`` (naive UTC) of an episode."""
    from django.db import connection  # noqa: PLC0415

    with connection.cursor() as cur:
        cur.execute(
            "SELECT s.name, s.genre, to_jsonb(s)->>'category', to_jsonb(s)->>'show_type_id',"
            " si.starts FROM cc_show_instances si JOIN cc_show s ON s.id = si.show_id"
            " WHERE si.id = %s",
            [int(instance_id)],
        )
        row = cur.fetchone()
        if row is None:
            return None
        type_name = ""
        if row[3]:
            cur.execute("SELECT to_regclass('cc_show_types') IS NOT NULL")
            if cur.fetchone()[0]:
                cur.execute("SELECT type_name FROM cc_show_types WHERE id = %s", [int(row[3])])
                found = cur.fetchone()
                type_name = found[0] if found else ""
    return {
        "show": row[0] or "",
        "genre": row[1] or "",
        "category": row[2] or "",
        "type": type_name or "",
        "starts": row[4],
    }


def local_start(starts_utc: datetime) -> datetime:
    """Naive station wall-clock time of a naive UTC timestamp."""
    if starts_utc.tzinfo is None:
        starts_utc = starts_utc.replace(tzinfo=UTC)
    return starts_utc.astimezone(station_timezone()).replace(tzinfo=None)


def parse_wall_clock(value) -> Optional[datetime]:
    """The ``starts`` parameter of the playout: a naive local ISO time."""
    text = str(value or "").strip()
    if not text:
        return None
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    if moment.tzinfo is not None:
        moment = moment.astimezone(station_timezone()).replace(tzinfo=None)
    return moment


def name_for_episode(instance_id, starts=None, settings: Optional[dict] = None) -> Optional[str]:
    """
    The file name of the episode's recording, None when the episode is
    unknown.  ``starts`` is the playout's wall-clock start (it names the day
    folder with the same clock); without it the episode's start in station
    time.  An empty result falls back to the default template.
    """
    try:
        episode = int(instance_id)
    except (TypeError, ValueError):
        return None
    if episode <= 0:
        return None
    fields = episode_fields(episode)
    if fields is None:
        return None
    settings = read_settings() if settings is None else settings
    when = parse_wall_clock(starts) or local_start(fields["starts"])
    language = settings_language(settings)
    name = render(settings_template(settings), when, fields, language)
    return name or render(DEFAULT_TEMPLATE, when, fields, language)


def preview_episode() -> Optional[tuple[int, str]]:
    """``(instance id, "next" | "last")`` of the recorded episode to show."""
    from django.db import connection  # noqa: PLC0415

    now = datetime.now(UTC).replace(tzinfo=None)
    base = (
        "SELECT si.id FROM cc_show_instances si"
        " WHERE si.record = 1 AND NOT si.modified_instance AND si.ends {cmp} %s"
        " ORDER BY si.starts {order} LIMIT 1"
    )
    with connection.cursor() as cur:
        for cmp, order, which in ((">", "ASC", "next"), ("<=", "DESC", "last")):
            cur.execute(base.format(cmp=cmp, order=order), [now])
            row = cur.fetchone()
            if row:
                return int(row[0]), which
    return None


def preview(template: str, language: str, sample: dict) -> dict:
    """The example name (sample values, EXAMPLE_WHEN) and the name of the next
    (or last) recorded episode with this template."""
    stem = render(template, EXAMPLE_WHEN, sample, language)
    result = {"ok": True, "example": stem, "episode": None}
    found = preview_episode()
    if found is not None:
        fields = episode_fields(found[0])
        if fields is not None:
            when = local_start(fields["starts"])
            name = render(template, when, fields, language) or render(
                DEFAULT_TEMPLATE, when, fields, language
            )
            result["episode"] = {
                "which": found[1],
                "name": name,
                "show": fields["show"],
                "starts": when.strftime("%Y-%m-%d %H:%M"),
            }
    return result


@csrf_exempt
@require_http_methods(["POST"])
def recording_name_preview(request: HttpRequest) -> JsonResponse:
    """
    POST {template, language, sample: {show, genre, category, type}} ->
    {ok, example, episode: {which, name, show, starts} | null}, or
    {ok: false, error: <TemplateError code>, block} for a bad template.
    Api-Key only (the legacy settings page asks through PHP).
    """
    if not check_authorization_header(request):
        return JsonResponse({"ok": False, "error": "forbidden"}, status=403)
    try:
        payload = json.loads(request.body or b"{}")
    except (TypeError, ValueError):
        return JsonResponse({"ok": False, "error": "bad-request"}, status=400)
    if not isinstance(payload, dict):
        return JsonResponse({"ok": False, "error": "bad-request"}, status=400)
    template = str(payload.get("template") or "").strip() or DEFAULT_TEMPLATE
    sample = payload.get("sample") if isinstance(payload.get("sample"), dict) else {}
    sample = {key: str(sample.get(key) or "")[:100] for key in SHOW_TOKENS}
    try:
        result = preview(template, language_of(payload.get("language")), sample)
    except TemplateError as exc:
        return JsonResponse({"ok": False, "error": exc.code, "block": exc.block})
    return JsonResponse(result)


__all__ = [
    "DEFAULT_TEMPLATE",
    "EXAMPLE_WHEN",
    "TOKENS",
    "TemplateError",
    "name_for_episode",
    "parse",
    "recording_name_preview",
    "render",
    "template_error",
]
