"""RASTATIME 2026-12-02 (§23.144) - external mount points and relay agents in the listener statistics."""

import json
from datetime import datetime
from unittest.mock import Mock

import pytest
from rastatime_playout.history.stats import (
    ExternalMount,
    MountedOutput,
    StatsCollector,
    external_listeners,
    external_mount,
    external_mounts_from_pref,
    relay_agents_from_pref,
    status_from_exception,
)

WHEN = datetime(2026, 12, 2, 13, 20, 0)

LOCAL_STATS = b"""<?xml version="1.0"?>
<icestats><source mount="/live"><listeners>6</listeners></source></icestats>"""

# Icecast 2.5 writes the client fields in lower case
LISTCLIENTS_25 = b"""<?xml version="1.0"?>
<icestats><source mount="/live">
<listener id="1"><ip>127.0.0.1</ip><useragent>Liquidsoap/2.4.0 (Unix; OCaml 4.14.2)</useragent></listener>
<listener id="2"><ip>127.0.0.1</ip><useragent>ExampleRelay/1.0</useragent></listener>
<listener id="3"><ip>127.0.0.1</ip><useragent>MonitorClient 3.0</useragent></listener>
<listener id="4"><ip>127.0.0.1</ip><useragent>MonitorClient 3.0</useragent></listener>
<listener id="5"><ip>127.0.0.1</ip><useragent>Mozilla/5.0</useragent></listener>
<listener id="6"><ip>127.0.0.1</ip><useragent>VLC/3.0.21</useragent></listener>
</source></icestats>"""

# Icecast 2.4 writes them capitalised
LISTCLIENTS_24 = b"""<?xml version="1.0"?>
<icestats><source mount="/live"><Listeners>2</Listeners>
<listener id="1"><IP>127.0.0.1</IP><UserAgent>Liquidsoap/2.4.0</UserAgent><Connected>10</Connected></listener>
<listener id="2"><IP>127.0.0.1</IP><UserAgent>VLC/3.0.21</UserAgent><Connected>9</Connected></listener>
</source></icestats>"""

NOWPLAYING = {
    "station": {
        "shortcode": "example",
        "mounts": [
            {
                "name": "/example_192",
                "path": "/example_192",
                "listeners": {"total": 3, "unique": 2, "current": 3},
            },
            {
                "name": "/example",
                "path": "/example",
                "listeners": {"total": 9, "unique": 8, "current": 9},
            },
        ],
    },
    "listeners": {"total": 12, "unique": 10, "current": 12},
}

AZURA_1 = "https://radio.example.org/listen/example/example"
AZURA_2 = "https://radio.example.org/listen/example/example_192"
API = "https://radio.example.org/api/nowplaying/example"


def local_output() -> MountedOutput:
    return MountedOutput(
        mount="live", host="127.0.0.1", port=8000, admin_password="secret", stream_id=1
    )


def pushed(client: Mock) -> list[dict]:
    assert client.push_stream_stats.call_count == 1
    return client.push_stream_stats.call_args.args[0]


def statuses(client: Mock) -> dict:
    out = {}
    for c in client.update_stream_setting_table.call_args_list:
        out.update(c.args[0])
    return out


# -- addresses -----------------------------------------------------------------


def test_azuracast_address():
    m = external_mount(AZURA_1, "azuracast", 1)
    assert m == ExternalMount(
        AZURA_1, "azuracast", "radio.example.org/example", API, "/example", "ext1"
    )


def test_azuracast_address_must_be_a_listen_url():
    assert external_mount("https://radio.example.org/public/example", "azuracast", 1) is None
    assert external_mount("https://radio.example.org/listen/example", "azuracast", 1) is None


def test_icecast_and_shoutcast_addresses():
    ice = external_mount("http://stream.example.org:8000/live.mp3", "icecast", 2)
    assert (ice.name, ice.stats_url, ice.key, ice.status_id) == (
        "stream.example.org:8000/live.mp3",
        "http://stream.example.org:8000/status-json.xsl",
        "/live.mp3",
        "ext2",
    )
    assert external_mount("http://stream.example.org:8000/", "icecast", 1) is None
    sc = external_mount("http://sc.example.org:8010/", "shoutcast", 3)
    assert (sc.name, sc.stats_url, sc.key) == (
        "sc.example.org:8010/",
        "http://sc.example.org:8010/statistics?json=1",
        "/",
    )


def test_addresses_refused():
    assert external_mount("ftp://radio.example.org/listen/a/b", "azuracast", 1) is None
    assert external_mount("https://user:pw@radio.example.org/listen/a/b", "azuracast", 1) is None
    assert external_mount("https://radio.example.org:99999/live", "icecast", 1) is None
    assert external_mount(AZURA_1, "unknown", 1) is None


