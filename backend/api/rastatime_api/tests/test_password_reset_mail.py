"""
RASTATIME 2026-12-16 (§23.168) - the "Forgot your password?" mail over the
SMTP server of Settings -> Alerts: Api-Key only, the account's own address,
clear answers for the legacy login page.
"""

import json
from types import SimpleNamespace

import pytest
from django.conf import settings
from django.test import RequestFactory

from .. import password_reset_mail as prm

KEY = {"HTTP_AUTHORIZATION": "Api-Key " + str(settings.CONFIG.general.api_key)}
URL = "/api/v2/auth/password-reset-mail"
GOOD = {"user_id": 7, "subject": "Password Reset", "body": "Hi, the link: https://example.test/x"}


def _post(payload, **extra):
    body = payload if isinstance(payload, (bytes, str)) else json.dumps(payload)
    return RequestFactory().post(URL, data=body, content_type="application/json", **extra)


@pytest.fixture
def sent(monkeypatch):
    calls = []
    monkeypatch.setattr(
        prm, "_account_email", lambda uid: "person@example.test" if uid == 7 else ""
    )
    monkeypatch.setattr(
        prm,
        "_mail_settings",
        lambda: SimpleNamespace(smtp_host="smtp.example.test", mail_from="station@example.test"),
    )
    monkeypatch.setattr(
        prm, "_send", lambda s, subject, body, to: calls.append((subject, body, to))
    )
    return calls


def test_sends_to_the_account_address(sent):
    resp = prm.password_reset_mail(_post(GOOD, **KEY))
    assert resp.status_code == 200
    assert json.loads(resp.content) == {"ok": True}
    assert sent == [("Password Reset", GOOD["body"], "person@example.test")]


@pytest.mark.parametrize(
    "extra",
    [{}, {"HTTP_AUTHORIZATION": "Api-Key wrong"}, {"HTTP_AUTHORIZATION": "Api-Key"}],
)
def test_needs_the_api_key_even_on_loopback(sent, extra):
    resp = prm.password_reset_mail(_post(GOOD, REMOTE_ADDR="127.0.0.1", **extra))
    assert resp.status_code == 403
    assert sent == []


def test_get_is_refused(sent):
    resp = prm.password_reset_mail(RequestFactory().get(URL, **KEY))
    assert resp.status_code == 405


@pytest.mark.parametrize(
    "payload",
    [
        b"not json",
        [1, 2],
        {"subject": "s", "body": "b"},
        {"user_id": "x", "subject": "s", "body": "b"},
        {"user_id": 0, "subject": "s", "body": "b"},
        {"user_id": 7, "subject": "  ", "body": "b"},
        {"user_id": 7, "subject": "s", "body": " \n "},
    ],
)
def test_bad_requests(sent, payload):
    assert prm.password_reset_mail(_post(payload, **KEY)).status_code == 400
    assert sent == []


def test_subject_is_one_line_and_capped(sent):
    payload = dict(GOOD, subject="Reset\r\nBcc: someone@example.test " + "x" * 500)
    assert prm.password_reset_mail(_post(payload, **KEY)).status_code == 200
    subject = sent[0][0]
    assert "\n" not in subject and "\r" not in subject
    assert len(subject) == prm.SUBJECT_MAX


def test_account_without_address(sent):
    resp = prm.password_reset_mail(_post(dict(GOOD, user_id=8), **KEY))
    assert resp.status_code == 422
    assert json.loads(resp.content) == {"error": "no-email"}
    assert sent == []


@pytest.mark.parametrize("host,sender", [("", "station@example.test"), ("smtp.example.test", "")])
def test_smtp_not_configured(sent, monkeypatch, host, sender):
    monkeypatch.setattr(
        prm, "_mail_settings", lambda: SimpleNamespace(smtp_host=host, mail_from=sender)
    )
    resp = prm.password_reset_mail(_post(GOOD, **KEY))
    assert resp.status_code == 503
    assert json.loads(resp.content) == {"error": "not-configured"}
    assert sent == []


def test_send_failure_is_502_without_the_address_in_the_log(sent, monkeypatch, caplog):
    def boom(*_args):
        raise OSError("refused person@example.test")

    monkeypatch.setattr(prm, "_send", boom)
    resp = prm.password_reset_mail(_post(GOOD, **KEY))
    assert resp.status_code == 502
    assert json.loads(resp.content) == {"error": "send-failed"}
    assert "person@example.test" not in caplog.text
