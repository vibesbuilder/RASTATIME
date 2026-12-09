var AIRTIME = (function (AIRTIME) {
  var mod,
    libraryInit,
    oTable,
    $libContent,
    $libTable,
    LIB_SELECTED_CLASS = "lib-selected",
    chosenItems = {},
    visibleChosenItems = {},
    $previouslySelected,
    flagForDeselection = false,
    $datatables = {},
    onDashboard = window.location.href.indexOf("showbuilder") > -1;

  // we need to know whether the criteria value is string or
  // numeric in order to provide a single textbox or range textboxes
  // in the advanced search
  // s => string
  // n => numberic
  var libraryColumnTypes = {
    0: "",
    album_title: "s",
    artist_name: "s",
    bit_rate: "n",
    bpm: "n",
    brightness: "n",
    energy: "n",
    comments: "s",
    composer: "s",
    conductor: "s",
    copyright: "s",
    cuein: "n",
    cueout: "n",
    description: "s",
    utime: "n",
    mtime: "n",
    lptime: "n",
    play_count: "n",
    id: "n",
    teaser: "s",
    country: "s",
    musical_key: "s",
    disc_number: "n",
    encoded_by: "s",
    genre: "s",
    isrc_number: "s",
    label: "s",
    language: "s",
    length: "n",
    lyricist: "s",
    mime: "s",
    mood: "s",
    name: "s",
    orchestra: "s",
    rating: "n",
    sample_rate: "n",
    track_title: "s",
    track_num: "n",
    year: "n",
    owner_id: "s",
    info_url: "s",
    replay_gain: "n",
    artwork: "s",
    track_type_id: "tt",
    filepath: "s",
  };

  if (AIRTIME.library === undefined) {
    AIRTIME.library = {};
  }
  mod = AIRTIME.library;

  /*  ############################################
                       CONFIGURATION
        ############################################ */

  mod.MediaTypeIntegerEnum = Object.freeze({
    DEFAULT: 1,
    FILE: 1,
    PLAYLIST: 2,
    BLOCK: 3,
    WEBSTREAM: 4,
    PODCAST: 5,
    // RASTATIME 2026-05-12 — Line-In as a fifth library media type.
    LINEIN: 6,
  });

  mod.MediaTypeStringEnum = Object.freeze({
    FILE: "au",
    PLAYLIST: "pl",
    BLOCK: "bl",
    WEBSTREAM: "ws",
    PODCAST: "pc",
    LINEIN: "li",
  });

  mod.MediaTypeFullToStringEnum = Object.freeze({
    //FILE: "au",
    playlist: "pl",
    block: "bl",
    stream: "ws",
    linein: "li",
  });

  mod.DataTableTypeEnum = Object.freeze({
    LIBRARY: "library",
    PODCAST: "podcast",
  });

  // RASTATIME 2026-12-09 - a disabled track (cc_files.disabled, PostgreSQL
  // bool: true from PDO, "t" from older paths) is greyed out in the table.
  mod.isDisabledRow = function (row) {
    var value = row ? row.disabled : null;
    return value === true || value === "t" || value === "true" || value === 1 || value === "1";
  };

  // The cause(s) of a disabled row, as untranslated msgids.  The dates are
  // compared as YYYY-MM-DD with the browser's date: an Expiry Date counts
  // from 00:00 of that day, an Enabled From until the day itself.
  mod.disabledCauses = function (row, today) {
    if (!today) {
      var now = new Date();
      today =
        now.getFullYear() +
        "-" +
        ("0" + (now.getMonth() + 1)).slice(-2) +
        "-" +
        ("0" + now.getDate()).slice(-2);
    }
    var day = function (value) {
      return value ? String(value).slice(0, 10) : "";
    };
    var causes = [];
    if (day(row.expires_at) && day(row.expires_at) <= today) {
      causes.push("expired");
    }
    if (day(row.enabled_from) && day(row.enabled_from) > today) {
      causes.push("not yet enabled");
    }
    if (!causes.length) {
      causes.push("by hand");
    }
    return causes;
  };

  mod.placeholder = function (mediaType) {
    switch (mediaType) {
      // TODO: remove duplication in a nice way?
      case mod.MediaTypeIntegerEnum.FILE:
        return {
          media: "tracks",
          icon: "icon-music",
          subtext: "Click 'Upload' to add some now.",
          href: "https://libretime.org/docs/user-manual/dashboard/",
        };
      case mod.MediaTypeIntegerEnum.PLAYLIST:
        return {
          media: "playlists",
          icon: "icon-list",
          subtext: "Click 'New' to create one now.",
          href: "https://libretime.org/docs/user-manual/playlists/",
        };
      case mod.MediaTypeIntegerEnum.BLOCK:
        return {
          media: "smart blocks",
          icon: "icon-time",
          subtext: "Click 'New' to create one now.",
          href: "https://libretime.org/docs/user-manual/playlists/",
        };
      case mod.MediaTypeIntegerEnum.WEBSTREAM:
        return {
          media: "webstreams",
          icon: "icon-random",
          subtext: "Click 'New' to create one now.",
          href: "https://libretime.org/docs/user-manual/webstreams/",
        };
      case mod.MediaTypeIntegerEnum.PODCAST:
        return {
          media: "podcasts",
          icon: "icon-headphones",
          subtext: "Click 'Add' to create one now.",
          href: "https://libretime.org/docs/user-manual/podcasts/",
        };
      case mod.MediaTypeIntegerEnum.LINEIN:
        return {
          media: "line inputs",
          icon: "icon-volume-up",
          subtext: "Click 'New' → 'Line Input' to create one now.",
          href: "",
        };
      default:
        break;
    }
  };

  /*  ############################################
                     END CONFIGURATION
        ############################################ */

  mod.getChosenItemsLength = function () {
    var cItem, selected, $trs;

    // Get visible items and check if any chosenItems are visible
    $trs = $libTable.find("tr");
    $trs.each(function (i) {
      for (cItem in chosenItems) {
        if (cItem === $(this).attr("id")) {
          visibleChosenItems[cItem] = $(this).data("aData");
        }
      }
    });

    selected = Object.keys(visibleChosenItems).length;
    visibleChosenItems = {};
    return selected;
  };

  mod.getChosenAudioFilesLength = function () {
    // var files = Object.keys(chosenItems),
    var files,
      $trs,
      cItem,
      i,
      length,
      count = 0,
      reAudio = /^(au|st|pl|bl)/;

    // Get visible items and check if any chosenItems are visible
    $trs = $libTable.find("tr");
    $trs.each(function (i) {
      for (cItem in chosenItems) {
        if (cItem === $(this).attr("id")) {
          visibleChosenItems[cItem] = $(this).data("aData");
        }
      }
    });

    files = Object.keys(visibleChosenItems);

    for (i = 0, length = files.length; i < length; i++) {
      if (files[i].search(reAudio) !== -1) {
        count++;
      }
    }
    visibleChosenItems = {};
    return count;
  };

  mod.changeAddButtonText = function ($button, btnText) {
    $button.text(btnText);
  };

  mod.createToolbarButtons = function () {
    $menu = $("<div class='btn-toolbar' />");
    if ($(".ui-dialog-content").length === 0) {
      $menu
        .append(
          "<div class='btn-group' title=" +
            $.i18n._("New") +
            ">" +
            "<button class='btn btn-small btn-new' id='sb-new'>" +
            "<i class='icon-white icon-plus'></i>" +
            "<span>" +
            $.i18n._("New") +
            "</span>" +
            "</button>" +
            "</div>",
        )
        .append(
          "<div class='btn-group' title=" +
            $.i18n._("Edit") +
            ">" +
            "<button class='btn btn-small' id='sb-edit'>" +
            "<i class='icon-white icon-pencil'></i>" +
            "<span>" +
            $.i18n._("Edit") +
            "</span>" +
            "</button>" +
            "</div>",
        );
    }

    $menu
      .append(
        "<div class='btn-group'>" +
          "<button class='btn btn-small' id='library-plus'>" +
          "<i class='icon-white icon-plus'></i>" +
          "<span id='lib-plus-text'></span>" +
          "</button>" +
          "</div>",
      )
      .append(
        "<div class='btn-group' title=" +
          $.i18n._("Delete") +
          ">" +
          "<button class='btn btn-small btn-danger' id='sb-delete'>" +
          "<i class='icon-white icon-trash'></i>" +
          "<span>" +
          $.i18n._("Delete") +
          "</span>" +
          "</button>" +
          "</div>",
      );

    // RASTATIME 2026-09-30 - detect the cue points of the selected files
    // from their audio (silent heads and tails); the upcoming shows follow.
    $menu.append(
      "<div class='btn-group' title='" +
        $.i18n._("Re-detect the cue points of the selected files") +
        "'>" +
        "<button class='btn btn-small' id='sb-cuepoints'>" +
        "<i class='icon-white icon-time'></i>" +
        "<span>" +
        $.i18n._("Cue Points") +
        "</span>" +
        "</button>" +
        "</div>",
    );

    // RASTATIME 2026-10-21 - re-read the tag columns of the selected files
    // from the files on disk (edited in Windows after the import)
    $menu.append(
      "<div class='btn-group' title='" +
        $.i18n._("Re-read the tags of the selected files from the files on disk") +
        "'>" +
        "<button class='btn btn-small' id='sb-reread-tags'>" +
        "<i class='icon-white icon-refresh'></i>" +
        "<span>" +
        $.i18n._("Re-read Tags") +
        "</span>" +
        "</button>" +
        "</div>",
    );

    if (onDashboard) {
      $menu.append(
        "<div class='btn-group' title=" +
          $.i18n._("Publish") +
          ">" +
          "<button class='btn btn-small' id='publish-btn'>" +
          "<i class='publish-icon'></i>" +
          "<span>" +
          $.i18n._("Publish") +
          "</span>" +
          "</button>" +
          "</div>",
      );
    }
  };

  mod.createToolbarDropDown = function () {
    $("#sb-select-page").click(function () {
      mod.selectCurrentPage();
    });
    $("#sb-dselect-page").click(function () {
      mod.deselectCurrentPage();
    });
    $("#sb-dselect-all").click(function () {
      mod.selectNone();
    });
  };

  mod.checkDeleteButton = function () {
    var selected = mod.getChosenItemsLength(),
      check = false;

    if (selected !== 0) {
      check = true;
    }

    if (check === true) {
      AIRTIME.button.enableButton("btn-group #sb-delete", false);
    } else {
      AIRTIME.button.disableButton("btn-group #sb-delete", false);
    }
  };

  mod.checkEditButton = function () {
    var selected = mod.getChosenItemsLength(),
      check = false;

    if (selected >= 1) {
      check = true;
    }

    if (check === true) {
      AIRTIME.button.enableButton("btn-group #sb-edit", false);
    } else {
      AIRTIME.button.disableButton("btn-group #sb-edit", false);
    }
  };

  mod.checkNewButton = function () {
    var selected = $(".media_type_selector.selected").data("selection-id"),
      check = false;

    if (selected != AIRTIME.library.MediaTypeIntegerEnum.FILE) {
      check = true;
    }

    if (check === true) {
      AIRTIME.button.enableButton("btn-group #sb-new", false);
    } else {
      AIRTIME.button.disableButton("btn-group #sb-new", false);
    }
  };

  mod.checkPublishButton = function () {
    var selected = mod.getChosenItemsLength(),
      mediaType = $(".media_type_selector.selected").data("selection-id"),
      check = false;

    if (
      mediaType == AIRTIME.library.MediaTypeIntegerEnum.FILE &&
      selected > 0
    ) {
      check = true;
    }

    if (check === true) {
      AIRTIME.button.enableButton("btn-group #publish-btn", false);
    } else {
      AIRTIME.button.disableButton("btn-group #publish-btn", false);
    }
  };

  mod.checkCuePointsButton = function () {
    var selected = mod.getChosenItemsLength(),
      mediaType = $(".media_type_selector.selected").data("selection-id");
    if (mediaType == AIRTIME.library.MediaTypeIntegerEnum.FILE && selected > 0) {
      AIRTIME.button.enableButton("btn-group #sb-cuepoints", false);
      AIRTIME.button.enableButton("btn-group #sb-reread-tags", false);
    } else {
      AIRTIME.button.disableButton("btn-group #sb-cuepoints", false);
      AIRTIME.button.disableButton("btn-group #sb-reread-tags", false);
    }
  };

  // RASTATIME 2026-10-21 - re-read the tags of the selected files from disk
  mod.fnRereadTags = function () {
    var aData = AIRTIME.library.getSelectedData(),
      aMedia = [],
      item;
    for (item in aData) {
      if (aData[item] !== null && aData[item].ftype === "audioclip") {
        aMedia.push({ id: aData[item].id, type: "audioclip" });
      }
    }
    if (aMedia.length === 0) {
      return;
    }
    if (
      !confirm(
        $.i18n._(
          "Re-read the tags of the selected file(s) from the files on disk? Title, artist, album, genre, year, track number, composer, copyright, label, ISRC, BPM, mood, language, country and comment are replaced by what the file carries, and a Media Type tag that names a track type sets the track type; everything else you set in RASTATIME (teaser, cue points, loudness, expiry and enable date) stays.",
        ),
      )
    ) {
      return;
    }
    AIRTIME.button.disableButton("btn-group #sb-reread-tags", false);
    $.post(
      baseUrl + "library/reread-tags",
      { format: "json", media: aMedia },
      function (json) {
        if (json.message !== undefined) {
          alert(json.message);
        }
        oTable.fnStandingRedraw();
        AIRTIME.button.enableButton("btn-group #sb-reread-tags", false);
      },
    ).fail(function () {
      alert($.i18n._("The tags could not be re-read."));
      AIRTIME.button.enableButton("btn-group #sb-reread-tags", false);
    });
    mod.selectNone();
  };

  mod.checkToolBarIcons = function () {
    AIRTIME.library.checkAddButton();
    AIRTIME.library.checkDeleteButton();
    AIRTIME.library.checkEditButton();
    AIRTIME.library.checkNewButton();
    AIRTIME.library.checkPublishButton();
    AIRTIME.library.checkCuePointsButton();
  };

  mod.getSelectedData = function () {
    var id,
      data = [],
      cItem,
      $trs;

    //$.fn.reverse = [].reverse;
    //$trs = $libTable.find("tr").reverse();

    // Get visible items and check if any chosenItems are visible
    $trs = $libTable.find("tr");
    $trs.each(function (i) {
      for (cItem in chosenItems) {
        if (cItem === $(this).attr("id")) {
          visibleChosenItems[cItem] = $(this).data("aData");
        }
      }
    });

    for (id in visibleChosenItems) {
      if (visibleChosenItems.hasOwnProperty(id)) {
        data.push(visibleChosenItems[id]);
      }
    }
    visibleChosenItems = {};
    return data;
  };

  mod.redrawChosen = function () {
    var ids = Object.keys(chosenItems),
      i,
      length,
      $el;

    for (i = 0, length = ids.length; i < length; i++) {
      $el = $libTable.find("#" + ids[i]);

      if ($el.length !== 0) {
        mod.highlightItem($el);
        mod.checkItem($el);
      }
    }
  };

  mod.isChosenItem = function ($el) {
    var id = $el.attr("id"),
      item = chosenItems[id];

    return item !== undefined;
  };

  mod.addToChosen = function ($el) {
    var id = $el.attr("id");

    chosenItems[id] = $el.data("aData");
  };

  mod.removeFromChosen = function ($el) {
    var id = $el.attr("id");

    // used to not keep dragged items selected.
    if (!$el.hasClass(LIB_SELECTED_CLASS)) {
      delete chosenItems[id];
    }
  };

  mod.checkItem = function ($el) {
    $el.find(".library_checkbox > input").prop("checked", true);
    $("#super-checkbox").prop("checked", true);
  };

  mod.uncheckItem = function ($el) {
    $el.find(".library_checkbox > input").prop("checked", false);
    if ($("." + LIB_SELECTED_CLASS).length == 0) {
      $("#super-checkbox").prop("checked", false);
    }
  };

  mod.highlightItem = function ($el) {
    $el.addClass(LIB_SELECTED_CLASS);
  };

  mod.unHighlightItem = function ($el) {
    $el.removeClass(LIB_SELECTED_CLASS);
  };

  mod.selectItem = function ($el) {
    mod.highlightItem($el);
    mod.addToChosen($el);
    mod.checkItem($el);
    // Remember this row so we can properly multiselect
    $previouslySelected = $el;

    mod.checkToolBarIcons();
  };

  mod.deselectItem = function ($el) {
    mod.unHighlightItem($el);
    mod.removeFromChosen($el);
    mod.uncheckItem($el);
    mod.checkToolBarIcons();
  };

  mod.selectAll = function ($els) {
    $els.each(function (i, el) {
      mod.highlightItem($(el));
      mod.addToChosen($(el));
      mod.checkItem($(el));
    });
    $previouslySelected = $els.last();
    mod.checkToolBarIcons();
  };

  mod.deselectAll = function ($els) {
    $els.each(function (i, el) {
      mod.unHighlightItem($(el));
      mod.removeFromChosen($(el));
      mod.uncheckItem($(el));
    });
    $previouslySelected = undefined;
    mod.checkToolBarIcons();
  };

  /*
   * selects all items which the user can currently see. (behaviour taken from
   * gmail)
   *
   * by default the items are selected in reverse order so we need to reverse
   * it back
   */
  mod.selectCurrentPage = function () {
    $.fn.reverse = [].reverse;
    var $trs = $libTable.find("tbody").find("tr").reverse();
    mod.selectAll($trs);
  };

  /*
   * deselects all items that the user can currently see. (behaviour taken
   * from gmail)
   */
  mod.deselectCurrentPage = function () {
    var $trs = $libTable.find("tr");
    mod.deselectAll($trs);
  };

  mod.selectNone = function () {
    var $trs = $libTable.find("tr");
    chosenItems = {};
    mod.deselectAll($trs);
  };

  mod.fnRedraw = function () {
    oTable.fnStandingRedraw();
  };

  mod.fnDeleteItems = function (aMedia, podcastId) {
    //Prevent the user from spamming the delete button while the AJAX request is in progress
    AIRTIME.button.disableButton("btn-group #sb-delete", false);
    // RASTATIME 2026-11-06 - a visible busy state while the server deletes
    // (operator finding: a bulk delete took minutes with no sign of
    // progress): the table's processing overlay, the button text with the
    // count, a progress cursor, and a message when the request fails or
    // times out (before, the button simply stayed disabled).
    var $deleteLabel = $("#sb-delete span"),
      deleteLabelText = $deleteLabel.text(),
      $deleteProcessing = oTable
        .closest(".dataTables_wrapper")
        .find(".dataTables_processing"),
      deleteCount = aMedia ? aMedia.length : 0;
    $deleteLabel.text(
      $.i18n._("Deleting %s item(s)...").replace("%s", deleteCount),
    );
    $deleteProcessing.css("display", "block");
    $("body").css("cursor", "progress");
    var restoreDeleteState = function () {
      $deleteProcessing.css("display", "none");
      $("body").css("cursor", "");
      $deleteLabel.text(deleteLabelText);
      //Re-enable the delete button
      AIRTIME.button.enableButton("btn-group #sb-delete", false);
    };
    var openTabObjectIds = $(".obj_id"),
      mediaIds = [];
    for (var i in aMedia) {
      mediaIds.push(parseInt(aMedia[i].id));
    }

    openTabObjectIds.each(function (i, el) {
      var v = parseInt($(el).val());
      if ($.inArray(v, mediaIds) > -1) {
        AIRTIME.tabs
          .get($(el).closest(".pl-content").attr("data-tab-id"))
          .close();
      }
    });

    $.post(baseUrl + "library/delete", { format: "json", media: aMedia })
      .done(function (json) {
        restoreDeleteState();
        if (json && json.message !== undefined) {
          alert(json.message);
        }

        chosenItems = {};

        if (typeof podcastId === "undefined") {
          oTable.fnStandingRedraw();
        } else {
          AIRTIME.podcast.episodeTables[podcastId].reload(this.podcast_id);
          AIRTIME.podcast.episodeTables[podcastId].clearSelection();
        }
      })
      .fail(function () {
        restoreDeleteState();
        alert(
          $.i18n._(
            "Deleting failed or timed out. Reload the page to see which items were removed.",
          ),
        );
        if (typeof podcastId === "undefined") {
          oTable.fnStandingRedraw();
        }
      });
    mod.selectNone();
  };

  // RASTATIME 2026-10-28 - a playlist that shows use as their autoloading,
  // intro or outro playlist (or the station default) is named before the
  // delete question, with the shows.  The lookup is one GET; when it fails
  // the plain question is asked, the library is never blocked.
  mod.confirmDeleteWithUsage = function (aData, proceed) {
    var plain = $.i18n._("Are you sure you want to delete the selected item(s)?");
    var playlistIds = [];
    $.each(aData, function (_, row) {
      if (row && row.ftype === "playlist" && row.id) {
        playlistIds.push(parseInt(row.id, 10));
      }
    });
    if (!playlistIds.length) {
      if (confirm(plain)) {
        proceed();
      }
      return;
    }
    $.ajax({
      url: baseUrl + "library/playlist-usage",
      data: { format: "json", ids: playlistIds },
      dataType: "json",
      timeout: 8000,
    })
      .done(function (json) {
        var usage = (json && json.usage) || {};
        var lines = [];
        $.each(usage, function (_, pl) {
          var items = [];
          $.each(pl.shows || [], function (_, s) {
            items.push(s.name + " (" + $.i18n._(s.role) + ")");
          });
          $.each(pl.defaults || [], function (_, d) {
            items.push($.i18n._("station default") + " " + $.i18n._(d));
          });
          if (items.length) {
            lines.push(pl.name + ": " + items.join(", "));
          }
        });
        var text = plain;
        if (lines.length) {
          text =
            $.i18n._("The following shows use the selected playlist(s):") +
            "\n\n" +
            lines.join("\n") +
            "\n\n" +
            $.i18n._(
              "Deleting switches autoloading off for these shows and removes the intro / outro; the shows would run silent until you pick another playlist."
            ) +
            "\n\n" +
            plain;
        }
        if (confirm(text)) {
          proceed();
        }
      })
      .fail(function () {
        if (confirm(plain)) {
          proceed();
        }
      });
  };

  mod.fnDeleteSelectedItems = function () {
    var selected = AIRTIME.library.getSelectedData();
    mod.confirmDeleteWithUsage(selected, function () {
      var aData = selected,
        item,
        temp,
        aMedia = [],
        currentObjId = $(".side_playlist.active-tab").find(".obj_id").val(),
        currentObjType = $(".side_playlist.active-tab").find(".obj_type").val(),
        closeObj = false;

      // process selected files/playlists.
      for (item in aData) {
        temp = aData[item];
        if (temp !== null && temp.hasOwnProperty("id")) {
          aMedia.push({ id: temp.id, type: temp.ftype });
          if (
            (temp.id == currentObjId && temp.ftype === currentObjType) ||
            (temp.id == currentObjId &&
              temp.ftype === "stream" &&
              currentObjType === "webstream")
          ) {
            closeObj = true;
          }
        }
      }

      AIRTIME.library.fnDeleteItems(aMedia);
    });
  };

  // RASTATIME 2026-10-09 - filter indicator: the "X of N tracks" count and
  // the "x" sit INSIDE the search box at its right end, left of the
  // advanced-search caret, vertically centred (operator 2026-10-18: right,
  // not left); the typed text stops before them (padding-right).  The box
  // spans the whole line on the dashboard, so a placement after it would
  // be off the panel.  Absolute inside the library table's
  // .dataTables_filter, measured from the input's box.
  mod.placeFilterIndicator = function () {
    var $filter = $("#library_display")
      .closest(".dataTables_wrapper")
      .find(".dataTables_filter");
    var $input = $filter.find('input[type="text"], input[type="search"]');
    var $clear = $("#lib-filter-clear");
    var $count = $("#lib-filter-count");
    var caretWidth = $("#advanced-options").find("button").outerWidth() || 0;
    if (!$filter.length || !$input.length) {
      return;
    }
    $input.css("padding-left", "");
    if (!$filter.hasClass("rt-filter-active")) {
      $input.css("padding-right", caretWidth);
      return;
    }
    var fr = $filter[0].getBoundingClientRect();
    var ir = $input[0].getBoundingClientRect();
    var right = fr.right - ir.right + caretWidth; // left of the caret
    var mid = ir.top - fr.top + ir.height / 2;
    $clear.css({
      right: right,
      top: mid - $clear.outerHeight() / 2,
      left: "auto",
    });
    right += $clear.outerWidth();
    $count.css({
      right: right,
      top: mid - $count.outerHeight() / 2,
      left: "auto",
    });
    $input.css(
      "padding-right",
      right + $count.outerWidth() + 10 - (fr.right - ir.right),
    );
    // RASTATIME 2026-10-23 - the box is measured while the layout may
    // still move (advanced-search panel opening, dialog settling, fonts):
    // the count then sat at the input's LEFT edge over the typed text
    // (operator).  Measure once more on the next frame and settle.
    if (!mod._placeAgain) {
      mod._placeAgain = true;
      var again = function () {
        mod._placeAgain = false;
        mod.placeFilterIndicator();
      };
      if (window.requestAnimationFrame) {
        window.requestAnimationFrame(function () {
          window.requestAnimationFrame(again);
        });
      } else {
        window.setTimeout(again, 50);
      }
    }
  };

  // RASTATIME 2026-10-18 - the count names the selected media type
  // (operator: "0 of 32 tracks" was wrong for smart blocks and the rest).
  mod.filterCountFormat = function (type) {
    var e = mod.MediaTypeIntegerEnum;
    var formats = {};
    formats[e.FILE] = "%s of %s tracks";
    formats[e.PLAYLIST] = "%s of %s playlists";
    formats[e.BLOCK] = "%s of %s smart blocks";
    formats[e.WEBSTREAM] = "%s of %s webstreams";
    formats[e.PODCAST] = "%s of %s podcasts";
    formats[e.LINEIN] = "%s of %s line inputs";
    return formats[type] || formats[e.FILE];
  };

  // RASTATIME 2026-10-08 - toolbar "Edit" with several tracks selected: one
  // dialog for all of them; empty fields stay unchanged (bulk-edit-file-md).
  mod.openBulkEditDialog = function (ids) {
    if (!ids || ids.length < 2) {
      return;
    }
    $.get(
      baseUrl + "library/bulk-edit-file-md",
      { count: ids.length },
      function (html) {
        var $dialog = $("<div id='bulk_md_dialog'></div>").html(html);
        $("body").append($dialog);
        $dialog.dialog({
          title: $.i18n._("Edit metadata of the selected tracks"),
          width: 520,
          height: "auto",
          modal: true,
          resizable: false,
          dialogClass: "bulk-md-dialog-wrapper",
          buttons: [
            {
              text: $.i18n._("Apply"),
              class: "btn",
              click: function () {
                var data = $dialog.find("form").serializeArray();
                $dialog.dialog("option", "disabled", true);
                // RASTATIME 2026-10-09 - ids and fields travel as ONE string
                // each: 1,000 selected tracks as ids[] plus the field pairs
                // exceeded PHP's max_input_vars (1000) and the server saw no
                // field at all ("Fill at least one field" on 1,000 tracks).
                $.post(
                  baseUrl + "library/bulk-edit-file-md",
                  { format: "json", ids: ids.join(","), data: JSON.stringify(data) },
                  function (json) {
                    $dialog.dialog("option", "disabled", false);
                    if (json && json.ok) {
                      var msg = $.i18n._("Updated %s track(s).").replace("%s", json.updated);
                      if (json.denied) {
                        msg += " " + $.i18n._("No permission for %s track(s).").replace("%s", json.denied);
                      }
                      // RASTATIME 2026-11-08 - "Track disabled: No" clears passed expiry dates
                      if (json.expiry_cleared) {
                        msg +=
                          " " +
                          $.i18n
                            ._("Cleared the passed expiry date of %s track(s).")
                            .replace("%s", json.expiry_cleared);
                      }
                      // RASTATIME 2026-11-08 - ... and enable dates still ahead
                      if (json.enable_cleared) {
                        msg +=
                          " " +
                          $.i18n
                            ._("Cleared the pending enable date of %s track(s).")
                            .replace("%s", json.enable_cleared);
                      }
                      alert(msg);
                      $dialog.dialog("close");
                      oTable.fnStandingRedraw();
                      mod.selectNone();
                    } else if (json && json.error === "nothing-to-change") {
                      alert($.i18n._("Fill at least one field; empty fields stay unchanged."));
                    } else if (json && json.error === "invalid" && json.messages) {
                      // RASTATIME 2026-11-08 - say what was refused
                      var lines = [];
                      $.each(json.messages, function (field, errs) {
                        $.each(errs, function (key, text) {
                          lines.push(text);
                        });
                      });
                      alert($.i18n._("The metadata could not be saved.") + "\n\n" + lines.join("\n"));
                    } else {
                      alert($.i18n._("The metadata could not be saved."));
                    }
                  },
                ).fail(function () {
                  $dialog.dialog("option", "disabled", false);
                  alert($.i18n._("The metadata could not be saved."));
                });
              },
            },
            {
              text: $.i18n._("Cancel"),
              class: "btn",
              click: function () {
                $dialog.dialog("close");
              },
            },
          ],
          close: function () {
            $(this).dialog("destroy").remove();
          },
        });
      },
    );
  };

  // RASTATIME 2026-09-30 - toolbar "Cue Points": re-detect the cue points
  // of the selected files and let the upcoming shows follow.
  mod.fnRedetectCuePoints = function () {
    var aData = AIRTIME.library.getSelectedData(),
      aMedia = [],
      item;
    for (item in aData) {
      if (aData[item] !== null && aData[item].ftype === "audioclip") {
        aMedia.push({ id: aData[item].id, type: "audioclip" });
      }
    }
    if (aMedia.length === 0) {
      return;
    }
    if (
      !confirm(
        $.i18n._(
          "Re-detect the cue points of the selected file(s) from their audio? Upcoming shows that schedule them are laid out again.",
        ),
      )
    ) {
      return;
    }
    AIRTIME.button.disableButton("btn-group #sb-cuepoints", false);
    $.post(
      baseUrl + "library/redetect-cue-points",
      { format: "json", media: aMedia },
      function (json) {
        if (json.message !== undefined) {
          alert(json.message);
        }
        oTable.fnStandingRedraw();
        AIRTIME.button.enableButton("btn-group #sb-cuepoints", false);
      },
    ).fail(function () {
      alert($.i18n._("The cue points could not be re-detected."));
      AIRTIME.button.enableButton("btn-group #sb-cuepoints", false);
    });
    mod.selectNone();
  };

  mod.handleAjaxError = function (r) {
    // If the request was denied due to permissioning
    if (r.status === 403) {
      var wrapper = $("#library_display_wrapper"),
        text = $.i18n._("You don't have permission to view the library.");
      // RASTATIME 2026-10-25 - the DataTables 1.13 layout has no
      // .empty_placeholder: the shared helper shows a note instead (guests)
      if (AIRTIME.widgets && AIRTIME.widgets.Table) {
        AIRTIME.widgets.Table.showAccessDenied(wrapper, text);
        return;
      }
      // Hide the processing div
      wrapper.find(".dt-process-rel").hide();
      wrapper.find(".empty_placeholder_text").text(text);
      wrapper.find(".empty_placeholder").show();
    }
  };

  libraryInit = function () {
    $libContent = $("#library_content");

    /*
     * Icon hover states in the toolbar.
     */

    var colReorderMap = new Array();

    $libTable = $("#library_display");

    // RASTATIME 2026-09-29: the decorated cells are column renderers, not
    // fnCreatedRow edits.  ColReorder rewrites every cell from the row data
    // (rows().invalidate("data")) whenever the columns are reordered - by a
    // drag or by the saved layout on load - and only a renderer runs again
    // then; the fnCreatedRow edits fell back to the raw values (track type
    // id, artwork path, an empty but clickable preview cell).
    var previewIcons = {
      audioclip: [$.i18n._("Track preview"), "icon_audioclip.png"],
      playlist: [$.i18n._("Playlist preview"), "icon_playlist.png"],
      block: [$.i18n._("Smart Block"), "icon_smart-block.png"],
      stream: [$.i18n._("Webstream preview"), "icon_webstream.png"],
    };

    function renderCheckbox(data, type, row) {
      return "<input type='checkbox' name='cb_" + row.id + "'>";
    }

    // RASTATIME 2026-12-09 - the Disabled column names the cause.  disabled
    // = by hand OR Expiry Date reached (from 00:00 of that day) OR Enabled
    // From still ahead (StoredFile::DISABLED_SQL); the feed carries the two
    // dates, so only "by hand" is what remains when neither explains it.
    function renderDisabled(data, type, row) {
      if (!mod.isDisabledRow(row)) {
        return "";
      }
      var causes = mod.disabledCauses(row).map(function (cause) {
        return $.i18n._(cause);
      });
      return $.i18n._("Yes") + " (" + causes.join(", ") + ")";
    }

    // image is empty from the backend; the showbuilder's fnRowCallback
    // stores the lock icon there for audio the browser cannot play.
    function renderPreview(data, type, row) {
      if (data) {
        return data;
      }
      var icon = previewIcons[row.ftype];
      return icon
        ? '<img title="' +
            icon[0] +
            '" src="' +
            baseUrl +
            "css/images/" +
            icon[1] +
            '">'
        : "";
    }

    function renderArtwork(data, type, row) {
      if (row.ftype !== "audioclip") {
        return "";
      }
      // RASTATIME 2026-11-06 - artwork_data is a cacheable URL (library/artwork),
      // no longer a Data URI (no loading="lazy": the covers of the visible
      // rows did not load with it in the scroll container)
      if (row.artwork_data) {
        return (
          '<img class="img_small" id="' +
          row.id +
          '" width="28" height="28" decoding="async" src="' +
          row.artwork_data +
          '">'
        );
      }
      return (
        '<img class="img_small" width="28" height="28" src="' +
        baseUrl +
        'css/images/no-cover.jpg">'
      );
    }

    function renderIsScheduled(data) {
      return data ? '<span class="small-icon is_scheduled"></span>' : "";
    }

    // TRACKTYPES lists the visible types only; a hidden one shows nothing.
    // RASTATIME 2026-09-29 (operator wish): the full type name ("Music",
    // "Jingles"), not the code.
    function renderTrackType(data) {
      var tt = data ? TRACKTYPES[data] : null;
      if (!tt) {
        return "";
      }
      var name = $("<div>").text(tt.name).html();
      return onDashboard
        ? "<div class='library_track_type_btn'>" + name + "</div>"
        : name;
    }

    function renderActions() {
      return "<div class='library_actions_btn'>...</div>";
    }

    // put hidden columns at the top to insure they can never be visible
    // on the table through column reordering.

    //IMPORTANT: WHEN ADDING A NEW COLUMN PLEASE CONSULT WITH THE WIKI
    // https://wiki.sourcefabric.org/display/CC/Adding+a+new+library+datatable+column
    var cols = [
      /* ftype */ {
        sTitle: "",
        mDataProp: "ftype",
        bSearchable: false,
        bVisible: false,
      },
      /* Checkbox */ {
        sTitle: "",
        mDataProp: "checkbox",
        mRender: renderCheckbox,
        bSortable: false,
        bSearchable: false,
        sWidth: "16px",
        sClass: "library_checkbox",
      },
      /* Type */ {
        // RASTATIME 2026-09-28 - labelled (operator wish): the column holds
        // the preview button (speaker / playlist / block icon).
        // 2026-10-27 - no heading any more, for Cover neither (operator:
        // the icons speak for themselves, the width goes to the text
        // columns); the Columns menu still names Cover (columnText below)
        sTitle: "",
        mDataProp: "image",
        mRender: renderPreview,
        bSortable: false,
        bSearchable: false,
        sWidth: "24px",
        sClass: "library_type",
        iDataSort: 0,
      },
      /* Artwork */ {
        sTitle: "",
        mDataProp: "artwork",
        mRender: renderArtwork,
        bSortable: false,
        bSearchable: false,
        sWidth: "32px",
        sClass: "library_artwork",
        iDataSort: 0,
      },
      /* Is Scheduled */ {
        sTitle: $.i18n._("Scheduled"),
        mDataProp: "is_scheduled",
        mRender: renderIsScheduled,
        bVisible: false,
        bSearchable: false,
        sWidth: "90px",
        sClass: "library_is_scheduled",
      },
      ///* Is Playlist */     { "sTitle" : $.i18n._("Playlist / Block")   , "mDataProp" : "is_playlist"  , "bSearchable" : false                 , "sWidth"      : "110px"                  , "sClass" : "library_is_playlist"}  ,
      /* Title */ {
        sTitle: $.i18n._("Title"),
        mDataProp: "track_title",
        sClass: "library_title",
        sWidth: "170px",
      },
      /* Creator */ {
        sTitle: $.i18n._("Creator"),
        mDataProp: "artist_name",
        sClass: "library_creator",
        sWidth: "160px",
      },
      /* Album */ {
        sTitle: $.i18n._("Album"),
        mDataProp: "album_title",
        bVisible: false,
        sClass: "library_album",
        sWidth: "150px",
      },
      /* Bit Rate */ {
        sTitle: $.i18n._("Bit Rate"),
        mDataProp: "bit_rate",
        bVisible: false,
        sClass: "library_bitrate",
        sWidth: "80px",
      },
      /* BPM */ {
        sTitle: $.i18n._("BPM"),
        mDataProp: "bpm",
        bVisible: false,
        sClass: "library_bpm",
        sWidth: "50px",
      },
      /* Key - RASTATIME 2026-11-15: cc_files.musical_key (migration 0086),
         a Camelot code shown as "8A · Am" (MUSICAL_KEYS from the layout
         plugin); sorting by it walks round the wheel.  Hidden by default. */ {
        sTitle: $.i18n._("Key"),
        mDataProp: "musical_key",
        bVisible: false,
        sClass: "library_key",
        sWidth: "80px",
        mRender: function (data, type) {
          if (type !== "display" || !data) {
            return data || "";
          }
          var labels = typeof MUSICAL_KEYS === "object" ? MUSICAL_KEYS : {};
          return $("<span>").text(labels[data] || data).html();
        },
      },
      /* Brightness - RASTATIME 2026-11-14: 1 (dark) .. 10 (bright),
         cc_files.brightness (migration 0085), measured by the task
         RASTATIME-AudioFeatures or set in Edit Track; hidden by default. */ {
        sTitle: $.i18n._("Brightness"),
        mDataProp: "brightness",
        bVisible: false,
        sClass: "library_bpm",
        sWidth: "60px",
      },
      /* Composer */ {
        sTitle: $.i18n._("Composer"),
        mDataProp: "composer",
        bVisible: false,
        sClass: "library_composer",
        sWidth: "150px",
      },
      /* Conductor */ {
        sTitle: $.i18n._("Conductor"),
        mDataProp: "conductor",
        bVisible: false,
        sClass: "library_conductor",
        sWidth: "125px",
      },
      /* Copyright */ {
        sTitle: $.i18n._("Copyright"),
        mDataProp: "copyright",
        bVisible: false,
        sClass: "library_copyright",
        sWidth: "125px",
      },
      /* Country - RASTATIME 2026-11-08: the COUNTRY tag (cc_files.country,
         migration 0081), hidden by default, searchable as text. */ {
        sTitle: $.i18n._("Country"),
        mDataProp: "country",
        bVisible: false,
        sClass: "library_country",
        sWidth: "110px",
      },
      /* Cue In */ {
        sTitle: $.i18n._("Cue In"),
        mDataProp: "cuein",
        bVisible: false,
        sClass: "library_length",
        sWidth: "80px",
      },
      /* Cue Out */ {
        sTitle: $.i18n._("Cue Out"),
        mDataProp: "cueout",
        bVisible: false,
        sClass: "library_length",
        sWidth: "80px",
      },
      /* Description */ {
        sTitle: $.i18n._("Description"),
        mDataProp: "description",
        bVisible: false,
        sClass: "library_description",
        sWidth: "150px",
      },
      /* Encoded */ {
        sTitle: $.i18n._("Encoded By"),
        mDataProp: "encoded_by",
        bVisible: false,
        sClass: "library_encoded",
        sWidth: "150px",
      },
      /* Energy - RASTATIME 2026-11-14: 1 (calm) .. 10 (very energetic),
         cc_files.energy (migration 0085), like Brightness; hidden by default. */ {
        sTitle: $.i18n._("Energy"),
        mDataProp: "energy",
        bVisible: false,
        sClass: "library_bpm",
        sWidth: "60px",
      },
      /* Track Type */ {
        sTitle: $.i18n._("Type"),
        mDataProp: "track_type_id",
        mRender: renderTrackType,
        sClass: "library_track_type",
        sWidth: "80px",
      },
      /* Genre */ {
        sTitle: $.i18n._("Genre"),
        mDataProp: "genre",
        sClass: "library_genre",
        sWidth: "100px",
      },
      /* ISRC Number */ {
        sTitle: $.i18n._("ISRC"),
        mDataProp: "isrc_number",
        bVisible: false,
        sClass: "library_isrc",
        sWidth: "150px",
      },
      /* Label */ {
        sTitle: $.i18n._("Label"),
        mDataProp: "label",
        bVisible: false,
        sClass: "library_label",
        sWidth: "125px",
      },
      /* Language */ {
        sTitle: $.i18n._("Language"),
        mDataProp: "language",
        bVisible: false,
        sClass: "library_language",
        sWidth: "125px",
      },
      /* Last Modified */ {
        sTitle: $.i18n._("Last Modified"),
        mDataProp: "mtime",
        bVisible: false,
        sClass: "library_modified_time",
        sWidth: "155px",
      },
      /* RASTATIME 2026-05-16 - Expiry Date + Disabled columns.
         Hidden by default; operator toggles via the columns picker.
         expires_at is YYYY-MM-DD string from the searchFiles backend,
         disabled is a 't'/'f' from PostgreSQL bool, normalised in the
         backend formatter. */
      /* Expiry Date - share class + width with Last Modified / Last
         Played so the header stays single-line and the column lines
         up visually with its siblings. */
      /* Enabled From - RASTATIME 2026-11-08: the enable date (migration
         0080), hidden by default, shaped like Expiry Date. */ {
        sTitle: $.i18n._("Enabled From"),
        mDataProp: "enabled_from",
        bVisible: false,
        sClass: "library_modified_time",
        sWidth: "155px",
      },
      {
        sTitle: $.i18n._("Expiry Date"),
        mDataProp: "expires_at",
        bVisible: false,
        sClass: "library_modified_time",
        sWidth: "155px",
      },
      /* Disabled - boolean, narrow column.  RASTATIME 2026-12-09: says why
         (the row itself is greyed out, see fnRowCallback). */ {
        sTitle: $.i18n._("Disabled"),
        mDataProp: "disabled",
        mRender: renderDisabled,
        bVisible: false,
        sClass: "library_disabled",
        sWidth: "70px",
      },
      /* Last Played */ {
        sTitle: $.i18n._("Last Played"),
        mDataProp: "lptime",
        bVisible: false,
        sClass: "library_modified_time",
        sWidth: "155px",
      },
      /* Length */ {
        sTitle: $.i18n._("Length"),
        mDataProp: "length",
        sClass: "library_length",
        sWidth: "80px",
      },
      /* Mime */ {
        sTitle: $.i18n._("Mime"),
        mDataProp: "mime",
        bVisible: false,
        sClass: "library_mime",
        sWidth: "80px",
      },
      /* Mood */ {
        sTitle: $.i18n._("Mood"),
        mDataProp: "mood",
        bVisible: false,
        sClass: "library_mood",
        sWidth: "70px",
      },
      /* Owner */ {
        sTitle: $.i18n._("Owner"),
        mDataProp: "owner_id",
        bVisible: false,
        sClass: "library_language",
        sWidth: "125px",
      },
      /* Play Count - RASTATIME 2026-10-07: times aired (playout history),
         hidden by default, sortable, range-searchable. */ {
        sTitle: $.i18n._("Play Count"),
        mDataProp: "play_count",
        bVisible: false,
        sClass: "library_bpm",
        sWidth: "90px",
      },
      /* Replay Gain */ {
        sTitle: $.i18n._("Replay Gain"),
        mDataProp: "replay_gain",
        bVisible: false,
        sClass: "library_replay_gain",
        sWidth: "125px",
      },
      /* Sample Rate */ {
        sTitle: $.i18n._("Sample Rate"),
        mDataProp: "sample_rate",
        bVisible: false,
        sClass: "library_sr",
        sWidth: "125px",
      },
      /* Track Number */ {
        sTitle: $.i18n._("Track Number"),
        mDataProp: "track_number",
        bVisible: false,
        sClass: "library_track",
        sWidth: "125px",
      },
      /* Upload Time */ {
        sTitle: $.i18n._("Uploaded"),
        mDataProp: "utime",
        sClass: "library_upload_time",
        sWidth: "155px",
      },
      /* Website */ {
        sTitle: $.i18n._("Website"),
        mDataProp: "info_url",
        bVisible: false,
        sClass: "library_url",
        sWidth: "150px",
      },
      /* Year */ {
        sTitle: $.i18n._("Year"),
        mDataProp: "year",
        bVisible: false,
        sClass: "library_year",
        sWidth: "60px",
      },
      /* Teaser - RASTATIME 2026-10-16: "Show name (today)" of a teaser
         jingle (cc_files.teaser_show_id / teaser_type), hidden by default,
         searchable as text. */ {
        sTitle: $.i18n._("Teaser"),
        mDataProp: "teaser",
        bVisible: false,
        sClass: "library_teaser",
        sWidth: "150px",
      },
      /* ID - RASTATIME 2026-10-16 (operator wish): the database id of a
         file, visible by default, sortable, range-searchable.  Playlists,
         smart blocks, webstreams and line-ins have their own number
         ranges, so their cells stay empty. */ {
        sTitle: $.i18n._("ID"),
        mDataProp: "id",
        mRender: function (data, type, full) {
          return full.ftype === "audioclip" ? data : "";
        },
        sClass: "library_id",
        sWidth: "60px",
      },
      /* File Name */ {
        sTitle: $.i18n._("File Name"),
        mDataProp: "filepath",
        bVisible: false,
        sClass: "library_file",
        sWidth: "170px",
      },
    ];

    if (onDashboard) {
      cols.push(
        /* Context Menu */ {
          sTitle: $.i18n._("Actions"),
          mDataProp: "options",
          mRender: renderActions,
          bSortable: false,
          bSearchable: false,
          sWidth: "60px",
          sClass: "library_actions",
        },
      );
    }

    // RASTATIME 2026-11-08 - column indices by name: the fixed numbers of
    // LibreTime 4.5 (35 = Actions, 29 = the default sort) drifted as
    // columns were added (35 had become Website, which the column picker
    // then left out, while Actions could be hidden)
    var colIndex = function (prop) {
      for (var i = 0; i < cols.length; i++) {
        if (cols[i].mDataProp === prop) {
          return i;
        }
      }
      return 0;
    };
    var colExclude = onDashboard ? [0, 1, 2, 3, colIndex("options")] : [0, 1, 2];

    /*  ############################################
                            DATATABLES
            ############################################ */

    // RASTATIME 2026-06-01 (JS-modernization stage 2): on ?jq3 the modern
    // DataTables Buttons extension is loaded, which we use to detect the 1.13
    // stack.  The fork-specific options (ColVis/ColReorder) are set after this
    // base config so they can branch old (1.9) vs modern (1.13).
    var dtModern = !!($.fn.dataTable && $.fn.dataTable.Buttons);
    var libDtOpts = {
      // put hidden columns at the top to insure they can never be visible
      // on the table through column reordering.

      //IMPORTANT: WHEN ADDING A NEW COLUMN PLEASE CONSULT WITH THE WIKI
      // https://wiki.sourcefabric.org/display/CC/Adding+a+new+library+datatable+column
      aoColumns: cols,
      bProcessing: true,
      bServerSide: true,
      iDisplayLength: 25,
      // RASTATIME 2026-10-09 - operator wish: 500 and 1000 in the page-length
      // menu.  2026-10-16: "All" (-1) dropped - with 21,700 tracks the feed
      // is 75 MB and the browser never finishes rendering the rows (library
      // spinner for ever); 2000 is the new top.  2026-10-27: 200 added.
      aLengthMenu: [
        [25, 50, 100, 200, 500, 1000, 2000],
        [25, 50, 100, 200, 500, 1000, 2000],
      ],
      bStateSave: true,
      fnStateSaveParams: function (oSettings, oData) {
        // remove oData components we don't want to save: searches must NOT
        // persist across page loads (otherwise the table comes back filtered
        // while the rebuilt advanced-search panel is empty + collapsed).
        delete oData.oSearch; // DataTables 1.9 global search
        delete oData.aoSearchCols; // DataTables 1.9 per-column searches
        // RASTATIME 2026-06-04 (?jq3): DataTables 1.13 renamed the state search
        // fields, so the 1.9 deletes above silently miss on the modern stack and
        // the search leaked into saved state.  Strip the 1.13 shapes too, but
        // keep columns[].visible so column show/hide still persists.
        delete oData.search; // DataTables 1.13 global search
        if (oData.columns) {
          $.each(oData.columns, function (i, c) {
            if (c && c.search) {
              c.search.search = "";
            }
          });
        }
        // RASTATIME 2026-09-29: the layout is kept, not the page - a page
        // saved days ago can lie beyond the end of today's result set.
        delete oData.start;
      },
      fnStateLoadParams: function (oSettings, oData) {
        // RASTATIME 2026-10-16 - a saved "All" (-1) or oversized page length
        // comes back as 100 (see aLengthMenu)
        if (oData && (oData.length === -1 || oData.length > 2000)) {
          oData.length = 100;
        }
        if (oData && (oData.iLength === -1 || oData.iLength > 2000)) {
          oData.iLength = 100;
        }
        // RASTATIME 2026-06-04 (?jq3): never restore a persisted search (see
        // fnStateSaveParams).  Stripping on load as well neutralises any search
        // already left in an older saved state, so the very first page load
        // after this fix is clean -- without waiting for the next state save.
        delete oData.oSearch;
        delete oData.aoSearchCols;
        delete oData.search;
        delete oData.start;
        if (oData.columns) {
          $.each(oData.columns, function (i, c) {
            if (c && c.search) {
              c.search.search = "";
            }
          });
          // The Actions column (last in original order, which is how
          // ColReorder saves the columns) always stays visible.
          if (onDashboard && oData.columns.length) {
            oData.columns[oData.columns.length - 1].visible = true;
          }
        }
      },

      sAjaxSource: baseUrl + "Library/contents-feed",
      sAjaxDataProp: "files",

      fnServerData: function (sSource, aoData, fnCallback) {
        /*
         * The fields are validated when they change (wireModernColumnFilter).
         * We also need to check it here
         * because datatable is redrawn everytime an action is performed
         * in the Library page. In order for datatable to redraw the
         * advanced search fields MUST all be valid.
         */
        var advSearchFields = $("div#advanced_search").children(":visible");
        var advSearchValid = validateAdvancedSearch(advSearchFields);
        var type;
        aoData.push({ name: "format", value: "json" });
        aoData.push({ name: "advSearch", value: advSearchValid });

        // push whether to search files/playlists or all.
        type = $(".media_type_selector.selected").data("selection-id");
        type =
          type === undefined
            ? AIRTIME.library.MediaTypeIntegerEnum.DEFAULT
            : type;
        aoData.push({ name: "type", value: type });

        $.ajax({
          dataType: "json",
          type: "POST",
          url: sSource,
          data: aoData,
          success: fnCallback,
          error: mod.handleAjaxError,
        }).done(function (data) {
          // RASTATIME 2026-10-09 - filter indicator (operator wish): the
          // dashboard carries #lib-filter-message (an id - upstream looked
          // for a class and never found it, so the text never showed).
          // While search text or an advanced field is set, the search bar
          // says "X of N tracks" (noun per media type, 2026-10-18), gets
          // the accent border (.rt-filter-active) and offers the clear
          // button.  Everything is scoped to THIS table's wrapper: the
          // podcast table under the same #library_content has a search
          // box of its own (widgets/table.js) and used to inherit the
          // count of the library table.
          var $libWrapper = $libTable.closest(".dataTables_wrapper");
          var filterMessage = $libWrapper
            .find(".filter-message")
            .add("#lib-filter-message");
          // DataTables 1.13 renders the box as <input type="search">
          var searchInput = $libContent.find(
            '.dataTables_filter input[type="text"], .dataTables_filter input[type="search"]',
          );
          var advancedSet =
            $("#advanced_search")
              .find('input[type="text"], select')
              .filter(function () {
                return $.trim($(this).val() || "") !== "";
              }).length > 0;
          // active = the operator set something (search text or an advanced
          // field); a bare difference between total and shown rows is not a
          // filter of theirs
          var filterActive =
            $.trim(searchInput.val() || "") !== "" || advancedSet;
          // the caret button keeps no text; count and "x" live in the
          // filter div, placed right after the input (mod.placeFilterIndicator)
          filterMessage.text("");
          var $filter = $libWrapper.find(".dataTables_filter");
          var $count = $filter.find("#lib-filter-count");
          if (!$count.length) {
            $count = $("<span id='lib-filter-count'></span>").appendTo($filter);
          }
          if (!$("#lib-filter-clear").parent().is($filter)) {
            $("#lib-filter-clear").appendTo($filter);
          }
          if (filterActive) {
            $count.text(
              $.i18n
                ._(mod.filterCountFormat(type))
                .replace("%s", Number(data.iTotalDisplayRecords).toLocaleString())
                .replace("%s", Number(data.iTotalRecords).toLocaleString()),
            );
            $(".empty_placeholder").hide();
            $libTable.find("tr:has(td.dataTables_empty)").show();
          } else {
            $count.text("");
          }
          $filter.toggleClass("rt-filter-active", filterActive);
          $count.toggle(filterActive);
          $("#lib-filter-clear").toggle(filterActive);
          mod.placeFilterIndicator(); // also sets the input's padding-right
          if (!$('#advanced_search input[type="text"]').is(":focus")) {
            $libContent.find('.dataTables_filter input[type="text"]').focus();
          }
        });
      },
      // RASTATIME 2026-12-09 - disabled tracks are greyed out on every
      // library screen.  The class sits on the tr, which a ColReorder
      // invalidate leaves alone, and fnRowCallback runs on every draw.
      fnRowCallback: function (nRow, aData) {
        AIRTIME.library.fnRowCallback.apply(this, arguments);
        $(nRow).toggleClass("lib-disabled", mod.isDisabledRow(aData));
      },
      fnCreatedRow: function (nRow, aData, iDataIndex, aCells) {
        // RASTATIME 2026-09-29: the cell contents come from the column
        // renderers (see previewIcons); only the click handlers are bound
        // here.  aCells holds every cell of the row, also those of columns
        // hidden right now (nRow only carries the visible ones); the td
        // elements survive a ColReorder invalidate, their handlers with them.
        var $cells = $(aCells);

        if (onDashboard) {
          $cells.filter("td.library_actions").on("click", function (e) {
            $(this).contextMenu({
              x: $(e.target).offset().left,
              y: $(e.target).offset().top,
            });
          });

          var has_type = !(
            aData.track_type_id == null ||
            aData.track_type_id == undefined ||
            aData.track_type_id == 0
          );

          $cells
            .filter("td.library_track_type")
            .on("click", function (e) {
              $.getJSON(baseUrl + "api/track-types", function (json) {
                var type_enabled = false;
                $.each(json, function (key, value) {
                  if (value["id"] == aData.track_type_id) {
                    $(
                      "#au_" +
                        aData.id +
                        " td.library_track_type div.library_track_type_btn",
                    ).rtTooltip({
                      overwrite: false,
                      content: {
                        text: value["type_name"],
                      },
                      style: {
                        classes: "track-type-tip",
                        widget: true,
                        def: false,
                        position: {
                          target: $(
                            "#au_" + aData.id + " td.library_track_type",
                          ), // my target
                          my: "bottom center",
                          at: "top center",
                          adjust: {
                            x: 50,
                          },
                        },
                        tip: {
                          height: 5,
                          width: 12,
                          corner: "bottom left",
                          mimic: "left",
                        },
                      },
                      show: {
                        ready: true,
                      },
                      hide: {
                        delay: 200,
                        fixed: true,
                      },
                    });

                    type_enabled = true;
                  }
                });

                if (type_enabled == false && has_type == true) {
                  alert("This type is disabled.");
                }
              });
            });
        }
      },
      // remove any selected nodes before the draw.
      fnPreDrawCallback: function (oSettings) {
        // make sure any dragging helpers are removed or else they'll be
        // stranded on the screen.
        $("#draggingContainer").remove();
      },
      fnDrawCallback: AIRTIME.library.fnDrawCallback,

      aaSorting: [[colIndex("owner_id"), "desc"]], // index 29 since 2026-10-16
      sPaginationType: "full_numbers",
      bJQueryUI: true,
      bAutoWidth: false,
      oLanguage: getLibraryDatatableStrings(),

      bScrollCollapse: false,
    };

    // RASTATIME 2026-06-01 (JS-modernization stage 2): the 2012 ColVis (sDom 'C')
    // + ColReorder (sDom 'R') do not register on DataTables 1.13, so on ?jq3 use
    // the modern Buttons (colvis) + ColReorder 1.6; on the default (1.9) keep the
    // old sDom 'R'/'C' + oColVis/oColReorder.
    if (dtModern) {
      // RASTATIME 2026-06-03: keep the leading 'R' (the modern ColReorder 1.6
      // build registers the feature letter) but the table 't' must be BARE --
      // NOT wrapped in a <"dataTables_scrolling"> div.  Nesting the 38-column
      // library table in that constrained scroll container aborts the
      // DataTables 1.13 init (the build detaches the table and never re-attaches
      // it -- no exception, no warning).  Column visibility is provided by the
      // programmatic Buttons (colvis) instance built right after init below; the
      // 'C' is a harmless empty toolbar slot (legacy ColVis is not loaded on jq3).
      libDtOpts.sDom =
        'Rf<"dt-process-rel"r><"H"<"library_toolbar"C>>t<"F"lip>';
    } else {
      // z = ColResize, R = ColReorder, C = ColVis
      libDtOpts.sDom =
        'Rf<"dt-process-rel"r><"H"<"library_toolbar"C>><"dataTables_scrolling"t<".empty_placeholder"<".empty_placeholder_image"><".empty_placeholder_text">>><"F"lip>>';
      libDtOpts.oColVis = {
        sAlign: "right",
        aiExclude: colExclude,
        sSize: "css",
        fnStateChange: setFilterElement,
        buttonText: $.i18n._("Columns"),
        iOverlayFade: 0,
      };
      libDtOpts.oColReorder = {
        iFixedColumnsRight: 1,
        iFixedColumns: 3,
      };
    }

    // RASTATIME 2026-09-29: the layout is saved per user on the server; the
    // Schedule Tracks dialog (no Actions column) has a layout of its own.
    $.extend(
      libDtOpts,
      rtDatatableServerState(
        baseUrl + "usersettings/get-library-datatable",
        baseUrl + "usersettings/set-library-datatable",
        onDashboard ? {} : { table: "builder" },
        // RASTATIME 2026-11-06 - the column profiles travel with the layout
        // (one synchronous request on open instead of two; the second used to
        // wait ~1 s for a free PHP worker while the first feed was running)
        function (state) {
          if (state && state.rtColumnProfiles) {
            mod.setColumnProfiles(state.rtColumnProfiles);
            delete state.rtColumnProfiles;
          }
        },
      ),
    );

    mod.libraryDataTable = $libTable.dataTable(libDtOpts);

    // RASTATIME 2026-06-03: the scroll container could not live in the sDom
    // (nesting the 38-column table in <"dataTables_scrolling"> aborts the 1.13
    // init), so wrap the freshly-built table in it here.  Post-init the build is
    // already complete, so this is safe, and the existing .dataTables_scrolling
    // CSS (absolute fill + overflow:auto) restores vertical + horizontal
    // scrolling exactly like the legacy path.  Only on ?jq3 -- the legacy sDom
    // already nests the table itself.
    if (dtModern) {
      $libTable.wrap('<div class="dataTables_scrolling"></div>');
    }

    // RASTATIME 2026-10-09 - a page change shows the top of the new page
    // (operator wish): the scroll container kept its old offset, so page 2
    // opened somewhere in the middle.  'page' fires before the server-side
    // draw, so remember it and scroll once the new rows are in.  The 1.13
    // triggers are namespaced ('page.dt'), and jQuery hands a namespaced
    // trigger only to handlers bound with that namespace.
    var libPageChanged = false;
    $libTable.on("page.dt", function () {
      libPageChanged = true;
    });
    $libTable.on("draw.dt", function () {
      if (libPageChanged) {
        libPageChanged = false;
        $libTable.closest(".dataTables_scrolling").scrollTop(0);
      }
    });

    // RASTATIME 2026-06-03 (JS-modernization stage 2): construct the modern
    // Buttons (colvis) AFTER the table is built and drop its container into the
    // toolbar slot.  Using the 'B' sDom feature letter silently aborts the
    // DataTables 1.13 init (table detached during DOM build, no error/warning),
    // so the programmatic Buttons API is the only reliable path.  Wrapped so a
    // colvis failure can never take the whole table down.
    if (dtModern && $.fn.dataTable.Buttons) {
      try {
        var libColVis = new $.fn.dataTable.Buttons($libTable.DataTable(), {
          buttons: [
            {
              extend: "colvis",
              // Icon only (no "Columns" label) -- the toolbar is crowded, so the
              // colvis shows just the columns icon + the Buttons down-arrow.
              text: '<i class="icon-white icon-th-list"></i>',
              titleAttr: $.i18n._("Columns"),
              columns: ":gt(2)", // first 3 columns are fixed, never toggled
              // the Cover column has no heading (2026-10-27); name it here
              columnText: function (dt, idx, title) {
                var prop = dt.settings()[0].aoColumns[idx].mDataProp;
                return prop === "artwork" ? $.i18n._("Cover") : title;
              },
              // Buttons inserts the collection inline next to the button, where
              // the panel's overflow:hidden clips it to a thin strip.  'fixed'
              // renders it as a position:fixed panel that escapes the clip;
              // rtColvisAnchor() (below) re-anchors it directly under the button,
              // with the centered fallback kept if Floating UI is unavailable.
              collectionLayout: "fixed",
            },
          ],
        });
        libColVis
          .container()
          .appendTo($("#library_display_wrapper .library_toolbar"))
          .rtColvisAnchor();
      } catch (colVisErr) {
        // A colvis failure must never take the whole library table down.
        if (window.console) {
          console.warn("library colvis button init failed:", colVisErr);
        }
      }
    }

    $datatables[mod.DataTableTypeEnum.LIBRARY] = mod.libraryDataTable;
    // RASTATIME 2026-10-24 - column visibility per media type; the
    // advanced-search builder below is closure-local, expose it for the
    // profile switch
    mod.setColumnFilter = setColumnFilter;
    mod.initColumnProfiles($libTable, onDashboard ? "" : "builder");

    /*  ############################################
                          END DATATABLES
            ############################################ */

    function getTableHeight() {
      return $libContent.height() - 175;
    }

    function setColumnFilter(oTable) {
      // TODO : remove this dirty hack once js is refactored
      if (!oTable.fnSettings()) {
        return;
      }
      var aoCols = oTable.fnSettings().aoColumns;
      var advanceSearchDiv = $("div#advanced_search");
      advanceSearchDiv.empty();
      $.each(aoCols, function (i, ele) {
        if (ele.bSearchable) {
          var currentColId = ele._ColReorder_iOrigCol;

          var inputClass = "filter_column filter_number_text";
          var labelStyle = "style='margin-right:35px;'";
          if (
            libraryColumnTypes[ele.mDataProp] == "n" ||
            libraryColumnTypes[ele.mDataProp] == "i"
          ) {
            inputClass = "filterColumn filter_number_range";
            labelStyle = "";
          } else if (libraryColumnTypes[ele.mDataProp] == "tt") {
            inputClass = "filterColumn filter_track_type_select";
            labelStyle = "";
          }

          if (ele.bVisible) {
            advanceSearchDiv.append(
              "<div id='advanced_search_col_" +
                currentColId +
                "' class='control-group'>" +
                "<label class='control-label'" +
                labelStyle +
                ">" +
                ele.sTitle +
                "</label>" +
                "<div id='" +
                ele.mDataProp +
                "' class='controls " +
                inputClass +
                "'></div>" +
                "</div>",
            );
          } else {
            advanceSearchDiv.append(
              "<div id='advanced_search_col_" +
                currentColId +
                "' class='control-group' style='display:none;'>" +
                "<label class='control-label'" +
                labelStyle +
                ">" +
                ele.sTitle +
                "</label>" +
                "<div id='" +
                ele.mDataProp +
                "' class='controls " +
                inputClass +
                "'></div>" +
                "</div>",
            );
          }
        }
      });

      // RASTATIME 2026-11-11 - the 2012 columnFilter plugin branch is gone
      // (never ran: the Buttons stack is always loaded).
      // RASTATIME 2026-06-04 (?jq3): rebuild the same per-column filters on the
      // modern stack.  The backend contract is unchanged -- DataTables 1.13 in
      // legacy-compat mode still sends sSearch_{N}/mDataProp_{N}, a range is
      // just the "min~max" string the backend already parses, and fnServerData
      // already sends advSearch -- so we only populate the #advanced_search
      // slots and wire fnFilter (which fnSetFilteringDelay debounces).
      wireModernColumnFilter(oTable, aoCols);
    }

    // RASTATIME 2026-06-04 (?jq3 / DataTables 1.13): modern replacement for the
    // 2012 dataTables.columnFilter.js plugin (advanced per-column library
    // search).  Populates the #advanced_search slots built by setColumnFilter()
    // with the right control per column type and wires each to fnFilter:
    //   "s"  text   -> sSearch_{idx} = value      (backend ILIKE substring)
    //   "n"  range  -> sSearch_{idx} = "from~to"  (backend >= / <= bounds)
    //   "tt" select -> sSearch_{idx} = type id    (backend exact match)
    // fnFilter is debounced globally by fnSetFilteringDelay(350); the table's
    // fnServerData already sends advSearch + validates, so the PHP backend stays
    // byte-for-byte unchanged.
    function wireModernColumnFilter(oTable, aoCols) {
      var sRangeFormat = $.i18n._("From {from} to {to}");
      // Same three label fragments the plugin produced from sRangeFormat.
      function rangeLabelPart(place) {
        if (place === 0) {
          return sRangeFormat.substring(0, sRangeFormat.indexOf("{from}"));
        }
        if (place === 1) {
          return sRangeFormat.substring(
            sRangeFormat.indexOf("{from}") + 6,
            sRangeFormat.indexOf("{to}"),
          );
        }
        return sRangeFormat.substring(sRangeFormat.indexOf("{to}") + 4);
      }
      // Unit/format hints, identical to the forked plugin's range placeholders.
      function rangePlaceholder(dbname) {
        if (dbname === "bit_rate") {
          return $.i18n._("kbps");
        }
        if (dbname === "sample_rate") {
          return $.i18n._("kHz");
        }
        if (dbname === "utime" || dbname === "mtime" || dbname === "lptime") {
          return $.i18n._("yyyy-mm-dd");
        }
        if (dbname === "length" || dbname === "cuein" || dbname === "cueout") {
          return $.i18n._("hh:mm:ss.t");
        }
        return "";
      }
      // Reorder-proof: the backend pairs sSearch_{i} with mDataProp_{i} by the
      // current aoColumns position, and ColReorder rewrites aoColumns, so resolve
      // the live index by data name at filter time rather than caching it.
      function liveColIndex(dbname) {
        var cols = oTable.fnSettings().aoColumns;
        for (var i = 0; i < cols.length; i++) {
          if (cols[i].mData === dbname) {
            return i;
          }
        }
        return -1;
      }
      // fnSetFilteringDelay only debounces the global search box, not column
      // filters, so debounce the server round-trip here (one timer per column).
      var filterTimers = {};
      // Validate immediately so the inline valid/invalid icon updates on every
      // keystroke, then debounce the actual column search + redraw.
      function applyFilter(dbname, value) {
        var advSearchFields = $("div#advanced_search").children(":visible");
        if (!validateAdvancedSearch(advSearchFields)) {
          return;
        }
        clearTimeout(filterTimers[dbname]);
        filterTimers[dbname] = setTimeout(function () {
          var idx = liveColIndex(dbname);
          if (idx >= 0) {
            oTable.fnFilter(value, idx, false, false);
          }
        }, 350);
      }

      $.each(aoCols, function (i, ele) {
        if (!ele.bSearchable) {
          return;
        }
        var dbname = ele.mDataProp;
        var type = libraryColumnTypes[dbname];
        // Scoped to #advanced_search so a same-named id elsewhere can't match.
        var $slot = $("#advanced_search").find("#" + dbname);
        if ($slot.length === 0) {
          return;
        }
        $slot.empty();

        if (type === "tt") {
          // Track type: a <select> of all types (exact match on track_type_id).
          var $sel = $('<select class="filter_track_type_select"></select>');
          $sel.append(
            $("<option></option>")
              .attr("value", "")
              .text($.i18n._("All track types")),
          );
          if (typeof TRACKTYPES !== "undefined" && TRACKTYPES) {
            $.each(TRACKTYPES, function (id, tt) {
              $sel.append(
                $("<option></option>")
                  .attr("value", id)
                  .text(tt && (tt.name || tt.code) ? tt.name || tt.code : id),
              );
            });
          }
          $sel.on("change", function () {
            applyFilter(dbname, this.value);
          });
          $slot.append($sel);
        } else if (type === "n") {
          // Numeric / length / date: a From-To pair joined as "from~to".
          var ph = rangePlaceholder(dbname);
          var $from = $('<input type="text" class="number_range_filter"/>').attr(
            "placeholder",
            ph,
          );
          var $to = $('<input type="text" class="number_range_filter"/>').attr(
            "placeholder",
            ph,
          );
          $slot
            .append(document.createTextNode(rangeLabelPart(0)))
            .append($from)
            .append(document.createTextNode(rangeLabelPart(1)))
            .append($to)
            .append(document.createTextNode(rangeLabelPart(2)));
          $slot.wrapInner(
            '<span class="filterColumn filter_number_range"></span>',
          );
          var onRange = function () {
            var from = ($from.val() || "").trim();
            var to = ($to.val() || "").trim();
            applyFilter(
              dbname,
              from === "" && to === "" ? "" : from + "~" + to,
            );
          };
          $from.add($to).on("keyup change", onRange);
        } else {
          // String ("s") or any unmapped searchable column: plain substring text.
          var $inp = $('<input type="text" class="text_filter"/>');
          $slot.append($inp);
          $slot.wrapInner('<span class="filter_column filter_text"></span>');
          $inp.on("keyup change", function () {
            applyFilter(dbname, this.value);
          });
        }
      });
    }

    function setFilterElement(iColumn, bVisible) {
      var actualId = colReorderMap[iColumn];
      var selector = "div#advanced_search_col_" + actualId;
      var $el = $(selector);

      if (bVisible) {
        $el.show();
      } else {
        $el.hide();
      }
    }

    function getLibraryDatatableStrings() {
      //Set up the datatables string translation table with different strings depending on
      //whether you're viewing files, playlists, smart blocks, etc.
      var type = parseInt(
        $(".media_type_selector.selected").data("selection-id"),
      );
      type =
        type === undefined
          ? AIRTIME.library.MediaTypeIntegerEnum.DEFAULT
          : type;

      //FIXME: The code that calls this function doesn't work as intended because you can't
      //       change the oLanguage property of a datatable dynamically. :(

      switch (type) {
        /*
                 case 0:
                 return getDatatablesStrings({
                 "sEmptyTable": $.i18n._("No files found"),
                 });
                 break;
                 case 1:
                 return getDatatablesStrings({
                 "sEmptyTable": $.i18n._("No playlists found"),
                 });
                 break;
                 case 2:
                 return getDatatablesStrings({
                 "sEmptyTable": $.i18n._("No smart blocks found"),
                 });
                 break;*/
        default:
          return getDatatablesStrings({
            sEmptyTable: $.i18n._(""),
            sZeroRecords: $.i18n._("No matching results found."),
          });
          break;
      }
    }

    var selected = $("a[href$='" + location.hash + "']"),
      table;
    if (
      selected.parent().data("selection-id") ==
      AIRTIME.library.MediaTypeIntegerEnum.PODCAST
    ) {
      table = mod.DataTableTypeEnum.PODCAST;
    } else {
      table = mod.DataTableTypeEnum.LIBRARY;
    }

    AIRTIME.library.setCurrentTable(table, false);
    oTable = $datatables[table];
    setColumnFilter(oTable);
    oTable.fnSetFilteringDelay(350);

    var simpleSearchText;

    $libContent.on("click", "legend", function () {
      $simpleSearch = $libContent.find("#library_display_filter label");
      var $fs = $(this).parents("fieldset"),
        searchHeight,
        tableHeight = getTableHeight(),
        height;

      if ($fs.hasClass("closed")) {
        $fs.removeClass("closed");
        searchHeight = $fs.height();

        //keep value of simple search for when user switches back to it
        simpleSearchText = $simpleSearch.find("input").val();

        // clear the simple search text field and reset datatable
        $(".dataTables_filter input").val("").keyup();

        $simpleSearch.addClass("sp-invisible");
      } else {
        // clear the advanced search fields
        var divs = $("div#advanced_search").children(":visible");
        $.each(divs, function (i, div) {
          fields = $(div).children().find("input");
          $.each(fields, function (i, field) {
            if ($(field).val() !== "") {
              $(field).val("");
              // we need to reset the results when removing
              // an advanced search field
              $(field).keyup();
            }
          });
        });

        //reset datatable with previous simple search results (if any)
        $(".dataTables_filter input").val(simpleSearchText).keyup();

        $simpleSearch.removeClass("sp-invisible");
        $fs.addClass("closed");
      }
    });

    AIRTIME.library.setupLibraryToolbar(oTable);

    $libTable
      .find("tbody")
      .on(
        "dblclick",
        "tr[class*='lib'] > td:not(.dataTables_empty)",
        function (ev) {
          var tr = $(this).parent(),
            data = tr.data("aData");
          AIRTIME.library.dblClickAdd(data, data.ftype);
        },
      );

    $libTable
      .find("tbody")
      .on("mousedown", "tr[class*='lib'] > td.library_checkbox", function (ev) {
        var $tr = $(this).parent(),
          // Get the ID of the selected row
          $rowId = $tr.attr("id");

        if (!$tr.hasClass(LIB_SELECTED_CLASS)) {
          if (ev.shiftKey && $previouslySelected !== undefined) {
            if ($previouslySelected.attr("id") == $rowId) {
              return;
            }

            // If the selected row comes before the previously selected row,
            // we want to select previous rows, otherwise we select next
            if ($previouslySelected.prevAll("#" + $rowId).length !== 0) {
              $previouslySelected.prevUntil($tr).each(function (i, el) {
                mod.selectItem($(el));
              });
            } else {
              $previouslySelected.nextUntil($tr).each(function (i, el) {
                mod.selectItem($(el));
              });
            }
          }
          mod.selectItem($tr);
        } else {
          flagForDeselection = true;
        }
      });

    // add the play function to the library_type td
    $libTable.on("click", "td.library_type", function () {
      var aData = $(this).parent().data().aData;

      // RASTATIME 2026-05-15 — dropped the ``aData.length !== "0.0"``
      // guard for playlist previews.  The upstream check was meant to
      // silently no-op on empty playlists; in practice it also blocked
      // playlists whose ``cc_playlist.length`` DB value happens to be
      // 0 even when they have items (legacy import quirk where the
      // length column was never re-summed).  Opening the popup with
      // no audio is better UX than a click that does nothing — the
      // operator immediately sees the playlist is empty / broken.
      if (aData.ftype === "playlist") {
        open_playlist_preview(aData.audioFile, 0);
      } else if (aData.ftype === "audioclip") {
        if (isAudioSupported(aData.mime)) {
          open_audio_preview(aData.ftype, aData.id);
        }
      } else if (aData.ftype == "stream") {
        if (isAudioSupported(aData.mime)) {
          open_audio_preview(aData.ftype, aData.id);
        }
      } else if (aData.ftype == "block" && aData.bl_type == "static") {
        open_block_preview(aData.audioFile, 0);
      }
      return false;
    });

    $libTable
      .find("tbody")
      .on(
        "mousedown",
        "tr[class*='lib'] > td:not(.library_checkbox, .dataTables_empty)",
        function (ev) {
          var $tr = $(this).parent(),
            // Get the ID of the selected row
            $rowId = $tr.attr("id");

          if (ev.which === 3 /* Right click */) {
            mod.selectNone();
            mod.selectItem($tr);
            return;
          }

          if (!$tr.hasClass(LIB_SELECTED_CLASS)) {
            if (ev.shiftKey && $previouslySelected !== undefined) {
              if ($previouslySelected.attr("id") == $rowId) {
                return;
              }

              // If the selected row comes before the previously selected row,
              // we want to select previous rows, otherwise we select next
              if ($previouslySelected.prevAll("#" + $rowId).length !== 0) {
                $previouslySelected.prevUntil($tr).each(function (i, el) {
                  mod.selectItem($(el));
                });
              } else {
                $previouslySelected.nextUntil($tr).each(function (i, el) {
                  mod.selectItem($(el));
                });
              }
            } else if (!ev.ctrlKey) {
              mod.selectNone();
            }

            mod.selectItem($tr);
          } else if (ev.ctrlKey) {
            flagForDeselection = true;
          }
        },
      );

    $libTable
      .find("tbody")
      .on("click", "tr > td.library_checkbox", function () {
        var tr = $(this).parent();
        if (flagForDeselection) {
          flagForDeselection = false;
          $previouslySelected = undefined;
          mod.deselectItem(tr);
        } else {
          mod.checkItem(tr);
        }
      });

    $libTable
      .find("tbody")
      .on(
        "click",
        "tr > td:not(.library_checkbox, .dataTables_empty)",
        function (e) {
          var tr = $(this).parent();
          if (flagForDeselection) {
            flagForDeselection = false;
            $previouslySelected = undefined;
            mod.deselectItem(tr);
          } else if (!(e.shiftKey || e.ctrlKey)) {
            mod.selectNone();
            mod.selectItem(tr);
          }
        },
      );

    $libTable
      .find("thead")
      .on("click", "th > input[type='checkbox']", function () {
        if ($(this).is(":checked")) {
          AIRTIME.library.selectCurrentPage();
          $(this).prop("checked", true);
        } else {
          AIRTIME.library.selectNone();
          $(this).prop("checked", false);
        }
      });

    $("#sb-actions").on("click", function (e) {
      $("#library_display tr:has(td)").contextMenu({
        x: $(e.target).offset().left,
        y: $(e.target).offset().top,
      });
    });

    // begin context menu initialization.
    AIRTIME.library.ctxMenu = !onDashboard
      ? {}
      : $.contextMenu({
          selector: "#library_display tr[class*='lib']:has(td)",
          //trigger: "left",
          trigger: "custom",

          build: function ($el, e) {
            var data, screen, items, callback, $tr;

            $tr = $el;
            data = $tr.data("aData");
            screen = $tr.data("screen");
            // RASTATIME 2026-10-21 - an active playlist / smart block editor
            // tab counts as the playlist screen, so the server offers "Add to
            // Playlist / Smart Block" (the dashboard rows say "timeline";
            // tabs.js updateActiveTab keeps the server session on that tab)
            var activeObjType = $(".active-tab .obj_type").val();
            if (activeObjType === "playlist" || activeObjType === "block") {
              screen = "playlist";
            }

            function processMenuItems(oItems) {
              // define an add to playlist callback.
              if (oItems.pl_add !== undefined) {
                var aItems = [];

                callback = function () {
                  aItems.push(new Array(data.id, data.ftype));
                  AIRTIME.playlist.fnAddItems(aItems, undefined, "after");
                };

                oItems.pl_add.callback = callback;
              }

              // define an edit callback.
              if (oItems.edit !== undefined) {
                if (data.ftype === "audioclip") {
                  callback = function () {
                    $.get(oItems.edit.url, { format: "json" }, function (json) {
                      AIRTIME.playlist.fileMdEdit(json, data.tr_id);
                    });
                  };
                } else if (
                  data.ftype === "playlist" ||
                  data.ftype === "block"
                ) {
                  callback = function () {
                    AIRTIME.playlist.fnEdit(data, baseUrl + "playlist/edit");
                    AIRTIME.playlist.validatePlaylistElements();
                  };
                } else if (data.ftype === "stream") {
                  callback = function () {
                    AIRTIME.playlist.fnEdit(data, baseUrl + "webstream/edit");
                  };
                } else if (data.ftype === "linein") {
                  // RASTATIME 2026-05-12 — Line-In edit dispatcher.
                  callback = function () {
                    AIRTIME.playlist.fnEdit(data, baseUrl + "linein/edit");
                  };
                } else {
                  throw new Exception($.i18n._("Unknown type: ") + data.ftype);
                }
                oItems.edit.callback = callback;
              }

              // define a play callback.
              if (oItems.play !== undefined) {
                if (oItems.play.mime !== undefined) {
                  if (!isAudioSupported(oItems.play.mime)) {
                    oItems.play.disabled = true;
                  }
                }

                callback = function () {
                  // RASTATIME 2026-05-15 — dropped the
                  // ``data.length !== "0.0"`` guard for playlist preview.
                  // See click-on-library_type handler above for the
                  // full rationale.
                  if (data.ftype === "playlist") {
                    playlistIndex = $(this).attr("id").substring(3); // remove the pl_
                    open_playlist_preview(playlistIndex, 0);
                  } else if (
                    data.ftype === "audioclip" ||
                    data.ftype === "stream"
                  ) {
                    open_audio_preview(data.ftype, data.id);
                  } else if (data.ftype === "block") {
                    blockIndex = $(this).attr("id").substring(3); // remove the pl_
                    open_block_preview(blockIndex, 0);
                  }
                };
                oItems.play.callback = callback;
              }

              // define a delete callback.
              if (oItems.del !== undefined) {
                // delete through the playlist controller, will reset
                // playlist screen if this is the currently edited
                // playlist.
                if (
                  (data.ftype === "playlist" || data.ftype === "block") &&
                  screen === "playlist"
                ) {
                  callback = function () {
                    aMedia = [];
                    aMedia.push({ id: data.id, type: data.ftype });
                    if (
                      confirm(
                        $.i18n._(
                          "Are you sure you want to delete the selected item?",
                        ),
                      )
                    ) {
                      AIRTIME.library.fnDeleteItems(aMedia);
                    }
                  };
                } else {
                  callback = function () {
                    var media = [];

                    if (
                      confirm(
                        $.i18n._(
                          "Are you sure you want to delete the selected item?",
                        ),
                      )
                    ) {
                      media.push({ id: data.id, type: data.ftype });
                      $.post(
                        oItems.del.url,
                        { format: "json", media: media },
                        function (json) {
                          var oTable;

                          if (json.message) {
                            alert(json.message);
                          }

                          oTable = $("#library_display").dataTable();
                          oTable.fnDeleteRow($tr[0]);
                        },
                      );
                    }
                  };
                }

                oItems.del.callback = callback;
              }

              // Publish.
              if (oItems.publish !== undefined) {
                if (data.ftype === "audioclip") {
                  callback = function () {
                    AIRTIME.publish.openPublishDialog(data.id);
                  };
                }
                oItems.publish.callback = callback;
              }

              // define a download callback.
              if (oItems.download !== undefined) {
                callback = function () {
                  document.location.href = oItems.download.url;
                };
                oItems.download.callback = callback;
              }
              // add callbacks for duplicate menu items.
              if (oItems.duplicate !== undefined) {
                var url = oItems.duplicate.url;
                callback = function () {
                  $.post(url, { format: "json", id: data.id }, function (json) {
                    oTable.fnStandingRedraw();
                  }).fail(function (xhr) {
                    // RASTATIME 2026-12-03 (§23.146) - the server names a
                    // refusal (rights, gone, line-in API)
                    var e = xhr.responseJSON && xhr.responseJSON.error;
                    alert(e && !/^[a-z-]+$/.test(e) ? e : $.i18n._("Could not save."));
                  });
                };
                oItems.duplicate.callback = callback;
              }
              // remove 'Add to smart block' option if the current
              // block is dynamic
              // RASTATIME 2026-10-21 - only the ACTIVE tab's block counts (a
              // dynamic block open in another tab hid it for playlists too)
              if (
                $(".active-tab input:radio[name=sp_type]:checked").val() === "0"
              ) {
                delete oItems.pl_add;
              }
              items = oItems;
            }

            request = $.ajax({
              url: baseUrl + "library/context-menu",
              type: "GET",
              data: {
                id: data.id,
                type: data.ftype,
                format: "json",
                screen: screen,
              },
              dataType: "json",
              async: false,
              success: function (json) {
                processMenuItems(json.items);
              },
            });

            return {
              items: items,
            };
          },
        });
  };

  /**
   * Show the given table in the left-hand pane of the dashboard and give it internal focus
   *
   * @param {string} table            the string name of the table to show
   * @param {boolean} [redraw=true]   whether or not to redraw the table
   */
  // RASTATIME 2026-10-24 - column visibility per media type (operator wish
  // 2026-10-23).  The DataTables state (order, sort, rows per page, and the
  // visibility of whatever type was shown last) stays the base layout; on top
  // of it every media type keeps its own set of visible columns, saved per
  // user and per table (dashboard / Schedule Tracks dialog) as
  // {type: {mDataProp: bool}} through usersettings/*-library-columns.  A
  // type without a saved profile gets the defaults below.  The three leading
  // columns and "Actions" are never part of a profile.
  var COLUMN_PROFILE_DEFAULTS = {
    1: ["artwork", "track_title", "artist_name", "track_type_id", "genre", "length", "utime", "id"],
    2: ["track_title", "description", "length", "owner_id", "mtime", "id"],
    3: ["track_title", "description", "length", "owner_id", "mtime", "id"],
    4: ["track_title", "description", "info_url", "length", "owner_id", "mtime", "id"],
    6: ["track_title", "description", "length", "mtime", "id"],
  };
  var COLUMN_PROFILE_FIXED = { ftype: true, checkbox: true, image: true, options: true };
  var columnProfiles = null; // {type: {prop: bool}}, loaded once from the server
  var columnProfileTable = null; // "" (dashboard) or "builder"
  var applyingColumnProfile = false;
  var columnProfileSaveTimer = null;

  function columnProfileType() {
    var type = parseInt($(".media_type_selector.selected").data("selection-id"), 10);
    return isNaN(type) ? mod.MediaTypeIntegerEnum.DEFAULT : type;
  }

  function columnProfileParams() {
    return columnProfileTable ? { table: columnProfileTable } : {};
  }

  // RASTATIME 2026-11-06 - profiles delivered with the layout (see libraryInit)
  mod.setColumnProfiles = function (profiles) {
    columnProfiles = profiles && typeof profiles === "object" ? profiles : {};
  };

  function loadColumnProfiles() {
    if (columnProfiles !== null) {
      return;
    }
    columnProfiles = {};
    $.ajax({
      url: baseUrl + "usersettings/get-library-columns",
      data: columnProfileParams(),
      dataType: "json",
      async: false,
    }).done(function (data) {
      if (data && typeof data === "object") {
        columnProfiles = data;
      }
    });
  }

  function libraryApi() {
    var dt = $datatables[mod.DataTableTypeEnum.LIBRARY];
    return dt && $.fn.dataTable && dt.api ? dt.api() : null;
  }

  // the current visibility of every non-fixed column, by mDataProp
  function currentColumnMap(api) {
    var map = {};
    api.columns().every(function () {
      var prop = this.settings()[0].aoColumns[this.index()].mDataProp;
      if (!COLUMN_PROFILE_FIXED[prop]) {
        map[prop] = this.visible();
      }
    });
    return map;
  }

  mod.applyColumnProfile = function () {
    var api = libraryApi();
    if (!api) {
      return;
    }
    loadColumnProfiles();
    var type = columnProfileType(),
      saved = columnProfiles[String(type)],
      defaults = COLUMN_PROFILE_DEFAULTS[type] || COLUMN_PROFILE_DEFAULTS[1],
      changed = false;
    applyingColumnProfile = true;
    try {
      api.columns().every(function () {
        var prop = this.settings()[0].aoColumns[this.index()].mDataProp;
        if (COLUMN_PROFILE_FIXED[prop]) {
          return;
        }
        var want = saved && typeof saved[prop] === "boolean" ? saved[prop] : $.inArray(prop, defaults) > -1;
        if (this.visible() !== want) {
          this.visible(want, false);
          changed = true;
        }
      });
      if (changed) {
        api.columns.adjust();
      }
    } finally {
      applyingColumnProfile = false;
    }
    if (changed && typeof mod.setColumnFilter === "function") {
      // the advanced-search fields follow the visible columns
      mod.setColumnFilter($datatables[mod.DataTableTypeEnum.LIBRARY]);
    }
  };

  function saveColumnProfile() {
    var api = libraryApi();
    if (!api || applyingColumnProfile) {
      return;
    }
    loadColumnProfiles();
    columnProfiles[String(columnProfileType())] = currentColumnMap(api);
    if (columnProfileSaveTimer) {
      clearTimeout(columnProfileSaveTimer);
    }
    columnProfileSaveTimer = setTimeout(function () {
      columnProfileSaveTimer = null;
      $.ajax({
        url: baseUrl + "usersettings/set-library-columns",
        type: "POST",
        data: $.extend({ settings: JSON.stringify(columnProfiles), format: "json" }, columnProfileParams()),
        dataType: "json",
      });
    }, 400);
  }

  mod.initColumnProfiles = function ($table, table) {
    columnProfileTable = table || "";
    $table.on("column-visibility.dt", function () {
      saveColumnProfile();
    });
  };

  mod.setCurrentTable = function (table, redraw) {
    if (typeof redraw === "undefined") {
      redraw = true;
    }
    var dt = $datatables[table],
      wrapper = $(dt).closest(".dataTables_wrapper");
    if (dt && typeof dt.fnClearTable === "function") {
      dt.fnClearTable(false);
    }
    if (table === mod.DataTableTypeEnum.LIBRARY) {
      // RASTATIME 2026-10-24 - the media type's own set of visible columns
      mod.applyColumnProfile();
    }
    // Don't redraw if we're switching to another hash for the library table
    $.when(redraw ? dt.fnDraw() : function () {}).done(function () {
      $("#library_content").find(".dataTables_wrapper").hide();
      wrapper.show();
    });
    // RASTATIME 2026-10-21 - the advanced-search caret belongs to the
    // library table; over the podcast table's own search box it would open
    // the track search
    var isPodcast = table === mod.DataTableTypeEnum.PODCAST;
    $("#advanced-options").toggle(!isPodcast);
    if (isPodcast) {
      $("#advanced_search").hide();
    }
    oTable = dt;
  };

  mod.getCurrentTable = function () {
    return oTable;
  };

  mod.openPodcastEpisodeDialog = function (podcastId) {
    var episode = AIRTIME.podcast.episodeTables[podcastId].getSelectedRows()[0];
    $("body").append("<div id='podcast_episode_dialog'></div>");
    // RASTATIME 2026-11-11 (CodeQL js/xss-through-dom) - the description
    // is the external feed's HTML, sent HTML-escaped (htmlspecialchars).
    // It used to be unescaped into the live page, which left only
    // SimplePie's incomplete attribute blacklist between a crafted feed
    // and script in the operator's browser.  Now it is parsed in inert
    // DOMParser documents (no scripts, no requests) and shown as plain
    // text; line breaks and paragraphs survive as newlines.
    var parseInert = function (html) {
      return new DOMParser().parseFromString(html || "", "text/html").body;
    };
    var body = parseInert(parseInert(episode.description).textContent);
    Array.prototype.forEach.call(body.querySelectorAll("br"), function (br) {
      br.replaceWith("\n");
    });
    Array.prototype.forEach.call(
      body.querySelectorAll("p, div, li, tr, h1, h2, h3, h4, h5, h6"),
      function (el) {
        el.append("\n");
      },
    );
    var dialog = $("#podcast_episode_dialog")
      .css({ "white-space": "pre-line", "max-width": "640px" })
      .text((body.textContent || "").replace(/\n{3,}/g, "\n\n").trim());
    dialog.dialog({
      title: episode.title,
      width: "auto",
      height: "auto",
      modal: true,
      resizable: false,
      dialogClass: "podcast-episode-dialog",
      open: function () {
        // Sometimes the dialog scrolls down partway if there are elements that need to render,
        // like images or video, so scroll it back up on open.
        $(this).parent().scrollTop(0);
      },
      close: function () {
        $(this).dialog("destroy").remove();
      },
    });
  };

  /**
   * Create the podcast datatable widget
   *
   * XXX: should this be moved to podcast.js
   */
  mod.initPodcastDatatable = function () {
    var aoColumns = [
        /* Title */ {
          sTitle: $.i18n._("Title"),
          mDataProp: "title",
          sClass: "library_title",
          sWidth: "170px",
        },
        /* Creator */ {
          sTitle: $.i18n._("Creator"),
          mDataProp: "creator",
          sClass: "library_creator",
          sWidth: "160px",
        },
        /* Website */ {
          sTitle: $.i18n._("Description"),
          mDataProp: "description",
          bVisible: false,
          sWidth: "150px",
        },
        /* Year */ {
          sTitle: $.i18n._("Owner"),
          mDataProp: "owner",
          bVisible: false,
          sWidth: "60px",
        },
        /* URL */ {
          sTitle: $.i18n._("Feed URL"),
          mDataProp: "url",
          bVisible: false,
          sWidth: "60px",
        },
        /* Import Date */ {
          sTitle: $.i18n._("Import Date"),
          mDataProp: "auto_ingest_timestamp",
          bVisible: true,
          sWidth: "60px",
        },
      ],
      ajaxSourceURL = baseUrl + "rest/podcast",
      podcastToolbarButtons = AIRTIME.widgets.Table.getStandardToolbarButtons();

    $.extend(
      true,
      podcastToolbarButtons[AIRTIME.widgets.Table.TOOLBAR_BUTTON_ROLES.NEW],
      {
        title: $.i18n._("Add"), //"New" Podcast is misleading
        eventHandlers: {
          click: AIRTIME.podcast.createUrlDialog,
        },
        validateConstraints: function () {
          return true;
        },
      },
    );
    $.extend(
      true,
      podcastToolbarButtons[AIRTIME.widgets.Table.TOOLBAR_BUTTON_ROLES.EDIT],
      {
        title: $.i18n._("Edit"),
        iconClass: "icon-pencil",
        eventHandlers: {
          click: AIRTIME.podcast.editSelectedPodcasts,
        },
        validateConstraints: function () {
          return this.getSelectedRows().length >= 1;
        },
      },
    );
    $.extend(
      true,
      podcastToolbarButtons[AIRTIME.widgets.Table.TOOLBAR_BUTTON_ROLES.DELETE],
      {
        eventHandlers: {
          click: AIRTIME.podcast.deleteSelectedPodcasts,
        },
        validateConstraints: function () {
          return this.getSelectedRows().length >= 1;
        },
      },
    );

    // RASTATIME 2026-10-25 (role audit R8) - podcasts are managed by Program
    // Managers and Admins; DJs and guests read the list without the tools
    // (the server refuses their changes anyway).
    var mayManagePodcasts =
      typeof userType !== "undefined" &&
      (userType === "S" || userType === "A" || userType === "P");
    if (!mayManagePodcasts) {
      podcastToolbarButtons = {};
    }

    //Set up the div with id "podcast_table" as a datatable.
    mod.podcastTableWidget = new AIRTIME.widgets.Table(
      $("#podcast_table"), //DOM node to create the table inside.
      true, //Enable item selection
      podcastToolbarButtons, //Toolbar buttons
      {
        //Datatables overrides.
        aoColumns: aoColumns,
        sAjaxSource: ajaxSourceURL,
        oColReorder: {
          iFixedColumns: 1, // Checkbox
        },
        fnDrawCallback: function () {
          AIRTIME.library.drawEmptyPlaceholder(this);
        },
        // RASTATIME 2026-10-18 - the search box says "X of N podcasts"
        rtFilterCountFormat: "%s of %s podcasts",
        // RASTATIME 2026-10-25 - guests: the podcast list is part of the library
        rtAccessDeniedText: $.i18n._(
          "You don't have permission to view the library.",
        ),
      },
    );

    // Edit podcast in right-side pane upon double click
    if (mayManagePodcasts) {
      mod.podcastTableWidget.assignDblClickHandler(function () {
        AIRTIME.podcast.editSelectedPodcasts();
      });
    }

    mod.podcastDataTable = mod.podcastTableWidget.getDatatable();
    $datatables[mod.DataTableTypeEnum.PODCAST] = mod.podcastDataTable;
  };

  mod.libraryInit = libraryInit;

  return AIRTIME;
})(AIRTIME || {});

