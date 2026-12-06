"""
dj_auth — DJ login check for the Liquidsoap harbors (RASTATIME 2026-09-10).

The harbors in rastatime.liq no longer accept a static password: their
``auth`` callback POSTs every login attempt to PLAYOUT's listener
(``/dj-auth``), and PLAYOUT asks the legacy web application, whose
``check-live-stream-auth`` endpoint holds the rules the operator sees in
the UI:

* **master** — username/password from Settings → Streams → Master Source
  (``live_stream_master_username`` / ``..._password``);
* **show** — the show on air right now: either a registered host's
  LibreTime login (``live_stream_using_airtime_auth``) or the custom
  username/password of the show's "Live Stream Input" section
  (``live_stream_using_custom_auth``).  No show on air → rejected.

The endpoint answers HTTP 200 plus the header ``icecast-auth-user: 1``
when the login is accepted and 401 otherwise (it was adapted for
Icecast's URL-auth contract).  Credentials travel in the POST body of a
localhost request; they never appear in a log line.

Verdicts: ``"ok"`` / ``"denied"`` / ``"error"``.  ``"error"`` (legacy web
unreachable) makes the harbor fall back to the static password from
rastatime.conf, so a DJ can still go on air while the web application
is down.
"""

from __future__ import annotations

import hashlib
import hmac
import ipaddress
import logging
import os
import secrets
import threading
import time
from pathlib import Path
from typing import Optional

import requests

logger = logging.getLogger(__name__)

CHECK_PATH = "/api/check-live-stream-auth/format/json"
DJTYPE_BY_SOURCE = {"master": "master", "show": "dj"}
# RASTATIME 2026-11-16 - the legacy grants an early show login at most 5 min
# ahead; a hold further out than this is not trusted (answered as a plain ok
# would put the DJ on air at once, so such a login is refused instead).
EARLY_LOGIN_MAX_SECONDS = 600


def hold_until_from(value: Optional[str], now: Optional[float] = None) -> Optional[int]:
    """
    RASTATIME 2026-11-16 - the ``X-Rastatime-Hold-Until`` header of an early
    show login as Unix time, or None: missing, not a number, already passed.
    A value more than EARLY_LOGIN_MAX_SECONDS ahead raises ValueError.
    """
    if value is None or not str(value).strip():
        return None
    try:
        hold = int(float(str(value).strip()))
    except ValueError:
        return None
    current = time.time() if now is None else now
    if hold <= current:
        return None
    if hold - current > EARLY_LOGIN_MAX_SECONDS:
        raise ValueError(f"hold {hold} is {hold - current:.0f} s ahead")
    return hold


# RASTATIME 2026-11-18 - the show source ends with the show: the legacy
# check names the end of the show (chain) the login goes on air for.  An end
# further out than this is not trusted and simply not applied (the DJ then
# stays until they disconnect, as before).
ON_AIR_MAX_SECONDS = 48 * 3600


def on_air_until_from(value: Optional[str], now: Optional[float] = None) -> Optional[int]:
    """
    The ``X-Rastatime-On-Air-Until`` header (Unix time until which the show
    DJ may stay on air), or None: missing, not a number, already passed or
    implausibly far away.
    """
    if value is None or not str(value).strip():
        return None
    try:
        until = int(float(str(value).strip()))
    except ValueError:
        return None
    current = time.time() if now is None else now
    if until <= current or until - current > ON_AIR_MAX_SECONDS:
        return None
    return until


def instance_from(value: Optional[str]) -> int:
    """The ``X-Rastatime-On-Air-Instance`` header as a positive int, else 0."""
    try:
        number = int(str(value or "").strip())
    except ValueError:
        return 0
    return number if number > 0 else 0


