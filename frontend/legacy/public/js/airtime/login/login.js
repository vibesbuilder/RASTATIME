$(window).on("load", function () {
  $("#username").focus();
});

$(document).ready(function () {
  // RASTATIME 2026-12-16 (§23.167) - "Account language" (empty) keeps the
  // account's language and leaves the cookie alone; a chosen language is
  // remembered for a year (after a successful login the server sets the
  // cookie to the account's language anyway).
  $("#submit").click(function () {
    var locale = $("#locale").val();
    if (locale) {
      Cookies.set("airtime_locale", locale, {
        path: "/",
        expires: 365,
        sameSite: "Lax",
      });
    }
  });
});