def test_pref_keeps_the_position_as_status_id():
    raw = json.dumps(
        [
            {"url": AZURA_1, "type": "azuracast", "enabled": False},
            {"url": AZURA_2, "type": "AzuraCast", "enabled": True},
            {"url": "https://radio.example.org/nope", "type": "azuracast"},
        ]
    )
    mounts = external_mounts_from_pref(raw)
    assert [(m.name, m.status_id) for m in mounts] == [("radio.example.org/example_192", "ext2")]


def test_pref_broken_or_empty():
    assert external_mounts_from_pref(None) == []
    assert external_mounts_from_pref("") == []
    assert external_mounts_from_pref("{not json") == []
    assert external_mounts_from_pref('{"url": "x"}') == []


def test_relay_agents():
    assert relay_agents_from_pref(None) == []
    assert relay_agents_from_pref(" Liquidsoap \r\nExampleRelay,, MonitorClient\n") == [
        "Liquidsoap",
        "ExampleRelay",
        "MonitorClient",
    ]
    assert len(relay_agents_from_pref("\n".join(f"a{i}" for i in range(30)))) == 20


# -- answers -------------------------------------------------------------------------


def test_listeners_azuracast_counts_connections():
    assert external_listeners("azuracast", NOWPLAYING, "/example") == 9
    assert external_listeners("azuracast", NOWPLAYING, "/example_192") == 3
    assert external_listeners("azuracast", NOWPLAYING, "/other") is None


def test_listeners_icecast_single_and_list():
    one = {"icestats": {"source": {"listenurl": "http://internal:8000/live.mp3", "listeners": 4}}}
    assert external_listeners("icecast", one, "/live.mp3") == 4
    many = {
        "icestats": {
            "source": [
                {"listenurl": "http://h/a", "listeners": 1},
                {"listenurl": "http://h/b", "listeners": 2},
            ]
        }
    }
    assert external_listeners("icecast", many, "/b") == 2
    assert external_listeners("icecast", {"icestats": {}}, "/b") is None


def test_listeners_shoutcast():
    single = {"streams": [{"streampath": "/stream", "currentlisteners": 5}]}
    assert external_listeners("shoutcast", single, "/stream") == 5
    assert external_listeners("shoutcast", single, "/") == 5
    two = {
        "streams": [
            {"streampath": "/a", "currentlisteners": 1},
            {"streampath": "/b", "currentlisteners": 2},
        ]
    }
    assert external_listeners("shoutcast", two, "/") is None


def test_listeners_not_an_object():
    with pytest.raises(ValueError):
        external_listeners("azuracast", [1, 2], "/example")


def test_status_of_a_json_error_is_invalid():
    assert status_from_exception(ValueError("Expecting value"), WHEN).startswith(
        "invalid|2026-12-02 13:20:00|"
    )


# -- relays on the local mount -------------------------------------------------------------


def test_relays_not_counted(requests_mock):
    requests_mock.get("http://127.0.0.1:8000/admin/stats.xml", content=LOCAL_STATS)
    clients = requests_mock.get("http://127.0.0.1:8000/admin/listclients", content=LISTCLIENTS_25)
    client = Mock()
    StatsCollector(client).collect(
        [local_output()],
        relay_agents=["liquidsoap", "ExampleRelay", "MonitorClient"],
        _timestamp=WHEN,
    )
    assert pushed(client) == [
        {"timestamp": "2026-12-02 13:20:00", "num_listeners": 2, "mount_name": "live"}
    ]
    assert clients.last_request.qs == {"mount": ["/live"]}
    assert clients.last_request.headers["Authorization"].startswith("Basic ")


def test_relays_icecast_24(requests_mock):
    requests_mock.get(
        "http://127.0.0.1:8000/admin/stats.xml",
        content=b'<icestats><source mount="/live"><listeners>2</listeners></source></icestats>',
    )
    requests_mock.get("http://127.0.0.1:8000/admin/listclients", content=LISTCLIENTS_24)
    client = Mock()
    StatsCollector(client).collect([local_output()], relay_agents=["Liquidsoap"], _timestamp=WHEN)
    assert pushed(client)[0]["num_listeners"] == 1


def test_no_agents_no_client_list(requests_mock):
    requests_mock.get("http://127.0.0.1:8000/admin/stats.xml", content=LOCAL_STATS)
    clients = requests_mock.get("http://127.0.0.1:8000/admin/listclients", content=LISTCLIENTS_25)
    client = Mock()
    StatsCollector(client).collect([local_output()], relay_agents=[], _timestamp=WHEN)
    assert pushed(client)[0]["num_listeners"] == 6
    assert clients.call_count == 0


