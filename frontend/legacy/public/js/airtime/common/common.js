var previewWidth = 482,
  previewHeight = 110;

// RASTATIME 2026-10-07 - a tab whose session had expired kept polling the
// dashboard every minute (now playing, preflight, calendar feed), collected
// 60 x 401 in an hour and tripped the firewall watcher - the operator was
// locked out of the studio machine.  Every poll registers its timer here;
// the first 401 stops them all (the page stays as it is, a click or reload
// goes to the login).
window.rtPollTimers = window.rtPollTimers || [];
window.rtSessionGone = false;
// RASTATIME 2026-11-06 - a CSRF refusal counts as well: a stale token
// (session changed in another tab) answers 401 since today, a missing one
// 403 with the X-RASTATIME-Refused header; both stop the polls.
$(document).ajaxError(function (event, xhr) {
  var refused = false;
  try {
    refused = !!(xhr && xhr.getResponseHeader && xhr.getResponseHeader("X-RASTATIME-Refused"));
  } catch (e) {
    refused = false;
  }
  if (xhr && (xhr.status === 401 || (xhr.status === 403 && refused)) && !window.rtSessionGone) {
    window.rtSessionGone = true;
    $.each(window.rtPollTimers, function (_, t) {
      clearInterval(t);
    });
    window.rtPollTimers = [];
  }
});

$(document).ready(function () {
  /* Removed as this is now (hopefully) unnecessary */
  //$("#Panel").stickyPanel({
  //    topPadding: 1,
  //    afterDetachCSSClass: "floated-panel",
  //    savePanelSpace: true
  //});

  //this statement tells the browser to fade out any success message after 5 seconds
  setTimeout(function () {
    $(".success").fadeOut("slow");
  }, 5000);

  // RASTATIME 2026-05-13 — Phase B.4 #2 dashboard banner.
  // First fetch on page load (so the banner is correct from the first
  // frame), then poll every 60 s.  Also re-pollable on demand via
  // loadPreflightWarnings() from save-flow hooks elsewhere.
  if (typeof loadPreflightWarnings === "function") {
    loadPreflightWarnings();
    window.rtPollTimers.push(setInterval(loadPreflightWarnings, 60 * 1000));
  }
});

/*
 * i18n_months and i18n_days_short are used in jquery datepickers
 * which we use in multiple places
 */
var i18n_months = [
  $.i18n._("January"),
  $.i18n._("February"),
  $.i18n._("March"),
  $.i18n._("April"),
  $.i18n._("May"),
  $.i18n._("June"),
  $.i18n._("July"),
  $.i18n._("August"),
  $.i18n._("September"),
  $.i18n._("October"),
  $.i18n._("November"),
  $.i18n._("December"),
];

var i18n_months_short = [
  $.i18n._("Jan"),
  $.i18n._("Feb"),
  $.i18n._("Mar"),
  $.i18n._("Apr"),
  $.i18n._("May"),
  $.i18n._("Jun"),
  $.i18n._("Jul"),
  $.i18n._("Aug"),
  $.i18n._("Sep"),
  $.i18n._("Oct"),
  $.i18n._("Nov"),
  $.i18n._("Dec"),
];

var i18n_days_short = [
  $.i18n._("Su"),
  $.i18n._("Mo"),
  $.i18n._("Tu"),
  $.i18n._("We"),
  $.i18n._("Th"),
  $.i18n._("Fr"),
  $.i18n._("Sa"),
];

var HTTPMethods = Object.freeze({
  GET: "GET",
  POST: "POST",
  PUT: "PUT",
  PATCH: "PATCH",
  DELETE: "DELETE",
  OPTIONS: "OPTIONS",
});

var dateStartId = "#sb_date_start",
  timeStartId = "#sb_time_start",
  dateEndId = "#sb_date_end",
  timeEndId = "#sb_time_end";