class RejectThrottle:
    """Per-address brake for the DJ harbor (RASTATIME 2026-10-06, brute-force
    protection): after ``limit`` rejections inside ``window`` seconds the
    address is refused for ``block`` seconds without asking the web
    application.  In-memory, per playout process; a restart forgets it,
    which is fine for a brake.  Operator thresholds: 5 / 10 min / 15 min.

    RASTATIME 2026-12-06 (§23.147) - a wrong password counts once per window:
    an encoder that retries at once with the same wrong password (five
    rejections in 2 s on 2026-11-21) is one mistake, not five guesses.
    ``first_in_window`` recognises a repetition by a fingerprint the caller
    computes; a guesser tries different passwords and is counted as before."""

    def __init__(
        self, limit: int = 5, window: float = 600.0, block: float = 900.0, clock=None
    ) -> None:
        self.limit = limit
        self.window = window
        self.block = block
        self._clock = clock or time.monotonic
        self._rejections: dict[str, list[float]] = {}
        self._blocked_until: dict[str, float] = {}
        # address -> {fingerprint: first seen}; the listener answers harbor
        # callbacks on several threads
        self._seen: dict[str, dict[bytes, float]] = {}
        self._seen_lock = threading.Lock()

    def first_in_window(self, address: str, fingerprint: bytes) -> bool:
        """True when this wrong password (``fingerprint``) is new for the
        address inside the window, False for a repetition.  A repetition does
        not extend the window: the same wrong password counts again once the
        window since its first sighting is over, so an encoder that keeps
        dialling with an old password still reaches the limits in the end."""
        key = address or ""
        now = self._clock()
        with self._seen_lock:
            for addr in list(self._seen):
                fresh = {fp: t for fp, t in self._seen[addr].items() if now - t <= self.window}
                if fresh:
                    self._seen[addr] = fresh
                else:
                    del self._seen[addr]
            seen = self._seen.setdefault(key, {})
            if fingerprint in seen:
                return False
            seen[fingerprint] = now
            return True

    def _forget_seen(self, key: str) -> None:
        with self._seen_lock:
            self._seen.pop(key, None)

    def blocked_for(self, address: str) -> float:
        """Seconds the address still has to wait, 0 when it may try."""
        until = self._blocked_until.get(address or "")
        if until is None:
            return 0.0
        left = until - self._clock()
        if left <= 0:
            self._blocked_until.pop(address or "", None)
            return 0.0
        return left

    def rejected(self, address: str) -> bool:
        """Records a rejection; True when this one triggered a block."""
        key = address or ""
        now = self._clock()
        stamps = [t for t in self._rejections.get(key, []) if now - t <= self.window]
        stamps.append(now)
        self._rejections[key] = stamps
        if len(stamps) >= self.limit:
            self._blocked_until[key] = now + self.block
            self._rejections[key] = []
            return True
        return False

    def accepted(self, address: str) -> None:
        self._rejections.pop(address or "", None)
        self._blocked_until.pop(address or "", None)
        self._forget_seen(address or "")

    def unblock(self, address: str) -> bool:
        """Operator action (System Status / rt-blocks.ps1): forget the
        address entirely.  True when something was cleared."""
        key = address or ""
        had = key in self._blocked_until or bool(self._rejections.get(key))
        self._rejections.pop(key, None)
        self._blocked_until.pop(key, None)
        self._forget_seen(key)
        return had

    def snapshot(self) -> list[dict[str, object]]:
        """Blocked addresses and addresses with recent rejections, for the
        operator's list: address, seconds left (0 = counting only),
        rejections inside the window."""
        now = self._clock()
        rows: list[dict[str, object]] = []
        for key in sorted(set(self._blocked_until) | set(self._rejections)):
            left = (
                max(0.0, self._blocked_until.get(key, 0.0) - now)
                if key in self._blocked_until
                else 0.0
            )
            if key in self._blocked_until and left <= 0:
                self._blocked_until.pop(key, None)
            recent = [t for t in self._rejections.get(key, []) if now - t <= self.window]
            if left <= 0 and not recent:
                continue
            rows.append(
                {
                    "address": key,
                    "blocked_seconds_left": int(round(left)),
                    "rejections_in_window": len(recent),
                    "limit": self.limit,
                    "window_seconds": int(self.window),
                    "block_seconds": int(self.block),
                }
            )
        return rows


