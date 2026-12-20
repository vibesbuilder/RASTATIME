# pylint: disable=invalid-name
#
# RASTATIME 2026-12-20 - operator request 2026-12-20 (ARCHITECTURE 23.180):
#
#   cc_show_types
#     + category_required  BOOLEAN NOT NULL DEFAULT TRUE
#       while "Category" is a required field (Settings -> General ->
#       Add/Edit Show), a show of a type with FALSE may be saved without a
#       category (New Show, Edit Show, show import).  TRUE keeps today's
#       rule, so nothing changes until a type is unticked under Settings ->
#       Show Types.
#
# The readers check the column first (information_schema / to_jsonb), so
# code and migration may come in any order.  Propel is not regenerated.

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
ALTER TABLE cc_show_types
    ADD COLUMN IF NOT EXISTS category_required BOOLEAN NOT NULL DEFAULT TRUE;
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0096_recording_delete_keeps_episode"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="97",
                sql=UP,
            )
        )
    ]
