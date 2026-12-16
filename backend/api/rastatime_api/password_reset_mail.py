"""
RASTATIME 2026-12-16 (operator Go, §23.168) - the "Forgot your password?"
mail goes out over the SMTP server of Settings -> Alerts (the sender the
alerts and the CBA link mail use: STARTTLS/SSL, login, certifi).  PHP
mail() reached for localhost:25, where no mail server runs, and the page
ended with HTTP 500.

The legacy login page builds the text (its language, the token link) and
posts it here.  The mail goes only to the e-mail address stored on the
account - never to an address the caller names.  Api-Key only (the legacy
PHP sends it on 127.0.0.1:8765); a loopback call without the key is
refused too, unlike internal_only().
"""

from __future__ import annotations

import json
import logging

from django.http import HttpRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from rastatime_api.permissions import check_authorization_header

logger = logging.getLogger(__name__)

SUBJECT_MAX = 200
BODY_MAX = 4000


def _account_email(user_id: int) -> str:
    from rastatime_api.core.models import User  # noqa: PLC0415 - lazy, like the other plain views

    value = User.objects.filter(pk=user_id).values_list("email", flat=True).first()
    return str(value or "").strip()


def _mail_settings():
    from rastatime_api.core.alert_watchdog import read_alert_settings  # noqa: PLC0415

    return read_alert_settings()


def _send(settings, subject: str, body: str, recipient: str) -> None:
    from rastatime_shared.alerts import send_mail  # noqa: PLC0415

    send_mail(settings, subject, body, recipients=[recipient])


@csrf_exempt
@require_http_methods(["POST"])
def password_reset_mail(request: HttpRequest) -> JsonResponse:
    """
    POST {"user_id": int, "subject": str, "body": str}.  Answers 200
    {"ok": true}; 403 without the Api-Key; 400 bad request; 422
    {"error": "no-email"} when the account has no address; 503
    {"error": "not-configured"} without SMTP server or sender; 502
    {"error": "send-failed"} when the server refused or could not be reached.
    """
    if not check_authorization_header(request):
        return JsonResponse({"error": "api key required"}, status=403)
    try:
        data = json.loads(request.body or b"{}")
        user_id = int(data.get("user_id"))
    except (ValueError, TypeError, AttributeError):
        return JsonResponse({"error": "user_id, subject and body expected"}, status=400)
    # one line, no header injection; EmailMessage would refuse CR/LF anyway
    subject = " ".join(str(data.get("subject") or "").split())[:SUBJECT_MAX]
    body = str(data.get("body") or "")[:BODY_MAX]
    if user_id <= 0 or not subject or not body.strip():
        return JsonResponse({"error": "user_id, subject and body expected"}, status=400)

    email = _account_email(user_id)
    if not email:
        return JsonResponse({"error": "no-email"}, status=422)
    settings = _mail_settings()
    if not (settings.smtp_host and settings.mail_from):
        return JsonResponse({"error": "not-configured"}, status=503)
    try:
        _send(settings, subject, body, email)
    except Exception as exc:  # pylint: disable=broad-exception-caught
        # the address stays out of the log; the user id is enough to look up
        logger.warning("password reset mail for user %d failed: %s", user_id, type(exc).__name__)
        return JsonResponse({"error": "send-failed"}, status=502)
    logger.info("password reset mail sent for user %d", user_id)
    return JsonResponse({"ok": True})
