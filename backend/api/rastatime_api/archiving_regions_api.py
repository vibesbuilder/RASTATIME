"""
RASTATIME 2026-12-06 - ``GET /api/v2/archiving/episodes/<id>/log-regions``:
the sections of an episode derived from the broadcast log
(:mod:`rastatime_api.archiving_regions`), for the legacy "Archive Online"
dialog ("Fill from the broadcast log").  Internal callers only - the legacy
PHP calls 127.0.0.1:8765 directly; it checks the user's rights itself.
"""

from __future__ import annotations

from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_GET

from rastatime_api.archiving_regions import regions_from_log
from rastatime_api.permissions import internal_only


@internal_only
@require_GET
def episode_log_regions(request: HttpRequest, instance_id: int) -> JsonResponse:
    regions, reason = regions_from_log(int(instance_id))
    status = 404 if reason == "no-episode" else 200
    return JsonResponse({"regions": regions, "reason": reason}, status=status)