class AllowList:
    """
    RASTATIME 2026-10-08 - addresses the brake leaves alone.  The web UI
    (System Status -> Allowed addresses) keeps the list in the database and
    mirrors it into ``<config dir>/allowlist.txt``, one address or CIDR
    network per line; this reader reloads the file whenever its
    modification time changes.  A missing or unreadable file is an empty
    list.
    """

    def __init__(self, path: Optional[Path] = None) -> None:
        self.path = path if path is not None else self.default_path()
        self._mtime: Optional[float] = None
        self._networks: list = []

    @staticmethod
    def default_path() -> Path:
        config = os.environ.get("RASTATIME_CONFIG_FILEPATH") or "/etc/libretime/config.yml"
        return Path(config).parent / "allowlist.txt"

    def _reload_if_changed(self) -> None:
        try:
            mtime = self.path.stat().st_mtime
        except OSError:
            self._mtime, self._networks = None, []
            return
        if mtime == self._mtime:
            return
        networks = []
        try:
            for line in self.path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    networks.append(ipaddress.ip_network(line, strict=False))
                except ValueError:
                    logger.warning(
                        "dj-auth: allow list entry %r is not an address or network - ignored", line
                    )
        except OSError as exc:
            logger.warning("dj-auth: cannot read the allow list %s: %s", self.path, exc)
            networks = []
        self._mtime, self._networks = mtime, networks

    def allows(self, address: str) -> bool:
        if not address:
            return False
        self._reload_if_changed()
        if not self._networks:
            return False
        try:
            ip = ipaddress.ip_address(address)
        except ValueError:
            return False
        return any(ip in net for net in self._networks)


#: RASTATIME 2026-12-01 - why a login was rejected, in words (preflight
#: warning ``dj_login_rejections``).  The first three come from the legacy
#: check (``X-Rastatime-Auth-Reason``), the last two from this module.
REJECTION_REASONS = {
    "not-host": "not a host of the show on air",
    "no-show": "no show on air",
    "bad-password": "wrong password",
    "brake": "address blocked after wrong passwords",
    "empty": "empty user or password",
}


class RejectionRuns:
    """
    RASTATIME 2026-12-01 - runs of rejected DJ logins per source, login and
    address (BACKLOG "Abgelehnte DJ-Logins treiben Liquidsoaps Speicher
    hoch", idea d).  Every rejected harbor login costs Liquidsoap memory it
    never gives back (46-62 KB in the probe of 2026-11-30, 52 KB measured in
    production on 2026-12-01), so an encoder that keeps reconnecting before
    or after its show drives the memory up for as long as it runs.

    A run ends after ``gap`` seconds without a rejection, or when the same
    login from the same address is accepted.  The preflight scan turns long
    runs into the warning ``dj_login_rejections`` (``sustained``); the
    address only separates the runs and is never handed out.  In memory, per
    playout process; recording never raises, so it cannot break a login
    check.
    """

    def __init__(self, gap: float = 300.0, clock=None, wall=None) -> None:
        self.gap = gap
        self._clock = clock or time.monotonic
        self._wall = wall or time.time
        self._lock = threading.Lock()
        # (source, login, address) -> {first, last, since, count, reason}
        self._runs: dict[tuple[str, str, str], dict] = {}

    def _prune(self, now: float) -> None:
        for key in [k for k, run in self._runs.items() if now - run["last"] > self.gap]:
            del self._runs[key]

    def record(self, source: str, user: str, address: str, reason: str) -> None:
        try:
            now = self._clock()
            key = (source or "", user or "", address or "")
            with self._lock:
                self._prune(now)
                run = self._runs.get(key)
                if run is None:
                    run = {"first": now, "since": self._wall(), "count": 0}
                    self._runs[key] = run
                run["last"] = now
                run["count"] += 1
                run["reason"] = reason
        except Exception as exc:  # pylint: disable=broad-exception-caught
            logger.debug("dj-auth: rejection bookkeeping failed: %s", exc)

    def accepted(self, source: str, user: str, address: str) -> None:
        try:
            with self._lock:
                self._runs.pop((source or "", user or "", address or ""), None)
        except Exception as exc:  # pylint: disable=broad-exception-caught
            logger.debug("dj-auth: rejection bookkeeping failed: %s", exc)

    def sustained(self, min_seconds: float, min_count: int) -> list[dict]:
        """Runs still going on (last rejection within ``gap``) that lasted at
        least ``min_seconds`` with at least ``min_count`` rejections, the
        largest first: source, login, count, seconds, since (Unix time of
        the first rejection), reason of the latest one.  No address."""
        now = self._clock()
        with self._lock:
            self._prune(now)
            rows = [
                {
                    "source": key[0],
                    "login": key[1],
                    "count": run["count"],
                    "seconds": run["last"] - run["first"],
                    "since": run["since"],
                    "reason": run["reason"],
                }
                for key, run in self._runs.items()
                if run["last"] - run["first"] >= min_seconds and run["count"] >= min_count
            ]
        return sorted(rows, key=lambda row: -row["count"])


