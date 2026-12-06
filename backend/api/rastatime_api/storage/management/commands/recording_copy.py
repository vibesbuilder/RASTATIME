"""
RASTATIME 2026-11-14 - copy finished show recordings to the folder set under
Settings -> Local Machine -> Show Recording -> "Copy finished recordings to";
since 2026-12-06 (§23.150) also the finished 24/7 hours to the folder set
under 24/7 Recording -> "Copy finished hours to", and both may delete the
original once its copy is verified.

Fired every two minutes by the Windows task RASTATIME-RecordingCopy (see
``scripts/recording-copy.ps1`` and
``infra/scripts/register-recording-copy.ps1``).  Prints one line per copied
or deleted file and per error (24/7 lines start with "24/7: "), nothing on
an idle run.

Exit codes: 0 = switched off, nothing to do or copied; 1 = a run reported
an error (target not reachable, a copy failed, an original could not be
deleted).
"""

from __future__ import annotations

from django.core.management.base import BaseCommand

from ... import recording_copy


class Command(BaseCommand):
    help = (
        "Copy finished show recordings and 24/7 hours to their configured second "
        "folder (once each), optionally deleting the verified originals."
    )

    def handle(self, *args, **options):
        states = recording_copy.run_all(log=self.stdout.write)
        if any(state.get("ok") is False for state in states):
            raise SystemExit(1)