def test_client_list_unreadable_keeps_the_raw_count(requests_mock):
    requests_mock.get("http://127.0.0.1:8000/admin/stats.xml", content=LOCAL_STATS)
    requests_mock.get("http://127.0.0.1:8000/admin/listclients", status_code=500)
    client = Mock()
    StatsCollector(client).collect([local_output()], relay_agents=["Liquidsoap"], _timestamp=WHEN)
    assert pushed(client)[0]["num_listeners"] == 6


def test_never_below_zero(requests_mock):
    # stats.xml and the client list are two moments: a relay may have joined in between
    requests_mock.get(
        "http://127.0.0.1:8000/admin/stats.xml",
        content=b'<icestats><source mount="/live"><listeners>1</listeners></source></icestats>',
    )
    requests_mock.get("http://127.0.0.1:8000/admin/listclients", content=LISTCLIENTS_25)
    client = Mock()
    StatsCollector(client).collect(
        [local_output()],
        relay_agents=["Liquidsoap", "ExampleRelay", "MonitorClient"],
        _timestamp=WHEN,
    )
    assert pushed(client)[0]["num_listeners"] == 0


# -- external mount points ----------------------------------------------------------------------


def test_external_mounts_one_request_same_timestamp(requests_mock):
    requests_mock.get("http://127.0.0.1:8000/admin/stats.xml", content=LOCAL_STATS)
    api = requests_mock.get(API, json=NOWPLAYING)
    client = Mock()
    external = [external_mount(AZURA_1, "azuracast", 1), external_mount(AZURA_2, "azuracast", 2)]
    StatsCollector(client).collect([local_output()], external=external, _timestamp=WHEN)
    rows = pushed(client)
    assert rows == [
        {"timestamp": "2026-12-02 13:20:00", "num_listeners": 6, "mount_name": "live"},
        {
            "timestamp": "2026-12-02 13:20:00",
            "num_listeners": 9,
            "mount_name": "radio.example.org/example",
        },
        {
            "timestamp": "2026-12-02 13:20:00",
            "num_listeners": 3,
            "mount_name": "radio.example.org/example_192",
        },
    ]
    assert api.call_count == 1
    assert api.last_request.headers["User-Agent"] == "RASTATIME listener statistics"
    assert statuses(client) == {1: "OK", "ext1": "OK", "ext2": "OK"}


def test_external_server_down(requests_mock):
    requests_mock.get("http://127.0.0.1:8000/admin/stats.xml", content=LOCAL_STATS)
    api = requests_mock.get(API, status_code=503)
    client = Mock()
    external = [external_mount(AZURA_1, "azuracast", 1), external_mount(AZURA_2, "azuracast", 2)]
    StatsCollector(client).collect([local_output()], external=external, _timestamp=WHEN)
    assert [r["mount_name"] for r in pushed(client)] == ["live"]
    st = statuses(client)
    assert st["ext1"].startswith("http|2026-12-02 13:20:00|") and st["ext2"].startswith("http|")
    assert api.call_count == 1


def test_external_answer_not_json(requests_mock):
    requests_mock.get(API, text="<html>maintenance</html>")
    client = Mock()
    StatsCollector(client).collect(
        [], external=[external_mount(AZURA_1, "azuracast", 1)], _timestamp=WHEN
    )
    assert statuses(client)["ext1"].startswith("invalid|")
    client.push_stream_stats.assert_not_called()


def test_external_answer_of_another_shape(requests_mock):
    requests_mock.get(API, json={"station": {"mounts": [{"path": "/example", "listeners": 5}]}})
    client = Mock()
    StatsCollector(client).collect(
        [], external=[external_mount(AZURA_1, "azuracast", 1)], _timestamp=WHEN
    )
    assert statuses(client)["ext1"].startswith("invalid|")


def test_external_mount_not_listed(requests_mock):
    requests_mock.get(API, json=NOWPLAYING)
    client = Mock()
    gone = external_mount("https://radio.example.org/listen/example/gone", "azuracast", 1)
    StatsCollector(client).collect([], external=[gone], _timestamp=WHEN)
    assert statuses(client) == {"ext1": "missing|2026-12-02 13:20:00|/gone"}
    client.push_stream_stats.assert_not_called()


def test_external_status_reported_once_per_change(requests_mock):
    requests_mock.get(API, json=NOWPLAYING)
    client = Mock()
    collector = StatsCollector(client)
    external = [external_mount(AZURA_1, "azuracast", 1)]
    collector.collect([], external=external, _timestamp=WHEN)
    collector.collect([], external=external, _timestamp=WHEN)
    assert client.update_stream_setting_table.call_count == 1
