// RASTATIME 2026-11-16 - Settings -> Show Types: the show type list
// (ARCHITECTURE 23.120).  The panel is server-rendered
// (tracktype/showtypes.phtml); every save / delete answers the re-rendered
// panel, which replaces #showtype_panel (delegated handlers).
// 2026-11-24: the colours of a type (colour picker of the show form) and
// "Apply colours" (every show of the type gets them, after a question).
// 2026-12-16 (§23.166): the boxes a type ticks in the show form ("Own
// production", "Record this show") and "Apply own production".

function rtShowtypeTips() {
  $("#showtype_panel")
    .find(".help_icon[data-rt-tip]")
    .each(function () {
      if ($(this).data("rt-tip-done")) {
        return;
      }
      $(this).data("rt-tip-done", true);
      $(this).rtTooltip({
        content: { text: $("<div>").text($(this).attr("data-rt-tip")).html() },
        placement: "right",
        interactive: true,
      });
    });
}

function rtShowtypeColorPickers() {
  if (!$.fn.ColorPicker) {
    return;
  }
  $("#showtype_panel input.showtype-color").ColorPicker({
    onChange: function (hsb, hex, rgb, el) {
      $(el).val(hex);
    },
    onSubmit: function (hsb, hex, rgb, el) {
      $(el).val(hex);
      $(el).ColorPickerHide();
    },
    onBeforeShow: function () {
      $(this).ColorPickerSetColor(this.value || "ffffff");
    },
  });
}

function rtShowtypeReplace(html, message) {
  // the colour pickers live in <body>: drop the ones of the old panel
  $("#showtype_panel input.showtype-color").each(function () {
    var id = $(this).data("colorpickerId");
    if (id) {
      $("#" + id).remove();
    }
  });
  $("#showtype_panel").replaceWith(html);
  rtShowtypeTips();
  rtShowtypeColorPickers();
  if (message) {
    $("#showtype_panel .showtype-message").text(message).show();
  }
}

function rtShowtypeForm(row) {
  var $form = $("#showtype_form");
  $form.find(".showtype-errors").hide().empty();
  $("#showtype_id").val(row ? row.data("id") : "");
  $("#showtype_code").val(row ? row.data("code") : "");
  $("#showtype_name").val(row ? row.data("name") : "");
  $("#showtype_repeat").prop("checked", row ? String(row.data("repeat")) === "1" : false);
  $("#showtype_order").val(row ? row.data("order") : "");
  $("#showtype_bg").val(row ? row.data("bg") || "" : "");
  $("#showtype_color").val(row ? row.data("color") || "" : "");
  $("#showtype_own").prop("checked", row ? String(row.data("own")) === "1" : false);
  $("#showtype_record").prop("checked", row ? String(row.data("record")) === "1" : false);
  // 2026-12-20 a new type needs a category, like the existing ones
  $("#showtype_category").prop("checked", row ? String(row.data("category")) === "1" : true);
  $form.show();
  $("#showtype_name").trigger("focus");
}

$(document).on("click", "#add_showtype_button", function () {
  rtShowtypeForm(null);
});

$(document).on("click", "#showtypes_table .showtype-edit", function (e) {
  e.preventDefault();
  rtShowtypeForm($(this).closest("tr"));
});

$(document).on("click", "#showtype_cancel", function () {
  $("#showtype_form").hide();
});

$(document).on("click", "#showtype_save", function () {
  var $btn = $(this).prop("disabled", true);
  var data = {
    id: $("#showtype_id").val(),
    code: $("#showtype_code").val(),
    type_name: $("#showtype_name").val(),
    counts_as_repeat: $("#showtype_repeat").prop("checked") ? "1" : "0",
    sort_order: $("#showtype_order").val(),
    background_color: $("#showtype_bg").val() || "",
    color: $("#showtype_color").val() || "",
  };
  // 2026-12-16 only once the boxes exist (migration 0095); absent = keep
  if ($("#showtype_own").length) {
    data.auto_own_production = $("#showtype_own").prop("checked") ? "1" : "0";
    data.auto_record = $("#showtype_record").prop("checked") ? "1" : "0";
  }
  // 2026-12-20 only once the box exists (migration 0097); absent = keep
  if ($("#showtype_category").length) {
    data.category_required = $("#showtype_category").prop("checked") ? "1" : "0";
  }
  $.post(
    baseUrl + "Tracktype/save-showtype/format/json",
    data,
    function (json) {
      if (json && json.ok) {
        rtShowtypeReplace(json.html);
        return;
      }
      var $err = $("#showtype_form .showtype-errors").empty();
      $.each((json && json.errors) || [], function (_, msg) {
        $err.append($("<div>").text(msg));
      });
      $err.show();
    },
    "json",
  ).always(function () {
    $btn.prop("disabled", false);
  });
});

$(document).on("click", "#showtypes_table .showtype-delete", function (e) {
  e.preventDefault();
  var $row = $(this).closest("tr");
  var shows = parseInt($row.data("shows"), 10) || 0;
  var question =
    shows > 0
      ? $.i18n._("Delete this show type? The shows using it keep no show type.")
      : $.i18n._("Delete this show type?");
  if (!confirm(question)) {
    return;
  }
  $.post(
    baseUrl + "Tracktype/remove-showtype/format/json",
    { id: $row.data("id") },
    function (json) {
      if (json && json.ok) {
        rtShowtypeReplace(json.html);
      }
    },
    "json",
  );
});

$(document).on("click", "#showtypes_table .showtype-apply-colors", function (e) {
  e.preventDefault();
  var $row = $(this).closest("tr");
  var question = $.i18n
    ._("Give all %d show(s) of the type \"%s\" its colours? Their own colours are replaced.")
    .replace("%d", parseInt($row.data("shows"), 10) || 0)
    .replace("%s", $row.data("name"));
  if (!confirm(question)) {
    return;
  }
  $.post(
    baseUrl + "Tracktype/apply-showtype-colors/format/json",
    { id: $row.data("id") },
    function (json) {
      if (json && json.ok) {
        rtShowtypeReplace(json.html, json.message);
      }
    },
    "json",
  );
});

// 2026-12-16 tick "Own production" for all shows of the type (never unticks)
$(document).on("click", "#showtypes_table .showtype-apply-own", function (e) {
  e.preventDefault();
  var $row = $(this).closest("tr");
  var question = $.i18n
    ._('Tick "Own production" for %d show(s) of the type "%s"? This also changes the figures of past years in Analytics.')
    .replace("%d", parseInt($row.data("unowned"), 10) || 0)
    .replace("%s", $row.data("name"));
  if (!confirm(question)) {
    return;
  }
  $.post(
    baseUrl + "Tracktype/apply-showtype-own-production/format/json",
    { id: $row.data("id") },
    function (json) {
      if (json && json.ok) {
        rtShowtypeReplace(json.html, json.message);
      }
    },
    "json",
  );
});

$(document).ready(function () {
  rtShowtypeTips();
  rtShowtypeColorPickers();
});
