from datetime import UTC, datetime
from zoneinfo import ZoneInfo

import pytest
from rastatime_shared import recording_segments as rs

BERLIN = ZoneInfo("Europe/Berlin")


def epoch(text: str) -> int:
    return int(datetime.fromisoformat(text).timestamp())


def plan_of(*pairs):
    return tuple(rs.Change(epoch(at), minutes) for at, minutes in pairs)


def test_no_plan_is_the_full_hour():
    assert rs.parse_plan("") == ()
    assert rs.minutes_at((), 1_800_000_000) == 60
    assert rs.desired_minutes(()) == 60
    assert rs.liquidsoap_values(()) == (60.0, 0.0, 0.0)


def test_plan_round_trip_and_bad_entries_are_left_out():
    text = (
        '[{"from": "2026-12-17T15:00:00Z", "minutes": 15},'
        ' {"from": "2026-12-17T15:30:00Z", "minutes": 30},'  # not a full hour
        ' {"from": "2026-12-18T09:00:00Z", "minutes": 20},'  # no such interval
        ' {"from": "nonsense", "minutes": 10}, "x",'
        ' {"from": "2026-12-18T10:00:00+00:00", "minutes": "10"}]'
    )
    plan = rs.parse_plan(text)
    assert plan == plan_of(("2026-12-17T15:00:00+00:00", 15), ("2026-12-18T10:00:00+00:00", 10))
    assert rs.parse_plan(rs.dump_plan(plan)) == plan
    assert rs.dump_plan(plan).startswith('[{"from":"2026-12-17T15:00:00Z","minutes":15}')
    assert rs.parse_plan("{not json") == ()
    assert rs.parse_plan('{"from": 1}') == ()


def test_minutes_and_segment_start_follow_the_plan():
    plan = plan_of(("2026-12-17T15:00:00+00:00", 15))
    before = epoch("2026-12-17T14:59:59+00:00")
    after = epoch("2026-12-17T15:20:00+00:00")
    assert rs.minutes_at(plan, before) == 60
    assert rs.segment_start(plan, before) == epoch("2026-12-17T14:00:00+00:00")
    assert rs.minutes_at(plan, after) == 15
    assert rs.segment_start(plan, after) == epoch("2026-12-17T15:15:00+00:00")
    assert rs.segment_start(plan, epoch("2026-12-17T15:00:00+00:00")) == epoch(
        "2026-12-17T15:00:00+00:00"
    )


@pytest.mark.parametrize(
    "now, expected",
    [
        ("2026-12-17T14:23:00+00:00", "2026-12-17T15:00:00+00:00"),
        ("2026-12-17T14:50:00+00:00", "2026-12-17T15:00:00+00:00"),
        ("2026-12-17T14:50:01+00:00", "2026-12-17T16:00:00+00:00"),
        ("2026-12-17T14:59:00+00:00", "2026-12-17T16:00:00+00:00"),
        ("2026-12-17T15:00:00+00:00", "2026-12-17T16:00:00+00:00"),
    ],
)
def test_a_change_waits_for_a_full_hour_at_least_ten_minutes_ahead(now, expected):
    assert rs.effective_at(epoch(now)) == epoch(expected)


def test_with_change_appends_replaces_and_reverts():
    now = epoch("2026-12-17T14:23:00+00:00")
    plan = rs.with_change((), 15, now)
    assert plan == plan_of(("2026-12-17T15:00:00+00:00", 15))
    assert rs.desired_minutes(plan) == 15
    assert rs.minutes_at(plan, now) == 60  # still the full hour until 15:00
    at = float(epoch("2026-12-17T15:00:00+00:00"))
    assert rs.liquidsoap_values(plan) == (60.0, 15.0, at)
    # chosen again before it took effect: the pending change is replaced
    assert rs.with_change(plan, 10, now + 60) == plan_of(("2026-12-17T15:00:00+00:00", 10))
    # back to the interval in force: nothing pending any more
    assert rs.with_change(plan, 60, now + 60) == ()
    # same value again: unchanged
    assert rs.with_change(plan, 15, now + 60) == plan
    later = epoch("2026-12-17T16:10:00+00:00")
    # the same values after the change took effect: nothing to push
    assert rs.liquidsoap_values(plan) == (60.0, 15.0, at)
    assert rs.liquidsoap_values(rs.with_change(plan, 10, later)) == (
        15.0,
        10.0,
        float(epoch("2026-12-17T17:00:00+00:00")),
    )
    assert rs.with_change(plan, 15, later) == plan


def test_with_change_refuses_other_intervals():
    with pytest.raises(ValueError):
        rs.with_change((), 20, 0)


def test_old_entries_go_but_the_one_in_force_stays():
    plan = plan_of(
        ("2026-01-01T00:00:00+00:00", 15),
        ("2026-02-01T00:00:00+00:00", 30),
        ("2026-03-01T00:00:00+00:00", 10),
    )
    now = epoch("2026-12-17T14:23:00+00:00")
    pruned = rs.with_change(plan, 10, now)
    assert pruned == plan_of(("2026-03-01T00:00:00+00:00", 10))
    assert rs.minutes_at(pruned, now) == 10


def test_at_most_fifty_entries():
    start = epoch("2026-12-01T00:00:00+00:00")
    plan = tuple(rs.Change(start + i * 3600, 15 if i % 2 else 30) for i in range(60))
    now = start + 60 * 3600
    kept = rs.with_change(plan, 10, now)
    assert len(kept) == rs.KEEP_ENTRIES
    assert kept[-1].minutes == 10


def test_names_and_wall_clock():
    assert rs.base_name(datetime(2026, 12, 17, 14, 0)) == "2026-12-17 14-00"
    assert rs.base_name(datetime(2026, 12, 17, 9, 45)) == "2026-12-17 09-45"
    assert rs.wall_segment_start(datetime(2026, 12, 17, 14, 37, 12), 15) == datetime(
        2026, 12, 17, 14, 30
    )
    assert rs.wall_segment_start(datetime(2026, 12, 17, 14, 37, 12), 10) == datetime(
        2026, 12, 17, 14, 30
    )
    assert rs.wall_segment_start(datetime(2026, 12, 17, 14, 37, 12), 60) == datetime(
        2026, 12, 17, 14, 0
    )


def test_wall_end_uses_the_interval_at_the_start():
    plan = plan_of(("2026-12-17T14:00:00+00:00", 15))  # 15:00 in Vienna
    assert rs.wall_end(datetime(2026, 12, 17, 14, 0), plan, BERLIN) == datetime(2026, 12, 17, 15, 0)
    assert rs.wall_end(datetime(2026, 12, 17, 15, 0), plan, BERLIN) == datetime(
        2026, 12, 17, 15, 15
    )
    assert rs.wall_end(datetime(2026, 12, 17, 15, 45), plan, BERLIN) == datetime(
        2026, 12, 17, 16, 0
    )


def test_clock_changes():
    # autumn: 02:00 repeats; fold 0 = the first pass (CEST)
    assert rs.wall_epoch(datetime(2026, 10, 25, 2, 15), BERLIN) == epoch(
        "2026-10-25T00:15:00+00:00"
    )
    # spring: 02:00 does not exist; the full hour is the instant the clock jumped
    assert rs.wall_epoch(datetime(2026, 3, 29, 2, 0), BERLIN) == epoch("2026-03-29T01:00:00+00:00")
    assert datetime.fromtimestamp(rs.effective_at(0), tz=UTC).minute == 0