/*
 * Validates the advanced search fields (fnServerData, wireModernColumnFilter).
 */
function validateAdvancedSearch(divs) {
  var valid,
    allValid = true,
    fieldName,
    fields,
    searchTerm = Array(),
    searchTermType,
    regExpr,
    timeRegEx =
      "\\d{2}[:]([0-5]){1}([0-9]){1}[:]([0-5]){1}([0-9]){1}([.]\\d{1,6})?",
    dateRegEx = "\\d{4}[-]\\d{2}[-]\\d{2}?",
    integerRegEx = "^\\d+$",
    numericRegEx = "^\\d+[.]?\\d*$";

  searchTerm[0] = "";
  searchTerm[1] = "";
  $.each(divs, function (i, div) {
    fieldName = $(div).children("div").attr("id");
    fields = $(div).children().find("input");
    searchTermType = validationTypes[fieldName];
    valid = true;

    $.each(fields, function (i, field) {
      searchTerm[i] = $(field).val();

      if (searchTerm[i] !== "") {
        if (searchTermType === "l") {
          regExpr = new RegExp("^" + timeRegEx + "$");
        } else if (searchTermType === "t") {
          var pieces = searchTerm[i].split(" ");
          if (pieces.length === 2) {
            regExpr = new RegExp("^" + dateRegEx + " " + timeRegEx + "$");
          } else if (pieces.length === 1) {
            regExpr = new RegExp("^" + dateRegEx + "$");
          }
        } else if (searchTermType === "i") {
          regExpr = new RegExp(integerRegEx);
        } else if (searchTermType === "n") {
          regExpr = new RegExp(numericRegEx);
          if (searchTerm[i].charAt(0) === "-") {
            searchTerm[i] = searchTerm[i].substr(1);
          }
        }

        // string fields do not need validation
        if (searchTermType !== "s") {
          valid = regExpr.test(searchTerm[i]);
          if (!valid) allValid = false;
        }

        addRemoveValidationIcons(valid, $(field), searchTermType);

        /*
         * Empty fields should not have valid/invalid indicator Range values
         * are considered valid even if only the 'From' value is provided.
         * Therefore, if the 'To' value is empty but the 'From' value is not
         * empty we need to keep the validation icon on screen.
         */
      } else if (
        (searchTerm[0] === "" && searchTerm[1] !== "") ||
        (searchTerm[0] === "" && searchTerm[1] === "")
      ) {
        if (
          $(field).closest("div").prev().hasClass("checked-icon") ||
          $(field).closest("div").prev().hasClass("not-available-icon")
        ) {
          $(field).closest("div").prev().remove();
        }
      }

      if (!valid) {
        return false;
      }
    });
  });

  return allValid;
}

