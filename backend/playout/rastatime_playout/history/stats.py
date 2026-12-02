import json
import logging
import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from threading import Thread
from time import sleep
from typing import Any, Optional, Union
from urllib.parse import urlsplit

import requests
from lxml import etree
from rastatime_api_client.v1 import ApiClient as LegacyClient
from rastatime_shared.config import IcecastOutput, ShoutcastOutput
from requests import Session

from ..config import Config

logger = logging.getLogger(__name__)

AnyOutput = Union[IcecastOutput, ShoutcastOutput]


@dataclass
class Stats:
    listeners: int


@dataclass
class MountedOutput:
    """
    Duck-typed stand-in for :class:`IcecastOutput` built from a
    ``cc_pref`` ``stream_output_N`` dict.

    RASTATIME 2026-08-30: since the Liquidsoap cutover the stream
    outputs live in ``cc_pref`` (rendered into rastatime.liq), while
    ``rastatime.conf``'s ``stream.outputs`` stayed empty — which left
    :class:`StatsCollector` polling nothing and ``cc_listener_count``
    forever empty (BACKLOG "Analytics: Listener Stats sammeln keine
    Daten").  Building full :class:`IcecastOutput` objects would drag
    in required fields the collector never touches (``audio``,
    ``source_password``), so this adapter carries exactly the fields
    :meth:`StatsCollector.collect` reads.
    """

    mount: str
    host: str = "127.0.0.1"
    port: int = 8000
    admin_user: str = "admin"
    admin_password: Optional[str] = None
    enabled: bool = True
    kind: str = "icecast"
    # RASTATIME 2026-10-26 - the N of stream_output_N, so the collection
    # status lands on the right stream even when an earlier one is off
    stream_id: Optional[int] = None


def outputs_from_stream_settings(settings: list[dict]) -> list[MountedOutput]:
    """
    Map ``cc_pref`` ``stream_output_N`` dicts (as returned by the
    playout's ``_read_stream_outputs``) to :class:`MountedOutput`.

    Entries without an ``admin_pass`` are skipped with a warning —
    the collector could not authenticate against ``/admin/stats.xml``
    anyway, and a loud skip beats a silent 401 loop.
    """
    outputs: list[MountedOutput] = []
    for entry in settings:
        mount = str(entry.get("mount", "")).lstrip("/")
        if not mount:
            continue
        admin_password = str(entry.get("admin_pass", "") or "")
        if not admin_password:
            logger.warning(
                "stream output %r has no admin_pass — skipping listener stats for this mount",
                mount,
            )
            continue
        try:
            port = int(entry.get("port", 8000))
        except (TypeError, ValueError):
            port = 8000
        try:
            stream_id: Optional[int] = int(entry["stream_id"])
        except (KeyError, TypeError, ValueError):
            stream_id = None
        outputs.append(
            MountedOutput(
                mount=mount,
                host=str(entry.get("host", "127.0.0.1") or "127.0.0.1"),
                port=port,
                admin_user=str(entry.get("admin_user", "admin") or "admin"),
                admin_password=admin_password,
                stream_id=stream_id,
            )
        )
    return outputs


def status_from_exception(exception: Exception, when: datetime) -> str:
    """
    RASTATIME 2026-10-26 - the collection status of a failed poll as
    ``kind|YYYY-MM-DD HH:MM:SS (UTC)|detail`` for Analytics -> Listener
    Stats, which turns the kind into its own message: ``auth`` (401/403),
    ``unreachable``, ``timeout``, ``invalid`` (no stats XML), ``http``
    (any other HTTP error), ``error``.
    """
    if isinstance(exception, requests.exceptions.HTTPError):
        response = exception.response
        code = response.status_code if response is not None else None
        kind = "auth" if code in (401, 403) else "http"
    # ConnectTimeout is a ConnectionError too: it counts as a timeout
    elif isinstance(exception, requests.exceptions.Timeout):
        kind = "timeout"
    elif isinstance(exception, requests.exceptions.ConnectionError):
        kind = "unreachable"
    elif isinstance(exception, etree.XMLSyntaxError):
        kind = "invalid"
    # 2026-12-02 - an external server's answer that is no JSON statistics
    # object (json errors are ValueErrors, also requests' own)
    elif isinstance(exception, ValueError):
        kind = "invalid"
    else:
        kind = "error"
    detail = " ".join(str(exception).split())[:300]
    return f"{kind}|{when:%Y-%m-%d %H:%M:%S}|{detail}"


