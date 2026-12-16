<?php

final class Application_Model_Locale
{
    private static $domains = ['rastatime'];

    // RASTATIME 2026-05-15 - Reduced from the upstream 22-language list to the
    // four languages we actually maintain.  Adding a language back requires:
    //   1. an entry here,
    //   2. a populated .po (+ compiled .mo) under locale/<LANG>/LC_MESSAGES/,
    //   3. matching files under public/js/datatables/i18n/<LANG>.txt and
    //      public/js/plupload/i18n/<LANG>.js,
    //   4. a row in locale/locale.gen (informational on Linux installs).
    public static $locales = [
        'en_US' => 'English',
        'de_DE' => 'Deutsch',
        'fr_FR' => 'Français',
        'es_ES' => 'Español',
    ];

    public static function getLocales()
    {
        return self::$locales;
    }

    public static function configureLocalization($locale = null)
    {
        $codeset = 'UTF-8';

        // RASTATIME 2026-05-15 - Resolve $locale up front.  The upstream code
        // only built $lang inside the is_null() branch and then ran
        // putenv("LANGUAGE={$locale}") with $locale still null, so every call
        // from PageLayoutInitPlugin (which passes no argument) silently emptied
        // LANGUAGE.  gettext then fell back to whatever LC_MESSAGES the PHP
        // worker process happened to carry from a prior request, which on
        // recycled Apache/fcgid workers produced a sticky-stale locale (the
        // "UI keeps showing German even after switching to English" symptom).
        if (is_null($locale)) {
            $locale = Application_Model_Preference::GetLocale();
        }
        $lang = $locale . '.' . $codeset;

        putenv("LANGUAGE={$locale}");

        // RASTATIME 2026-05-15 - Try multiple setlocale variants so the call
        // succeeds on Windows hosts that do not expose POSIX-style locale
        // names like "en_US.UTF-8" (Windows wants e.g. "en-US" or
        // "english_united-states.utf8").  gettext's actual .mo lookup is
        // driven by the LANGUAGE env var above and bindtextdomain() below,
        // so setlocale here primarily affects PHP's own LC_* state.
        $variants = [$lang, $locale, str_replace('_', '-', $locale)];
        $setlocaleOk = false;
        foreach ($variants as $variant) {
            if (setlocale(LC_ALL, $variant) !== false) {
                $setlocaleOk = true;
                break;
            }
        }
        if (!$setlocaleOk) {
            Logging::warn('setlocale rejected all variants for ' . $locale
                . ' (tried: ' . implode(', ', $variants) . ')');
        }

        // RASTATIME 2026-10-09 - keep LC_CTYPE at "C".  Under a Windows
        // code-page locale (German_Austria.1252) PCRE's \s also matches the
        // byte 0xA0, so Zend_Filter_StringTrim cut the last byte off every
        // UTF-8 value ending in a character like "†" or "à" (E2 80 A0,
        // C3 A0); the StringLength validator then saw an incomplete
        // multibyte character and the whole record was rejected with 400
        // (13 analyzer callbacks of the first bulk import).  gettext is
        // driven by the LANGUAGE variable above, not by LC_CTYPE.
        setlocale(LC_CTYPE, 'C');

        // RASTATIME 2026-12-14 - and LC_NUMERIC at "C" as well.  Under a
        // German, French or Spanish interface sprintf("%f") wrote a decimal
        // comma: the cue points went to PostgreSQL as "00:00:00,000000"
        // (refused, every save of the track editor failed) and inline CSS
        // widths like "45,3%" were dropped by the browser.  The few numbers
        // PHP formats for the interface (disk usage, measured tempo) now
        // show a decimal point in every language.
        setlocale(LC_NUMERIC, 'C');

        // RASTATIME 2026-05-15 - Use an absolute path resolved from this
        // file's location instead of "../locale".  Apache/fcgid does not
        // guarantee a stable CWD, so the relative path made the lookup
        // brittle.  __DIR__ is application/models/, so locale/ is three
        // levels up.
        $localeDir = realpath(__DIR__ . '/../../locale');
        foreach (self::$domains as $domain) {
            bindtextdomain($domain, $localeDir);
            bind_textdomain_codeset($domain, $codeset);
        }

        textdomain('rastatime');
    }

    /**
     * We need this function for the case where a user has logged out, but
     * has an airtime_locale cookie containing their locale setting.
     *
     * If the user does not have an airtime_locale cookie set, we default
     * to the station locale.
     *
     * When the user logs in, the value set in the login form will be passed
     * into the airtime_locale cookie. This cookie is also updated when
     * a user updates their user settings.
     */
    public static function getUserLocale()
    {
        $request = Zend_Controller_Front::getInstance()->getRequest();

        return $request->getCookie('airtime_locale', Application_Model_Preference::GetLocale());
    }

    /**
     * RASTATIME 2026-12-16 (§23.167) - the language of the login pages: the
     * airtime_locale cookie when it names a language of the list, else the
     * station language (an empty or unknown cookie used to reach
     * configureLocalization() as it was).
     */
    public static function cookieLocale(): string
    {
        $request = Zend_Controller_Front::getInstance()->getRequest();
        $cookie = $request ? (string) $request->getCookie('airtime_locale', '') : '';

        return isset(self::$locales[$cookie]) ? $cookie : (string) Application_Model_Preference::GetDefaultLocale();
    }

    /**
     * RASTATIME 2026-12-16 (§23.167) - remember the language in this browser
     * for a year (it was a session cookie: after every browser restart the
     * login page came up in the station language).  Not HttpOnly: the
     * profile dialog sets it from JS as well.
     */
    public static function rememberLocale($locale): void
    {
        $locale = (string) $locale;
        if (!isset(self::$locales[$locale]) || headers_sent()) {
            return;
        }
        setcookie('airtime_locale', $locale, [
            'expires' => time() + 365 * 24 * 60 * 60,
            'path' => '/',
            'samesite' => 'Lax',
        ]);
    }
}
