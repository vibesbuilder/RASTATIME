import logging

from rest_framework import views
from rest_framework.response import Response

from ... import recording_name
from ...permissions import IsSystemTokenOrUser
from ..models import Preference
from ..serializers import StreamPreferencesSerializer, StreamStateSerializer

logger = logging.getLogger(__name__)


class StreamPreferencesView(views.APIView):
    permission_classes = [IsSystemTokenOrUser]
    serializer_class = StreamPreferencesSerializer
    model_permission_name = "streamsetting"

    def get(self, request):
        data = Preference.get_stream_preferences()
        return Response(
            data.model_dump(
                include={
                    "input_fade_transition",
                    "message_format",
                    "message_offline",
                    "replay_gain_enabled",
                    "replay_gain_offset",
                    "loudness_mode",
                    "loudness_target_lufs",
                    "loudness_true_peak_dbtp",
                }
            )
        )


class StreamStateView(views.APIView):
    permission_classes = [IsSystemTokenOrUser]
    serializer_class = StreamStateSerializer
    model_permission_name = "streamsetting"

    def get(self, request):
        data = Preference.get_stream_state()
        return Response(
            data.model_dump(
                include={
                    "input_main_connected",
                    "input_main_streaming",
                    "input_show_connected",
                    "input_show_streaming",
                    "schedule_streaming",
                }
            )
        )


class LocalRecordingFolderView(views.APIView):
    """
    RASTATIME 2026-05-17 — Read-only endpoint that returns the
    operator-configured Local Recording Folder (cc_pref key
    ``local_recording_folder``).  Consumed by the playout's
    PlayoutScheduler when a SHOW_RECORD_START event fires.

    Returns ``{"folder": "<path>", "format": "mp3", "bitrate": 320}`` —
    an empty folder if the operator has not yet configured one (recording
    will be skipped at show-start with a warning in the playout log).
    Format and bitrate (RASTATIME 2026-10-18, Settings -> Local Machine ->
    Show Recording) are informational here: the playout names the file
    after the encoder it rendered, not after the setting of the moment.

    ``record_start_offset`` (RASTATIME 2026-11-13, "Record Start", cc_pref
    ``local_recording_start_offset``): seconds by which a show recording
    starts AND ends later (positive) or earlier (negative) than the show,
    -60..60, 0 when unset or unreadable.  The playout reads it with every
    schedule fetch (``player.schedule.fetch_record_start_offset``).

    ``name`` (RASTATIME 2026-12-17, §23.169): with ``?instance_id=`` (and the
    playout's wall-clock ``?starts=``) the file name of the episode's
    recording, without extension, from the template under Settings -> Local
    Machine -> Show Recording (``rastatime_api.recording_name``).  Absent
    when the episode is unknown or anything fails - the playout then
    writes the default name.
    """

    RECORD_START_OFFSET_MAX = 60.0

    @classmethod
    def record_start_offset(cls, raw) -> float:
        try:
            value = float(str(raw or "0").strip().replace(",", "."))
        except (TypeError, ValueError):
            return 0.0
        if value != value:  # NaN
            return 0.0
        value = max(-cls.RECORD_START_OFFSET_MAX, min(cls.RECORD_START_OFFSET_MAX, value))
        return round(value, 1)

    permission_classes = [IsSystemTokenOrUser]

    def get(self, request):
        entries = dict(
            Preference.site.filter(
                key__in=[
                    "local_recording_folder",
                    "local_recording_format",
                    "local_recording_bitrate",
                    "local_recording_start_offset",
                ]
            ).values_list("key", "value")
        )
        folder = (entries.get("local_recording_folder") or "").strip()
        fmt = (entries.get("local_recording_format") or "").strip().lower()
        if fmt not in ("mp3", "aac", "ogg", "opus"):
            fmt = "mp3"
        try:
            bitrate = int(entries.get("local_recording_bitrate") or 0)
        except (TypeError, ValueError):
            bitrate = 0
        if bitrate <= 0:
            bitrate = 320
        payload = {
            "folder": folder,
            "format": fmt,
            "bitrate": bitrate,
            "record_start_offset": self.record_start_offset(
                entries.get("local_recording_start_offset")
            ),
        }
        # RASTATIME 2026-12-17 (§23.169) - with ?instance_id= (and the
        # playout's wall-clock ?starts=) the file name of the recording from
        # the template under Settings -> Local Machine -> Show Recording.  No
        # name = the playout writes the default name; a failure here must
        # never cost the folder.
        instance_id = request.query_params.get("instance_id")
        if instance_id:
            try:
                name = recording_name.name_for_episode(
                    instance_id, request.query_params.get("starts")
                )
            except Exception as exc:  # noqa: BLE001 - the default name is the fallback
                logger.warning(
                    "recording name for episode %s failed: %s: %s",
                    instance_id,
                    type(exc).__name__,
                    exc,
                )
                name = None
            if name:
                payload["name"] = name
        return Response(payload)