function getDatatablesStrings(overrideDict) {
  var dict = {
    sEmptyTable: $.i18n._("No data available in table"),
    sInfo: $.i18n._("Showing _START_ to _END_ of _TOTAL_ entries"),
    sInfoEmpty: $.i18n._("Showing 0 to 0 of 0 entries"),
    sInfoFiltered: "", // $.i18n._("(filtered from _MAX_ total entries)"),
    sInfoPostFix: $.i18n._(""),
    sInfoThousands: $.i18n._(","),
    sLengthMenu: $.i18n._("Show _MENU_"),
    sLoadingRecords: $.i18n._("Loading..."),
    //"sProcessing":     $.i18n._("Processing..."),
    sProcessing: $.i18n._(""),
    sSearch: $.i18n._(""),
    sZeroRecords: $.i18n._("No matching records found"),
    oPaginate: {
      sFirst: "&laquo;",
      sLast: "&raquo;",
      sNext: "&rsaquo;",
      sPrevious: "&lsaquo;",
    },
    //"oPaginate": {
    //    "sFirst":    $.i18n._("First"),
    //    "sLast":     $.i18n._("Last"),
    //    "sNext":     $.i18n._("Next"),
    //    "sPrevious": $.i18n._("Previous")
    //},
    oAria: {
      sSortAscending: $.i18n._(": activate to sort column ascending"),
      sSortDescending: $.i18n._(": activate to sort column descending"),
    },
  };

  return $.extend({}, dict, overrideDict);
}

/*
 * RASTATIME 2026-09-29 - per-user DataTables layout (column order and
 * visibility, rows per page, sort) kept on the server as a user preference.
 * DataTables 1.13 ignores the 1.9 fnStateSave / fnStateLoad options, so the
 * library and timeline tables had fallen back to the built-in localStorage
 * state: per browser, and dropped after two hours.  Returns the options to
 * merge into a table's settings.  DataTables saves on every draw (the
 * timeline redraws on its refresh timer), so only a changed layout is
 * posted.  params are sent along on both calls (e.g. {table: "builder"}).
 *
 * The load is synchronous on purpose: with an asynchronous state load
 * DataTables builds the table only after the response, while the code
 * right after $(...).dataTable() expects it built - the library's scroll
 * wrapper then enclosed the whole table with its header and footer (they
 * scrolled away) and the column pickers found no toolbar to sit in.
 *
 * RASTATIME 2026-10-27 - saves wait until the table is built, a burst of
 * saves is posted once (its last layout), and one post runs at a time.
 * While the library was still being built it posted up to ~30 layouts at
 * once: ColReorder restores the saved column order only on the first draw,
 * so all but the last carried the default order, and whichever the server
 * handled last won - a column order never survived the next page load.
 *
 * RASTATIME 2026-11-06 - onLoad(state) sees the raw response before the
 * layout check, so a caller can take extra data out of it (the library's
 * column profiles travel with the layout).
 */
function rtDatatableServerState(getUrl, setUrl, params, onLoad) {
  var lastSaved = null;
  var pendingState = null; // the newest layout not yet posted
  var saveTimer = null;
  var posting = false;

  // The layout without its timestamp, to recognise an unchanged save.
  function layoutOf(state) {
    return JSON.stringify($.extend({}, state, { time: 0 }));
  }

  function saveData(state) {
    return $.extend({ settings: JSON.stringify(state), format: "json" }, params);
  }

  function postPending() {
    saveTimer = null;
    if (posting || pendingState === null) {
      return;
    }
    var state = pendingState;
    pendingState = null;
    posting = true;
    $.ajax({ url: setUrl, type: "POST", data: saveData(state), dataType: "json" }).always(
      function () {
        posting = false;
        postPending();
      },
    );
  }

  // a layout changed right before leaving the page still reaches the server
  // (a beacon carries no header, so the CSRF token travels in the body)
  $(window).on("pagehide", function () {
    if (pendingState === null || !navigator.sendBeacon) {
      return;
    }
    var body = new URLSearchParams(saveData(pendingState));
    if (typeof CSRF_TOKEN === "string") {
      body.append("csrf_token", CSRF_TOKEN);
    }
    navigator.sendBeacon(setUrl, body);
    pendingState = null;
  });

  return {
    iStateDuration: 0, // never expire (the DataTables default is 2 hours)
    fnStateLoadCallback: function () {
      var loaded = null;
      $.ajax({ url: getUrl, data: params, dataType: "json", async: false })
        .done(function (state) {
          if (typeof onLoad === "function") {
            onLoad(state);
          }
          if (state && state.time) {
            lastSaved = layoutOf(state);
            loaded = state;
          }
        });
      return loaded;
    },
    fnStateSaveCallback: function (settings, state) {
      if (!settings._bInitComplete) {
        return;
      }
      var layout = layoutOf(state);
      if (layout === lastSaved) {
        return;
      }
      lastSaved = layout;
      pendingState = state;
      if (saveTimer) {
        clearTimeout(saveTimer);
      }
      saveTimer = setTimeout(postPending, 300);
    },
  };
}

