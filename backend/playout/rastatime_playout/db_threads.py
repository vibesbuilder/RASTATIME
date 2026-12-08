"""
RASTATIME 2026-12-08 - every thread closes its own database connections when it ends.

Django keeps one connection per thread (the connection handler is
thread-local).  PLAYOUT starts many short-lived threads: a
``threading.Timer`` per scheduled start, stop and queue-ahead, the live
text and ICY metadata pushes, TuneIn, the alerts, and one thread per
request of the source switcher's HTTP listener (DJ logins and harbor
events).  A thread that read ``cc_pref`` through the ORM left its
connection open after it ended: the ``DatabaseWrapper`` sits in a
reference cycle, so only Python's cyclic garbage collector closed it,
minutes or hours later.  On 2026-12-08 PLAYOUT held 19 to 31 of the 97
connections the database role may open (the oldest idle for eight
hours), and a burst of library cover requests filled the rest -
``legacy.log``: "remaining connection slots are reserved for roles with
the SUPERUSER attribute".

``install()`` wraps ``threading.Thread.run`` and ``threading.Timer.run``
once at start-up.  After the thread's own work ``connections.close_all()``
closes the connections THIS thread opened: the handler is thread-local,
so other threads keep theirs, and a thread that never touched the
database costs nothing (only initialised connections are closed).
Long-lived threads keep their one connection for as long as they run, as
before.  Subclasses that override ``run`` themselves (the stats
collector, the recording retention) are long-lived and not wrapped.
"""

from __future__ import annotations

import functools
import logging
import threading
from collections.abc import Callable, Iterable

logger = logging.getLogger(__name__)

# marks a run method that already closes the connections (install twice = once)
_MARK = "_rastatime_closes_db_connections"


def close_thread_connections() -> None:
    """Close the database connections the calling thread opened; never raises."""
    try:
        from django.db import connections  # noqa: PLC0415

        connections.close_all()
    except Exception as exc:  # pylint: disable=broad-exception-caught
        # a thread's end must not fail because of the database
        logger.debug("db_threads: closing this thread's connections failed: %s", exc)


def _closing(run: Callable[..., object]) -> Callable[..., object]:
    @functools.wraps(run)
    def run_then_close(self, *args, **kwargs):
        try:
            return run(self, *args, **kwargs)
        finally:
            close_thread_connections()

    setattr(run_then_close, _MARK, True)
    return run_then_close


def install(classes: Iterable[type] = (threading.Thread, threading.Timer)) -> int:
    """
    Make every thread of these classes close its connections when ``run`` ends.

    Call once, after Django is set up and before threads start (a thread
    already inside ``run`` keeps the old method).  Returns how many classes
    were changed; a second call changes nothing.  Tests pass their own
    subclasses so the process-wide classes stay untouched.
    """
    changed = 0
    for cls in classes:
        run = cls.__dict__.get("run")
        if run is None or getattr(run, _MARK, False):
            continue
        cls.run = _closing(run)
        changed += 1
    if changed:
        logger.info("db_threads: threads close their database connections when they end.")
    return changed