class DjAuthenticator:
    def __init__(
        self,
        base_url: str,
        *,
        timeout: float = 2.5,
        session: Optional[requests.Session] = None,
        throttle: Optional[RejectThrottle] = None,
        allow_list: Optional[AllowList] = None,
        runs: Optional[RejectionRuns] = None,
    ) -> None:
        self._base = (base_url or "").rstrip("/")
        self._timeout = timeout
        self._session = session or requests.Session()
        self._throttle = throttle or RejectThrottle()
        self._allow_list = allow_list or AllowList()
        self._runs = runs if runs is not None else RejectionRuns()
        # RASTATIME 2026-12-03 (§23.145) - the login last accepted per source,
        # named in the dead-air alert while that source is connected (the
        # Show Source takes one client at a time, so the last accepted login
        # is the connected one)
        self._accepted_lock = threading.Lock()
        self._last_accepted: dict[str, str] = {}
        # RASTATIME 2026-12-06 (§23.147) - key of the repetition fingerprint,
        # random per process and kept in memory only
        self._fingerprint_key = secrets.token_bytes(32)

    def _fingerprint(self, user: str, password: str) -> bytes:
        """Keyed digest of login and password, only to recognise the same
        wrong password again (``RejectThrottle.first_in_window``).  Neither
        the password nor the digest is logged or shown anywhere."""
        data = f"{user}\0{password}".encode("utf-8", "surrogatepass")
        return hmac.new(self._fingerprint_key, data, hashlib.sha256).digest()

    def last_accepted(self, source: str) -> Optional[str]:
        """The login last accepted for ``source`` (master / show), or None."""
        with self._accepted_lock:
            return self._last_accepted.get(source)

    def _denied(self, source: str, user: str, address: str, reason: str) -> str:
        """RASTATIME 2026-12-01 - every rejection of a known source joins its
        run (preflight warning ``dj_login_rejections``)."""
        self._runs.record(source, user, address, reason)
        return "denied"

    @property
    def check_url(self) -> str:
        return f"{self._base}{CHECK_PATH}"

    def check(self, source: str, user: str, password: str, address: str = "") -> str:
        djtype = DJTYPE_BY_SOURCE.get((source or "").lower())
        who = f"{source} login {user!r} from {address or '?'}"
        if djtype is None:
            logger.warning("dj-auth: unknown source %r - rejected", source)
            return "denied"
        if not self._base:
            logger.warning("dj-auth: no web base URL configured - %s cannot be checked", who)
            return "error"
        if not user or not password:
            logger.info("dj-auth: %s rejected (empty user or password)", who)
            return self._denied(source, user, address, "empty")
        # RASTATIME 2026-10-08 - an allowed address is never braked nor counted
        allowed = self._allow_list.allows(address)
        left = 0.0 if allowed else self._throttle.blocked_for(address)
        if left > 0:
            logger.warning(
                "dj-auth: %s refused - address blocked for another %.0f s (brute-force brake)",
                who,
                left,
            )
            return self._denied(source, user, address, "brake")
        try:
            resp = self._session.post(
                self.check_url,
                # early=1 (RASTATIME 2026-11-16): this PLAYOUT keeps an early
                # show login off air until the show starts - only then does the
                # legacy grant one (an older PLAYOUT would air it at once)
                data={"djtype": djtype, "username": user, "password": password, "early": "1"},
                timeout=self._timeout,
            )
        except Exception as exc:  # pylint: disable=broad-exception-caught
            logger.warning(
                "dj-auth: web application unreachable at %s (%s) - %s falls back "
                "to the static harbor password",
                self.check_url,
                exc,
                who,
            )
            return "error"
        accepted = resp.status_code == 200 and resp.headers.get("icecast-auth-user") == "1"
        if accepted:
            self._throttle.accepted(address)
            self._runs.accepted(source, user, address)
            with self._accepted_lock:
                self._last_accepted[source] = user
            # RASTATIME 2026-11-16 - early show login: the legacy check names
            # the start of the next show (Unix time) for a host who connects
            # up to 5 min early; Liquidsoap keeps the DJ off air until then.
            try:
                hold = hold_until_from(resp.headers.get("x-rastatime-hold-until"))
            except ValueError as exc:
                logger.warning("dj-auth: %s refused - implausible early-login hold (%s)", who, exc)
                return self._denied(source, user, address, "implausible-hold")
            # RASTATIME 2026-11-18 - the show source ends with the show: the
            # end (Unix time) and the episode it belongs to travel as
            # "ok <hold> <until> <instance>"; the listener keeps the episode
            # and hands Liquidsoap "ok <hold> <until>".
            until = None
            instance = 0
            if djtype == "dj":
                until = on_air_until_from(resp.headers.get("x-rastatime-on-air-until"))
                instance = instance_from(resp.headers.get("x-rastatime-on-air-instance"))
            tail = ""
            if until is not None:
                ends = time.strftime("%H:%M:%S", time.localtime(until))
                tail = f" - on air until {ends} (show end)"
            if hold is not None and djtype == "dj":
                logger.info(
                    "dj-auth: %s accepted early - waits off air until %s (show start)%s",
                    who,
                    time.strftime("%H:%M:%S", time.localtime(hold)),
                    tail,
                )
                return f"ok {hold}" if until is None else f"ok {hold} {until} {instance}"
            logger.info("dj-auth: %s accepted%s", who, tail)
            return "ok" if until is None else f"ok 0 {until} {instance}"
        if resp.status_code not in (200, 401):
            logger.warning(
                "dj-auth: unexpected HTTP %s from %s - %s falls back to the static harbor password",
                resp.status_code,
                self.check_url,
                who,
            )
            return "error"
        # RASTATIME 2026-10-06 - the legacy check names the reason; only a
        # wrong password counts towards the brake.  "no-show" (nothing on
        # air) and "not-host" (name is not a host of the running show) are
        # refusals without a password check - a DJ dialling in too early
        # must never end up blocked.  No header (older legacy) counts.
        reason = (resp.headers.get("x-rastatime-auth-reason") or "bad-password").strip().lower()
        if reason != "bad-password":
            logger.info("dj-auth: %s rejected (%s, not counted)", who, reason)
            return self._denied(source, user, address, reason)
        if allowed:
            logger.info("dj-auth: %s rejected (bad password; allowed address, not counted)", who)
        elif not self._throttle.first_in_window(address, self._fingerprint(user, password)):
            # RASTATIME 2026-12-06 (§23.147) - the same wrong password again
            # inside the window: neither the brake nor the firewall watcher
            # counts it (its pattern needs "(bad password)" right after the
            # address, this wording does not match)
            logger.info("dj-auth: %s rejected (bad password, repeated - not counted)", who)
        elif self._throttle.rejected(address):
            logger.warning(
                "dj-auth: %s rejected (bad password) - address blocked for "
                "%.0f min after %d rejections (brute-force brake)",
                who,
                self._throttle.block / 60,
                self._throttle.limit,
            )
        else:
            logger.info("dj-auth: %s rejected (bad password)", who)
        return self._denied(source, user, address, "bad-password")

    @property
    def throttle(self) -> RejectThrottle:
        return self._throttle

    @property
    def runs(self) -> RejectionRuns:
        return self._runs