function addRemoveValidationIcons(valid, field, searchTermType) {
  var title = "";
  if (searchTermType === "i") {
    title = $.i18n._("Input must be a positive number");
  } else if (searchTermType === "n") {
    title = $.i18n._("Input must be a number");
  } else if (searchTermType === "t") {
    title = $.i18n._("Input must be in the format: yyyy-mm-dd");
  } else if (searchTermType === "l") {
    title = $.i18n._("Input must be in the format: hh:mm:ss.t");
  }

  var validIndicator = " <span class='checked-icon sp-checked-icon'></span>",
    invalidIndicator =
      " <span title='" +
      title +
      "' class='not-available-icon sp-checked-icon'></span>";

  if (valid) {
    if (!field.closest("div").prev().hasClass("checked-icon")) {
      // remove invalid icon before adding valid icon
      if (field.closest("div").prev().hasClass("not-available-icon")) {
        field.closest("div").prev().remove();
      }
      field.closest("div").before(validIndicator);
    }
  } else {
    if (!field.closest("div").prev().hasClass("not-available-icon")) {
      // remove valid icon before adding invalid icon
      if (field.closest("div").prev().hasClass("checked-icon")) {
        field.closest("div").prev().remove();
      }
      field.closest("div").before(invalidIndicator);
    }
  }
}