function adjustDateToServerDate(date, serverTimezoneOffset) {
  //date object stores time in the browser's localtime. We need to artificially shift
  //it to
  var timezoneOffset = date.getTimezoneOffset() * 60 * 1000;

  date.setTime(date.getTime() + timezoneOffset + serverTimezoneOffset * 1000);

  /* date object has been shifted to artificial UTC time. Now let's
   * shift it to the server's timezone */
  return date;
}

/**
 *handle to the jplayer window
 */
var _preview_window = null;

/**
 *Gets the info from the view when menu action play choosen and opens the jplayer window.
 */
function openAudioPreview(p_event) {
  p_event.stopPropagation();

  var audioFileID = $(this).attr("audioFile");
  var objId = $(".obj_id:first").attr("value");
  var objType = $(".obj_type:first").attr("value");
  var playIndex = $(this).parent().parent().attr("id");
  playIndex = playIndex.substring(4); //remove the spl_

  if (objType == "playlist") {
    open_playlist_preview(objId, playIndex);
  } else if (objType == "block") {
    open_block_preview(objId, playIndex);
  }
}

function open_audio_preview(type, id) {
  // The reason that we need to encode artist and title string is that
  // sometime they contain '/' or '\' and apache reject %2f or %5f
  // so the work around is to encode it twice.
  openPreviewWindow(
    baseUrl + "audiopreview/audio-preview/audioFileID/" + id + "/type/" + type,
    previewWidth,
    previewHeight,
  );
  _preview_window.focus();
}

/**
 *Opens a jPlayer window for the specified info, for either an audio file or playlist.
 *If audioFile, audioFileTitle, audioFileArtist is supplied the jplayer opens for one file
 *Otherwise the playlistID and playlistIndex was supplied and a playlist is played starting with the
 *given index.
 */
function open_playlist_preview(p_playlistID, p_playlistIndex) {
  if (p_playlistIndex == undefined)
    //Use a resonable default.
    p_playlistIndex = 0;

  if (_preview_window != null && !_preview_window.closed)
    _preview_window.playAllPlaylist(p_playlistID, p_playlistIndex);
  else
    openPreviewWindow(
      baseUrl +
        "audiopreview/playlist-preview/playlistIndex/" +
        p_playlistIndex +
        "/playlistID/" +
        p_playlistID,
      previewWidth,
      previewHeight,
    );
  _preview_window.focus();
}

function open_block_preview(p_blockId, p_blockIndex) {
  if (p_blockIndex == undefined)
    //Use a resonable default.
    p_blockIndex = 0;

  if (_preview_window != null && !_preview_window.closed)
    _preview_window.playBlock(p_blockId, p_blockIndex);
  else
    openPreviewWindow(
      baseUrl +
        "audiopreview/block-preview/blockIndex/" +
        p_blockIndex +
        "/blockId/" +
        p_blockId,
      previewWidth,
      previewHeight,
    );
  _preview_window.focus();
}

