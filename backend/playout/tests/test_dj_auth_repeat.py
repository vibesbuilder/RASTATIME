"""
RASTATIME 2026-12-06 (§23.147) - a wrong DJ password counts once per window.

An encoder that retries at once with the same wrong password (five
rejections in 2 s on 2026-11-21) set off the PLAYOUT brake and, through its
log lines, the firewall watcher.  The same wrong password of the same login
from the same address now counts once per brake window; different passwords
(a guesser) count as before.
"""

from __future__ import annotations

import logging
import re
from types import SimpleNamespace
from unittest.mock import MagicMock

from rastatime_playout.dj_auth import DjAuthenticator, RejectThrottle

ADDRESS = "203.0.113.45"
# the firewall watcher's pattern (infra/scripts/rt-firewall-watch.ps1, section 3)
WATCHER = re.compile(r"dj-auth: .* from (\S+) (accepted|rejected \(bad password\))")


class Clock:
    def __init__(self, start=1000.0):
        self.now = start

    def __call__(self):
        return self.now


def _auth(clock, limit=5):
    session = MagicMock()
    session.post.return_value = SimpleNamespace(
        status_code=401,
        headers={"icecast-auth-user": "0", "x-rastatime-auth-reason": "bad-password"},
    )
    throttle = RejectThrottle(limit=limit, window=600, block=900, clock=clock)
    return DjAuthenticator("http://web", session=session, throttle=throttle), throttle, session


def test_first_in_window_recognises_a_repetition_until_the_window_is_over():
    clock = Clock()
    t = RejectThrottle(window=600, clock=clock)
    assert t.first_in_window("a", b"x") is True
    clock.now += 10
    assert t.first_in_window("a", b"x") is False  # repetition
    assert t.first_in_window("a", b"y") is True  # another password
    assert t.first_in_window("b", b"x") is True  # another address
    clock.now += 595  # 605 s after the first sighting; a repetition does not extend it
    assert t.first_in_window("a", b"x") is True
    clock.now += 10
    assert t.first_in_window("a", b"x") is False


def test_stale_fingerprints_are_dropped():
    clock = Clock()
    t = RejectThrottle(window=600, clock=clock)
    t.first_in_window("a", b"x")
    t.first_in_window("b", b"y")
    clock.now += 601
    t.first_in_window("c", b"z")
    assert set(t._seen) == {"c"}  # pylint: disable=protected-access


def test_accept_and_unblock_forget_the_fingerprints():
    clock = Clock()
    t = RejectThrottle(window=600, clock=clock)
    t.first_in_window("a", b"x")
    t.accepted("a")
    assert t.first_in_window("a", b"x") is True
    t.unblock("a")
    assert t.first_in_window("a", b"x") is True


def test_encoder_retry_burst_counts_once_and_is_not_braked(caplog):
    clock = Clock()
    auth, throttle, session = _auth(clock)
    with caplog.at_level(logging.INFO):
        for _ in range(5):  # 2026-11-21: five rejections in about 2 s
            assert auth.check("show", "dj1", "old-password", ADDRESS) == "denied"
            clock.now += 0.4
    assert throttle.blocked_for(ADDRESS) == 0
    assert session.post.call_count == 5  # the web application is still asked every time
    lines = [r.getMessage() for r in caplog.records if "dj-auth:" in r.getMessage()]
    assert sum("rejected (bad password)" in m for m in lines) == 1
    assert sum("rejected (bad password, repeated - not counted)" in m for m in lines) == 4
    # the firewall watcher counts exactly the one counted line
    assert sum(1 for m in lines if WATCHER.search(m)) == 1


def test_different_passwords_are_still_braked():
    clock = Clock()
    auth, throttle, _ = _auth(clock)
    for i in range(5):
        auth.check("show", "dj1", f"guess-{i}", ADDRESS)
        clock.now += 1
    assert throttle.blocked_for(ADDRESS) > 0


def test_same_password_of_another_login_counts_separately():
    clock = Clock()
    auth, throttle, _ = _auth(clock, limit=2)
    auth.check("show", "dj1", "same", ADDRESS)
    auth.check("show", "dj2", "same", ADDRESS)
    assert throttle.blocked_for(ADDRESS) > 0


def test_a_stuck_encoder_counts_again_every_window():
    clock = Clock()
    auth, throttle, _ = _auth(clock, limit=2)
    auth.check("show", "dj1", "old", ADDRESS)
    clock.now += 300
    auth.check("show", "dj1", "old", ADDRESS)  # repetition
    assert throttle.blocked_for(ADDRESS) == 0
    clock.now += 301  # the window since the first sighting is over
    auth.check("show", "dj1", "old", ADDRESS)
    assert throttle.blocked_for(ADDRESS) == 0  # the first count fell out of the brake window
    assert throttle.snapshot()[0]["rejections_in_window"] == 1


def test_password_and_fingerprint_never_reach_the_log(caplog):
    clock = Clock()
    auth, throttle, _ = _auth(clock)
    secret = "s3cr3t-Passw0rd"
    with caplog.at_level(logging.DEBUG):
        auth.check("show", "dj1", secret, ADDRESS)
        auth.check("show", "dj1", secret, ADDRESS)
    fingerprint = auth._fingerprint("dj1", secret)  # pylint: disable=protected-access
    assert secret not in caplog.text
    assert fingerprint.hex() not in caplog.text
    assert secret not in repr(throttle.snapshot())


def test_fingerprint_key_differs_per_authenticator():
    a = DjAuthenticator("http://web", session=MagicMock())
    b = DjAuthenticator("http://web", session=MagicMock())
    assert a._fingerprint("dj", "pw") != b._fingerprint("dj", "pw")  # pylint: disable=protected-access
    assert a._fingerprint("dj", "pw") == a._fingerprint("dj", "pw")  # pylint: disable=protected-access
