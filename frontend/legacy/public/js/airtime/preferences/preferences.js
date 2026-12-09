function showErrorSections() {
  var selector = $("[id$=-settings]");
  selector.each(function (i) {
    var el = $(this);
    var errors = el.find(".errors");
    if (errors.length > 0) {
      el.show();
      $(window).scrollTop(errors.position().top);
    }
  });
}

function setConfigureMailServerListener() {
  var configMailServer = $("#configureMailServer");
  configMailServer.click(function (event) {
    setMailServerInputReadonly();
  });

  var msRequiresAuth = $("#msRequiresAuth");
  msRequiresAuth.click(function (event) {
    setMsAuthenticationFieldsReadonly($(this));
  });
}

function setEnableSystemEmailsListener() {
  var enableSystemEmails = $("#enableSystemEmail");
  enableSystemEmails.click(function (event) {
    setSystemFromEmailReadonly();
  });
}

function setPodcastAutoSmartblockReadonly() {
  var disablePodcastAutomSmartblock = $("#podcastAutoSmartblock-0");
  var enablePodcastAutomSmartblock = $("#podcastAutoSmartblock-1");
  var podcastOverride = $("#podcastAlbumOverride-1");
  if ($(podcastOverride).is(":checked")) {
    enablePodcastAutomSmartblock.removeAttr("readonly");
  } else {
    disablePodcastAutomSmartblock.prop("checked", true);
    disablePodcastAutomSmartblock.attr("readonly", "readonly");
    enablePodcastAutomSmartblock.attr("readonly", "readonly");
  }
}

function setSystemFromEmailReadonly() {
  var enableSystemEmails = $("#enableSystemEmail");
  var systemFromEmail = $("#systemEmail");
  if ($(enableSystemEmails).is(":checked")) {
    systemFromEmail.removeAttr("readonly");
  } else {
    systemFromEmail.attr("readonly", "readonly");
  }
}

function setMailServerInputReadonly() {
  var configMailServer = $("#configureMailServer");
  var mailServer = $("#mailServer");
  var port = $("#port");
  var requiresAuthCB = $("#msRequiresAuth");

  if (configMailServer.is(":checked")) {
    mailServer.removeAttr("readonly");
    port.removeAttr("readonly");
    requiresAuthCB.parent().show();
  } else {
    mailServer.attr("readonly", "readonly");
    port.attr("readonly", "readonly");
    requiresAuthCB.parent().hide();
  }

  setMsAuthenticationFieldsReadonly(requiresAuthCB);
}

function setTuneInSettingsListener() {
  var enableTunein = $("#enable_tunein");
  enableTunein.click(function (event) {
    setTuneInSettingsReadonly();
  });
}

function setTuneInSettingsReadonly() {
  var enableTunein = $("#enable_tunein");
  var stationId = $("#tunein_station_id");
  var partnerKey = $("#tunein_partner_key");
  var partnerId = $("#tunein_partner_id");

  if (enableTunein.is(":checked")) {
    stationId.removeAttr("readonly");
    partnerKey.removeAttr("readonly");
    partnerId.removeAttr("readonly");
  } else {
    stationId.attr("readonly", "readonly");
    partnerKey.attr("readonly", "readonly");
    partnerId.attr("readonly", "readonly");
  }
}

/*
 * Enable/disable mail server authentication fields
 */
function setMsAuthenticationFieldsReadonly(ele) {
  var email = $("#email");
  var password = $("#ms_password");
  var configureMailServer = $("#configureMailServer");

  if (ele.is(":checked") && configureMailServer.is(":checked")) {
    email.removeAttr("readonly");
    password.removeAttr("readonly");
  } else if (ele.not(":checked") || configureMailServer.not(":checked")) {
    email.attr("readonly", "readonly");
    password.attr("readonly", "readonly");
  }
}

function removeLogo() {
  $.post(
    baseUrl + "preference/remove-logo",
    { csrf_token: $("#csrf").val() },
    function (json) {
      // Reload without resubmitting the form
      location.href = location.href.replace(location.hash, "");
    },
  );
}

// RASTATIME 2026-05-15 - Counterpart to removeLogo for the custom favicon.
function removeFavicon() {
  $.post(
    baseUrl + "preference/remove-favicon",
    { csrf_token: $("#csrf").val() },
    function (json) {
      location.href = location.href.replace(location.hash, "");
    },
  );
}

// RASTATIME 2026-10-07 - counterpart to removeLogo for the landing page background.
function removeLandingBackground() {
  $.post(
    baseUrl + "preference/remove-landing-background",
    { csrf_token: $("#csrf").val() },
    function (json) {
      location.href = location.href.replace(location.hash, "");
    },
  );
}