/**
 *Opens a jPlayer window for the specified info, for either an audio file or playlist.
 *If audioFile, audioFileTitle, audioFileArtist is supplied the jplayer opens for one file
 *Otherwise the playlistID and playlistIndex was supplied and a playlist is played starting with the
 *given index.
 */
function open_show_preview(p_showID, p_showIndex) {
  if (_preview_window != null && !_preview_window.closed)
    _preview_window.playAllShow(p_showID, p_showIndex);
  else
    openPreviewWindow(
      baseUrl +
        "audiopreview/show-preview/showID/" +
        p_showID +
        "/showIndex/" +
        p_showIndex,
      previewWidth,
      previewHeight,
    );
  _preview_window.focus();
}

function openPreviewWindow(url, w, h) {
  var dim = w && h ? "width=" + w + ",height=" + h + "," : "";
  // Hardcoding this here is kinda gross, but the alternatives aren't much better...
  _preview_window = window.open(
    url,
    $.i18n._("Audio Player"),
    dim + "scrollbars=yes",
  );
  return false;
}

function validateTimeRange() {
  var oRange,
    inputs = $(".sb-timerange > input"),
    start,
    end;

  oRange = AIRTIME.utilities.fnGetScheduleRange(
    dateStartId,
    timeStartId,
    dateEndId,
    timeEndId,
  );

  start = oRange.start;
  end = oRange.end;

  if (end >= start) {
    inputs.removeClass("error");
  } else {
    if (!inputs.hasClass("error")) {
      inputs.addClass("error");
    }
  }

  return {
    start: start,
    end: end,
    isValid: end >= start,
  };
}

// validate uploaded images
function validateImage(img, el) {
  // remove any existing error messages
  if ($("#img-err")) {
    $("#img-err").remove();
  }

  if (img.size > 2048000) {
    // 2MB - pull this from somewhere instead?
    // hack way of inserting an error message
    var err = $.i18n._("Selected file is too large");
    el.parent().after(
      "<ul id='img-err' class='errors'>" + "<li>" + err + "</li>" + "</ul>",
    );
    return false;
  } else if (validateMimeType(img.type) < 0) {
    var err = $.i18n._("File format is not supported");
    el.parent().after(
      "<ul id='img-err' class='errors'>" + "<li>" + err + "</li>" + "</ul>",
    );
    return false;
  }
  return true;
}

// validate image mime type
function validateMimeType(mime) {
  var extensions = [
    "image/jpeg",
    "image/png",
    "image/gif",
    "image/webp", // RASTATIME 2026-10-25
    // BMP?
  ];
  return $.inArray(mime, extensions);
}

function pad(number, length) {
  return sprintf("%'0" + length + "d", number);
}

function removeSuccessMsg() {
  var $status = $(".success");

  $status.fadeOut("slow", function () {
    $status.empty();
  });
}

function hideHint(h) {
  h.hide("slow").addClass("hidden");
}

function showHint(h) {
  h.show("slow").removeClass("hidden");
}

function getUsabilityHint() {
  var pathname = window.location.pathname;
  $.getJSON(
    baseUrl + "api/get-usability-hint",
    { format: "json", userPath: pathname },
    function (json) {
      var $hint_div = $(".usability_hint");
      var current_hint = $hint_div.html();
      if (json === "") {
        // there are no more hints to display to the user
        hideHint($hint_div);
      } else if (current_hint !== json) {
        // we only change the message if it is new
        if ($hint_div.is(":visible")) {
          hideHint($hint_div);
        }
        $hint_div.html(json);
        showHint($hint_div);
      } else {
        // hint is the same before we hid it so we just need to show it
        if ($hint_div.is(":hidden")) {
          showHint($hint_div);
        }
      }
    },
  );
}

