# pylint: disable=invalid-name
#
# RASTATIME 2026-12-06 - sections (chapters) of an archived episode, sent to
# cba.media as "regions" (operator Go 2026-12-06, option B, ARCHITECTURE
# 23.149):
#
#   cc_episode_region  (new)
#     one row per section of an episode (show instance): start / end in
#     seconds of the recording, type music | spokenword, licence (a CBA
#     licence key), title, author, description; edited in the calendar's
#     "Archive Online" dialog, prefilled from the broadcast log.
#   cc_episode
#     + regions_saved_at  TIMESTAMPTZ NULL - set when someone saved the
#       sections (also an empty list = "send none"); NULL = never saved, the
#       automatic upload may take them from the broadcast log
#     + remove_copyright  BOOLEAN - "Remove copyrighted music from download
#       and RSS" (meta remove_copyright_regions)
#   cc_show_archiving
#     + log_regions  BOOLEAN - Edit Show -> Archiving -> "Sections from the
#       broadcast log" for episodes nobody edited
#   cc_cba_upload
#     + regions_sent    INTEGER NULL      - how many sections went along
#     + regions_source  VARCHAR(8) NULL   - 'saved' or 'log'
#
# The readers check table and columns first, so code and migration may come
# in any order.  Propel is not regenerated.

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
CREATE TABLE IF NOT EXISTS cc_episode_region (
    id SERIAL PRIMARY KEY,
    instance_id INTEGER NOT NULL REFERENCES cc_show_instances (id) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    start_sec NUMERIC(10, 3) NOT NULL,
    end_sec NUMERIC(10, 3) NOT NULL,
    type VARCHAR(16) NOT NULL,
    license VARCHAR(32) NOT NULL DEFAULT '',
    title VARCHAR(255) NOT NULL DEFAULT '',
    author VARCHAR(255) NOT NULL DEFAULT '',
    description VARCHAR(1000) NOT NULL DEFAULT '',
    CONSTRAINT cc_episode_region_type_check CHECK (type IN ('music', 'spokenword')),
    CONSTRAINT cc_episode_region_time_check CHECK (start_sec >= 0 AND end_sec > start_sec)
);
CREATE INDEX IF NOT EXISTS cc_episode_region_instance_idx ON cc_episode_region (instance_id, position);
ALTER TABLE cc_episode
    ADD COLUMN regions_saved_at TIMESTAMPTZ NULL,
    ADD COLUMN remove_copyright BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE cc_show_archiving
    ADD COLUMN log_regions BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE cc_cba_upload
    ADD COLUMN regions_sent INTEGER NULL,
    ADD COLUMN regions_source VARCHAR(8) NULL;
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0090_show_type_colors_link_mail"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="91",
                sql=UP,
            )
        )
    ]
