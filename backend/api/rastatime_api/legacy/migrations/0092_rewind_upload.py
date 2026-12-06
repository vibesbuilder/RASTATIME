# pylint: disable=invalid-name
#
# RASTATIME 2026-12-06 - ledger of the catch-up export to RASTAREWIND
# (operator Go 2026-12-06 for P2, ARCHITECTURE 23.151,
# docs/integration/RASTAREWIND_EXPORT.md):
#
#   cc_rewind_upload  (new)
#     one row per file delivered to the VPS inbox: path "<day>/<name>"
#     (relative to the inbox, unique), kind audio | meta | cues, size in
#     bytes, sha256 of what was sent (audio: of the file itself), uploaded_at.
#     RASTATIME-WORKER writes a row only after the whole sftp batch of an
#     hour succeeded and drops rows older than the window; the 24/7 copy
#     (23.150) reads it before it deletes an original while the export is on.
#
# The readers check the table first, so code and migration may come in any
# order.  Propel is not regenerated.

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
CREATE TABLE IF NOT EXISTS cc_rewind_upload (
    id SERIAL PRIMARY KEY,
    path VARCHAR(255) NOT NULL UNIQUE,
    kind VARCHAR(8) NOT NULL,
    size BIGINT NOT NULL,
    sha256 CHAR(64) NULL,
    uploaded_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT cc_rewind_upload_kind_check CHECK (kind IN ('audio', 'meta', 'cues'))
);
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0091_episode_regions"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="92",
                sql=UP,
            )
        )
    ]
