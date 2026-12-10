# pylint: disable=invalid-name
#
# RASTATIME 2026-12-10 - the listening figures of the catch-up player
# RASTAREWIND under Analytics -> Listen Again (operator Go 2026-12-10,
# storage option A; ARCHITECTURE 23.160, docs/integration/RASTAREWIND_EXPORT.md
# section 14):
#
#   cc_rewind_stats_day  (new)
#     one row per calendar day of the station: plays, seconds of audio
#     delivered, plays on a phone or tablet, listeners and visitors (devices
#     of that day - never to be added up over days).
#   cc_rewind_stats_episode  (new)
#     one row per (day of the plays, episode): show id and start of the
#     episode as the extract had them (no foreign keys - a deleted episode
#     keeps its figures), plays, seconds.
#
# RASTATIME-WORKER fetches outbox/stats.json with the hourly extract and
# replaces the rows of the days the file covers; older days stay, so the
# history grows beyond the 30 days of the file.  The plays by hour of the
# day (over the days of the file only) live in cc_pref rewind_stats_state.
#
# The readers check the tables first, so code and migration may come in any
# order.  Propel is not regenerated.

from django.db import migrations

from ._migrations import legacy_migration_factory

UP = """
SET LOCAL lock_timeout = '5s';
CREATE TABLE IF NOT EXISTS cc_rewind_stats_day (
    day DATE PRIMARY KEY,
    plays INTEGER NOT NULL DEFAULT 0,
    seconds BIGINT NOT NULL DEFAULT 0,
    mobile_plays INTEGER NOT NULL DEFAULT 0,
    listeners INTEGER NOT NULL DEFAULT 0,
    visitors INTEGER NOT NULL DEFAULT 0,
    fetched_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS cc_rewind_stats_episode (
    day DATE NOT NULL,
    episode_id INTEGER NOT NULL,
    show_id INTEGER NOT NULL,
    starts TIMESTAMPTZ NOT NULL,
    plays INTEGER NOT NULL DEFAULT 0,
    seconds BIGINT NOT NULL DEFAULT 0,
    PRIMARY KEY (day, episode_id)
);
CREATE INDEX IF NOT EXISTS cc_rewind_stats_episode_show_idx ON cc_rewind_stats_episode (show_id, day);
"""


class Migration(migrations.Migration):
    dependencies = [
        ("legacy", "0093_episode_region_history"),
    ]
    operations = [
        migrations.RunPython(
            code=legacy_migration_factory(
                target="94",
                sql=UP,
            )
        )
    ]