# ---------------------------------------------------------------------------
# RASTATIME 2026-12-02 (§23.144) - external mount points and relay agents.
# Analytics -> Listener Stats (admins) stores two cc_pref values: the
# external mount points whose listeners are added to the statistics (a JSON
# list of {"url", "type", "enabled"}) and the user agents that are not
# counted on the local mount points (relays of an external server that pull
# the local stream, monitoring devices; one per line).
# ---------------------------------------------------------------------------

EXTERNAL_PREF_KEY = "listener_stats_external"
RELAY_AGENTS_PREF_KEY = "listener_stats_relay_agents"
EXTERNAL_KINDS = ("azuracast", "icecast", "shoutcast")
#: seconds per external request - a slow server must not hold up the poll
EXTERNAL_TIMEOUT = 10
RELAY_AGENTS_MAX = 20


@dataclass
class ExternalMount:
    """
    One external mount point.  ``name`` lands in ``cc_mount_name`` (server
    and mount, e.g. ``radio.example.org/live``), ``stats_url`` is the public
    statistics page of its server, ``key`` the mount as that page names it
    and ``status_id`` the key of its collection status (``ext<N>``, N = the
    position in the stored list).
    """

    url: str
    kind: str
    name: str
    stats_url: str
    key: str
    status_id: str


def external_mount(url: str, kind: str, index: int) -> Optional[ExternalMount]:
    """
    The external mount point for a listen address, None when the address
    does not fit the type:

    - ``azuracast``: ``https://server/listen/<station>/<mount>`` - the
      station's public now-playing API (``/api/nowplaying/<station>``)
      lists every mount with its listeners;
    - ``icecast``: ``http(s)://server[:port]/<mount>`` - ``status-json.xsl``;
    - ``shoutcast``: ``http(s)://server:port[/<path>]`` - ``statistics?json=1``.

    Addresses with a user name or password are refused (no credentials in
    the settings).
    """
    try:
        parts = urlsplit(url.strip())
        port = parts.port
    except ValueError:
        return None
    if parts.scheme not in ("http", "https") or not parts.hostname:
        return None
    if parts.username or parts.password:
        return None
    server = parts.hostname + (f":{port}" if port else "")
    base = f"{parts.scheme}://{server}"
    path = parts.path.rstrip("/")
    status_id = f"ext{index}"
    if kind == "azuracast":
        segments = [s for s in path.split("/") if s]
        if len(segments) != 3 or segments[0] != "listen":
            return None
        station, mount = segments[1], segments[2]
        return ExternalMount(
            url,
            kind,
            f"{server}/{mount}",
            f"{base}/api/nowplaying/{station}",
            "/" + mount,
            status_id,
        )
    if kind == "icecast":
        if not path:
            return None
        return ExternalMount(
            url, kind, f"{server}{path}", f"{base}/status-json.xsl", path, status_id
        )
    if kind == "shoutcast":
        return ExternalMount(
            url, kind, f"{server}{path or '/'}", f"{base}/statistics?json=1", path or "/", status_id
        )
    return None


def external_mounts_from_pref(raw: Optional[str]) -> list[ExternalMount]:
    """The enabled, usable entries of ``listener_stats_external``."""
    if raw is None or str(raw).strip() == "":
        return []
    try:
        entries = json.loads(raw)
    except ValueError:
        logger.warning("cc_pref %s is no JSON list - no external mount points", EXTERNAL_PREF_KEY)
        return []
    if not isinstance(entries, list):
        logger.warning("cc_pref %s is no JSON list - no external mount points", EXTERNAL_PREF_KEY)
        return []
    mounts: list[ExternalMount] = []
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict) or not entry.get("enabled", True):
            continue
        mount = external_mount(str(entry.get("url", "")), str(entry.get("type", "")).lower(), index)
        if mount is None:
            logger.warning(
                "external mount point %d (%r) does not fit its type %r - skipped",
                index,
                entry.get("url"),
                entry.get("type"),
            )
            continue
        mounts.append(mount)
    return mounts


