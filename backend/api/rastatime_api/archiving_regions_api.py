"""
RASTATIME 2026-12-06 - the sections of an archived episode for the legacy
"Archive Online" dialog (:mod:`rastatime_api.archiving_regions`):

* ``GET /api/v2/archiving/episodes/<id>/log-regions`` - the sections the
  broadcast log gives (§23.149);
* ``GET /api/v2/archiving/episodes/<id>/sections`` - the dialog's view since
  P3 B (§23.153): music sections = history rows, the saved spoken-word
  sections, what the log would give.

Internal callers only - the legacy PHP calls 127.0.0.1:8765 directly; it
checks the user's rights itself.
"""

from __future__ import annotations

from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_GET

from rastatime_api.archiving_regions import episode_sections, regions_from_log
from rastatime_api.permissions import internal_only


@internal_only
@require_GET
def episode_log_regions(request: HttpRequest, instance_id: int) -> JsonResponse:
    regions, reason = regions_from_log(int(instance_id))
    status = 404 if reason == "no-episode" else 200
    return JsonResponse({"regions": regions, "reason": reason}, status=status)


@internal_only
@require_GET
def episode_sections_view(request: HttpRequest, instance_id: int) -> JsonResponse:
    model = episode_sections(int(instance_id))
    status = 404 if model["reason"] == "no-episode" else 200
    return JsonResponse(model, status=status)