function resizeAdvancedSearch() {
  var s = $("#advanced_search");
  s.css("max-height", $(window).height() / 4);
  s.css("overflow", "auto");
}

/*
 * Validation types: s => string i => integer n => numeric (positive/negative,
 * whole/decimals) t => timestamp l => length
 */
var validationTypes = {
  album_title: "s",
  artist_name: "s",
  bit_rate: "i",
  bpm: "i",
  brightness: "i",
  energy: "i",
  comments: "s",
  composer: "s",
  conductor: "s",
  copyright: "s",
  cuein: "l",
  cueout: "l",
  description: "s",
  encoded_by: "s",
  utime: "t",
  mtime: "t",
  lptime: "t",
  play_count: "i",
  id: "i",
  teaser: "s",
  country: "s",
  musical_key: "s",
  disc_number: "i",
  genre: "s",
  isrc_number: "s",
  label: "s",
  language: "s",
  length: "l",
  lyricist: "s",
  mood: "s",
  mime: "s",
  name: "s",
  orchestra: "s",
  owner_id: "s",
  rating: "i",
  replay_gain: "n",
  sample_rate: "n",
  track_title: "s",
  track_number: "i",
  info_url: "s",
  artwork: "s",
  track_type_id: "s",
  year: "i",
};

function airtimeScheduleJsonpError(jqXHR, textStatus, errorThrown) {}

