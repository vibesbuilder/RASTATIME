# pylint: disable=invalid-name
#
# RASTATIME 2026-12-16 - operator Go 2026-12-16 (ARCHITECTURE 23.166):
#
#   cc_show_types
#     + auto_own_production  BOOLEAN NOT NULL DEFAULT FALSE
#     + auto_record          BOOLEAN NOT NULL DEFAULT FALSE
#       choosing a type of its own accord under New Show / Edit Show ticks
#       "Own production" and / or "Record this show" (add-show.js; never
#       unticks).  Settings -> Show Types sets them per type and can give
#       every show of a type the own-production tick ("Apply own production").
#
# The readers check the columns first (information_schema / to_jsonb), so
# code and migration may come in any order.  Propel is not regenerated.

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
ALTER TABLE cc_show_types
    ADD COLUMN auto_own_production BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN auto_record BOOLEAN NOT NULL DEFAULT FALSE;
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0094_rewind_stats"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="95",
                sql=UP,
            )
        )
    ]
