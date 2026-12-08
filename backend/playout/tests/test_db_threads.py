"""RASTATIME 2026-12-08 - threads close their own database connections (db_threads)."""

from __future__ import annotations

import threading

import pytest
from rastatime_playout import db_threads


class _FakeConnections:
    """Stands in for django.db.connections: records which thread closed."""

    def __init__(self, fail: bool = False):
        self.closed_in: list[int] = []
        self.fail = fail

    def close_all(self):
        self.closed_in.append(threading.get_ident())
        if self.fail:
            raise RuntimeError("database gone")


@pytest.fixture()
def fake(monkeypatch):
    django_db = pytest.importorskip("django.db")
    conns = _FakeConnections()
    monkeypatch.setattr(django_db, "connections", conns)
    return conns


def _classes():
    # own subclasses: the process-wide Thread/Timer stay untouched
    class T(threading.Thread):
        run = threading.Thread.run

    class Tm(threading.Timer):
        run = threading.Timer.run

    return T, Tm


def test_thread_closes_its_connections_in_its_own_thread(fake):
    T, Tm = _classes()
    assert db_threads.install((T, Tm)) == 2
    seen = []
    t = T(target=lambda: seen.append(threading.get_ident()))
    t.start()
    t.join(5)
    assert seen and fake.closed_in == seen  # closed once, inside the worker thread


def test_timer_closes_after_its_function(fake):
    T, Tm = _classes()
    db_threads.install((T, Tm))
    order = []
    t = Tm(0.01, lambda: order.append("work"))
    t.start()
    t.join(5)
    assert order == ["work"]
    assert len(fake.closed_in) == 1 and fake.closed_in[0] != threading.get_ident()


def test_cancelled_timer_still_closes(fake):
    T, Tm = _classes()
    db_threads.install((T, Tm))
    t = Tm(10, lambda: None)
    t.start()
    t.cancel()
    t.join(5)
    assert len(fake.closed_in) == 1


def test_closes_when_the_work_raises(fake, monkeypatch):
    T, Tm = _classes()
    db_threads.install((T, Tm))
    monkeypatch.setattr(threading, "excepthook", lambda args: None)

    def boom():
        raise ValueError("work failed")

    t = T(target=boom)
    t.start()
    t.join(5)
    assert len(fake.closed_in) == 1


def test_close_failure_does_not_break_the_thread(monkeypatch):
    django_db = pytest.importorskip("django.db")
    monkeypatch.setattr(django_db, "connections", _FakeConnections(fail=True))
    T, Tm = _classes()
    db_threads.install((T, Tm))
    errors = []
    monkeypatch.setattr(threading, "excepthook", lambda args: errors.append(args))
    done = []
    t = T(target=lambda: done.append(1))
    t.start()
    t.join(5)
    assert done == [1] and errors == []


def test_install_twice_wraps_once(fake):
    T, Tm = _classes()
    assert db_threads.install((T, Tm)) == 2
    assert db_threads.install((T, Tm)) == 0
    t = T(target=lambda: None)
    t.start()
    t.join(5)
    assert len(fake.closed_in) == 1


def test_inherited_run_is_left_alone():
    class Sub(threading.Thread):  # no run of its own: nothing to wrap here
        pass

    assert db_threads.install((Sub,)) == 0
    assert "run" not in Sub.__dict__


def test_close_thread_connections_never_raises(monkeypatch):
    django_db = pytest.importorskip("django.db")
    monkeypatch.setattr(django_db, "connections", _FakeConnections(fail=True))
    db_threads.close_thread_connections()  # logged at debug, not raised


def test_main_installs_after_django_setup():
    # the hook sits right after the Django bootstrap, before any thread starts
    import inspect  # noqa: PLC0415

    from rastatime_playout import __main__ as main_mod  # noqa: PLC0415

    src = inspect.getsource(main_mod.main)
    setup = src.index("django_ok = _setup_django()")
    hook = src.index("close_db_at_thread_end()")
    first_thread = min(i for i in (src.find("Thread("), src.find(".start()")) if i >= 0)
    assert setup < hook < first_thread
