"""
RASTATIME 2026-12-29 - the start mark of a service in its error log.

NSSM appends everything a service writes to stderr to one file per
service (``logs/<service>-stderr.log``) and cuts it only at 10 MB.  What
lands there has no date of its own: a traceback of an uncaught exception,
the "--- Logging error ---" block of the logging module, the warnings of a
library.  A file that grows by a few hundred KB a month therefore shows
errors of months ago as if they were of today (finding 2026-12-29: old
database errors at the end of ``api-stderr.log`` read like a failed
restart).

Every Python service writes one line with date and time when it starts.
Everything above the last such line is from an earlier run.
"""

from __future__ import annotations

import os
import sys
from datetime import datetime
from typing import Optional, TextIO

MARK_PREFIX = "=== "
MARK_SUFFIX = " ==="


def start_mark_line(service: str, now: Optional[datetime] = None) -> str:
    """
    The line itself: service name, local date and time with the UTC offset,
    process id and version.  ASCII only - the error log of a service is
    written in the code page of the machine.
    """
    moment = (now or datetime.now()).astimezone()
    try:
        from . import VERSION  # noqa: PLC0415 - not importable from a bare source tree

        version = f", version {VERSION}"
    except Exception:  # pylint: disable=broad-exception-caught
        version = ""
    stamp = moment.strftime("%Y-%m-%d %H:%M:%S %z")
    return f"{MARK_PREFIX}{service} started {stamp} (pid {os.getpid()}{version}){MARK_SUFFIX}"


def write_start_mark(service: str, stream: Optional[TextIO] = None) -> None:
    """
    Write the start mark to stderr (or ``stream``).  Never raises: a service
    must not fail to start because its error log cannot be written.
    """
    try:
        target = stream if stream is not None else sys.stderr
        if target is None:  # pythonw / no console
            return
        target.write(start_mark_line(service) + "\n")
        target.flush()
    except Exception:  # pylint: disable=broad-exception-caught
        pass