def relay_agents_from_pref(raw: Optional[str]) -> list[str]:
    """``listener_stats_relay_agents``: one user agent pattern per line (or comma)."""
    if raw is None:
        return []
    agents = [part.strip() for part in re.split(r"[\r\n,]+", str(raw)) if part.strip()]
    return agents[:RELAY_AGENTS_MAX]


def external_listeners(kind: str, payload: Any, key: str) -> Optional[int]:
    """
    The listeners of mount ``key`` in a parsed statistics answer, None when
    the server does not list it.  AzuraCast counts ``listeners.current``
    (connections, like Icecast), not the unique addresses.
    """
    if not isinstance(payload, dict):
        raise ValueError("the answer is no statistics object")
    if kind == "azuracast":
        for mount in (payload.get("station") or {}).get("mounts") or []:
            if key in (mount.get("path"), mount.get("name")):
                return int((mount.get("listeners") or {}).get("current", 0))
        return None
    if kind == "icecast":
        sources = (payload.get("icestats") or {}).get("source") or []
        if isinstance(sources, dict):
            sources = [sources]
        for source in sources:
            if urlsplit(str(source.get("listenurl", ""))).path.rstrip("/") == key:
                return int(source.get("listeners", 0))
        return None
    if kind == "shoutcast":
        streams = payload.get("streams") or []
        for stream in streams:
            if (str(stream.get("streampath", "")).rstrip("/") or "/") == key:
                return int(stream.get("currentlisteners", 0))
        if key == "/" and len(streams) == 1:
            return int(streams[0].get("currentlisteners", 0))
        return None
    return None