/* ----------------------------------------------------------------------
 * RASTATIME 2026-05-13 — Phase B.4 #2 dashboard banner for pre-flight
 * warnings (e.g. Line-In device unavailable for upcoming shows).
 *
 * Reads from the PHP proxy /api/get-preflight-warnings, which in turn
 * fetches the Django /api/v2/preflight/warnings endpoint over
 * localhost.  The endpoint returns:
 *
 *   {"warnings": [{
 *      "id":            42,
 *      "warning_type":  "linein_device_unavailable",
 *      "severity":      "warning" | "error",
 *      "show_id":       12,
 *      "starts_at":     "2026-05-14T08:00:00Z",
 *      "detail":        { "linein_name": "...", "device_id": "...",
 *                          "show_name": "..." }
 *    }, ...]}
 *
 * Render strategy
 * ---------------
 * Empty list      → banner stays / becomes hidden.
 * One warning     → single-line banner.
 * Multiple        → bulleted list, sorted server-side by starts_at.
 * Any "error"     → banner gets ".severity-error" class (red).
 *
 * Polling
 * -------
 * Called once on page load (see jQuery ready hook below) and every
 * 60 s thereafter via setInterval.  Also called explicitly from the
 * existing showbuilder / schedule save flows right after they ping
 * /reload-schedule, so the banner updates within seconds of an edit
 * instead of waiting for the next 60-s tick.
 * -------------------------------------------------------------------- */