// RASTATIME 2026-10-14 - Dangerous Options > Clear Calendar
function clearCalendar() {
  if (
    !confirm(
      $.i18n._(
        "Clear the calendar? Every show that has not started yet is removed with its content and all repeats end. The show on air and the past stay.",
      ),
    )
  ) {
    return;
  }
  $.post(
    baseUrl + "preference/clear-calendar",
    { csrf_token: $("#csrf").val() },
    function (json) {
      if (json && json.ok) {
        alert(
          $.i18n
            ._("Calendar cleared: %s episodes removed, %s shows deleted.")
            .replace("%s", json.instances)
            .replace("%s", json.deleted),
        );
      } else {
        alert($.i18n._("The calendar could not be cleared."));
      }
      location.reload();
    },
    "json",
  ).fail(function () {
    alert($.i18n._("The calendar could not be cleared."));
  });
}

function deleteAllFiles() {
  var resp = confirm(
    $.i18n._("Are you sure you want to delete all the tracks in your library?"),
  );
  if (resp) {
    $.post(
      baseUrl + "preference/delete-all-files",
      { csrf_token: $("#csrf").val() },
      function (json) {
        location.reload();
      },
    );
  }
}

// RASTATIME 2026-06-08 — render the "Song-Request Pool" MultiCheckbox as a
// "Smart Blocks" dropdown styled after the Library "Columns" colvis control:
// a grey button toggling a dark panel of checkboxes.  The checkbox markup
// (names / values / submit) is only WRAPPED, never changed, so the form posts
// exactly as before; the look lives in styles.css (.rt-sbdd*).
function setupRequestablePoolDropdown() {
  var $dd = $("#requestablePoolSelect-element");
  if ($dd.length === 0 || $dd.find(".rt-sbdd-button").length > 0) {
    return;
  }
  var $panel = $('<div class="rt-sbdd-panel"></div>').append($dd.contents());
  var $btn = $('<button type="button" class="rt-sbdd-button">Smart Blocks</button>');
  var $wrap = $('<div class="rt-sbdd"></div>').append($btn, $panel);
  $dd.append($wrap);

  $btn.on("click", function (e) {
    e.stopPropagation();
    $wrap.toggleClass("open");
  });
  $(document).on("click", function (e) {
    if ($(e.target).closest(".rt-sbdd").length === 0) {
      $wrap.removeClass("open");
    }
  });
}

// RASTATIME 2026-09-29 - UI primary colour: the form field is a plain hex
// text input (Zend renders no type="color"); a native colour picker and a
// reset button sit next to it, both kept in step with the text.
// RASTATIME 2026-10-26 - the same for the secondary colour.
function setupAccentColorPicker(fieldId, DEFAULT_ACCENT) {
  var $text = $("#" + fieldId);
  if ($text.length === 0) {
    return;
  }
  var $picker = $('<input type="color" class="rt-accent-picker">');
  var $reset = $('<button type="button" class="btn rt-accent-reset"></button>').text(
    $.i18n._("Reset to default"),
  );
  var valid = function (v) {
    return /^#[0-9a-fA-F]{6}$/.test(v);
  };
  $picker.val(valid($text.val()) ? $text.val().toLowerCase() : DEFAULT_ACCENT);
  $picker.on("input change", function () {
    $text.val(this.value);
  });
  $text.on("input change", function () {
    var v = $.trim(this.value);
    if (valid(v)) {
      $picker.val(v.toLowerCase());
    }
  });
  $reset.on("click", function () {
    $text.val(DEFAULT_ACCENT);
    $picker.val(DEFAULT_ACCENT);
  });
  $text.after($reset).after($picker);
}

