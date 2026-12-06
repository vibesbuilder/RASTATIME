# pylint: disable=invalid-name
#
# RASTATIME 2026-12-06 - the sections of an archived episode in step with the
# broadcast log (operator Go 2026-12-06 for P3 B, ARCHITECTURE 23.153): the
# music sections ARE history rows.
#
#   cc_playout_history
#     + by_hand  BOOLEAN - the row was typed in by a person (history editor,
#       Archive Online dialog), not written by the playout; such a row
#       without a file counts as music, a playout row without a file (live,
#       line-in, webstream, a deleted file) stays unknown.  Existing rows:
#       FALSE (on the reference machine every row without a file came from
#       the playout - all carry its "showname").
#   cc_episode_region
#     + history_id  INTEGER NULL -> cc_playout_history ON DELETE CASCADE:
#       set = what the log has no field for, per music row of the episode
#       (hidden = "not a chapter", licence, description); start / end then
#       stay NULL - the times are the history row's.  NULL = a free
#       (spoken-word) section as before.
#     + hidden  BOOLEAN - the music row is no chapter (the history row stays)
#     start_sec / end_sec may be NULL now, the time check covers both kinds;
#     one override per (history row, episode).
#   indexes for the lookups of the dialog: history rows by start, metadata
#   by history row (also the cascade from a deleted history row).
#
# The readers check the columns first, so code and migration may come in any
# order.  Propel is not regenerated (it ignores the new column).

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
ALTER TABLE cc_playout_history
    ADD COLUMN by_hand BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE cc_episode_region
    ADD COLUMN history_id INTEGER NULL REFERENCES cc_playout_history (id) ON DELETE CASCADE,
    ADD COLUMN hidden BOOLEAN NOT NULL DEFAULT FALSE,
    ALTER COLUMN start_sec DROP NOT NULL,
    ALTER COLUMN end_sec DROP NOT NULL,
    DROP CONSTRAINT cc_episode_region_time_check;
ALTER TABLE cc_episode_region
    ADD CONSTRAINT cc_episode_region_time_check CHECK (
        CASE WHEN history_id IS NULL
             THEN start_sec IS NOT NULL AND end_sec IS NOT NULL AND start_sec >= 0 AND end_sec > start_sec
             ELSE start_sec IS NULL AND end_sec IS NULL
        END);
CREATE UNIQUE INDEX IF NOT EXISTS cc_episode_region_history_idx
    ON cc_episode_region (history_id, instance_id) WHERE history_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS cc_playout_history_starts_idx ON cc_playout_history (starts);
CREATE INDEX IF NOT EXISTS cc_playout_history_metadata_history_idx ON cc_playout_history_metadata (history_id);
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0092_rewind_upload"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="93",
                sql=UP,
            )
        )
    ]