function tracktypesJson() {
  $(function () {
    jQuery.getJSON(baseUrl + "api/track-types", function (json) {
      var ttSelect = $("#track_type_id .filter_select .select_filter");
      $.each(json, function (key, value) {
        var option = $("<option/>", {
          value: value["id"],
          text: value["type_name"],
        });
        ttSelect.append(option);
      });
    });
  });
}

function readArtworkURL(input, id) {
  if (input.files && input.files[0]) {
    var reader = new FileReader();
    reader.onload = function (e) {
      $(".artwork-preview-" + id).css(
        "background-image",
        "url(" + e.target.result + ")",
      );
      $(".artwork-preview-" + id).hide();
      $(".artwork-preview-" + id).fadeIn(500);
      $(".set_artwork_" + id).val(function () {
        return e.target.result;
      });
    };
    reader.readAsDataURL(input.files[0]);
  }
}

// Resample Artwork
var resampleImg = (function (canvas) {
  function resampleImg(img, width, height, onresample) {
    var load = typeof img == "string",
      i = load || img;
    if (load) {
      i = new Image();
      i.onload = onload;
      i.onerror = onerror;
    }
    i._onresample = onresample;
    i._width = width;
    i._height = height;
    load ? (i.src = img) : onload.call(img);
  }

  function onerror() {
    throw "not found: " + this.src;
  }

  function onload() {
    var img = this,
      width = img._width,
      height = img._height,
      onresample = img._onresample;

    var minValue = Math.min(img.height, img.width);
    width == null && (width = round((img.width * height) / img.height));
    height == null && (height = round((img.height * width) / img.width));

    delete img._onresample;
    delete img._width;
    delete img._height;
    canvas.width = width;
    canvas.height = height;
    context.drawImage(img, 0, 0, minValue, minValue, 0, 0, width, height);
    onresample(canvas.toDataURL("image/jpeg"));
  }

  var context = canvas.getContext("2d"),
    round = Math.round;

  return resampleImg;
})(this.document.createElement("canvas"));