function loadPreflightWarnings() {
  if (window.rtSessionGone) {
    return;
  }
  $.getJSON(
    baseUrl + "api/get-preflight-warnings",
    function (json) {
      var $banner = $("#preflight_warnings_banner");
      if (!$banner.length) {
        return; // banner div not on this page (e.g. login screen)
      }
      var warnings = (json && json.warnings) ? json.warnings : [];

      if (warnings.length === 0) {
        $banner.empty().addClass("hidden").removeClass("severity-error");
        return;
      }

      // Build the rendered HTML.  Use jQuery DOM construction (not
      // innerHTML string concat) so detail.show_name / linein_name
      // get auto-escaped — they originate from user-supplied show
      // titles and could contain anything.
      var $list = $("<ul></ul>");
      var anyError = false;
      $.each(warnings, function (_, w) {
        if (w.severity === "error") {
          anyError = true;
        }
        var detail = w.detail || {};
        var $li = $("<li></li>");

        // "Today 14:00" / "Tomorrow 08:00" / "Wed 14 May 08:00"
        if (w.starts_at) {
          var when = _formatPreflightWhen(w.starts_at);
          $li.append(
            $("<span class='pw-when'></span>").text(when + ":")
          );
        }

        // Warning-type-specific copy.  Currently one type, but the
        // dispatch keeps the door open for more.
        if (w.warning_type === "linein_device_unavailable") {
          // Show name in italics, device name plain.
          var showLabel = detail.show_name || $.i18n._("(untitled show)");
          var lineinLabel = detail.linein_name || detail.device_id || "?";
          $li.append(
            document.createTextNode(" " + $.i18n._("Line-In") + " ")
          );
          $li.append($("<strong></strong>").text(lineinLabel));
          $li.append(
            document.createTextNode(
              " " + $.i18n._("for show") + " "
            )
          );
          $li.append($("<span class='pw-show'></span>").text(showLabel));
          $li.append(
            document.createTextNode(
              " " + $.i18n._("is not currently reachable.")
            )
          );
        } else if (w.warning_type === "liquidsoap_memory_high") {
          // RASTATIME 2026-09-05: the Liquidsoap process leaks memory
          // on Windows (Unix.select); the preflight warns above the
          // configured threshold so the operator restarts in time.
          $li.append(
            document.createTextNode(
              " " + $.i18n._("Liquidsoap uses") + " "
            )
          );
          $li.append($("<strong></strong>").text(
            (detail.private_mb || "?") + " MB"
          ));
          $li.append(
            document.createTextNode(
              " " + $.i18n._("(threshold") + " " +
              (detail.threshold_mb || "?") + " MB). " +
              $.i18n._("Restart PLAYOUT, then LIQUIDSOAP, in a quiet moment.")
            )
          );
        } else if (w.warning_type === "main_output_session_missing") {
          // RASTATIME 2026-09-05: Liquidsoap holds no audio session on
          // the configured Main Output endpoint (PortAudio index drift
          // after a reboot played the monitor to the wrong jack).
          var actualList = (detail.actual && detail.actual.length)
            ? detail.actual.join(", ")
            : $.i18n._("no output device");
          $li.append(
            document.createTextNode(
              " " + $.i18n._("Main Output: Liquidsoap plays to") + " "
            )
          );
          $li.append($("<strong></strong>").text(actualList));
          $li.append(
            document.createTextNode(
              " " + $.i18n._("instead of") + " "
            )
          );
          $li.append($("<strong></strong>").text(detail.expected || "?"));
          $li.append(
            document.createTextNode(
              ". " + $.i18n._("Restart PLAYOUT, then LIQUIDSOAP.")
            )
          );
        } else if (w.warning_type === "liquidsoap_unavailable") {
          // RASTATIME 2026-09-07: no liquidsoap.exe at all, or a fresh
          // PID on every scan (NSSM throttling a crash loop).  The
          // 04:02-08:21 outage after a nightly restart looked like
          // "no warnings active" before this type existed.
          $li.append(
            document.createTextNode(
              " " + (detail.crash_loop
                ? $.i18n._("Liquidsoap keeps restarting (crash loop)")
                : $.i18n._("Liquidsoap is not running")) + ". "
            )
          );
          if (detail.pids && detail.pids.length) {
            $li.append(
              document.createTextNode(
                $.i18n._("Recent PIDs") + ": " + detail.pids.join(", ") + ". "
              )
            );
          }
          $li.append(
            document.createTextNode(
              $.i18n._("Check liquidsoap.log (Main Output device?), then restart PLAYOUT, then LIQUIDSOAP.")
            )
          );
        } else if (w.warning_type === "imports_failed") {
          // RASTATIME 2026-10-28: failed uploads waiting on the Upload page
          // and/or files left in the analyzer's organize folder.
          var bits = [];
          if (detail.failed_count) {
            bits.push(detail.failed_count + " " + $.i18n._("failed upload(s)"));
          }
          if (detail.leftover_count) {
            bits.push(detail.leftover_count + " " + $.i18n._("file(s) left in the organize folder"));
          }
          $li.append(document.createTextNode(" " + bits.join(", ") + ". "));
          var $link = $("<a></a>").attr("href", baseUrl + "plupload").text($.i18n._("Open the Upload page"));
          $li.append($link);
          $li.append(document.createTextNode(" " + $.i18n._("(filter Failed: Download or Clear).")));
        } else if (w.warning_type === "autoplaylist_missing") {
          // RASTATIME 2026-10-28: "Add Autoloading Playlist" is ticked but
          // the playlist is gone (deleted from the library) - the show
          // would run silent.
          $li.append(
            document.createTextNode(
              " " + $.i18n._("Autoloading is on, but the show has no playlist") + ": "
            )
          );
          $li.append($("<em></em>").text(detail.show_name || $.i18n._("(untitled show)")));
          $li.append(
            document.createTextNode(
              " - " + $.i18n._("the show would run silent. Edit the show and pick a playlist.")
            )
          );
        } else if (w.warning_type === "auto_dj_buffer_unusable") {
          // RASTATIME 2026-11-13: the Auto DJ buffer playlist is gone or has
          // no track that outlasts the maximum gap (Section 23.107).
          var bufferText = detail.reason === "missing"
            ? $.i18n._("Auto DJ: the buffer playlist no longer exists.")
            : $.i18n._("Auto DJ: no playable track of the buffer playlist is longer than the maximum gap + 5 s")
              + " (" + Math.round(detail.required_seconds || 0) + " s).";
          $li.append(
            document.createTextNode(
              " " + bufferText + " " + $.i18n._("Small leftover gaps at show ends stay silent.") + " "
            )
          );
          if (typeof userType !== "undefined" && userType === "A") {
            $li.append($("<a></a>").attr("href", baseUrl + "preference/auto-dj").text($.i18n._("Open Settings → Auto DJ")));
          }
        } else if (w.warning_type === "dj_login_rejections") {
          // RASTATIME 2026-12-01: the same DJ login from the same address has
          // been rejected for 15 min or longer - an encoder that keeps
          // reconnecting before or after its show; every rejected attempt
          // costs Liquidsoap memory.  The address is never shown.
          var rejectReasons = {
            "not-host": $.i18n._("not a host of the show on air"),
            "no-show": $.i18n._("no show on air"),
            "bad-password": $.i18n._("wrong password"),
            "brake": $.i18n._("address blocked after wrong passwords"),
            "empty": $.i18n._("empty user or password")
          };
          var rejectHead = (detail.source === "master"
            ? $.i18n._("Master login %1 rejected %2 times in %3 min since %4")
            : $.i18n._("Show login %1 rejected %2 times in %3 min since %4"))
            .replace("%1", "'" + (detail.login || "?") + "'")
            .replace("%2", detail.count || "?")
            .replace("%3", detail.minutes || "?")
            .replace("%4", detail.since || "?");
          var rejectReason = rejectReasons[detail.reason] || detail.reason || "";
          $li.append(
            document.createTextNode(
              " " + rejectHead + (rejectReason ? " (" + rejectReason + ")" : "") + ". "
              + $.i18n._("Probably an encoder that keeps reconnecting; each attempt costs the audio engine memory. Ask the DJ to stop the encoder.")
            )
          );
        } else if (w.warning_type === "storage_root_unavailable") {
          // RASTATIME 2026-09-16: the media library root (Settings -> Local
          // Machine -> Media Library Location) is missing or read-only.
          $li.append(
            document.createTextNode(
              " " + $.i18n._("Media library location") + " " + (detail.root || "?") + " "
              + (detail.exists ? $.i18n._("is not writable") : $.i18n._("is missing")) + ". "
              + $.i18n._("Check the drive, then Settings → Local Machine.")
            )
          );
        } else if (w.warning_type === "archive_failed") {
          // RASTATIME 2026-11-03 (archiving stage 3): an automatic upload to
          // cba.media failed, stayed unclear or was given up; the worker
          // drops the line once the episode has a post (by hand or linked).
          var head = detail.status === "unclear"
            ? $.i18n._("Automatic archiving on cba.media is unclear for")
            : (detail.status === "skipped"
              ? $.i18n._("Automatic archiving on cba.media gave up on")
              : $.i18n._("Automatic archiving on cba.media failed for"));
          $li.append(document.createTextNode(" " + head + " "));
          $li.append($("<em></em>").text(detail.show_name || $.i18n._("(untitled show)")));
          if (detail.reason) {
            $li.append(document.createTextNode(": " + detail.reason));
          }
          $li.append(
            document.createTextNode(
              ". " + (detail.status === "unclear"
                ? $.i18n._("Look on cba.media first, then link the post or archive again under Archive Online in the calendar.")
                : $.i18n._("Archive it by hand under Archive Online in the calendar."))
              + " "
            )
          );
          // 2026-11-04: the overview of every upload (Program Managers and Admins)
          if (typeof userType !== "undefined" && /^[APS]$/.test(userType)) {
            $li.append($("<a></a>").attr("href", baseUrl + "archiving/status").text($.i18n._("Open Archive Status")));
          }
        } else if (w.warning_type === "podcast_download_failed") {
          // RASTATIME 2026-10-08: an automatic or manual episode download
          // failed (Application_Model_PodcastDownloadFailures); clears when
          // the download succeeds or the podcast is removed.
          var last = detail.last_attempt ? _formatPreflightWhen(detail.last_attempt) : "?";
          $li.append(
            document.createTextNode(
              $.i18n._("Podcast download failed:") + " " + (detail.podcast || "?") + " – " + (detail.episode || "?")
              + " (" + $.i18n._("%s attempt(s), last %s").replace("%s", detail.attempts || 1).replace("%s", last) + ")"
              + (detail.error ? ": " + detail.error : "") + ". "
              + $.i18n._("Check the feed and the episode's download address under Library → Podcasts.")
            )
          );
        } else {
          // Unknown warning type — render a generic fallback so future
          // backend additions surface even before the JS catches up.
          $li.text(
            (w.warning_type || "warning") + ": " + JSON.stringify(detail)
          );
        }

        $list.append($li);
      });

      $banner
        .empty()
        .append($list)
        .removeClass("hidden")
        .toggleClass("severity-error", anyError);
    },
  ).fail(function () {
    // Network blip — keep whatever the banner currently shows rather
    // than blanking it.  Next 60-s tick will retry.
  });
}

