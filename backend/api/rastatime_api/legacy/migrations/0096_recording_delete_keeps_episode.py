# pylint: disable=invalid-name
#
# RASTATIME 2026-12-20 - operator Go 2026-12-20 (ARCHITECTURE 23.178):
#
#   cc_show_instances.file_id -> cc_files.id (cc_recorded_file_fkey)
#     ON DELETE CASCADE  ->  ON DELETE SET NULL
#
# The link points from an episode to its recording in the library (Copy Show
# Recordings into Library, 23.66).  Inherited from LibreTime with CASCADE:
# deleting the recording in the library deleted the episode itself, with its
# scheduled content, sections and archiving rows; the broadcast log kept its
# rows without an episode.  Now only the link is cleared, the episode stays in
# the calendar and in the history.
#
# DROP ... IF EXISTS + ADD, so the migration also runs on a database built from
# the updated schema.sql (which already has SET NULL).  The new constraint is
# checked against every row (cc_show_instances is small); lock_timeout makes a
# busy table fail the migration instead of blocking the playout - run it again.
# Propel needs no regeneration: it relies on the database for this rule.

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
ALTER TABLE cc_show_instances DROP CONSTRAINT IF EXISTS cc_recorded_file_fkey;
ALTER TABLE cc_show_instances
    ADD CONSTRAINT cc_recorded_file_fkey
    FOREIGN KEY (file_id) REFERENCES cc_files (id) ON DELETE SET NULL;
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0095_show_type_auto_flags"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="96",
                sql=UP,
            )
        )
    ]