$(document).ready(function () {
  tracktypesJson();

  if (window.location.href.indexOf("showbuilder") > -1) {
    AIRTIME.library.initPodcastDatatable();
  }

  $("#advanced-options").on("click", function () {
    resizeAdvancedSearch();
    // RASTATIME 2026-10-23 - the panel changes the filter box's layout
    window.setTimeout(AIRTIME.library.placeFilterIndicator, 0);
    window.setTimeout(AIRTIME.library.placeFilterIndicator, 400);
  });

  $(window).resize(function () {
    AIRTIME.library.placeFilterIndicator();
  });

  // RASTATIME 2026-10-09 - "x" in the search bar: clear the search text and
  // every advanced-search field in one draw
  $(document).on("click", "#lib-filter-clear", function (e) {
    e.preventDefault();
    e.stopPropagation();
    var $adv = $("#advanced_search");
    $adv.find('input[type="text"]').val("");
    $adv.find("select").prop("selectedIndex", 0);
    $("#library_content").find(".dataTables_filter input").val("");
    var api = $("#library_display").DataTable();
    api.search("").columns().search("").draw();
  });

  $(window).resize(function () {
    resizeAdvancedSearch();
  });

  // delete artwork
  $(document).on("click", ".delete-artwork", function (event) {
    event.preventDefault();
    event.stopPropagation();
    var id = $(this).attr("data-id");
    $(".artwork-preview-" + id).css(
      "background-image",
      "url(" + baseUrl + "css/images/no-cover.jpg)",
    );
    $(".artwork-preview-" + id).hide();
    $(".artwork-preview-" + id).fadeIn(500);
    $(".artwork_" + id).val(function () {
      return "";
    });
    $(".set_artwork_" + id).val(function () {
      return "";
    });
    $(".remove_artwork_" + id).val(function () {
      return 1;
    });
  });

  // image upload by clicking on the artwork container
  $(document).on("change", ".artworkUpload", "input", function (event) {
    event.preventDefault();
    event.stopPropagation();
    var id = $(this).attr("data-id");
    readArtworkURL(this, id);
  });

  // image upload by dragging onto the artwork container
  // RASTATIME 2026-09-17 - jQuery 3 removed $.event.props (the push threw
  // once jquery-migrate is gone and broke this whole file); the drop
  // handler reads event.originalEvent.dataTransfer instead.
  (function () {
    var s;
    var Artwork = {
      settings: {
        body: $("body"),
      },
      init: function () {
        s = Artwork.settings;
        Artwork.bindUIActions();
      },
      bindUIActions: function () {
        var timer;
        s.body.on("dragover", ".artwork-upload", function (event) {
          event.preventDefault();
          event.stopPropagation();
          clearTimeout(timer);
          Artwork.showDroppableArea();
          return false;
        });
        s.body.on("dragleave", ".artwork-upload", function (event) {
          event.preventDefault();
          event.stopPropagation();
          timer = setTimeout(function () {
            Artwork.hideDroppableArea();
          }, 200);
        });
        s.body.on("drop", ".artwork-upload", function (event) {
          event.preventDefault();
          event.stopPropagation();
          var id = $(this).attr("data-id");
          Artwork.handleDrop(event.originalEvent.dataTransfer.files, id);
        });
      },
      showDroppableArea: function () {
        s.body.addClass("droppable");
      },
      hideDroppableArea: function () {
        s.body.removeClass("droppable");
      },
      handleDrop: function (files, id) {
        Artwork.hideDroppableArea();
        var file = files[0];
        if (typeof file !== "undefined" && file.type.match("image.*")) {
          Artwork.resizeImage(file, 512, function (data) {
            Artwork.placeImage(data, id);
          });
        } else {
          alert("The file is not an image.");
        }
      },
      resizeImage: function (file, size, callback) {
        var fileTracker = new FileReader();
        fileTracker.onload = function () {
          resampleImg(this.result, size, size, callback);
        };
        fileTracker.readAsDataURL(file);
        fileTracker.onabort = function () {
          alert("Upload aborted!");
        };
        fileTracker.onerror = function () {
          alert("File could not be read.");
        };
      },
      placeImage: function (data, id) {
        $(".artwork-preview-" + id).css(
          "background-image",
          "url(" + data + ")",
        );
        $(".artwork-preview-" + id).hide();
        $(".artwork-preview-" + id).fadeIn(500);
        $(".set_artwork_" + id).val(function () {
          return data;
        });
      },
    };
    Artwork.init();
  })();
});