# pylint: disable=too-few-public-methods
class StatsCollector:
    """
    Collect stats from Icecast and Shoutcast.
    """

    _session: Session

    def __init__(self, legacy_client: LegacyClient):
        self._session = Session()
        self._timeout = 30
        self._legacy_client = legacy_client
        # RASTATIME 2026-10-26 - the status kind last reported per stream.
        # Upstream reported failures only and never "OK", so an error stayed
        # on Listener Stats for good once Icecast had recovered (operator
        # report: three 401s from the password change of 2026-10-24).  Now
        # every change is reported once, nothing in between.
        # 2026-12-02 - external mount points report as "ext<N>".
        self._reported: dict[Union[int, str], str] = {}
        # 2026-12-02 - the relay connections last not counted per local
        # mount, so the playout log names a change once
        self._relays_seen: dict[str, dict[str, int]] = {}

    def _report_status(self, stream_id: Union[int, str], status: str) -> None:
        kind = status.split("|", 1)[0]
        if self._reported.get(stream_id) == kind:
            return
        response = self._legacy_client.update_stream_setting_table({stream_id: status})
        # the v1 wrapper returns None when the request failed: try again
        # on the next poll
        if response is not None:
            self._reported[stream_id] = kind

    def get_output_url(self, output: AnyOutput) -> str:
        if output.kind == "icecast":
            return f"http://{output.host}:{output.port}/admin/stats.xml"
        return f"http://{output.host}:{output.port}/admin.cgi?sid=1&mode=viewxml"

    def collect_output_stats(
        self,
        output: AnyOutput,
    ) -> dict[str, Stats]:
        response = self._session.get(
            url=self.get_output_url(output),
            auth=(output.admin_user, output.admin_password or ""),
            timeout=self._timeout,
        )
        response.raise_for_status()

        root = etree.fromstring(  # nosec
            response.content,
            parser=etree.XMLParser(resolve_entities=False),
        )

        stats = {}

        # Shoutcast specific parsing
        if output.kind == "shoutcast":
            listeners_el = root.find("CURRENTLISTENERS")
            listeners = 0 if listeners_el is None else int(listeners_el.text)

            stats["shoutcast"] = Stats(
                listeners=listeners,
            )
            return stats

        # Icecast specific parsing
        for source in root.iterchildren("source"):
            mount = source.attrib.get("mount")
            if mount is None:
                continue

            listeners_el = source.find("listeners")
            listeners = 0 if listeners_el is None else int(listeners_el.text)

            mount = mount.lstrip("/")
            stats[mount] = Stats(
                listeners=listeners,
            )

        return stats

    def relay_connections(self, output: AnyOutput, agents: list[str]) -> dict[str, int]:
        """
        RASTATIME 2026-12-02 - the connections on a local Icecast mount whose
        user agent contains one of ``agents`` (case-insensitive), counted per
        pattern, from ``/admin/listclients`` (same admin login as
        ``stats.xml``).  Behind the HTTPS proxy every client has the address
        127.0.0.1, so the user agent is what tells a relay from a listener.
        Icecast 2.4 names the element ``UserAgent``, 2.5 ``useragent``.
        """
        response = self._session.get(
            url=f"http://{output.host}:{output.port}/admin/listclients",
            params={"mount": "/" + output.mount.lstrip("/")},
            auth=(output.admin_user, output.admin_password or ""),
            timeout=self._timeout,
        )
        response.raise_for_status()
        root = etree.fromstring(  # nosec
            response.content,
            parser=etree.XMLParser(resolve_entities=False),
        )
        patterns = [(agent, agent.lower()) for agent in agents]
        found: dict[str, int] = {}
        for listener in root.iter("listener"):
            user_agent = ""
            for child in listener:
                if isinstance(child.tag, str) and child.tag.lower() == "useragent":
                    user_agent = (child.text or "").lower()
            for agent, lowered in patterns:
                if lowered in user_agent:
                    found[agent] = found.get(agent, 0) + 1
                    break
        return found

    def _without_relays(self, output: AnyOutput, agents: list[str], listeners: int) -> int:
        """The listeners of a local mount without the relay connections; the
        raw number when the client list cannot be read."""
        try:
            found = self.relay_connections(output, agents)
        except (
            etree.XMLSyntaxError,
            requests.exceptions.ConnectionError,
            requests.exceptions.HTTPError,
            requests.exceptions.Timeout,
        ) as exception:
            logger.warning(
                "listener stats: client list of %s not readable (%s) - relays counted as listeners",
                output.mount,
                exception,
            )
            return listeners
        if self._relays_seen.get(output.mount) != found:
            self._relays_seen[output.mount] = found
            logger.info(
                "listener stats: %s - %d connection(s) not counted (%s)",
                output.mount,
                sum(found.values()),
                ", ".join(f"{agent} {n}" for agent, n in found.items()) or "none",
            )
        return max(0, listeners - sum(found.values()))

    def fetch_external(self, mount: ExternalMount) -> dict[str, Any]:
        """RASTATIME 2026-12-02 - the public statistics answer of an external server."""
        response = self._session.get(
            url=mount.stats_url,
            headers={"User-Agent": "RASTATIME listener statistics", "Accept": "application/json"},
            timeout=EXTERNAL_TIMEOUT,
        )
        response.raise_for_status()
        payload = response.json()
        if not isinstance(payload, dict):
            raise ValueError("the answer is no statistics object")
        return payload

    def _collect_external(
        self,
        external: list[ExternalMount],
        stats: list[dict[str, Any]],
        stats_timestamp: str,
        when: datetime,
    ) -> None:
        """One request per statistics page, however many of its mounts are set."""
        answers: dict[str, Union[dict[str, Any], Exception]] = {}
        for mount in external:
            if mount.stats_url not in answers:
                try:
                    answers[mount.stats_url] = self.fetch_external(mount)
                except (requests.exceptions.RequestException, ValueError) as exception:
                    answers[mount.stats_url] = exception
            answer = answers[mount.stats_url]
            failure: Optional[Exception] = None
            listeners: Optional[int] = None
            if isinstance(answer, Exception):
                failure = answer
            else:
                try:
                    listeners = external_listeners(mount.kind, answer, mount.key)
                except ValueError as exception:
                    failure = exception
                except (TypeError, AttributeError) as exception:
                    # a JSON object of another shape
                    failure = ValueError(f"unexpected statistics answer: {exception}")
            if failure is not None:
                status = status_from_exception(failure, when)
                if self._reported.get(mount.status_id) != status.split("|", 1)[0]:
                    logger.warning(
                        "listener stats: external mount point %s: %s", mount.name, failure
                    )
                self._report_status(mount.status_id, status)
                continue
            if listeners is None:
                if self._reported.get(mount.status_id) != "missing":
                    logger.warning(
                        "listener stats: %s does not list the mount point %s",
                        mount.stats_url,
                        mount.key,
                    )
                self._report_status(
                    mount.status_id, f"missing|{when:%Y-%m-%d %H:%M:%S}|{mount.key}"
                )
                continue
            self._report_status(mount.status_id, "OK")
            stats.append(
                {
                    "timestamp": stats_timestamp,
                    "num_listeners": max(0, listeners),
                    "mount_name": mount.name,
                }
            )

    def collect(
        self,
        outputs: list[AnyOutput],
        *,
        external: Optional[list[ExternalMount]] = None,
        relay_agents: Optional[list[str]] = None,
        _timestamp: Optional[datetime] = None,
    ) -> None:
        """
        One poll: the local outputs (2026-12-02: without the connections whose
        user agent is in ``relay_agents``), then the ``external`` mount
        points; everything goes out in one push with the same timestamp, so
        the per-timestamp sums (Show Listener Stats, the Total line) add the
        mounts of the same poll.
        """
        if _timestamp is None:
            _timestamp = datetime.utcnow()

        stats: list[dict[str, Any]] = []
        stats_timestamp = _timestamp.strftime("%Y-%m-%d %H:%M:%S")
        cache: dict[str, dict[str, Stats]] = {}

        for output_id, output in enumerate(outputs, start=1):
            if (
                output.kind not in ("icecast", "shoutcast")
                or not output.enabled
                or output.admin_password is None
            ):
                continue

            stream_id = getattr(output, "stream_id", None) or output_id
            output_url = self.get_output_url(output)
            if output_url not in cache:
                try:
                    cache[output_url] = self.collect_output_stats(output)
                except (
                    etree.XMLSyntaxError,
                    requests.exceptions.ConnectionError,
                    requests.exceptions.HTTPError,
                    requests.exceptions.Timeout,
                ) as exception:
                    logger.exception(exception)
                    self._report_status(stream_id, status_from_exception(exception, _timestamp))
                    continue

            self._report_status(stream_id, "OK")
            output_stats = cache[output_url]

            mount = "shoutcast" if output.kind == "shoutcast" else output.mount

            if mount in output_stats:
                listeners = output_stats[mount].listeners
                if relay_agents and output.kind == "icecast":
                    listeners = self._without_relays(output, relay_agents, listeners)
                stats.append(
                    {
                        "timestamp": stats_timestamp,
                        "num_listeners": listeners,
                        "mount_name": mount,
                    }
                )

        if external:
            self._collect_external(external, stats, stats_timestamp, _timestamp)

        if stats:
            self._legacy_client.push_stream_stats(stats)