$(document).ready(function () {
  setupRequestablePoolDropdown();
  setupAccentColorPicker("uiAccentColor", "#ff5d1a");
  setupAccentColorPicker("uiSecondaryColor", "#1adeff");

  // RASTATIME 2026-09-28 - the long explanations under these General
  // fields become help-icon tooltips right of the label (operator wish);
  // the short notes under Station Logo / Favicon stay as text.
  $.rtDescriptionTooltips($("#general-settings, form"), {
    where: "label",
    only: [
      "uiAccentColor",
      "uiSecondaryColor",
      "stationDefaultCrossfadeDuration",
      "stationDefaultShowCrossfadeDuration",
      // intro / outro autoloading playlist (2026-11-14)
      "introPlaylistSelect",
      "outroPlaylistSelect",
      "trafficAlertBlockSelect",
      "showShiftFillerPlaylistSelect",
      // day teasers "soon" / "now" (2026-11-13)
      "teaserSoonMinutes",
      "teaserSoonOneShowMinutes",
      "podcastAlbumOverride",
      "podcastAutoSmartblock",
      "thirdPartyApi",
      // password rules (2026-12-09)
      "passwordMinLength",
      // Live Text Info (2026-09-28)
      "live_text_file_path",
      "live_text_ftp_port",
      "live_text_ftp_password",
      "live_text_ftp_path",
      "live_text_delay",
      // Radioplayer Feed (2026-11-10)
      "radioplayer_key",
      "radioplayer_rp_id",
      "radioplayer_service_description",
      "radioplayer_previous",
      "radioplayer_min_seconds",
      "radioplayer_poll_seconds",
      "radioplayer_delay",
    ],
  });

  // RASTATIME 2026-11-10 - server-rendered help icons (intro texts of
  // Live Text Info / Radioplayer Feed), text escaped like the Zend ones.
  $("#pref_form, form")
    .find(".help_icon[data-rt-tip]")
    .each(function () {
      $(this).rtTooltip({
        content: { text: $("<div>").text($(this).attr("data-rt-tip")).html() },
        placement: "right",
        interactive: true,
      });
    });

  // RASTATIME 2026-11-10 - field groups that only show while their switch
  // is on (Live Text FTP push).
  $("[data-rt-toggle]").each(function () {
    var $group = $(this);
    var $switch = $("#" + $group.attr("data-rt-toggle"));
    $switch.on("change", function () {
      $group.toggle(this.checked);
    });
  });
  $(document).on("click", ".collapsible-header", function () {
    $(this).next().toggle("fast");
    $(this).toggleClass("closed");
    return false;
  });

  // RASTATIME 2026-10-08 - every segment starts collapsed; the one that holds
  // a validation error after a save opens, so the red hint is not hidden.
  $(".collapsible-content").each(function () {
    if ($(this).find(".errors").length > 0) {
      $(this).show();
      $(this).prev(".collapsible-header").removeClass("closed");
    }
  });

  /* No longer using AJAX for this form. Zend + our code makes it needlessly hard to deal with. -- Albert
    $('#pref_save').live('click', function() {
        var data = $('#pref_form').serialize();
        var url = baseUrl+'Preference/index';

        $.post(url, {format: "json", data: data}, function(json){
            $('#content').empty().append(json.html);
            setTimeout(removeSuccessMsg, 5000);
            showErrorSections();
            setMailServerInputReadonly();
            setConfigureMailServerListener();
            setEnableSystemEmailsListener();
        });
    });*/

  // when an image is uploaded, preview it to the user
  var logo = $("#stationLogo"),
    preview = $("#logo-img");
  logo.change(function (e) {
    if (this.files && this.files[0]) {
      preview.show();
      var reader = new FileReader(); // browser compatibility?
      reader.onload = function (e) {
        console.log("Reader loaded");
        preview.attr("src", e.target.result);
      };

      // check image size so we don't crash the page trying to render
      if (validateImage(this.files[0], logo)) {
        // read the image data as though it were a data URI
        reader.readAsDataURL(this.files[0]);
      } else {
        // remove the file element data
        $(this).val("").replaceWith($(this).clone(true));
        preview.hide();
      }
    } else {
      preview.hide();
    }
  });

  // RASTATIME 2026-10-07 - live preview for the landing page background.
  var landingBg = $("#landingBackground"),
    landingBgPreview = $("#landing-background-img");
  landingBg.change(function () {
    if (this.files && this.files[0]) {
      var r = new FileReader();
      r.onload = function (e) {
        landingBgPreview.attr("src", e.target.result).css("visibility", "visible").show();
      };
      r.readAsDataURL(this.files[0]);
    }
  });

  // RASTATIME 2026-05-15 - Same live-preview wiring for the favicon upload.
  // No size validation here (favicons are tiny by definition; the form's
  // setMaxFileSize(200000) is the only gate).
  var favicon = $("#stationFavicon"),
    faviconPreview = $("#favicon-img");
  favicon.change(function (e) {
    if (this.files && this.files[0]) {
      // Create the preview <img> if it didn't exist yet (operator hadn't
      // uploaded one before).
      if (faviconPreview.length === 0) {
        $("#Favicon-img-container").append('<img id="favicon-img" />');
        faviconPreview = $("#favicon-img");
      }
      faviconPreview.show();
      $("#favicon-remove-btn").show();
      var reader = new FileReader();
      reader.onload = function (e) {
        faviconPreview.attr("src", e.target.result);
      };
      reader.readAsDataURL(this.files[0]);
    }
  });

  if (preview.attr("src").indexOf("images/") > -1) {
    $("#logo-remove-btn").hide();
  }

  showErrorSections();

  setMailServerInputReadonly();
  setPodcastAutoSmartblockReadonly();
  setSystemFromEmailReadonly();
  setConfigureMailServerListener();
  setEnableSystemEmailsListener();
  setTuneInSettingsReadonly();
  setTuneInSettingsListener();
});