/* Format an ISO-8601 UTC timestamp (e.g. "2026-05-14T08:00:00Z") into
 * a short, operator-friendly string in the browser's local time zone.
 * "Today" / "Tomorrow" / "Wed 14 May" prefix + HH:MM. */
function _formatPreflightWhen(iso) {
  var d = new Date(iso);
  if (isNaN(d.getTime())) {
    return iso;
  }
  var now = new Date();
  var today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  var thatDay = new Date(d.getFullYear(), d.getMonth(), d.getDate());
  var dayDiff = Math.round((thatDay - today) / 86400000);

  var hh = ("0" + d.getHours()).slice(-2);
  var mm = ("0" + d.getMinutes()).slice(-2);
  var hhmm = hh + ":" + mm;

  if (dayDiff === 0) {
    return $.i18n._("Today") + " " + hhmm;
  }
  if (dayDiff === 1) {
    return $.i18n._("Tomorrow") + " " + hhmm;
  }
  // Day-of-week + day + abbreviated month (browser-locale aware).
  var dow = d.toLocaleDateString(undefined, { weekday: "short" });
  var dnum = d.getDate();
  var mon = d.toLocaleDateString(undefined, { month: "short" });
  return dow + " " + dnum + " " + mon + " " + hhmm;
}

// TODO: build this out so we can use it as a fallback in fail cases
function buildErrorDialog(message) {
  var el = $("<div id='error_dialog'></div>");
  el.text(message);
  $(document.body).append(el);
  $("#error_dialog").dialog({
    title: $.i18n._("Something went wrong!"),
    resizable: false,
    modal: true,
    width: "auto",
    height: "auto",
  });
}

/**
 * Add title attributes (whose values are their inner text) to all elements in the calling parent matching selector
 *
 * @param selector jQuery selector to search descendants
 * @returns {jQuery}
 */
jQuery.fn.addTitles = function (selector) {
  this.each(function () {
    // Put this in a mouseenter event handler so it's dynamic
    // (newly created elements will have the title applied on hover)
    $(this).on("mouseenter", selector, function () {
      $(this).attr("title", $(this).text());
    });
  });

  return this; // jQuery chaining
};

// XXX: Old code to pan selector text; keeping this around in case we want to use it later - Duncan
jQuery.fn.scrollText = function (selector) {
  this.each(function () {
    $(this).on("mouseenter", selector, function () {
      var sw = $(this)[0].scrollWidth - parseFloat($(this).css("textIndent")),
        iw = $(this).innerWidth();
      if (sw > iw) {
        $(this)
          .stop()
          .animate(
            {
              textIndent: "-" + (sw + 1 - iw) + "px",
            },
            sw * 8,
          );
      }
    });
    $(this).on("mouseleave", selector, function () {
      $(this).stop().animate(
        {
          textIndent: "0",
        },
        500,
      );
    });
  });

  return this;
};