class StatsCollectorThread(Thread):
    name = "stats collector"
    daemon = True

    def __init__(
        self,
        config: Config,
        legacy_client: LegacyClient,
        outputs_provider: Optional[Callable[[], list[Any]]] = None,
        extras_provider: Optional[Callable[[], tuple[list[ExternalMount], list[str]]]] = None,
    ) -> None:
        """
        ``outputs_provider`` — optional callable returning the output
        list to poll (RASTATIME: built fresh from ``cc_pref`` each
        cycle, so Settings → Streams changes are picked up within one
        poll interval).  Without it the thread falls back to the
        ``rastatime.conf`` ``stream.outputs.merged`` list (upstream
        behaviour — empty on RASTATIME deployments).

        ``extras_provider`` (2026-12-02) — optional callable returning the
        external mount points and the relay user agents, read fresh each
        cycle like the outputs.
        """
        super().__init__()
        self._config = config
        self._collector = StatsCollector(legacy_client)
        self._outputs_provider = outputs_provider
        self._extras_provider = extras_provider

    def run(self) -> None:
        logger.info("starting %s", self.name)
        while True:
            try:
                if self._outputs_provider is not None:
                    outputs = self._outputs_provider()
                else:
                    outputs = self._config.stream.outputs.merged
                external: list[ExternalMount] = []
                agents: list[str] = []
                if self._extras_provider is not None:
                    try:
                        external, agents = self._extras_provider()
                    except Exception as exception:  # pylint: disable=broad-exception-caught
                        logger.warning(
                            "listener stats: external settings not readable: %s", exception
                        )
                self._collector.collect(outputs, external=external, relay_agents=agents)
            except Exception as exception:  # pylint: disable=broad-exception-caught
                logger.exception(exception)
            sleep(120)
