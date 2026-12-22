<?php

class Application_Model_Preference
{
    private static function getUserId()
    {
        // pass in true so the check is made with the autoloader
        // we need this check because saas calls this function from outside Zend
        if (!class_exists('Zend_Session', true) || !Zend_Session::isStarted() || !class_exists('Zend_Auth', true) || !Zend_Auth::getInstance()->hasIdentity()) {
            $userId = null;
        } else {
            $auth = Zend_Auth::getInstance();
            $userId = $auth->getIdentity()->id;
        }

        return $userId;
    }

    /**
     * @param bool  $isUserValue is true when we are setting a value for the current user
     * @param mixed $key
     * @param mixed $value
     */
    private static function setValue($key, $value, $isUserValue = false)
    {
        $con = Propel::getConnection(CcPrefPeer::DATABASE_NAME);

        // We are using row-level locking in Postgres via "FOR UPDATE" instead of a transaction here
        // because sometimes this function needs to be called while a transaction is already started.

        try {
            /* Comment this out while we reevaluate it in favor of a unique constraint
            static::_lock($con); */
            $userId = self::getUserId();

            if ($isUserValue && is_null($userId)) {
                throw new Exception("User id can't be null for a user preference {$key}.");
            }

            // Check if key already exists
            $sql = 'SELECT valstr FROM cc_pref'
                . ' WHERE keystr = :key';

            $paramMap = [];
            $paramMap[':key'] = $key;

            // For user specific preference, check if id matches as well
            if ($isUserValue) {
                $sql .= ' AND subjid = :id';
                $paramMap[':id'] = $userId;
            }

            $sql .= ' FOR UPDATE';

            $result = Application_Common_Database::prepareAndExecute(
                $sql,
                $paramMap,
                Application_Common_Database::ROW_COUNT,
                PDO::FETCH_ASSOC,
                $con
            );

            $paramMap = [];
            if ($result > 1) {
                // this case should not happen.
                $caller = debug_backtrace()[1]['function'];

                throw new Exception('Invalid number of results returned. Should be ' .
                    "0 or 1, but is '{$result}' instead, caller={$caller}");
            }
            if ($result == 1) {
                // result found
                if (!$isUserValue) {
                    // system pref
                    $sql = 'UPDATE cc_pref'
                        . ' SET subjid = NULL, valstr = :value'
                        . ' WHERE keystr = :key';
                } else {
                    // user pref
                    $sql = 'UPDATE cc_pref'
                        . ' SET valstr = :value'
                        . ' WHERE keystr = :key AND subjid = :id';

                    $paramMap[':id'] = $userId;
                }
            } else {
                // result not found
                if (!$isUserValue) {
                    // system pref
                    $sql = 'INSERT INTO cc_pref (keystr, valstr)'
                        . ' VALUES (:key, :value)';
                } else {
                    // user pref
                    $sql = 'INSERT INTO cc_pref (subjid, keystr, valstr)'
                        . ' VALUES (:id, :key, :value)';

                    $paramMap[':id'] = $userId;
                }
            }
            $paramMap[':key'] = $key;
            $paramMap[':value'] = $value;

            Application_Common_Database::prepareAndExecute(
                $sql,
                $paramMap,
                Application_Common_Database::EXECUTE,
                PDO::FETCH_ASSOC,
                $con
            );
        } catch (Exception $e) {
            header('HTTP/1.0 503 Service Unavailable');
            Logging::info('Database error: ' . $e->getMessage());

            exit;
        }
    }

    /**
     * Given a PDO connection, lock the cc_pref table for the current transaction.
     *
     * Creates a table level lock, which defaults to ACCESS EXCLUSIVE mode;
     * see https://www.postgresql.org/docs/9.1/static/explicit-locking.html
     *
     * @param PDO $con
     */
    private static function _lock($con)
    {
        // If we're not in a transaction, a lock is pointless
        if (!$con->inTransaction()) {
            return;
        }
        // Don't specify NOWAIT here; we should block on obtaining this lock
        // in case we're handling simultaneous requests.
        // Locks only last until the end of the transaction, so we shouldn't have to
        // worry about this causing any noticeable difference in request processing speed
        $sql = 'LOCK TABLE cc_pref';
        $st = $con->prepare($sql);
        $st->execute();
    }

    /**
     * @param string     $key          the preference key string
     * @param bool|false $isUserValue  select the preference for the current user
     * @param bool|false $forceDefault only look for default (no user ID) values
     *
     * @return mixed the preference value
     */
    private static function getValue($key, $isUserValue = false, $forceDefault = false)
    {
        try {
            $userId = null;
            if ($isUserValue) {
                // This is nested in here because so we can still use getValue() when the session hasn't started yet.
                $userId = self::getUserId();
                if (is_null($userId)) {
                    throw new Exception("User id can't be null for a user preference.");
                }
            }

            // Check if key already exists
            $sql = 'SELECT COUNT(*) FROM cc_pref'
                . ' WHERE keystr = :key';

            $paramMap = [];
            $paramMap[':key'] = $key;

            // For user specific preference, check if id matches as well
            if ($isUserValue) {
                $sql .= ' AND subjid = :id';
                $paramMap[':id'] = $userId;
            } elseif ($forceDefault) {
                $sql .= ' AND subjid IS NULL';
            }

            $result = Application_Common_Database::prepareAndExecute($sql, $paramMap, Application_Common_Database::COLUMN);

            // return an empty string if the result doesn't exist.
            if ($result == 0) {
                $res = '';
            } else {
                $sql = 'SELECT valstr FROM cc_pref'
                    . ' WHERE keystr = :key';

                $paramMap = [];
                $paramMap[':key'] = $key;

                // For user specific preference, check if id matches as well
                if ($isUserValue) {
                    $sql .= ' AND subjid = :id';
                    $paramMap[':id'] = $userId;
                }

                $result = Application_Common_Database::prepareAndExecute($sql, $paramMap, Application_Common_Database::COLUMN);

                $res = ($result !== false) ? $result : '';
            }

            return $res;
        } catch (Exception $e) {
            header('HTTP/1.0 503 Service Unavailable');
            Logging::info('Could not connect to database: ' . $e);

            exit;
        }
    }

    public static function GetHeadTitle()
    {
        $title = self::getValue('station_name');
        if (empty($title)) {
            $title = PRODUCT_NAME;
        }

        return $title;
    }

    public static function SetHeadTitle($title, $view = null)
    {
        self::setValue('station_name', $title);

        // in case this is called from airtime-saas script
        if ($view !== null) {
            // set session variable to new station name so that html title is updated.
            // should probably do this in a view helper to keep this controller as minimal as possible.
            $view->headTitle()->exchangeArray([]); // clear headTitle ArrayObject
            $view->headTitle(self::GetHeadTitle());
        }

        $eventType = 'update_station_name';
        $md = ['station_name' => $title];

        Application_Model_RabbitMq::SendMessageToPypo($eventType, $md);
    }

    /**
     * Set the furthest date that a never-ending show
     * should be populated until.
     *
     * @param DateTime $dateTime
     *                           A row from cc_show_days table
     */
    public static function SetShowsPopulatedUntil($dateTime)
    {
        $dateTime->setTimezone(new DateTimeZone('UTC'));
        self::setValue('shows_populated_until', $dateTime->format(DEFAULT_TIMESTAMP_FORMAT));
    }

    /**
     * Get the furthest date that a never-ending show
     * should be populated until.
     *
     * Returns null if the value hasn't been set, otherwise returns
     * a DateTime object representing the date.
     *
     * @return DateTime (in UTC Timezone)
     */
    public static function GetShowsPopulatedUntil()
    {
        $date = self::getValue('shows_populated_until');

        if ($date == '') {
            return null;
        }

        return new DateTime($date, new DateTimeZone('UTC'));
    }

    public static function SetDefaultCrossfadeDuration($duration)
    {
        self::setValue('default_crossfade_duration', $duration);
    }

    public static function GetDefaultCrossfadeDuration()
    {
        $duration = self::getValue('default_crossfade_duration');

        if ($duration === '') {
            // the default value of the fade is 00.5
            return '0';
        }

        return $duration;
    }

    // RASTATIME 2026-09-27 - Default Show Crossfade Duration: at a show
    // boundary the old show fades out over this many seconds while the
    // new show's first track starts at full level at once; the same value
    // shapes every input switch (track <-> webstream <-> line-in).
    public static function SetDefaultShowCrossfadeDuration($duration)
    {
        self::setValue('default_show_crossfade_duration', $duration);
    }

    public static function GetDefaultShowCrossfadeDuration()
    {
        $duration = self::getValue('default_show_crossfade_duration');

        if ($duration === '') {
            return '1';
        }

        return $duration;
    }

    public static function SetDefaultFadeIn($fade)
    {
        self::setValue('default_fade_in', $fade);
    }

    public static function GetDefaultFadeIn()
    {
        $fade = self::getValue('default_fade_in');

        if ($fade === '') {
            // the default value of the fade is 00.5
            return '0.5';
        }

        return $fade;
    }

    public static function SetDefaultFadeOut($fade)
    {
        self::setValue('default_fade_out', $fade);
    }

    public static function GetDefaultFadeOut()
    {
        $fade = self::getValue('default_fade_out');

        if ($fade === '') {
            // the default value of the fade is 0.5
            return '0.5';
        }

        return $fade;
    }

    public static function SetDefaultFade($fade)
    {
        self::setValue('default_fade', $fade);
    }

    public static function SetDefaultTransitionFade($fade)
    {
        self::setValue('default_transition_fade', $fade);

        $eventType = 'update_transition_fade';
        $md = ['transition_fade' => $fade];
        Application_Model_RabbitMq::SendMessageToPypo($eventType, $md);
    }

    public static function GetDefaultTransitionFade()
    {
        $transition_fade = self::getValue('default_transition_fade');

        // RASTATIME 2026-09-28 - the field shapes the DJ hand-over now; 1 s start value.
        return ($transition_fade == '') ? '1' : $transition_fade;
    }

    /**
     * RASTATIME 2026-11-21 - Settings -> Streams "Level live DJ inputs": the
     * Master and Show Source are brought to the -23 LUFS the library plays at
     * (rendered into rastatime.liq; the playout's settings fingerprint applies
     * a change with a planned Liquidsoap restart).  On unless it was switched
     * off - a missing key is on (operator decision 2026-11-21).
     */
    public static function GetDjAutoLevel(): bool
    {
        $value = strtolower(trim((string) self::getValue('dj_auto_level')));

        return !in_array($value, ['0', 'false', 'off', 'no'], true);
    }

    public static function SetDjAutoLevel($on)
    {
        self::setValue('dj_auto_level', $on ? '1' : '0');
    }

    public static function SetStreamLabelFormat($type)
    {
        self::setValue('stream_label_format', $type);

        $eventType = 'update_stream_format';
        $md = ['stream_format' => $type];

        Application_Model_RabbitMq::SendMessageToPypo($eventType, $md);
    }

    public static function GetStreamLabelFormat()
    {
        // RASTATIME 2026-11-02 - a fresh database has no stream_label_format row, so
        // getValue() yields ''; option 0 ("Artist - Title") is the default then.
        $format = self::getValue('stream_label_format');

        return ($format === '' || $format === false || $format === null) ? '0' : (string) $format;
    }

    public static function getOffAirMeta()
    {
        return self::getValue('off_air_meta');
    }

    public static function setOffAirMeta($offAirMeta)
    {
        self::setValue('off_air_meta', $offAirMeta);

        Application_Model_RabbitMq::SendMessageToPypo(
            'update_message_offline',
            ['message_offline' => $offAirMeta]
        );
    }

    public static function GetStationName()
    {
        return self::getValue('station_name');
    }

    public static function SetStationName($station_name)
    {
        self::setValue('station_name', $station_name);
    }

    public static function SetAllow3rdPartyApi($bool)
    {
        self::setValue('third_party_api', $bool);
    }

    public static function GetAllow3rdPartyApi()
    {
        $val = self::getValue('third_party_api');

        return (strlen($val) == 0) ? '1' : $val;
    }

    public static function SetPodcastAlbumOverride($bool)
    {
        self::setValue('podcast_album_override', $bool);
    }

    public static function GetPodcastAlbumOverride()
    {
        $val = self::getValue('podcast_album_override');

        return $val === '1' ? true : false;
    }

    public static function SetPodcastAutoSmartblock($bool)
    {
        self::setValue('podcast_auto_smartblock', $bool);
    }

    public static function GetPodcastAutoSmartblock()
    {
        $val = self::getValue('podcast_auto_smartblock');

        return $val === '1' ? true : false;
    }

    public static function SetTrackTypeDefault($tracktype)
    {
        self::setValue('tracktype_default', $tracktype);
    }

    public static function GetTrackTypeDefault()
    {
        return self::getValue('tracktype_default');
    }

    public static function GetIntroPlaylist()
    {
        return self::getValue('intro_playlist');
    }

    public static function GetOutroPlaylist()
    {
        return self::getValue('outro_playlist');
    }

    public static function SetIntroPlaylist($playlist)
    {
        self::setValue('intro_playlist', $playlist);
    }

    public static function SetOutroPlaylist($playlist)
    {
        self::setValue('outro_playlist', $playlist);
    }

    // RASTATIME 2026-05-21 — Section 23.20.  Auto-DJ feature settings.
    // Stored in cc_pref as plain key/value rows (no schema change).
    // Keys:
    //   auto_dj_enabled         "true" / "false"   on/off master switch
    //   auto_dj_show_name       string             default name for auto-created shows
    //   auto_dj_playlist_id     integer            cc_playlist.id of the filler playlist
    //   auto_dj_fill_any_show   "true" / "false"   if on, fill incomplete shows after auto-build
    //   auto_dj_logo_path       string             storage-root-relative path to default show logo image (2026-09-16)
    public static function GetAutoDjEnabled()
    {
        return self::getValue('auto_dj_enabled') === 'true';
    }

    public static function SetAutoDjEnabled($enabled)
    {
        self::setValue('auto_dj_enabled', $enabled ? 'true' : 'false');
    }

    public static function GetAutoDjShowName()
    {
        $name = self::getValue('auto_dj_show_name');
        return $name === '' ? 'Auto DJ' : $name;
    }

    public static function SetAutoDjShowName($name)
    {
        self::setValue('auto_dj_show_name', (string) $name);
    }

    public static function GetAutoDjPlaylistId()
    {
        $id = self::getValue('auto_dj_playlist_id');
        return ($id === '' || $id === null) ? null : (int) $id;
    }

    public static function SetAutoDjPlaylistId($id)
    {
        self::setValue('auto_dj_playlist_id', $id === null ? '' : (string) (int) $id);
    }

    public static function GetAutoDjFillAnyShow()
    {
        return self::getValue('auto_dj_fill_any_show') === 'true';
    }

    public static function SetAutoDjFillAnyShow($enabled)
    {
        self::setValue('auto_dj_fill_any_show', $enabled ? 'true' : 'false');
    }

    public static function GetAutoDjLogoPath()
    {
        return self::getValue('auto_dj_logo_path');
    }

    public static function SetAutoDjLogoPath($path)
    {
        self::setValue('auto_dj_logo_path', (string) $path);
    }

    // RASTATIME 2026-05-21 — Section 23.20 v2.  Additional show-detail
    // defaults that AutoDjService stamps onto each auto-created show.
    // All optional; missing/empty values are passed through as empty
    // strings to ShowService and silently ignored by Propel's setters.
    public static function GetAutoDjShowUrl()             { return self::getValue('auto_dj_show_url'); }
    public static function SetAutoDjShowUrl($v)           { self::setValue('auto_dj_show_url',         (string) $v); }
    public static function GetAutoDjShowGenre()           { return self::getValue('auto_dj_show_genre'); }
    public static function SetAutoDjShowGenre($v)         { self::setValue('auto_dj_show_genre',       (string) $v); }
    public static function GetAutoDjShowDescription()     { return self::getValue('auto_dj_show_description'); }
    public static function SetAutoDjShowDescription($v)   { self::setValue('auto_dj_show_description', (string) $v); }
    public static function GetAutoDjShowBgColor()         { return self::getValue('auto_dj_show_bg_color'); }
    public static function SetAutoDjShowBgColor($v)       { self::setValue('auto_dj_show_bg_color',    (string) $v); }
    public static function GetAutoDjShowTextColor()       { return self::getValue('auto_dj_show_text_color'); }
    public static function SetAutoDjShowTextColor($v)     { self::setValue('auto_dj_show_text_color',  (string) $v); }

    // RASTATIME 2026-11-13 - Auto DJ buffer track (Section 23.107).  A
    // playlist of long, fade-ready tracks; the fill pass appends one of them
    // when a leftover gap of more than 5 s and at most "Maximum Gap" seconds
    // finds no fitting track.  The API reads the same keys
    // (backend/api/rastatime_api/schedule/buffer.py).
    //   auto_dj_buffer_playlist_id   integer, '' = off
    //   auto_dj_buffer_max_gap       seconds (6..600, default 60)
    //   auto_dj_buffer_end_mode      "cut" | "fade"
    //   auto_dj_buffer_fade_seconds  0.5..3.0 (default 3.0)
    public static function GetAutoDjBufferPlaylistId()
    {
        return (int) self::getValue('auto_dj_buffer_playlist_id');
    }

    public static function SetAutoDjBufferPlaylistId($id)
    {
        self::setValue('auto_dj_buffer_playlist_id', $id ? (string) (int) $id : '');
    }

    public static function GetAutoDjBufferMaxGap()
    {
        $v = (int) self::getValue('auto_dj_buffer_max_gap');

        return $v > 0 ? max(6, min(600, $v)) : 60;
    }

    public static function SetAutoDjBufferMaxGap($secs)
    {
        self::setValue('auto_dj_buffer_max_gap', (string) max(6, min(600, (int) $secs)));
    }

    public static function GetAutoDjBufferEndMode()
    {
        return self::getValue('auto_dj_buffer_end_mode') === 'fade' ? 'fade' : 'cut';
    }

    public static function SetAutoDjBufferEndMode($mode)
    {
        self::setValue('auto_dj_buffer_end_mode', $mode === 'fade' ? 'fade' : 'cut');
    }

    public static function GetAutoDjBufferFadeSeconds()
    {
        $v = self::getValue('auto_dj_buffer_fade_seconds');

        return $v === '' || $v === null ? 3.0 : max(0.5, min(3.0, (float) $v));
    }

    public static function SetAutoDjBufferFadeSeconds($secs)
    {
        // %F, not %f: the locale-independent decimal point (the API parses it)
        self::setValue('auto_dj_buffer_fade_seconds', sprintf('%.1F', max(0.5, min(3.0, (float) $secs))));
    }

    // RASTATIME 2026-05-22 — Now-Playing Widget empty-state texts.
    // Four operator-configurable labels that the Current Show /
    // Track widgets render when there is no current / next item.
    // Defaults match the English source strings used pre-2026-05-22
    // so an upgrading operator sees no visible behaviour change
    // until they explicitly customise the labels under
    // Widgets → Current Show/Track.
    public static function GetWidgetNoCurrentShow()
    {
        $v = self::getValue('widget_no_current_show');
        return $v === '' ? 'No show on air' : $v;
    }
    public static function SetWidgetNoCurrentShow($v)     { self::setValue('widget_no_current_show', (string) $v); }

    public static function GetWidgetNoUpcomingShow()
    {
        $v = self::getValue('widget_no_upcoming_show');
        return $v === '' ? 'No upcoming show' : $v;
    }
    public static function SetWidgetNoUpcomingShow($v)    { self::setValue('widget_no_upcoming_show', (string) $v); }

    public static function GetWidgetNoCurrentTrack()
    {
        $v = self::getValue('widget_no_current_track');
        return $v === '' ? 'No track playing' : $v;
    }
    public static function SetWidgetNoCurrentTrack($v)    { self::setValue('widget_no_current_track', (string) $v); }

    public static function GetWidgetNoUpcomingTrack()
    {
        $v = self::getValue('widget_no_upcoming_track');
        return $v === '' ? 'No upcoming track' : $v;
    }
    public static function SetWidgetNoUpcomingTrack($v)   { self::setValue('widget_no_upcoming_track', (string) $v); }

    // RASTATIME 2026-05-22 — Next-Shows / Latest-Shows widget empty-
    // state labels.  Shown by the list widget when the requested
    // show has no future (resp. no past) instances, or when the
    // operator forgot to fill in show_id / show in the iframe URL.
    // Same English-fallback pattern as the four labels above.
    public static function GetWidgetNoNextShows()
    {
        $v = self::getValue('widget_no_next_shows');
        return $v === '' ? 'No upcoming shows' : $v;
    }
    public static function SetWidgetNoNextShows($v)       { self::setValue('widget_no_next_shows', (string) $v); }

    public static function GetWidgetNoLatestShows()
    {
        $v = self::getValue('widget_no_latest_shows');
        return $v === '' ? 'No past shows' : $v;
    }
    public static function SetWidgetNoLatestShows($v)     { self::setValue('widget_no_latest_shows', (string) $v); }

    // RASTATIME 2026-11-10 - date format of the Next / Latest Shows widgets
    // (Application_Model_WidgetDateFormat::FORMATS, default 'locale').
    public static function GetWidgetShowsDateFormat()
    {
        return Application_Model_WidgetDateFormat::normalize(self::getValue('widget_shows_date_format'));
    }
    public static function SetWidgetShowsDateFormat($v)
    {
        self::setValue('widget_shows_date_format', Application_Model_WidgetDateFormat::normalize($v));
    }

    // RASTATIME 2026-11-10 - Next / Latest Shows: show name as heading
    // (default on) and font size in px (default 14, 10..32).  Defaults for
    // every embed; ?title= / ?size= override them per iframe.
    public const WIDGET_SHOWS_FONT_SIZE_DEFAULT = 14;
    public const WIDGET_SHOWS_FONT_SIZE_MIN = 10;
    public const WIDGET_SHOWS_FONT_SIZE_MAX = 32;

    public static function GetWidgetShowsShowTitle()
    {
        return self::getValue('widget_shows_show_title') !== '0';
    }
    public static function SetWidgetShowsShowTitle($v)
    {
        self::setValue('widget_shows_show_title', $v ? '1' : '0');
    }

    public static function ClampWidgetShowsFontSize($v)
    {
        $v = (int) $v;
        if ($v <= 0) {
            return self::WIDGET_SHOWS_FONT_SIZE_DEFAULT;
        }

        return max(self::WIDGET_SHOWS_FONT_SIZE_MIN, min(self::WIDGET_SHOWS_FONT_SIZE_MAX, $v));
    }
    public static function GetWidgetShowsFontSize()
    {
        return self::ClampWidgetShowsFontSize(self::getValue('widget_shows_font_size'));
    }
    public static function SetWidgetShowsFontSize($v)
    {
        self::setValue('widget_shows_font_size', (string) self::ClampWidgetShowsFontSize($v));
    }

    // RASTATIME 2026-11-10 - Next / Latest Shows text colour, "#rrggbb" or
    // '' (= the theme colours); ?color= overrides it per iframe.
    public static function NormalizeWidgetColor($v)
    {
        $v = trim((string) $v);
        if (preg_match('/^#?([0-9a-fA-F]{6})$/', $v, $m)) {
            return '#' . strtolower($m[1]);
        }

        return '';
    }
    public static function GetWidgetShowsTextColor()
    {
        return self::NormalizeWidgetColor(self::getValue('widget_shows_text_color'));
    }
    public static function SetWidgetShowsTextColor($v)
    {
        self::setValue('widget_shows_text_color', self::NormalizeWidgetColor($v));
    }

    // RASTATIME 2026-11-10 - Next / Latest Shows background colour,
    // "#rrggbb" or '' (= transparent, the embedding page shows through);
    // ?bgcolor= overrides it per iframe.
    public static function GetWidgetShowsBgColor()
    {
        return self::NormalizeWidgetColor(self::getValue('widget_shows_bg_color'));
    }
    public static function SetWidgetShowsBgColor($v)
    {
        self::setValue('widget_shows_bg_color', self::NormalizeWidgetColor($v));
    }

    // RASTATIME 2026-11-10 - Next / Latest Shows bold text (default off);
    // ?bold=0|1 overrides it per iframe.
    public static function GetWidgetShowsBold()
    {
        return self::getValue('widget_shows_bold') === '1';
    }
    public static function SetWidgetShowsBold($v)
    {
        self::setValue('widget_shows_bold', $v ? '1' : '0');
    }

    // RASTATIME 2026-11-10 - Next / Latest Shows font: key => [label, CSS
    // font-family].  'system' is the widget CSS default (no override);
    // 'archivo' is served locally (public/fonts/archivo, OFL), the others
    // are installed on practically every device.  ?font= per iframe.
    public const WIDGET_FONTS = [
        'system'  => ['System font (default)', ''],
        'archivo' => ['Archivo', "'Archivo', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"],
        'arial'   => ['Arial', 'Arial, Helvetica, sans-serif'],
        'verdana' => ['Verdana', 'Verdana, Geneva, sans-serif'],
        'georgia' => ['Georgia', "Georgia, 'Times New Roman', serif"],
        'serif'   => ['Times New Roman (serif)', "'Times New Roman', Times, serif"],
        'mono'    => ['Monospace', "Consolas, 'Courier New', monospace"],
    ];

    public static function NormalizeWidgetFont($v)
    {
        $v = strtolower(trim((string) $v));

        return array_key_exists($v, self::WIDGET_FONTS) ? $v : 'system';
    }
    public static function GetWidgetShowsFont()
    {
        return self::NormalizeWidgetFont(self::getValue('widget_shows_font'));
    }
    public static function SetWidgetShowsFont($v)
    {
        self::setValue('widget_shows_font', self::NormalizeWidgetFont($v));
    }

    // RASTATIME 2026-12-18 - Next Shows: also list the episodes of the shows
    // that repeat the show ("Repeat of", cc_show.repeat_of_show_id), marked
    // with a label ('' = the translated "Repeat").  Default off; ?repeats=0|1
    // per iframe (§23.174).
    public const WIDGET_SHOWS_LABEL_MAX = 40;

    public static function GetWidgetShowsRepeats()
    {
        return self::getValue('widget_shows_repeats') === '1';
    }
    public static function SetWidgetShowsRepeats($v)
    {
        self::setValue('widget_shows_repeats', $v ? '1' : '0');
    }
    public static function NormalizeWidgetShowsLabel($v, $max = self::WIDGET_SHOWS_LABEL_MAX)
    {
        $v = trim(preg_replace('/\s+/u', ' ', (string) $v) ?? '');

        return mb_substr($v, 0, (int) $max, 'UTF-8');
    }
    public static function GetWidgetShowsRepeatLabel()
    {
        return self::NormalizeWidgetShowsLabel(self::getValue('widget_shows_repeat_label'));
    }
    public static function SetWidgetShowsRepeatLabel($v)
    {
        self::setValue('widget_shows_repeat_label', self::NormalizeWidgetShowsLabel($v));
    }

    // RASTATIME 2026-12-18 - Latest Shows: link every episode RASTAREWIND has
    // in full to the page of the station website that carries its player
    // (<page>#e=<episode id>); '' = no links.  Link text '' = the translated
    // "Listen again".  ?rewind=0 per iframe (§23.175).
    public const WIDGET_SHOWS_REWIND_URL_MAX = 300;

    /** "https://..." without its #fragment, or '' when it is not an http(s) address */
    public static function NormalizeWidgetRewindUrl($v)
    {
        $v = trim((string) $v);
        $hash = strpos($v, '#');
        if ($hash !== false) {
            $v = substr($v, 0, $hash);
        }
        if ($v === '' || strlen($v) > self::WIDGET_SHOWS_REWIND_URL_MAX
                || !preg_match('#^https?://[^/\s?\#"<>]+(?:[/?][^\s"<>]*)?$#i', $v)
                || filter_var($v, FILTER_VALIDATE_URL) === false) {
            return '';
        }

        return $v;
    }
    public static function GetWidgetShowsRewindUrl()
    {
        return self::NormalizeWidgetRewindUrl(self::getValue('widget_shows_rewind_url'));
    }
    public static function SetWidgetShowsRewindUrl($v)
    {
        self::setValue('widget_shows_rewind_url', self::NormalizeWidgetRewindUrl($v));
    }
    public static function GetWidgetShowsRewindLabel()
    {
        return self::NormalizeWidgetShowsLabel(self::getValue('widget_shows_rewind_label'));
    }
    public static function SetWidgetShowsRewindLabel($v)
    {
        self::setValue('widget_shows_rewind_label', self::NormalizeWidgetShowsLabel($v));
    }

    // RASTATIME 2026-12-18 (§23.176) - Latest Shows lists only the episodes
    // RASTAREWIND holds (default off; ?rewind=only|1|0 per embed) and its
    // empty text in that mode ('' = the translated default).
    public const WIDGET_SHOWS_EMPTY_MAX = 80;
    public static function GetWidgetShowsRewindOnly()
    {
        return self::getValue('widget_shows_rewind_only') === '1';
    }
    public static function SetWidgetShowsRewindOnly($on)
    {
        self::setValue('widget_shows_rewind_only', $on ? '1' : '0');
    }
    public static function GetWidgetShowsNoRewindLabel()
    {
        return self::NormalizeWidgetShowsLabel(self::getValue('widget_shows_no_rewind_label'), self::WIDGET_SHOWS_EMPTY_MAX);
    }
    public static function SetWidgetShowsNoRewindLabel($v)
    {
        self::setValue('widget_shows_no_rewind_label', self::NormalizeWidgetShowsLabel($v, self::WIDGET_SHOWS_EMPTY_MAX));
    }

    // RASTATIME 2026-12-18 (§23.177) - per widget ('next' / 'latest'): its
    // own heading text ('' = the show name as before; {show} inserts the
    // show name), ?heading= per iframe; and the number of episodes
    // (default 4 / 3, 1..20), ?limit= per iframe.
    public const WIDGET_SHOWS_HEADING_MAX = 60;
    public const WIDGET_SHOWS_LIMIT_MAX = 20;

    private static function widgetShowsKey($direction, $what)
    {
        return 'widget_shows_' . ($direction === 'latest' ? 'latest' : 'next') . '_' . $what;
    }
    public static function DefaultWidgetShowsLimit($direction)
    {
        return $direction === 'latest' ? 3 : 4;
    }
    /** 1..20; anything else (blank, 0, text) = the default of the widget */
    public static function ClampWidgetShowsLimit($v, $direction)
    {
        $v = is_scalar($v) ? (int) $v : 0;
        if ($v <= 0) {
            return self::DefaultWidgetShowsLimit($direction);
        }

        return min(self::WIDGET_SHOWS_LIMIT_MAX, $v);
    }
    public static function GetWidgetShowsLimit($direction)
    {
        return self::ClampWidgetShowsLimit(self::getValue(self::widgetShowsKey($direction, 'limit')), $direction);
    }
    public static function SetWidgetShowsLimit($direction, $v)
    {
        self::setValue(self::widgetShowsKey($direction, 'limit'), (string) self::ClampWidgetShowsLimit($v, $direction));
    }
    public static function GetWidgetShowsHeading($direction)
    {
        return self::NormalizeWidgetShowsLabel(self::getValue(self::widgetShowsKey($direction, 'heading')), self::WIDGET_SHOWS_HEADING_MAX);
    }
    public static function SetWidgetShowsHeading($direction, $v)
    {
        self::setValue(self::widgetShowsKey($direction, 'heading'), self::NormalizeWidgetShowsLabel($v, self::WIDGET_SHOWS_HEADING_MAX));
    }

    // RASTATIME 2026-05-22 — On-Air-Today widget empty-state label.
    // Shown when neither a currently-airing show nor any upcoming
    // shows fall within the station day's remaining window.
    public static function GetWidgetNoOnAirToday()
    {
        $v = self::getValue('widget_no_on_air_today');
        return $v === '' ? 'No shows on air today' : $v;
    }
    public static function SetWidgetNoOnAirToday($v)      { self::setValue('widget_no_on_air_today', (string) $v); }

    // RASTATIME 2026-10-25 (operator) - On-Air-Today widget title.  Empty
    // = the translated default "On Air Today" (chosen by the widget, so it
    // follows the station language).
    public static function GetWidgetOnAirTodayTitle()
    {
        return (string) self::getValue('widget_on_air_today_title');
    }
    public static function SetWidgetOnAirTodayTitle($v)   { self::setValue('widget_on_air_today_title', trim((string) $v)); }

    // RASTATIME 2026-05-22 — Weekly-Schedule widget empty-state
    // label.  Shown per-day-tab when the displayed week has no
    // shows scheduled for that particular day.
    public static function GetWidgetNoWeeklyShows()
    {
        $v = self::getValue('widget_no_weekly_shows');
        return $v === '' ? 'No shows scheduled on this day' : $v;
    }
    public static function SetWidgetNoWeeklyShows($v)     { self::setValue('widget_no_weekly_shows', (string) $v); }

    // RASTATIME 2026-05-22 — Multi-View Schedule widget empty-
    // state label.  Shown when the requested date range has no
    // scheduled shows.  Standalone label so the operator can
    // tune the wording independently of the simpler Weekly-
    // Schedule widget.
    public static function GetWidgetNoMultiViewSchedule()
    {
        $v = self::getValue('widget_no_multi_view_schedule');
        return $v === '' ? 'No shows scheduled' : $v;
    }
    public static function SetWidgetNoMultiViewSchedule($v) { self::setValue('widget_no_multi_view_schedule', (string) $v); }

    // RASTATIME 2026-05-22 — Track History widget empty-state
    // label.  Shown when the picked day has no track history
    // entries (e.g. the playout engine wasn't running that day,
    // or the operator picked a future date which got clamped
    // to today but today's playout hasn't started yet).
    public static function GetWidgetNoTrackHistory()
    {
        $v = self::getValue('widget_no_track_history');
        return $v === '' ? 'No tracks played on this day' : $v;
    }
    public static function SetWidgetNoTrackHistory($v)    { self::setValue('widget_no_track_history', (string) $v); }

    // RASTATIME 2026-11-10 - text of the Track History widget's "Load more"
    // button; empty = the translated default (station language).
    public static function GetWidgetTrackHistoryLoadMore()
    {
        return trim((string) self::getValue('widget_track_history_load_more'));
    }
    public static function SetWidgetTrackHistoryLoadMore($v) { self::setValue('widget_track_history_load_more', trim((string) $v)); }

    // RASTATIME 2026-11-14 - own listener texts of the song request widget
    // (key => text, JSON in one row); keys and defaults live in
    // Application_Service_SongRequestTexts, a missing key = standard text.
    public static function GetWidgetSongRequestTexts(): array
    {
        $raw = (string) self::getValue('widget_song_request_texts');
        $texts = $raw === '' ? [] : json_decode($raw, true);

        return is_array($texts) ? $texts : [];
    }

    public static function SetWidgetSongRequestTexts(array $texts): void
    {
        self::setValue('widget_song_request_texts', json_encode($texts, JSON_UNESCAPED_UNICODE));
    }

    // RASTATIME 2026-05-22 v14 — exclude tracks shorter than N
    // seconds from the Track History widget (operator-typical:
    // short fillers / jingles / silence-tail entries clutter
    // the public log).  Two prefs: the toggle, and the
    // threshold seconds.  Defaults are "exclude shorter than
    // 60 seconds" which catches most filler material without
    // hiding legitimate short tracks like news jingles or
    // station IDs that an operator might actually want listed.
    // RASTATIME 2026-09-18 — Stream Player widget: show cover artwork.
    public static function GetWidgetPlayerShowArt()
    {
        $v = self::getValue('widget_player_show_art');
        if ($v === '' || $v === null) { return true; }   // default on
        return ($v === '1' || $v === 1 || $v === true || $v === 'true');
    }
    public static function SetWidgetPlayerShowArt($v)
    {
        self::setValue('widget_player_show_art', $v ? '1' : '0');
    }

    /**
     * RASTATIME 2026-10-01 - the player's default cover (Settings ->
     * Widgets -> Player): the last link of the cover chain (track
     * artwork, show image, default cover).  Stored like the favicon as
     * base64 in cc_pref, but scaled to at most 256 px and re-encoded as
     * PNG on upload (GD), so the blob stays small whatever the operator
     * uploads.
     *
     * @param string $imagePath the uploaded file
     *
     * @return bool false when the file is not an image GD can read
     */
    public static function SetWidgetDefaultCover($imagePath)
    {
        $bytes = @file_get_contents($imagePath);
        if ($bytes === false || $bytes === '') {
            Logging::warn('SetWidgetDefaultCover: could not read ' . $imagePath);

            return false;
        }
        $im = @imagecreatefromstring($bytes);
        if (!$im) {
            Logging::warn('SetWidgetDefaultCover: not an image GD can read');

            return false;
        }
        $w = imagesx($im);
        $h = imagesy($im);
        if (max($w, $h) > 256) {
            $scaled = imagescale($im, $w >= $h ? 256 : -1, $w >= $h ? -1 : 256);
            if ($scaled) {
                imagedestroy($im);
                $im = $scaled;
            }
        }
        imagesavealpha($im, true);
        ob_start();
        imagepng($im, null, 8);
        $png = ob_get_clean();
        imagedestroy($im);
        self::setValue('widget_default_cover', base64_encode($png));

        return true;
    }

    public static function RemoveWidgetDefaultCover()
    {
        self::setValue('widget_default_cover', '');
    }

    /** @return null|string the PNG, base64-encoded; null when none is set */
    public static function GetWidgetDefaultCover()
    {
        $b64 = self::getValue('widget_default_cover');

        return ($b64 === '' || $b64 === null) ? null : $b64;
    }

    public static function GetWidgetTrackHistoryExcludeShort()
    {
        $v = self::getValue('widget_track_history_exclude_short');
        if ($v === '' || $v === null) { return true; }   // default true
        return ($v === '1' || $v === 1 || $v === true || $v === 'true');
    }
    public static function SetWidgetTrackHistoryExcludeShort($v)
    {
        self::setValue('widget_track_history_exclude_short', $v ? '1' : '0');
    }

    public static function GetWidgetTrackHistoryMinSeconds()
    {
        $v = self::getValue('widget_track_history_min_seconds');
        if ($v === '' || $v === null) { return 60; }     // default 60 s
        $i = (int) $v;
        return max(1, min(3600, $i ?: 60));
    }
    public static function SetWidgetTrackHistoryMinSeconds($v)
    {
        $i = max(1, min(3600, (int) $v));
        self::setValue('widget_track_history_min_seconds', (string) $i);
    }

    // RASTATIME 2026-05-22 v17 — display label for Line-In
    // sessions written into cc_playout_history when a
    // master_dj / live_dj source switches ON.  Operator
    // request: surface line-input sessions in the public
    // Track History widget + the internal Playout History
    // dashboard with a recognisable name (since Liquidsoap
    // doesn't send real metadata for raw-audio sources).
    // The label is shared between master_dj and live_dj
    // switches — differentiation between the two would be
    // a follow-up if needed.
    public static function GetWidgetLineInputLabel()
    {
        $v = self::getValue('widget_line_input_label');
        return $v === '' ? 'Line Input' : $v;
    }
    public static function SetWidgetLineInputLabel($v)    { self::setValue('widget_line_input_label', (string) $v); }

    public static function SetPhone($phone)
    {
        self::setValue('phone', $phone);
    }

    public static function GetPhone()
    {
        return self::getValue('phone');
    }

    public static function SetEmail($email)
    {
        self::setValue('email', $email);
    }

    public static function GetEmail()
    {
        return self::getValue('email');
    }

    public static function SetStationWebSite($site)
    {
        self::setValue('station_website', $site);
    }

    public static function GetStationWebSite()
    {
        return self::getValue('station_website');
    }

    public static function SetSupportFeedback($feedback)
    {
        self::setValue('support_feedback', $feedback);
    }

    public static function GetSupportFeedback()
    {
        return self::getValue('support_feedback');
    }

    public static function SetPublicise($publicise)
    {
        self::setValue('publicise', $publicise);
    }

    public static function GetPublicise()
    {
        return self::getValue('publicise');
    }

    public static function SetRegistered($registered)
    {
        self::setValue('registered', $registered);
    }

    public static function GetRegistered()
    {
        return self::getValue('registered');
    }

    public static function SetStationCountry($country)
    {
        self::setValue('country', $country);
    }

    public static function GetStationCountry()
    {
        return self::getValue('country');
    }

    public static function SetStationCity($city)
    {
        self::setValue('city', $city);
    }

    public static function GetStationCity()
    {
        return self::getValue('city');
    }

    public static function SetStationDescription($description)
    {
        self::setValue('description', $description);
    }

    public static function GetStationDescription()
    {
        $description = self::getValue('description');
        if (!empty($description)) {
            return $description;
        }

        return sprintf(_('Powered by %s'), SAAS_PRODUCT_BRANDING_NAME);
    }

    // Returns station default timezone (from preferences)
    public static function GetDefaultTimezone()
    {
        return Config::get('general.timezone');
    }

    public static function SetUserTimezone($timezone = null)
    {
        self::setValue('user_timezone', $timezone, true);
    }

    public static function GetUserTimezone()
    {
        $timezone = self::getValue('user_timezone', true);
        if (!$timezone) {
            return self::GetDefaultTimezone();
        }

        return $timezone;
    }

    // Always attempts to returns the current user's personal timezone setting
    public static function GetTimezone()
    {
        $userId = self::getUserId();

        if (!is_null($userId)) {
            return self::GetUserTimezone();
        }

        return self::GetDefaultTimezone();
    }

    // This is the language setting on preferences page
    public static function SetDefaultLocale($locale)
    {
        self::setValue('locale', $locale);
    }

    public static function GetDefaultLocale()
    {
        // T20.1 — fall back to 'en_US' when cc_pref has no locale row yet
        // (e.g. fresh install without data.sql, or row deleted by mistake).
        $locale = self::getValue('locale');
        return empty($locale) ? 'en_US' : $locale;
    }

    public static function GetUserLocale()
    {
        $locale = self::getValue('user_locale', true);
        // empty() checks for null and empty strings - more robust than !val
        if (empty($locale)) {
            return self::GetDefaultLocale();
        }

        return $locale;
    }

    public static function SetUserLocale($locale = null)
    {
        // When a new user is created they will get the default locale
        // setting which the admin sets on preferences page
        if (is_null($locale)) {
            $locale = self::GetDefaultLocale();
        }
        self::setValue('user_locale', $locale, true);
    }

    public static function GetLocale()
    {
        $userId = self::getUserId();

        if (!is_null($userId)) {
            return self::GetUserLocale();
        }

        return self::GetDefaultLocale();
    }

    public static function SetStationLogo($imagePath)
    {
        if (empty($imagePath)) {
            Logging::info('Removed station logo');
        }
        $image = @file_get_contents($imagePath);
        $image = base64_encode($image);
        self::setValue('logoImage', $image);
    }

    public static function GetStationLogo()
    {
        $logoImage = self::getValue('logoImage');
        if (!empty($logoImage)) {
            return $logoImage;
        }
        // We return the Airtime logo if no logo is set in the database.
        // airtime_logo.png is stored under the public directory
        $image = @file_get_contents(ROOT_PATH . '/public/' . DEFAULT_LOGO_FILE);

        return base64_encode($image);
    }

    /** RASTATIME 2026-10-08 - failed podcast downloads (JSON by episode guid), see Application_Model_PodcastDownloadFailures */
    public static function GetPodcastDownloadFailures()
    {
        return self::getValue('podcast_download_failures');
    }

    public static function SetPodcastDownloadFailures($json)
    {
        self::setValue('podcast_download_failures', (string) $json);
    }

    /**
     * RASTATIME 2026-10-08 - addresses the brute-force brakes leave alone
     * (System Status -> Allowed addresses); JSON list of strings, see
     * Application_Model_AllowedAddresses.
     *
     * @return string[]
     */
    public static function GetAllowedAddresses()
    {
        $raw = (string) self::getValue('allowed_addresses');
        $list = $raw === '' ? [] : json_decode($raw, true);
        if (!is_array($list)) {
            return [];
        }

        return array_values(array_filter(array_map('strval', $list), 'strlen'));
    }

    public static function SetAllowedAddresses(array $list)
    {
        self::setValue('allowed_addresses', json_encode(array_values($list)));
    }

    /**
     * RASTATIME 2026-11-23 - comment and date per allowed address, kept
     * apart from the list itself so the mirror file and its readers stay
     * untouched; JSON object entry -> {comment, added}.
     *
     * @return array<string, array{comment: string, added: string}>
     */
    public static function GetAllowedAddressNotes()
    {
        $raw = (string) self::getValue('allowed_address_notes');
        $map = $raw === '' ? [] : json_decode($raw, true);
        if (!is_array($map)) {
            return [];
        }
        $out = [];
        foreach ($map as $entry => $note) {
            if (!is_string($entry) || $entry === '' || !is_array($note)) {
                continue;
            }
            $out[$entry] = [
                'comment' => isset($note['comment']) ? (string) $note['comment'] : '',
                'added' => isset($note['added']) ? (string) $note['added'] : '',
            ];
        }

        return $out;
    }

    public static function SetAllowedAddressNotes(array $map)
    {
        self::setValue('allowed_address_notes', json_encode((object) $map, JSON_UNESCAPED_UNICODE));
    }

    /**
     * RASTATIME 2026-10-07 - background image of the public landing page
     * (Settings -> General).  Unlike the logo it is a FILE: it lives in the
     * storage root under landing/ (so the nightly media mirror backs it up),
     * cc_pref keeps only its name, IndexController::backgroundAction streams
     * it with cache headers and the page cache-busts with the file's mtime.
     * '' = the built-in image of radio-page.css.
     */
    const LANDING_BACKGROUND_DIR = 'landing';

    public static function landingBackgroundPath($name)
    {
        return Application_Common_Storage::root() . self::LANDING_BACKGROUND_DIR . '/' . $name;
    }

    /** @return string the file name ('background.jpg' / '.png' / '.webp') or '' */
    public static function GetLandingBackground()
    {
        $name = (string) self::getValue('landing_background');
        if (!preg_match('/^background\.(jpg|png|webp)$/', $name)) {
            return '';
        }

        return is_file(self::landingBackgroundPath($name)) ? $name : '';
    }

    /** @return string the URL the page uses (cache-busted), '' when built-in */
    public static function GetLandingBackgroundUrl()
    {
        $name = self::GetLandingBackground();
        if ($name === '') {
            return '';
        }

        return Config::getBasePath() . 'index/background?v=' . (int) @filemtime(self::landingBackgroundPath($name));
    }

    /**
     * @param string $uploadedPath the received upload (moved into landing/)
     *
     * @throws Exception when the file is not a JPEG, PNG or WebP image
     */
    public static function SetLandingBackground($uploadedPath)
    {
        $info = @getimagesize($uploadedPath);
        $byMime = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];
        if ($info === false || !isset($byMime[$info['mime']])) {
            @unlink($uploadedPath);

            throw new Exception('The landing page background must be a JPEG, PNG or WebP image.');
        }
        self::RemoveLandingBackground();
        $name = 'background.' . $byMime[$info['mime']];
        $target = self::landingBackgroundPath($name);
        $dir = dirname($target);
        if (!is_dir($dir) && !@mkdir($dir, 0775, true)) {
            throw new Exception('Cannot create ' . $dir);
        }
        if (!@copy($uploadedPath, $target)) {
            throw new Exception('Cannot write ' . $target);
        }
        @unlink($uploadedPath);
        self::setValue('landing_background', $name);
        Logging::info('Landing page background set: ' . $target . ' (' . $info[0] . 'x' . $info[1] . ')');
    }

    public static function RemoveLandingBackground()
    {
        foreach (['jpg', 'png', 'webp'] as $ext) {
            $path = self::landingBackgroundPath('background.' . $ext);
            if (is_file($path)) {
                @unlink($path);
            }
        }
        self::setValue('landing_background', '');
    }

    /**
     * RASTATIME 2026-05-15 - Favicon stored as a base64-encoded blob plus its
     * MIME type, both in cc_pref.  Render path emits a data: URI link.  Empty
     * value falls back to the static public/favicon.ico (legacy behaviour).
     *
     * @param string $imagePath path to the uploaded file (empty string clears the favicon)
     */
    public static function SetStationFavicon($imagePath)
    {
        if (empty($imagePath)) {
            Logging::info('Removed station favicon');
            self::setValue('station_favicon', '');
            self::setValue('station_favicon_mime', '');
            return;
        }
        $bytes = @file_get_contents($imagePath);
        if ($bytes === false || $bytes === '') {
            Logging::warn('SetStationFavicon: could not read ' . $imagePath);
            return;
        }
        // Detect MIME type.  getimagesize() recognises PNG/JPEG/GIF/etc.
        // For .ico we fall back to a static MIME since getimagesize does not
        // identify it reliably on every PHP build.
        $mime = '';
        $info = @getimagesize($imagePath);
        if ($info !== false && !empty($info['mime'])) {
            $mime = $info['mime'];
        } else {
            $ext = strtolower(pathinfo($imagePath, PATHINFO_EXTENSION));
            if ($ext === 'ico') {
                $mime = 'image/x-icon';
            } else {
                $mime = 'image/png';  // safe default
            }
        }
        self::setValue('station_favicon', base64_encode($bytes));
        self::setValue('station_favicon_mime', $mime);
    }

    /**
     * @return string|null base64-encoded favicon data, or null if not set
     */
    public static function GetStationFavicon()
    {
        $favicon = self::getValue('station_favicon');
        return empty($favicon) ? null : $favicon;
    }

    /**
     * @return string MIME type for the stored favicon (defaults to image/png
     *                when nothing is recorded, so legacy data uploaded before
     *                the MIME column was introduced still renders).
     */
    public static function GetStationFaviconMime()
    {
        $mime = self::getValue('station_favicon_mime');
        return empty($mime) ? 'image/png' : $mime;
    }

    /**
     * Build the value to drop into the href attribute of the favicon
     * <link>.  Returns a data: URI when the operator has uploaded a custom
     * favicon, or null when nothing custom is set (caller falls back to the
     * static public/favicon.ico).
     */
    public static function GetStationFaviconHref()
    {
        $b64 = self::GetStationFavicon();
        if ($b64 === null) {
            return null;
        }
        return 'data:' . self::GetStationFaviconMime() . ';base64,' . $b64;
    }

    public static function SetUniqueId($id)
    {
        self::setValue('uniqueId', $id);
    }

    public static function GetUniqueId()
    {
        return self::getValue('uniqueId');
    }

    public static function GetCountryList()
    {
        $sql = 'SELECT * FROM cc_country';

        $res = Application_Common_Database::prepareAndExecute($sql, []);

        $out = [];
        $out[''] = _('Select Country');
        foreach ($res as $r) {
            $out[$r['isocode']] = $r['name'];
        }

        return $out;
    }

    public static function GetSystemInfo($returnArray = false, $p_testing = false)
    {
        exec('/usr/bin/airtime-check-system --no-color', $output);
        $output = preg_replace('/\s+/', ' ', $output);

        $systemInfoArray = [];
        foreach ($output as $key => &$out) {
            $info = explode('=', $out);
            if (isset($info[1])) {
                $key = str_replace(' ', '_', trim($info[0]));
                $key = strtoupper($key);
                if (
                    $key == 'WEB_SERVER' || $key == 'CPU' || $key == 'OS' || $key == 'TOTAL_RAM'
                    || $key == 'FREE_RAM' || $key == 'AIRTIME_VERSION' || $key == 'KERNAL_VERSION'
                    || $key == 'MACHINE_ARCHITECTURE' || $key == 'TOTAL_MEMORY_MBYTES' || $key == 'TOTAL_SWAP_MBYTES'
                    || $key == 'PLAYOUT_ENGINE_CPU_PERC'
                ) {
                    if ($key == 'AIRTIME_VERSION') {
                        // remove hash tag on the version string
                        $version = explode('+', $info[1]);
                        $systemInfoArray[$key] = $version[0];
                    } else {
                        $systemInfoArray[$key] = $info[1];
                    }
                }
            }
        }

        $outputArray = [];

        $outputArray['LIVE_DURATION'] = Application_Model_LiveLog::GetLiveShowDuration($p_testing);
        $outputArray['SCHEDULED_DURATION'] = Application_Model_LiveLog::GetScheduledDuration($p_testing);

        $outputArray['STATION_NAME'] = self::GetStationName();
        $outputArray['PHONE'] = self::GetPhone();
        $outputArray['EMAIL'] = self::GetEmail();
        $outputArray['STATION_WEB_SITE'] = self::GetStationWebSite();
        $outputArray['STATION_COUNTRY'] = self::GetStationCountry();
        $outputArray['STATION_CITY'] = self::GetStationCity();
        $outputArray['STATION_DESCRIPTION'] = self::GetStationDescription();

        // get web server info
        if (isset($systemInfoArray['AIRTIME_VERSION_URL'])) {
            $url = $systemInfoArray['AIRTIME_VERSION_URL'];
            $index = strpos($url, '/api/');
            $url = substr($url, 0, $index);

            $headerInfo = get_headers(trim($url), 1);
            $outputArray['WEB_SERVER'] = $headerInfo['Server'][0];
        }

        $outputArray['NUM_OF_USERS'] = Application_Model_User::getUserCount();
        $outputArray['NUM_OF_SONGS'] = Application_Model_StoredFile::getFileCount();
        $outputArray['NUM_OF_PLAYLISTS'] = Application_Model_Playlist::getPlaylistCount();
        $outputArray['NUM_OF_SCHEDULED_PLAYLISTS'] = Application_Model_Schedule::getSchduledPlaylistCount();
        $outputArray['NUM_OF_PAST_SHOWS'] = Application_Model_ShowInstance::GetShowInstanceCount(gmdate(DEFAULT_TIMESTAMP_FORMAT));
        $outputArray['UNIQUE_ID'] = self::GetUniqueId();
        $outputArray['INSTALL_METHOD'] = self::GetInstallMethod();
        $outputArray['NUM_OF_STREAMS'] = self::GetNumOfStreams();
        $outputArray['STREAM_INFO'] = Application_Model_StreamSetting::getStreamInfoForDataCollection();

        $outputArray = array_merge($systemInfoArray, $outputArray);

        $outputString = "\n";
        foreach ($outputArray as $key => $out) {
            if ($key == 'STREAM_INFO') {
                $outputString .= $key . " :\n";
                foreach ($out as $s_info) {
                    foreach ($s_info as $k => $v) {
                        $outputString .= "\t" . strtoupper($k) . ' : ' . $v . "\n";
                    }
                }
            } else {
                $outputString .= $key . ' : ' . $out . "\n";
            }
        }
        if ($returnArray) {
            $outputArray['PROMOTE'] = self::GetPublicise();
            $outputArray['LOGOIMG'] = self::GetStationLogo();

            return $outputArray;
        }

        return $outputString;
    }

    public static function SetRemindMeDate($p_never = false)
    {
        if ($p_never) {
            self::setValue('remindme', -1);
        } else {
            $weekAfter = mktime(0, 0, 0, gmdate('m'), gmdate('d') + 7, gmdate('Y'));
            self::setValue('remindme', $weekAfter);
        }
    }

    public static function GetRemindMeDate()
    {
        return self::getValue('remindme');
    }

    public static function SetImportTimestamp()
    {
        $now = time();
        if (self::GetImportTimestamp() + 5 < $now) {
            self::setValue('import_timestamp', $now);
        }
    }

    public static function GetImportTimestamp()
    {
        return (int) self::getValue('import_timestamp');
    }

    public static function SetPrivacyPolicyCheck($flag)
    {
        self::setValue('privacy_policy', $flag);
    }

    public static function GetPrivacyPolicyCheck()
    {
        return self::getValue('privacy_policy');
    }

    public static function GetNumOfStreams()
    {
        return count(Config::get('stream.outputs.merged'));
    }

    public static function SetEnableStreamConf($bool)
    {
        self::setValue('enable_stream_conf', $bool);
    }

    public static function GetEnableStreamConf()
    {
        if (self::getValue('enable_stream_conf') == null) {
            return 'true';
        }

        return self::getValue('enable_stream_conf');
    }

    public static function GetSchemaVersion()
    {
        CcPrefPeer::clearInstancePool(); // Ensure we don't get a cached Propel object (cached DB results)
        // because we're updating this version number within this HTTP request as well.

        // New versions use schema_version
        $pref = CcPrefQuery::create()
            ->filterByKeystr('schema_version')
            ->findOne();

        if (empty($pref)) {
            // Pre-2.5.2 releases all used this ambiguous "system_version" key to represent both the code and schema versions...
            $pref = CcPrefQuery::create()
                ->filterByKeystr('system_version')
                ->findOne();
        }

        return $pref->getValStr();
    }

    public static function SetSchemaVersion($version)
    {
        self::setValue('schema_version', $version);
    }

    public static function GetLatestVersion()
    {
        $config = Config::getConfig();

        $latest = json_decode(self::getValue('latest_version'));
        $nextCheck = self::getValue('latest_version_nextcheck');
        if ($latest && $nextCheck > time()) {
            return $latest;
        }

        $rss = new SimplePie();
        $rss->set_feed_url([LIBRETIME_UPDATE_FEED]);
        $rss->enable_cache(false);
        $rss->init();
        $rss->handle_content_type();
        // get all available versions ut to default github api limit
        $versions = [];
        foreach ($rss->get_items() as $item) {
            $versions[] = $item->get_title();
        }
        $latest = $versions;
        self::setValue('latest_version_nextcheck', strtotime('+1 week'));
        if (empty($latest)) {
            return [$config['airtime_version']];
        }

        self::setValue('latest_version', json_encode($latest));

        return $latest;
    }

    public static function SetLatestVersion($version)
    {
        $pattern = '/^[0-9]+\.[0-9]+\.[0-9]+/';
        if (preg_match($pattern, $version)) {
            self::setValue('latest_version', $version);
        }
    }

    public static function GetLatestLink()
    {
        $link = self::getValue('latest_link');
        if ($link == null || strlen($link) == 0) {
            return LIBRETIME_WHATS_NEW_URL;
        }

        return $link;
    }

    public static function SetLatestLink($link)
    {
        $pattern = '#^(http|https|ftp)://' .
            '([a-zA-Z0-9]+\.)*[a-zA-Z0-9]+' .
            '(/[a-zA-Z0-9\-\.\_\~\:\?\#\[\]\@\!\$\&\'\(\)\*\+\,\;\=]+)*/?$#';
        if (preg_match($pattern, $link)) {
            self::setValue('latest_link', $link);
        }
    }

    public static function SetWeekStartDay($day)
    {
        self::setValue('week_start_day', $day);
    }

    public static function GetWeekStartDay()
    {
        $val = self::getValue('week_start_day');

        return (strlen($val) == 0) ? '0' : $val;
    }

    /**
     * Stores the last timestamp of user updating stream setting.
     */
    public static function SetStreamUpdateTimestamp()
    {
        $now = time();
        self::setValue('stream_update_timestamp', $now);
    }

    /**
     * Gets the last timestamp of user updating stream setting.
     */
    public static function GetStreamUpdateTimestemp()
    {
        $update_time = self::getValue('stream_update_timestamp');

        return ($update_time == null) ? 0 : $update_time;
    }

    public static function GetClientId()
    {
        return self::getValue('client_id');
    }

    public static function SetClientId($id)
    {
        if (is_numeric($id)) {
            self::setValue('client_id', $id);
        } else {
            Logging::warn("Attempting to set client_id to invalid value: {$id}");
        }
    }

    // User specific preferences start

    /**
     * Sets the time scale preference (agendaDay/agendaWeek/month) in Calendar.
     *
     * @param $timeScale new time scale
     */
    public static function SetCalendarTimeScale($timeScale)
    {
        self::setValue('calendar_time_scale', $timeScale, true /* user specific */);
    }

    /**
     * Retrieves the time scale preference for the current user.
     * Defaults to month if no entry exists.
     */
    public static function GetCalendarTimeScale()
    {
        $val = self::getValue('calendar_time_scale', true /* user specific */);
        if (strlen($val) == 0) {
            $val = 'month';
        }

        return $val;
    }

    /**
     * Sets the number of entries to show preference in library under Playlist Builder.
     *
     * @param $numEntries new number of entries to show
     */
    public static function SetLibraryNumEntries($numEntries)
    {
        self::setValue('library_num_entries', $numEntries, true /* user specific */);
    }

    /**
     * Retrieves the number of entries to show preference in library under Playlist Builder.
     * Defaults to 10 if no entry exists.
     */
    public static function GetLibraryNumEntries()
    {
        $val = self::getValue('library_num_entries', true /* user specific */);
        if (strlen($val) == 0) {
            $val = '10';
        }

        return $val;
    }

    /**
     * Sets the time interval preference in Calendar.
     *
     * @param $timeInterval new time interval
     */
    public static function SetCalendarTimeInterval($timeInterval)
    {
        self::setValue('calendar_time_interval', $timeInterval, true /* user specific */);
    }

    /**
     * Retrieves the time interval preference for the current user.
     * Defaults to 10 min if no entry exists (RASTATIME 2026-10-27,
     * operator; was 30).
     */
    public static function GetCalendarTimeInterval()
    {
        $val = self::getValue('calendar_time_interval', true /* user specific */);

        return (strlen($val) == 0) ? '10' : $val;
    }

    public static function SetDiskQuota($value)
    {
        self::setValue('disk_quota', $value, false);
    }

    public static function GetDiskQuota()
    {
        $val = self::getValue('disk_quota');

        return empty($val) ? 2147483648 : $val;  // If there is no value for disk quota, return 2GB
    }

    public static function SetLiveStreamMasterUsername($value)
    {
        self::setValue('live_stream_master_username', $value, false);
    }

    public static function GetLiveStreamMasterUsername()
    {
        return self::getValue('live_stream_master_username');
    }

    public static function SetLiveStreamMasterPassword($value)
    {
        self::setValue('live_stream_master_password', $value, false);
    }

    public static function GetLiveStreamMasterPassword()
    {
        return self::getValue('live_stream_master_password');
    }

    public static function SetSourceStatus($sourcename, $status)
    {
        self::setValue($sourcename, $status, false);
    }

    /**
     * RASTATIME 2026-05-14 — fetch live source-connection state from the
     * playout's :8770/source-state JSON endpoint, with a per-request
     * static cache so multiple calls within one dashboard poll don't
     * trigger N HTTP calls.
     *
     * Returns an associative array:
     *   [ 'master_connected' => bool, 'show_connected' => bool ]
     *
     * On any failure (playout not running, timeout, parse error) falls
     * back to ``false``/``false`` so the dashboard's On-Air light just
     * goes dark — a safe, visible failure mode.  We deliberately do
     * NOT fall back to cc_pref: those columns are no longer written by
     * any path after the direct-to-:8770 mount_add/remove refactor, so
     * reading them would yield stale data that's worse than "off".
     */
    /**
     * RASTATIME 2026-11-17 - per-request cache of GetPlayoutSourceState();
     * setPlayoutSourceState() fills it for CLI probes (no playout needed).
     */
    private static $playoutSourceState = null;

    /**
     * RASTATIME 2026-11-17 - for CLI probes and tests: use this source state
     * instead of asking the playout (null = ask again on the next call).
     */
    public static function setPlayoutSourceState(?array $state)
    {
        self::$playoutSourceState = $state === null ? null : $state + [
            'master_connected' => false,
            'show_connected' => false,
            'show_hold_until' => null,
        ];
    }

    public static function GetPlayoutSourceState()
    {
        if (self::$playoutSourceState !== null) {
            return self::$playoutSourceState;
        }
        $cache = &self::$playoutSourceState;

        $default = ['master_connected' => false, 'show_connected' => false, 'show_hold_until' => null];

        $ctx = stream_context_create([
            'http' => [
                'method'        => 'GET',
                'timeout'       => 0.5,    // 500 ms — dashboard polls every 5 s
                'ignore_errors' => true,
            ],
        ]);
        $resp = @file_get_contents(
            'http://127.0.0.1:8770/source-state',
            false,
            $ctx
        );
        if ($resp === false) {
            $cache = $default;

            return $cache;
        }
        $data = json_decode($resp, true);
        if (!is_array($data)) {
            $cache = $default;

            return $cache;
        }
        // RASTATIME 2026-11-16 - show_hold_until: a show DJ who connected
        // early (up to 5 min before the show) and waits off air until then
        // (Unix time, null = not waiting).
        $hold = $data['show_hold_until'] ?? null;
        $cache = [
            'master_connected' => (bool) ($data['master_connected'] ?? false),
            'show_connected'   => (bool) ($data['show_connected'] ?? false),
            'show_hold_until'  => is_numeric($hold) ? (int) $hold : null,
        ];

        return $cache;
    }

    /**
     * RASTATIME 2026-11-16 - Unix time until which the connected show DJ
     * waits off air (early login before the show), or null.
     */
    public static function GetShowSourceWaitingUntil()
    {
        $state = self::GetPlayoutSourceState();
        $hold = $state['show_hold_until'] ?? null;

        return ($state['show_connected'] && $hold !== null && $hold > time()) ? $hold : null;
    }

    /**
     * RASTATIME 2026-11-16 - the status line under "Show Source" while an
     * early show DJ waits: "waiting until 10:07" in the user's time zone,
     * '' otherwise.
     */
    public static function GetShowSourceWaitingLabel()
    {
        $hold = self::GetShowSourceWaitingUntil();
        if ($hold === null) {
            return '';
        }
        $at = new DateTime('@' . $hold);
        $at->setTimezone(new DateTimeZone(self::GetTimezone()));

        return sprintf(_('waiting until %s'), $at->format('H:i'));
    }

    public static function GetSourceStatus($sourcename)
    {
        // RASTATIME 2026-05-14 — master_dj / live_dj source-connection
        // state now comes from the playout's SourceSwitcher live state,
        // not from cc_pref (which is no longer written by anyone since
        // the direct-to-:8770 mount_add/remove refactor — see
        // backend/playout/rastatime_playout/source_switcher.py and the
        // icecast.xml comment block above the <authentication> elements
        // for the full rationale).
        if ($sourcename == 'master_dj') {
            $state = self::GetPlayoutSourceState();

            return $state['master_connected'];
        }
        if ($sourcename == 'live_dj') {
            $state = self::GetPlayoutSourceState();

            return $state['show_connected'];
        }

        // Fallback for unknown source names: legacy cc_pref read.
        $value = self::getValue($sourcename);

        return !($value == null || $value == 'false');
    }

    public static function SetSourceSwitchStatus($sourcename, $status)
    {
        self::setValue($sourcename . '_switch', $status, false);
    }

    public static function GetSourceSwitchStatus($sourcename)
    {
        // Scheduled play switch should always be "on".
        // Even though we've hidden this element in the dashboard we should
        // always make sure it's on or else a station's stream could go offline.
        if ($sourcename == 'scheduled_play') {
            return 'on';
        }

        // RASTATIME 2026-05-14 — same redirect as GetSourceStatus.
        // Classic LibreTime had a separate admin-toggle here so an
        // operator could pre-emptively kick a DJ off-air via the
        // dashboard switch.  RASTATIME doesn't (yet) expose that
        // toggle in the UI, so 'on' simply mirrors "is the DJ
        // currently connected?" — when nothing is connected the
        // switch reads 'off', when a DJ is on it reads 'on'.  The
        // separate operator-kick flow is covered by the
        // /disconnect-source endpoint (Cancel Show button).
        if ($sourcename == 'master_dj') {
            $state = self::GetPlayoutSourceState();

            return $state['master_connected'] ? 'on' : 'off';
        }
        if ($sourcename == 'live_dj') {
            $state = self::GetPlayoutSourceState();

            // RASTATIME 2026-11-16 - an early show DJ is connected but not on
            // air yet: the switch stays off until the show starts
            return ($state['show_connected'] && self::GetShowSourceWaitingUntil() === null) ? 'on' : 'off';
        }

        $value = self::getValue($sourcename . '_switch');

        return ($value == null || $value == 'off') ? 'off' : 'on';
    }

    public static function GetMasterDJSourceConnectionURL()
    {
        if (Config::has('stream.inputs.main.public_url') && Config::get('stream.inputs.main.public_url')) {
            return Config::get('stream.inputs.main.public_url');
        }

        $host = Config::get('general.public_url_raw')->getHost();
        $port = Application_Model_StreamSetting::getMasterLiveStreamPort();
        $mount = Application_Model_StreamSetting::getMasterLiveStreamMountPoint();
        $secure = Application_Model_StreamSetting::getMasterLiveStreamSecure();

        $scheme = $secure ? 'https' : 'http';

        return "{$scheme}://{$host}:{$port}/{$mount}";
    }

    public static function GetLiveDJSourceConnectionURL()
    {
        if (Config::has('stream.inputs.show.public_url') && Config::get('stream.inputs.show.public_url')) {
            return Config::get('stream.inputs.show.public_url');
        }

        $host = Config::get('general.public_url_raw')->getHost();
        $port = Application_Model_StreamSetting::getDjLiveStreamPort();
        $mount = Application_Model_StreamSetting::getDjLiveStreamMountPoint();
        $secure = Application_Model_StreamSetting::getDjLiveStreamSecure();

        $scheme = $secure ? 'https' : 'http';

        return "{$scheme}://{$host}:{$port}/{$mount}";
    }

    /*
     * RASTATIME 2026-05-14 — SetAutoTransition / GetAutoTransition /
     * SetAutoSwitch / GetAutoSwitch removed.  These wrapped cc_pref
     * rows that were only consumed by ApiController::updateSourceStatusAction
     * which sent RabbitMQ messages to the Liquidsoap-based Pypo playout
     * — both removed in ADR-002.  The replacement SourceSwitcher in
     * backend/playout/rastatime_playout/source_switcher.py performs the
     * Master > Show > Scheduled priority transitions unconditionally.
     * The cc_pref rows themselves (keystr = 'auto_transition' /
     * 'auto_switch') are left in place for legacy data preservation;
     * they are no longer read by any code path.
     */
    // User specific preferences end

    public static function ShouldShowPopUp()
    {
        $today = mktime(0, 0, 0, gmdate('m'), gmdate('d'), gmdate('Y'));
        $remindDate = Application_Model_Preference::GetRemindMeDate();
        $retVal = false;

        if (is_null($remindDate) || ($remindDate != -1 && $today >= $remindDate)) {
            $retVal = true;
        }

        return $retVal;
    }

    /*
     * RASTATIME 2026-09-29 - per-user DataTables layouts (column order and
     * visibility, rows per page, sort) as the DataTables 1.13 state JSON,
     * one user value per table.  The library table of the Schedule Tracks
     * dialog has no Actions column, so it keeps a layout of its own next to
     * the dashboard's; the timeline is the same table in both places.
     * Values written by the DataTables 1.9 stack (PHP-serialized) do not
     * decode and read as "no layout".
     */
    private const DATATABLE_SETTING_KEYS = [
        'library' => 'library_datatable',
        'library_builder' => 'library_builder_datatable',
        'timeline' => 'timeline_datatable',
        // RASTATIME 2026-10-24 - visible columns per media type (library.js)
        'library_columns' => 'library_columns_by_type',
        'library_builder_columns' => 'library_builder_columns_by_type',
    ];

    /**
     * @param string $table key of DATATABLE_SETTING_KEYS
     * @param string $json  the DataTables state object as JSON
     *
     * @return bool false when the table or the state is not accepted
     */
    public static function setDatatableSetting($table, $json)
    {
        if (!isset(self::DATATABLE_SETTING_KEYS[$table])
            || !is_string($json) || strlen($json) > 65536) {
            return false;
        }
        $state = json_decode($json);
        if (!is_object($state)) {
            return false;
        }
        self::setValue(self::DATATABLE_SETTING_KEYS[$table], json_encode($state), true);

        return true;
    }

    /**
     * @param string $table key of DATATABLE_SETTING_KEYS
     *
     * @return null|object the saved DataTables state
     */
    public static function getDatatableSetting($table)
    {
        if (!isset(self::DATATABLE_SETTING_KEYS[$table])) {
            return null;
        }
        $state = json_decode(self::getValue(self::DATATABLE_SETTING_KEYS[$table], true));

        return is_object($state) ? $state : null;
    }

    public static function setNowPlayingScreenSettings($settings)
    {
        $data = serialize($settings);
        self::setValue('nowplaying_screen', $data, true);
    }

    public static function getNowPlayingScreenSettings()
    {
        $data = self::getValue('nowplaying_screen', true);

        return ($data != '') ? unserialize($data) : null;
    }

    public static function setLibraryScreenSettings($settings)
    {
        $data = serialize($settings);
        self::setValue('library_screen', $data, true);
    }

    public static function getLibraryScreenSettings()
    {
        $data = self::getValue('library_screen', true);

        return ($data != '') ? unserialize($data) : null;
    }

    public static function SetEnableReplayGain($value)
    {
        self::setValue('enable_replay_gain', $value, false);
    }

    public static function GetEnableReplayGain()
    {
        return self::getValue('enable_replay_gain', false);
    }

    public static function getReplayGainModifier()
    {
        $rg_modifier = self::getValue('replay_gain_modifier');

        if ($rg_modifier === '') {
            return '0';
        }

        return $rg_modifier;
    }

    public static function setReplayGainModifier($rg_modifier)
    {
        self::setValue('replay_gain_modifier', $rg_modifier, false);
    }

    // RASTATIME 2026-09-28 - Loudness Normalization (EBU R128, stage 1).
    // loudness_mode: off | replaygain | r128.  A database from before the
    // setting derives the mode from the ReplayGain switch; setting the
    // mode keeps enable_replay_gain in step for the legacy readers.
    public static function getLoudnessMode()
    {
        $mode = self::getValue('loudness_mode');
        if (in_array($mode, ['off', 'replaygain', 'r128'], true)) {
            return $mode;
        }

        return self::GetEnableReplayGain() ? 'replaygain' : 'off';
    }

    public static function setLoudnessMode($mode)
    {
        if (!in_array($mode, ['off', 'replaygain', 'r128'], true)) {
            $mode = 'off';
        }
        self::setValue('loudness_mode', $mode, false);
        self::SetEnableReplayGain($mode === 'replaygain' ? 1 : 0);
    }

    public static function getLoudnessTargetLufs()
    {
        $v = self::getValue('loudness_target_lufs');

        return ($v === '' || $v === null) ? '-23' : $v;
    }

    public static function setLoudnessTargetLufs($value)
    {
        $v = (float) str_replace(',', '.', (string) $value);
        $v = max(-40.0, min(-5.0, $v));
        self::setValue('loudness_target_lufs', (string) $v, false);
    }

    public static function getLoudnessTruePeakDbtp()
    {
        $v = self::getValue('loudness_true_peak_dbtp');

        return ($v === '' || $v === null) ? '-1' : $v;
    }

    public static function setLoudnessTruePeakDbtp($value)
    {
        $v = (float) str_replace(',', '.', (string) $value);
        $v = max(-12.0, min(0.0, $v));
        self::setValue('loudness_true_peak_dbtp', (string) $v, false);
    }

    // RASTATIME 2026-10-02 - Output Processing (Stereo Tool), optional and
    // off by default.  The playout reads these keys through the ORM and
    // renders the stereotool() operator onto the bus; the licence key is
    // never sent back to the browser (see the form: blank keeps it).
    public static function getStereoToolEnabled()
    {
        return self::getValue('stereotool_enabled') === '1';
    }

    public static function setStereoToolEnabled($enabled)
    {
        self::setValue('stereotool_enabled', $enabled ? '1' : '0', false);
    }

    public static function getStereoToolLibrary()
    {
        return trim((string) self::getValue('stereotool_library'));
    }

    public static function setStereoToolLibrary($path)
    {
        self::setValue('stereotool_library', trim((string) $path), false);
    }

    public static function getStereoToolPreset()
    {
        return trim((string) self::getValue('stereotool_preset'));
    }

    public static function setStereoToolPreset($path)
    {
        self::setValue('stereotool_preset', trim((string) $path), false);
    }

    public static function hasStereoToolLicenseKey()
    {
        return trim((string) self::getValue('stereotool_license_key')) !== '';
    }

    public static function setStereoToolLicenseKey($key)
    {
        self::setValue('stereotool_license_key', trim((string) $key), false);
    }

    public static function SetHistoryItemTemplate($value)
    {
        self::setValue('history_item_template', $value);
    }

    public static function GetHistoryItemTemplate()
    {
        return self::getValue('history_item_template');
    }

    public static function SetHistoryFileTemplate($value)
    {
        self::setValue('history_file_template', $value);
    }

    public static function GetHistoryFileTemplate()
    {
        return self::getValue('history_file_template');
    }

    public static function getDiskUsage()
    {
        $val = self::getValue('disk_usage');

        return (strlen($val) == 0) ? 0 : $val;
    }

    public static function setDiskUsage($value)
    {
        self::setValue('disk_usage', $value);
    }

    public static function updateDiskUsage($filesize)
    {
        $currentDiskUsage = self::getDiskUsage();
        if (empty($currentDiskUsage)) {
            $currentDiskUsage = 0;
        }

        self::setDiskUsage($currentDiskUsage + $filesize);
    }

    // RASTATIME 2026-09-28 - Live Text Info (Settings -> General): the "now
    // playing" line as a text file, written by the playout.
    // RASTATIME 2026-11-10 - Radioplayer "now playing" feed for ORF Sound
    // (/embed/radioplayer-events, Settings -> General).  Independent of Live
    // Text Info and of the public API switch.
    public static function getRadioplayerEnabled()
    {
        return self::getValue('radioplayer_enabled') === '1';
    }

    public static function setRadioplayerEnabled($value)
    {
        self::setValue('radioplayer_enabled', $value ? '1' : '0');
    }

    public static function getRadioplayerKey()
    {
        $v = trim((string) self::getValue('radioplayer_key'));

        return preg_match('/^[A-Za-z0-9_-]{1,64}$/', $v) ? $v : '';
    }

    public static function setRadioplayerKey($value)
    {
        $v = trim((string) $value);
        self::setValue('radioplayer_key', preg_match('/^[A-Za-z0-9_-]{1,64}$/', $v) ? $v : '');
    }

    public static function getRadioplayerRpId()
    {
        $v = trim((string) self::getValue('radioplayer_rp_id'));

        return preg_match('/^[A-Za-z0-9_.-]{1,32}$/', $v) ? $v : '';
    }

    public static function setRadioplayerRpId($value)
    {
        $v = trim((string) $value);
        self::setValue('radioplayer_rp_id', preg_match('/^[A-Za-z0-9_.-]{1,32}$/', $v) ? $v : '');
    }

    public static function getRadioplayerServiceDescription()
    {
        return trim((string) self::getValue('radioplayer_service_description'));
    }

    public static function setRadioplayerServiceDescription($value)
    {
        self::setValue('radioplayer_service_description', mb_substr(trim((string) $value), 0, 1000));
    }

    private static function radioplayerInt($key, $default, $min, $max)
    {
        $raw = trim((string) self::getValue($key));
        if ($raw === '' || !ctype_digit($raw)) {
            return $default;
        }

        return max($min, min($max, (int) $raw));
    }

    public static function getRadioplayerPrevious()
    {
        return self::radioplayerInt('radioplayer_previous', 7, 0, 20);
    }

    public static function setRadioplayerPrevious($value)
    {
        $v = trim((string) $value);
        self::setValue('radioplayer_previous', ctype_digit($v) ? (string) max(0, min(20, (int) $v)) : '');
    }

    public static function getRadioplayerMinSeconds()
    {
        return self::radioplayerInt('radioplayer_min_seconds', 60, 0, 600);
    }

    public static function setRadioplayerMinSeconds($value)
    {
        $v = trim((string) $value);
        self::setValue('radioplayer_min_seconds', ctype_digit($v) ? (string) max(0, min(600, (int) $v)) : '');
    }

    public static function getRadioplayerPollSeconds()
    {
        return self::radioplayerInt('radioplayer_poll_seconds', 6, 5, 120);
    }

    // RASTATIME 2026-11-10 - Radioplayer delay (s, 0..60): the feed answers
    // as of "now minus delay", so now / next / previous change later.
    public static function getRadioplayerDelay()
    {
        return self::radioplayerInt('radioplayer_delay', 0, 0, 60);
    }

    public static function setRadioplayerDelay($value)
    {
        $v = trim((string) $value);
        self::setValue('radioplayer_delay', ctype_digit($v) ? (string) max(0, min(60, (int) $v)) : '');
    }

    public static function setRadioplayerPollSeconds($value)
    {
        $v = trim((string) $value);
        self::setValue('radioplayer_poll_seconds', ctype_digit($v) ? (string) max(5, min(120, (int) $v)) : '');
    }

    public static function getLiveTextEnabled()
    {
        return self::getValue('live_text_enabled') === '1';
    }

    public static function setLiveTextEnabled($value)
    {
        self::setValue('live_text_enabled', $value ? '1' : '0');
    }

    public static function getLiveTextFormat()
    {
        $v = (int) self::getValue('live_text_format');

        return in_array($v, [0, 1, 2], true) ? $v : 0;
    }

    public static function setLiveTextFormat($value)
    {
        self::setValue('live_text_format', (string) (in_array((int) $value, [0, 1, 2], true) ? (int) $value : 0));
    }

    public static function getLiveTextWebEnabled()
    {
        $v = self::getValue('live_text_web_enabled');

        return $v === '' ? true : $v === '1';
    }

    public static function setLiveTextWebEnabled($value)
    {
        self::setValue('live_text_web_enabled', $value ? '1' : '0');
    }

    public static function getLiveTextFilePath()
    {
        return self::getValue('live_text_file_path');
    }

    public static function setLiveTextFilePath($value)
    {
        self::setValue('live_text_file_path', trim((string) $value));
    }

    // RASTATIME 2026-11-10 - Live Text delay (s, 0..60): the playout holds
    // every line back so the text changes when the listener hears it.
    public static function getLiveTextDelay()
    {
        $v = trim((string) self::getValue('live_text_delay'));

        return ctype_digit($v) ? max(0, min(60, (int) $v)) : 0;
    }

    public static function setLiveTextDelay($value)
    {
        $v = trim((string) $value);
        self::setValue('live_text_delay', ctype_digit($v) ? (string) max(0, min(60, (int) $v)) : '0');
    }

    // FTP push settings as one JSON row (like the FTP import); the password
    // stays here and is never sent back to the browser.
    public static function getLiveTextFtpConfig()
    {
        $defaults = [
            'enabled' => false, 'protocol' => 'ftp', 'host' => '',
            'port' => '', 'username' => '', 'password' => '', 'path' => '/',
        ];
        $raw = self::getValue('live_text_ftp_config');
        $data = $raw ? json_decode($raw, true) : null;

        return is_array($data) ? array_merge($defaults, $data) : $defaults;
    }

    public static function setLiveTextFtpConfig(array $config)
    {
        self::setValue('live_text_ftp_config', json_encode($config));
    }

    public static function setTuneinEnabled($value)
    {
        self::setValue('tunein_enabled', $value);
    }

    public static function getTuneinEnabled()
    {
        return self::getValue('tunein_enabled');
    }

    public static function setTuneinPartnerKey($value)
    {
        self::setValue('tunein_partner_key', $value);
    }

    public static function getTuneinPartnerKey()
    {
        return self::getValue('tunein_partner_key');
    }

    public static function setTuneinPartnerId($value)
    {
        self::setValue('tunein_partner_id', $value);
    }

    public static function getTuneinPartnerId()
    {
        return self::getValue('tunein_partner_id');
    }

    public static function setTuneinStationId($value)
    {
        self::setValue('tunein_station_id', $value);
    }

    public static function getTuneinStationId()
    {
        return self::getValue('tunein_station_id');
    }

    public static function geLastTuneinMetadataUpdate()
    {
        return self::getValue('last_tunein_metadata_update');
    }

    public static function setLastTuneinMetadataUpdate($value)
    {
        self::setValue('last_tunein_metadata_update', $value);
    }

    // TaskManager Lock Timestamp

    public static function getTaskManagerLock()
    {
        return self::getValue('task_manager_lock');
    }

    public static function setTaskManagerLock($value)
    {
        self::setValue('task_manager_lock', $value);
    }

    // SAAS-876 - Toggle indicating whether user is using custom stream settings

    public static function getUsingCustomStreamSettings()
    {
        $val = self::getValue('using_custom_stream_settings');

        return empty($val) ? false : $val;
    }

    public static function setUsingCustomStreamSettings($value)
    {
        self::setValue('using_custom_stream_settings', $value);
    }

    // SAAS-876 - Store the default Icecast password to restore when switching
    //            back to Airtime Pro streaming settings

    public static function getRadioPageDisplayLoginButton()
    {
        return self::getValue('radio_page_display_login_button');
    }

    public static function setRadioPageDisplayLoginButton($value)
    {
        self::setValue('radio_page_display_login_button', $value);
    }

    public static function getScheduleTrimOverbooked()
    {
        return boolval(self::getValue('schedule_trim_overbooked', false));
    }

    public static function setScheduleTrimOverbooked($value)
    {
        self::setValue('schedule_trim_overbooked', $value);
    }

    public static function getRadioPageDisabled()
    {
        return boolval(self::getValue('radio_page_disabled', false));
    }

    public static function setRadioPageDisabled($value)
    {
        self::setValue('radio_page_disabled', $value);
    }

    // RASTATIME 2026-09-29 - the UI's primary colour, '#rrggbb' or '' for
    // the default (see Application_Model_AccentColor).
    public static function GetUiAccentColor()
    {
        return self::getValue('ui_accent_color');
    }

    public static function SetUiAccentColor($hex)
    {
        self::setValue('ui_accent_color', Application_Model_AccentColor::normalize($hex) ?? '');
    }

    // RASTATIME 2026-10-26 - the UI's secondary colour, '#rrggbb' or '' for
    // the default (see Application_Model_AccentColor::secondaryPalette).
    public static function GetUiSecondaryColor()
    {
        return self::getValue('ui_secondary_color');
    }

    public static function SetUiSecondaryColor($hex)
    {
        self::setValue('ui_secondary_color', Application_Model_AccentColor::normalize($hex) ?? '');
    }

    // RASTATIME 2026-12-17 (§23.172) - font size of the show slots in the
    // calendar (time and name), percent of the calendar text, for the whole
    // station.  85 = FullCalendar's own size (--fc-small-font-size .85em).
    public const CALENDAR_SLOT_FONT_SIZES = [85, 100, 115, 130];

    public const CALENDAR_SLOT_FONT_SIZE_DEFAULT = 85;

    public static function getCalendarSlotFontSize()
    {
        $value = (int) self::getValue('calendar_slot_font_size');

        return in_array($value, self::CALENDAR_SLOT_FONT_SIZES, true)
            ? $value
            : self::CALENDAR_SLOT_FONT_SIZE_DEFAULT;
    }

    /** Unknown sizes are refused (InvalidArgumentException), nothing stored. */
    public static function setCalendarSlotFontSize($percent)
    {
        $value = (int) $percent;
        if (!in_array($value, self::CALENDAR_SLOT_FONT_SIZES, true)) {
            throw new InvalidArgumentException('unknown calendar slot font size: ' . $percent);
        }
        self::setValue('calendar_slot_font_size', (string) $value);
    }

    public static function getLangTimezoneSetupComplete()
    {
        return self::getValue('lang_tz_setup_complete');
    }

    public static function setLangTimezoneSetupComplete($value)
    {
        self::setValue('lang_tz_setup_complete', $value);
    }

    public static function getWhatsNewDialogViewed()
    {
        $val = self::getValue('whats_new_dialog_viewed', true);
        if (empty($val)) {
            // Check the default (no user ID) value if the user value is empty
            // This is so that new stations won't see the popup
            $val = self::getValue('whats_new_dialog_viewed', false, true);
        }

        return empty($val) ? false : $val;
    }

    public static function setWhatsNewDialogViewed($value)
    {
        self::setValue('whats_new_dialog_viewed', $value, true);
    }

    public static function getAutoPlaylistPollLock()
    {
        return self::getValue('autoplaylist_poll_lock');
    }

    public static function setAutoPlaylistPollLock($value)
    {
        self::setValue('autoplaylist_poll_lock', $value);
    }

    // RASTATIME 2026-11-03 - Settings -> Alerts (keys alerts_*, read by the
    // playout and the API service; secrets stay in the database only)
    public static function getAlertSetting($key)
    {
        if (strpos((string) $key, 'alerts_') !== 0) {
            return null;
        }

        return self::getValue($key);
    }

    public static function setAlertSetting($key, $value)
    {
        if (strpos((string) $key, 'alerts_') !== 0) {
            return;
        }
        self::setValue($key, (string) $value);
    }

    // RASTATIME 2026-10-18 - RepeatFillTask poll lock ("Repeat of show")
    public static function getRepeatFillPollLock()
    {
        return self::getValue('repeat_fill_poll_lock');
    }

    public static function setRepeatFillPollLock($value)
    {
        self::setValue('repeat_fill_poll_lock', $value);
    }

    public static function getPodcastPollLock()
    {
        return self::getValue('podcast_poll_lock');
    }

    public static function setPodcastPollLock($value)
    {
        self::setValue('podcast_poll_lock', $value);
    }

    public static function getStationPodcastId()
    {
        // Create the Station podcast if it doesn't exist.
        $stationPodcastId = self::getValue('station_podcast_id');
        if (empty($stationPodcastId)) {
            $stationPodcastId = Application_Service_PodcastService::createStationPodcast();
        }

        return $stationPodcastId;
    }

    public static function setStationPodcastId($value)
    {
        self::setValue('station_podcast_id', $value);
    }

    // SAAS-1081 - Implement a universal download key for downloading episodes from the station podcast
    //             Store and increment the download counter, resetting every month

    public static function getStationPodcastDownloadKey()
    {
        return self::getValue('station_podcast_download_key');
    }

    public static function setStationPodcastDownloadKey($value = null)
    {
        $value = empty($value) ? (new Application_Model_Auth())->generateRandomString() : $value;
        self::setValue('station_podcast_download_key', $value);
    }

    public static function getStationPodcastDownloadResetTimer()
    {
        return self::getValue('station_podcast_download_reset_timer');
    }

    public static function setStationPodcastDownloadResetTimer($value)
    {
        self::setValue('station_podcast_download_reset_timer', $value);
    }

    public static function getStationPodcastDownloadCounter()
    {
        return self::getValue('station_podcast_download_counter');
    }

    public static function resetStationPodcastDownloadCounter()
    {
        self::setValue('station_podcast_download_counter', 0);
    }

    public static function incrementStationPodcastDownloadCounter()
    {
        $c = self::getStationPodcastDownloadCounter();
        self::setValue('station_podcast_download_counter', empty($c) ? 1 : ++$c);
    }

    // For fail cases, we may need to decrement the download counter
    public static function decrementStationPodcastDownloadCounter()
    {
        $c = self::getStationPodcastDownloadCounter();
        self::setValue('station_podcast_download_counter', empty($c) ? 0 : --$c);
    }

    /**
     * @return int either 0 (public) or 1 (private)
     */
    public static function getStationPodcastPrivacy()
    {
        return self::getValue('station_podcast_privacy');
    }

    public static function setStationPodcastPrivacy($value)
    {
        self::setValue('station_podcast_privacy', $value);
    }

    // RASTATIME 2026-05-16 - Track Expiry / Podcast Auto-Expiry pruner
    // last-run timestamp.  Used by TrackExpiryTask to throttle the
    // hourly run interval (TRACK_EXPIRY_INTERVAL_SECONDS = 3600).
    public static function getTrackExpiryLastRun()
    {
        return self::getValue('track_expiry_last_run');
    }

    public static function setTrackExpiryLastRun($value)
    {
        self::setValue('track_expiry_last_run', $value);
    }

    // RASTATIME 2026-11-14 - StationPodcastExpiryTask ("published until")
    public static function getStationPodcastExpiryLastRun()
    {
        return self::getValue('station_podcast_expiry_last_run');
    }

    public static function setStationPodcastExpiryLastRun($value)
    {
        self::setValue('station_podcast_expiry_last_run', $value);
    }

    // RASTATIME 2026-05-16 - Local Import Folder.  Operator-configured
    // absolute path on the RASTATIME host (Settings -> Local Machine).
    // A LocalImportScanTask (TaskManager, 5-min interval) walks the
    // folder and moves every audio file into the standard import pipeline
    // (organize -> analyzer -> cc_files) per design decision A modified
    // 2026-05-16 ("drop-folder semantics, single folder").  Since
    // 2026-10-14 a file whose hand-over fails is moved to <folder>/_failed/
    // instead of being deleted.
    public static function getLocalImportFolder()
    {
        return self::getValue('local_import_folder');
    }

    public static function setLocalImportFolder($value)
    {
        self::setValue('local_import_folder', trim((string) $value));
    }

    // RASTATIME 2026-09-16 - Media Library Location (Settings -> Local
    // Machine).  Empty = storage.path from rastatime.conf.  The move job
    // state is JSON written by the API (rastatime_api.storage.move).
    public static function getLocalStorageFolder()
    {
        return self::getValue('local_storage_folder');
    }

    public static function setLocalStorageFolder($value)
    {
        self::setValue('local_storage_folder', trim((string) $value));
    }

    public static function getLocalStorageMoveState()
    {
        return self::getValue('local_storage_move');
    }

    public static function getLocalImportLastRun()
    {
        return self::getValue('local_import_last_run');
    }

    public static function setLocalImportLastRun($value)
    {
        self::setValue('local_import_last_run', $value);
    }

    public static function getLocalImportLastStatus()
    {
        return self::getValue('local_import_last_status');
    }

    public static function setLocalImportLastStatus($value)
    {
        self::setValue('local_import_last_status', $value);
    }

    // RASTATIME 2026-09-17 - Import from FTP Server (Settings -> Local
    // Machine).  One JSON config in cc_pref: enabled, protocol
    // (ftp|ftps|sftp), host, port, username, password, path.  The
    // password lives here like the other service passwords and is never
    // sent back to the browser (the save action keeps it when the field
    // comes back empty).
    public static function getFtpImportConfig()
    {
        $defaults = [
            'enabled' => false, 'protocol' => 'ftp', 'host' => '',
            'port' => '', 'username' => '', 'password' => '', 'path' => '/',
        ];
        $raw = self::getValue('local_ftp_import_config');
        $data = $raw ? json_decode($raw, true) : null;
        return is_array($data) ? array_merge($defaults, $data) : $defaults;
    }

    public static function setFtpImportConfig(array $config)
    {
        self::setValue('local_ftp_import_config', json_encode($config));
    }

    public static function getFtpImportLastRun()
    {
        return self::getValue('local_ftp_import_last_run');
    }

    public static function setFtpImportLastRun($value)
    {
        self::setValue('local_ftp_import_last_run', $value);
    }

    public static function getFtpImportLastStatus()
    {
        return self::getValue('local_ftp_import_last_status');
    }

    public static function setFtpImportLastStatus($value)
    {
        self::setValue('local_ftp_import_last_status', $value);
    }

    /** Remote quiet rule: {name: {size, seen_at}} between fetch cycles. */
    public static function getFtpImportPending()
    {
        $raw = self::getValue('local_ftp_import_pending');
        $data = $raw ? json_decode($raw, true) : null;
        return is_array($data) ? $data : [];
    }

    public static function setFtpImportPending(array $pending)
    {
        self::setValue('local_ftp_import_pending', json_encode($pending));
    }

    // RASTATIME 2026-10-14 - Settings -> Local Machine -> Import Format:
    // convert lossless audio (WAV, FLAC, ALAC, ...) to MP3 320 kbps on
    // import (upload, import folder, FTP, bulk import).  Default ON while
    // the key is absent (operator decision 2026-10-14).  Stored as
    // 'true' / 'false'; RabbitMq::SendMessageToAnalyzer hands it to the
    // analyzer as options.convert_lossless with every import message.
    public static function getConvertLosslessToMp3()
    {
        $v = strtolower(trim((string) self::getValue('convert_lossless_to_mp3')));
        if ($v === '') {
            return true;   // default on
        }

        return in_array($v, ['true', '1', 'on', 'yes'], true);
    }

    public static function setConvertLosslessToMp3($value)
    {
        // (string) true === '1', (string) false === ''
        $on = in_array(strtolower(trim((string) $value)), ['true', '1', 'on', 'yes'], true);
        self::setValue('convert_lossless_to_mp3', $on ? 'true' : 'false');
    }

    // RASTATIME 2026-10-16 - bulk import: import a file although its md5
    // (or source_md5) is already in the library (same audio, different
    // tags).  Default OFF while the key is absent.  Read by the API
    // management command bulk_import when --allow-duplicates is not given
    // (Settings -> Local Machine -> Import Folder).
    public static function getBulkImportAllowDuplicates()
    {
        $v = strtolower(trim((string) self::getValue('bulk_import_allow_duplicates')));

        return in_array($v, ['true', '1', 'on', 'yes'], true);
    }

    public static function setBulkImportAllowDuplicates($value)
    {
        $on = in_array(strtolower(trim((string) $value)), ['true', '1', 'on', 'yes'], true);
        self::setValue('bulk_import_allow_duplicates', $on ? 'true' : 'false');
    }

    // RASTATIME 2026-05-17 - Local Recording Folder (Section 23.13).
    // Operator-configured absolute path on the RASTATIME host (Settings ->
    // Local Machine).  The playout PlayoutScheduler reads this via the
    // GET /api/v2/preferences/local-recording-folder endpoint when a
    // SHOW_RECORD_START event fires, then writes
    //   <folder>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM-SS> - <show-name>.mp3
    // by tapping the first Icecast output mountpoint with `-c copy`.
    public static function getLocalRecordingFolder()
    {
        return self::getValue('local_recording_folder');
    }

    public static function setLocalRecordingFolder($value)
    {
        self::setValue('local_recording_folder', trim((string) $value));
    }

    // RASTATIME 2026-10-18 - show recording encoder (format + bitrate),
    // read by the playout render (fingerprint -> planned restart).  MP3
    // 320 kbps unless the operator chose otherwise.
    public static function getLocalRecordingFormat()
    {
        $fmt = strtolower(trim((string) self::getValue('local_recording_format')));

        return in_array($fmt, ['mp3', 'aac', 'ogg', 'opus'], true) ? $fmt : 'mp3';
    }

    public static function setLocalRecordingFormat($value)
    {
        self::setValue('local_recording_format', strtolower(trim((string) $value)));
    }

    public static function getLocalRecordingBitrate()
    {
        $b = (int) self::getValue('local_recording_bitrate');

        return $b > 0 ? $b : 320;
    }

    public static function setLocalRecordingBitrate($value)
    {
        self::setValue('local_recording_bitrate', (string) (int) $value);
    }

    // RASTATIME 2026-11-14 - "Copy finished recordings to": a second
    // folder (usually on a network drive) where the show makers pick up
    // their recordings.  manage.py recording_copy (Windows task
    // RASTATIME-RecordingCopy, every two minutes, under a user account that
    // may write there) copies each recording finished after ..._since once
    // and reports into ..._state (JSON); empty folder = off.
    //
    // 2026-12-06 (§23.150): the same for the 24/7 recording (prefix
    // local_247_recording_copy, "Copy finished hours to"), and for both
    // "Delete the original after the copy" (..._delete_original, off by
    // default): the task deletes a recording only after its copy was read
    // back and compared by checksum (see recording_copy.py).
    public const RECORDING_COPY_SHOW = 'local_recording_copy';
    public const RECORDING_COPY_247 = 'local_247_recording_copy';

    public static function getLocalRecordingCopyFolder()
    {
        return self::getRecordingCopyFolder(self::RECORDING_COPY_SHOW);
    }

    public static function setLocalRecordingCopyFolder($value)
    {
        self::setRecordingCopyFolder(self::RECORDING_COPY_SHOW, $value);
    }

    public static function localRecordingCopyFolderError($value)
    {
        return self::recordingCopyFolderError($value, self::getLocalRecordingFolder());
    }

    public static function getLocalRecordingCopyStatus()
    {
        return self::getRecordingCopyStatus(self::RECORDING_COPY_SHOW);
    }

    public static function getLocalRecordingCopyDeleteOriginal()
    {
        return self::getRecordingCopyDeleteOriginal(self::RECORDING_COPY_SHOW);
    }

    public static function setLocalRecordingCopyDeleteOriginal($value)
    {
        self::setValue(self::RECORDING_COPY_SHOW . '_delete_original', $value ? 'true' : 'false');
    }

    public static function getLocal247RecordingCopyFolder()
    {
        return self::getRecordingCopyFolder(self::RECORDING_COPY_247);
    }

    public static function setLocal247RecordingCopyFolder($value)
    {
        self::setRecordingCopyFolder(self::RECORDING_COPY_247, $value);
    }

    public static function local247RecordingCopyFolderError($value)
    {
        return self::recordingCopyFolderError($value, (string) self::getLocal247RecordingFolder());
    }

    public static function getLocal247RecordingCopyStatus()
    {
        return self::getRecordingCopyStatus(self::RECORDING_COPY_247);
    }

    public static function getLocal247RecordingCopyDeleteOriginal()
    {
        return self::getRecordingCopyDeleteOriginal(self::RECORDING_COPY_247);
    }

    public static function setLocal247RecordingCopyDeleteOriginal($value)
    {
        self::setValue(self::RECORDING_COPY_247 . '_delete_original', $value ? 'true' : 'false');
    }

    private static function getRecordingCopyFolder($prefix)
    {
        return trim((string) self::getValue($prefix . '_folder'));
    }

    private static function getRecordingCopyDeleteOriginal($prefix)
    {
        $v = strtolower(trim((string) self::getValue($prefix . '_delete_original')));

        return in_array($v, ['true', '1', 'on', 'yes'], true);
    }

    /**
     * Stores the folder; a changed folder restarts the "only recordings
     * finished from now on" mark and clears the status of the old target.
     *
     * @param string $prefix one of the RECORDING_COPY_* constants
     * @param mixed  $value
     */
    private static function setRecordingCopyFolder($prefix, $value)
    {
        $current = self::getRecordingCopyFolder($prefix);
        $folder = rtrim(trim((string) $value), "\\/");
        if (preg_match('/^[A-Za-z]:$/', $folder)) {
            $folder .= '\\';
        }
        if (strcasecmp($folder, rtrim($current, "\\/")) !== 0
            && strcasecmp($folder, $current) !== 0) {
            self::setValue($prefix . '_since', $folder === '' ? '' : gmdate('Y-m-d\TH:i:s\Z'));
            self::setValue($prefix . '_state', '');
        }
        self::setValue($prefix . '_folder', $folder);
    }

    /**
     * Why $value is no usable target folder, or null when it is fine
     * ('' = off).  The web server runs as SYSTEM and cannot look into a
     * network share, so a network path is only checked for its form; a
     * drive-letter path must exist here - a mapped drive does not, and the
     * copy task would not see it either.
     *
     * @param mixed  $value
     * @param string $recordingFolder the folder the recordings are written to
     *
     * @return null|string
     */
    public static function recordingCopyFolderError($value, $recordingFolder)
    {
        $folder = trim((string) $value);
        if ($folder === '') {
            return null;
        }
        // plain string tests: \\server\share[\...] or X:\...
        $norm = str_replace('/', '\\', $folder);
        $parts = array_values(array_filter(explode('\\', $norm), 'strlen'));
        $isUnc = strncmp($norm, '\\\\', 2) === 0 && count($parts) >= 2;
        $isDrive = !$isUnc && strlen($norm) >= 3 && ctype_alpha($norm[0]) && $norm[1] === ':' && $norm[2] === '\\';
        if (!$isUnc && !$isDrive) {
            return _('Enter the folder as a network path (\\\\server\\share\\folder) or as a path on a local drive.');
        }
        if ($isDrive && !is_dir($folder)) {
            return _('Folder not found. A mapped network drive (a letter like S:) is not visible to the copy task - enter the network path (\\\\server\\share\\folder) instead.');
        }
        $source = rtrim(str_replace('/', '\\', (string) $recordingFolder), '\\');
        $target = rtrim(str_replace('/', '\\', $folder), '\\');
        if ($source !== '' && (strcasecmp($target, $source) === 0 || stripos($target . '\\', $source . '\\') === 0)) {
            return _('The folder must not be the recording folder itself or lie inside it.');
        }

        return null;
    }

    /**
     * The copy task's last report for the status line.
     *
     * @param string $prefix one of the RECORDING_COPY_* constants
     *
     * @return array{enabled: bool, since: string, last_run: ?string, ok: ?bool, message: string,
     *               last_file: ?string, last_copied_at: ?string, pending: int, copied_total: int,
     *               delete_original: bool, deleted_total: int, last_deleted: ?string, waiting: int}
     */
    private static function getRecordingCopyStatus($prefix)
    {
        $state = json_decode((string) self::getValue($prefix . '_state'), true);
        $state = is_array($state) ? $state : [];

        return [
            'enabled' => self::getRecordingCopyFolder($prefix) !== '',
            'since' => (string) self::getValue($prefix . '_since'),
            'last_run' => isset($state['last_run']) ? (string) $state['last_run'] : null,
            'ok' => array_key_exists('ok', $state) && $state['ok'] !== null ? (bool) $state['ok'] : null,
            'message' => isset($state['message']) ? (string) $state['message'] : '',
            'last_file' => isset($state['last_file']) ? (string) $state['last_file'] : null,
            'last_copied_at' => isset($state['last_copied_at']) ? (string) $state['last_copied_at'] : null,
            'pending' => (int) ($state['pending'] ?? 0),
            'copied_total' => (int) ($state['copied_total'] ?? 0),
            'delete_original' => self::getRecordingCopyDeleteOriginal($prefix),
            'deleted_total' => (int) ($state['deleted_total'] ?? 0),
            'last_deleted' => isset($state['last_deleted']) ? (string) $state['last_deleted'] : null,
            'waiting' => (int) ($state['waiting'] ?? 0),
        ];
    }

    // RASTATIME 2026-12-06 - catch-up export of the 24/7 recording to
    // RASTAREWIND by SFTP (23.151, docs/integration/RASTAREWIND_EXPORT.md).
    // RASTATIME-WORKER (rastatime_worker/rewind_export.py) reads the
    // cc_pref rewind_export_* keys every minute and writes its report to
    // rewind_export_state; the key pair is Application_Model_RewindExport.
    public const REWIND_EXPORT = 'rewind_export';
    public const REWIND_WINDOW_DEFAULT = 7;
    public const REWIND_WINDOW_MAX = 60;
    public const REWIND_UPCOMING_MAX = 60;
    public const REWIND_KBIT_MAX = 1000000;

    /**
     * The two picture switches (2026-12-10, contract revision d, 23.159):
     * show_images = pictures of shows and the station logo, track_covers =
     * the covers of played library files.  Both off until the station sets
     * them.  2026-12-10 (23.160): stats = fetch the listening figures of
     * RASTAREWIND with the export (Analytics -> Listen Again).  2026-12-22
     * (contract revision h, 23.181): upcoming_days = "Days ahead", the
     * planned episodes in the data extract, 0 = off.
     *
     * @return array{enabled: bool, host: string, port: int, user: string, inbox: string,
     *               host_key: string, window_days: int, kbit: int, show_images: bool,
     *               track_covers: bool, stats: bool, upcoming_days: int}
     */
    public static function getRewindExportSettings()
    {
        $p = self::REWIND_EXPORT . '_';
        $port = (int) self::getValue($p . 'port');
        $window = trim((string) self::getValue($p . 'window_days'));
        $on = function ($key) use ($p) {
            return in_array(strtolower(trim((string) self::getValue($p . $key))), ['true', '1', 'on', 'yes'], true);
        };

        return [
            'enabled' => $on('enabled'),
            'host' => trim((string) self::getValue($p . 'host')),
            'port' => $port >= 1 && $port <= 65535 ? $port : 22,
            'user' => trim((string) self::getValue($p . 'user')),
            'inbox' => trim((string) self::getValue($p . 'inbox')),
            'host_key' => trim((string) self::getValue($p . 'host_key')),
            'window_days' => $window === '' ? self::REWIND_WINDOW_DEFAULT
                : max(1, min(self::REWIND_WINDOW_MAX, (int) $window)),
            'kbit' => max(0, min(self::REWIND_KBIT_MAX, (int) self::getValue($p . 'kbit'))),
            'show_images' => $on('show_images'),
            'track_covers' => $on('track_covers'),
            'stats' => $on('stats'),
            'upcoming_days' => max(0, min(self::REWIND_UPCOMING_MAX, (int) self::getValue($p . 'upcoming_days'))),
        ];
    }

    /** RASTATIME 2026-12-10 - the switch "Fetch the listening figures" (menu entry Listen Again). */
    public static function getRewindStatsEnabled(): bool
    {
        return in_array(strtolower(trim((string) self::getValue(self::REWIND_EXPORT . '_stats'))), ['true', '1', 'on', 'yes'], true);
    }

    /** RASTATIME 2026-12-10 - the worker's report of the last fetch of the figures (cc_pref rewind_stats_state). */
    public static function getRewindStatsState(): array
    {
        $state = json_decode((string) self::getValue('rewind_stats_state'), true);

        return is_array($state) ? $state : [];
    }

    /** @param array $values the keys of getRewindExportSettings(), already validated */
    public static function setRewindExportSettings(array $values)
    {
        $p = self::REWIND_EXPORT . '_';
        foreach (['enabled', 'show_images', 'track_covers', 'stats'] as $key) {
            self::setValue($p . $key, !empty($values[$key]) ? 'true' : 'false');
        }
        foreach (['host', 'user', 'inbox', 'host_key'] as $key) {
            self::setValue($p . $key, (string) $values[$key]);
        }
        foreach (['port', 'window_days', 'kbit', 'upcoming_days'] as $key) {
            self::setValue($p . $key, (string) (int) $values[$key]);
        }
    }

    /**
     * The worker's last report for the status line.
     *
     * @return array{last_run: ?string, ok: ?bool, message: string, pending: int, last_hour: ?string,
     *               last_delivered_at: ?string, delivered_total: int, last_extract_at: ?string,
     *               images_named: int, images_message: string, delivered_until: ?string,
     *               window_days: ?int, upcoming_episodes: ?int, upcoming_end: ?string}
     */
    public static function getRewindExportStatus()
    {
        $state = json_decode((string) self::getValue(self::REWIND_EXPORT . '_state'), true);
        $state = is_array($state) ? $state : [];
        $text = function ($key) use ($state) {
            return isset($state[$key]) && $state[$key] !== null ? (string) $state[$key] : null;
        };

        return [
            'last_run' => $text('last_run'),
            'ok' => array_key_exists('ok', $state) && $state['ok'] !== null ? (bool) $state['ok'] : null,
            'message' => (string) ($state['message'] ?? ''),
            'pending' => (int) ($state['pending'] ?? 0),
            'last_hour' => $text('last_hour'),
            'last_delivered_at' => $text('last_delivered_at'),
            'delivered_total' => (int) ($state['delivered_total'] ?? 0),
            'last_extract_at' => $text('last_extract_at'),
            'images_named' => (int) ($state['images_named'] ?? 0),
            'images_message' => (string) ($state['images_message'] ?? ''),
            // RASTATIME 2026-12-18 - for the catch-up links of the Latest
            // Shows widget (Application_Model_RewindExport::deliveredRange)
            'delivered_until' => $text('delivered_until'),
            'window_days' => isset($state['window_days']) && is_numeric($state['window_days'])
                ? (int) $state['window_days'] : null,
            // RASTATIME 2026-12-22 - planned episodes of the last extract
            'upcoming_episodes' => isset($state['upcoming_episodes']) ? (int) $state['upcoming_episodes'] : null,
            'upcoming_end' => $text('upcoming_end'),
        ];
    }

    // RASTATIME 2026-11-13 - "Record Start": seconds by which a show
    // recording starts AND ends later (positive) or earlier (negative) than
    // the show, to line the file up with a source that reaches the mix late
    // (the Line Input).  Read by the playout with every schedule fetch
    // (GET /api/v2/recording-folder -> record_start_offset).
    public const LOCAL_RECORDING_START_OFFSET_MAX = 60.0;

    /** @return null|float the offset in seconds, null when $raw is no number in range */
    public static function parseLocalRecordingStartOffset($raw)
    {
        $text = str_replace(',', '.', trim((string) $raw));
        if ($text === '') {
            return 0.0;
        }
        if (!preg_match('/^[+-]?\d{1,3}(\.\d+)?$/', $text)) {
            return null;
        }
        $value = round((float) $text, 1);
        if (abs($value) > self::LOCAL_RECORDING_START_OFFSET_MAX) {
            return null;
        }

        return $value == 0.0 ? 0.0 : $value;
    }

    public static function getLocalRecordingStartOffset()
    {
        $value = self::parseLocalRecordingStartOffset(self::getValue('local_recording_start_offset'));

        return $value === null ? 0.0 : $value;
    }

    public static function setLocalRecordingStartOffset($value)
    {
        $parsed = self::parseLocalRecordingStartOffset($value);
        self::setValue('local_recording_start_offset', number_format($parsed === null ? 0.0 : $parsed, 1, '.', ''));
    }

    // RASTATIME 2026-12-17 (§23.169) - "File name" of a show recording, put
    // together from blocks such as {YYYY} or {show}.  The API renders it
    // when a recording starts (backend/api/rastatime_api/recording_name.py,
    // GET /api/v2/recording-folder?instance_id=); the block list here must
    // stay the same as there (test_recording_name.py compares them).
    public const RECORDING_NAME_BLOCKS = [
        'YYYY', 'YY', 'MM', 'M', 'MMMM', 'MMM', 'DD', 'D', 'dddd', 'ddd',
        'hh', 'h', 'hh12', 'h12', 'AM', 'am', 'mm', 'ss',
        'show', 'genre', 'category', 'type',
    ];
    public const RECORDING_NAME_DEFAULT = '{YYYY}-{MM}-{DD} {hh}-{mm}-{ss} - {show}';
    public const RECORDING_NAME_MAX = 200;
    public const RECORDING_NAME_LANGUAGES = ['en', 'de', 'fr', 'es'];

    /** The template of the recording file name (the default when unset). */
    public static function getLocalRecordingNameTemplate(): string
    {
        $value = trim((string) self::getValue('local_recording_name_template'));

        return $value === '' ? self::RECORDING_NAME_DEFAULT : $value;
    }

    /** Stores the template; the default (or nothing) is stored as empty. */
    public static function setLocalRecordingNameTemplate($value): void
    {
        $value = trim((string) $value);
        self::setValue('local_recording_name_template', $value === self::RECORDING_NAME_DEFAULT ? '' : $value);
    }

    /**
     * Language of the month and weekday names in the file name: en, de, fr
     * or es; the station's default language until one is chosen.
     */
    public static function getLocalRecordingNameLanguage(): string
    {
        $value = strtolower(trim((string) self::getValue('local_recording_name_language')));
        if (in_array($value, self::RECORDING_NAME_LANGUAGES, true)) {
            return $value;
        }
        $station = strtolower(substr((string) self::GetDefaultLocale(), 0, 2));

        return in_array($station, self::RECORDING_NAME_LANGUAGES, true) ? $station : 'en';
    }

    public static function setLocalRecordingNameLanguage($value): void
    {
        $value = strtolower(trim((string) $value));
        if (in_array($value, self::RECORDING_NAME_LANGUAGES, true)) {
            self::setValue('local_recording_name_language', $value);
        }
    }

    /**
     * null when the template can be used (empty = the default), else the
     * reason for the operator.
     *
     * @param mixed $template
     */
    public static function recordingNameTemplateError($template): ?string
    {
        $text = trim((string) $template);
        if ($text === '') {
            return null;
        }
        if (mb_strlen($text) > self::RECORDING_NAME_MAX) {
            return sprintf(_('The file name may have at most %d characters.'), self::RECORDING_NAME_MAX);
        }
        preg_match_all('/\{([^{}]*)\}/', $text, $matches);
        foreach ($matches[1] as $block) {
            if (!in_array(trim($block), self::RECORDING_NAME_BLOCKS, true)) {
                return sprintf(_('Unknown block: %s'), '{' . trim($block) . '}');
            }
        }
        $rest = preg_replace('/\{[^{}]*\}/', '', $text);
        if (strpos($rest, '{') !== false || strpos($rest, '}') !== false) {
            return _('A brace stands alone. A block looks like {show}.');
        }
        if (count($matches[1]) === 0) {
            return _('The file name needs at least one block, for example {show} or {YYYY}.');
        }

        return null;
    }

    // RASTATIME 2026-10-19 - "Copy Show Recordings into Library": a closed
    // per-show recording is imported (as a tagged copy, track type
    // "Recordings", linked to the show instance) when this is on.  Read by
    // Application_Service_ShowRecordingService on api/recording-finished.
    public static function getLocalRecordingCopyToLibrary()
    {
        $v = strtolower(trim((string) self::getValue('local_recording_copy_to_library')));

        return in_array($v, ['true', '1', 'on', 'yes'], true);
    }

    public static function setLocalRecordingCopyToLibrary($value)
    {
        self::setValue('local_recording_copy_to_library', $value ? 'true' : 'false');
    }

    // RASTATIME 2026-06-05 - 24/7 hourly archive recording (Record-per-Hour).
    // A continuous Liquidsoap output.file on the bus, rotating hourly,
    // independent of shows (Settings -> Local Machine -> "24/7 Recording").
    // The playout render + retention task read these cc_pref keys directly
    // (local_247_recording_*); these accessors back the Settings form.
    public static function getLocal247RecordingEnabled()
    {
        return self::getValue('local_247_recording_enabled') === 'true';
    }

    public static function setLocal247RecordingEnabled($value)
    {
        $on = ($value === true || $value === 'true' || $value === '1' || $value === 1);
        self::setValue('local_247_recording_enabled', $on ? 'true' : 'false');
    }

    public static function getLocal247RecordingFolder()
    {
        return self::getValue('local_247_recording_folder');
    }

    public static function setLocal247RecordingFolder($value)
    {
        self::setValue('local_247_recording_folder', trim((string) $value));
    }

    public static function getLocal247RecordingFormat()
    {
        $fmt = strtolower(trim((string) self::getValue('local_247_recording_format')));

        return $fmt !== '' ? $fmt : 'mp3';
    }

    public static function setLocal247RecordingFormat($value)
    {
        self::setValue('local_247_recording_format', strtolower(trim((string) $value)));
    }

    public static function getLocal247RecordingBitrate()
    {
        $b = (int) self::getValue('local_247_recording_bitrate');

        return $b > 0 ? $b : 192;
    }

    public static function setLocal247RecordingBitrate($value)
    {
        self::setValue('local_247_recording_bitrate', (string) (int) $value);
    }

    public static function getLocal247RecordingRetentionDays()
    {
        return (int) self::getValue('local_247_recording_retention_days');
    }

    public static function setLocal247RecordingRetentionDays($value)
    {
        $d = (int) $value;
        self::setValue('local_247_recording_retention_days', (string) ($d < 0 ? 0 : $d));
    }

    // RASTATIME 2026-12-17 (§23.170) - 24/7 Recording -> "Split every":
    // the length of a piece of the 24/7 recording, 60 / 30 / 15 / 10
    // minutes.  Stored as a plan of changes under
    // local_247_recording_interval_plan, a JSON list
    // [{"from": "<full hour, UTC>Z", "minutes": n}, ...]: a change takes
    // effect at the first full hour at least ten minutes ahead (no piece is
    // cut short), and the playout, the cue writer, the copy task and the
    // catch-up export read the length of every piece from it.  The Python
    // twin is rastatime_shared.recording_segments - keep the two in step.
    public const LOCAL_247_INTERVALS = [60, 30, 15, 10];
    public const LOCAL_247_INTERVAL_LEAD = 600;
    private const LOCAL_247_INTERVAL_KEEP = 7776000; // 90 days
    private const LOCAL_247_INTERVAL_KEEP_ENTRIES = 50;

    /**
     * The stored plan: epoch of the change (a full hour) => minutes, sorted;
     * unreadable entries are left out.  Empty = 60 minutes.
     *
     * @return array<int,int>
     */
    public static function getLocal247RecordingIntervalPlan()
    {
        $list = json_decode((string) self::getValue('local_247_recording_interval_plan'), true);
        $plan = [];
        if (!is_array($list)) {
            return $plan;
        }
        foreach ($list as $entry) {
            if (!is_array($entry) || !isset($entry['from'], $entry['minutes']) || !is_numeric($entry['minutes'])) {
                continue;
            }
            $minutes = (int) $entry['minutes'];
            try {
                $at = (new DateTimeImmutable((string) $entry['from'], new DateTimeZone('UTC')))->getTimestamp();
            } catch (Exception $e) {
                continue;
            }
            if ($at % 3600 !== 0 || !in_array($minutes, self::LOCAL_247_INTERVALS, true)) {
                continue;
            }
            $plan[$at] = $minutes;
        }
        ksort($plan);

        return $plan;
    }

    /** Length in minutes of the piece that contains the instant $epoch. */
    public static function local247IntervalAt(array $plan, $epoch)
    {
        $minutes = 60;
        foreach ($plan as $at => $m) {
            if ($at > $epoch) {
                break;
            }
            $minutes = $m;
        }

        return $minutes;
    }

    /** The interval the operator chose last (in force or still pending). */
    public static function getLocal247RecordingInterval()
    {
        $plan = self::getLocal247RecordingIntervalPlan();

        return $plan === [] ? 60 : (int) end($plan);
    }

    /**
     * The change that has not taken effect yet: [minutes, epoch], or null.
     *
     * @param null|int $now
     */
    public static function getLocal247RecordingIntervalPending($now = null)
    {
        $now = $now ?? time();
        foreach (self::getLocal247RecordingIntervalPlan() as $at => $m) {
            if ($at > $now) {
                return [$m, $at];
            }
        }

        return null;
    }

    /**
     * Store the operator's choice: from the first full hour at least ten
     * minutes ahead (a pending change is replaced; the interval in force
     * only drops it).  Throws InvalidArgumentException for other values.
     *
     * @param int      $minutes
     * @param null|int $now
     */
    public static function setLocal247RecordingInterval($minutes, $now = null)
    {
        $minutes = (int) $minutes;
        if (!in_array($minutes, self::LOCAL_247_INTERVALS, true)) {
            throw new InvalidArgumentException('Split every: 60, 30, 15 or 10 minutes.');
        }
        $now = $now ?? time();
        $kept = [];
        foreach (self::getLocal247RecordingIntervalPlan() as $at => $m) {
            if ($at <= $now) {
                $kept[$at] = $m;
            }
        }
        if (self::local247IntervalAt($kept, $now) !== $minutes) {
            $at = intdiv($now + self::LOCAL_247_INTERVAL_LEAD + 3599, 3600) * 3600;
            $kept[$at] = $minutes;
        }
        while (count($kept) > 1) {
            $keys = array_keys($kept);
            if ($keys[1] > $now - self::LOCAL_247_INTERVAL_KEEP && count($kept) <= self::LOCAL_247_INTERVAL_KEEP_ENTRIES) {
                break;
            }
            unset($kept[$keys[0]]);
        }
        $out = [];
        foreach ($kept as $at => $m) {
            $out[] = ['from' => gmdate('Y-m-d\TH:i:s\Z', $at), 'minutes' => $m];
        }
        self::setValue('local_247_recording_interval_plan', json_encode($out));
    }

    /**
     * The status line under "Split every": empty without a pending change,
     * otherwise which length applies until when (station time).
     *
     * @param null|int $now
     */
    public static function getLocal247RecordingIntervalNote($now = null)
    {
        $now = $now ?? time();
        $pending = self::getLocal247RecordingIntervalPending($now);
        if ($pending === null) {
            return '';
        }
        try {
            $at = new DateTime('@' . $pending[1]);
            $at->setTimezone(new DateTimeZone(self::GetDefaultTimezone() ?: 'UTC'));
            $when = $at->format('H:i');
        } catch (Exception $e) {
            $when = gmdate('H:i', $pending[1]) . ' UTC';
        }

        return sprintf(
            _('Until %1$s the recording is split every %2$d minutes, from %1$s on every %3$d minutes (the first full hour at least ten minutes after saving, so no file is cut short).'),
            $when,
            self::local247IntervalAt(self::getLocal247RecordingIntervalPlan(), $now),
            $pending[0]
        );
    }

    // RASTATIME 2026-06-07 - Song Requests: the "Requestable Pool".
    // Stores the cc_block ids of the smart block(s) whose members define
    // which tracks listeners may request, as a comma-separated string
    // (e.g. "4,6,7").  The RequestablePoolSyncTask (TaskManager) expands
    // the UNION of those blocks and flips cc_files.requestable
    // accordingly.  Empty = no pool configured (nothing requestable).
    public static function getRequestablePoolBlockIds()
    {
        $raw = trim((string) self::getValue('requestable_pool_block_ids'));
        if ($raw === '') {
            return [];
        }
        $ids = [];
        foreach (explode(',', $raw) as $part) {
            $id = (int) trim($part);
            if ($id > 0 && !in_array($id, $ids, true)) {
                $ids[] = $id;
            }
        }

        return $ids;
    }

    public static function setRequestablePoolBlockIds($values)
    {
        // Accept an array of ids (from the multicheckbox) or a CSV string.
        if (!is_array($values)) {
            $values = ($values === null || $values === '') ? [] : explode(',', (string) $values);
        }
        $ids = [];
        foreach ($values as $v) {
            $id = (int) $v;
            if ($id > 0 && !in_array($id, $ids, true)) {
                $ids[] = $id;
            }
        }
        self::setValue('requestable_pool_block_ids', implode(',', $ids));
    }

    public static function getRequestablePoolLastSync()
    {
        return self::getValue('requestable_pool_last_sync');
    }

    public static function setRequestablePoolLastSync($value)
    {
        self::setValue('requestable_pool_last_sync', $value);
    }

    // RASTATIME 2026-06-16 - Traffic Alerts: the single smart block whose
    // newly-imported tracks are auto-inserted into the running show after the
    // current track (within the SLA).  0 / empty = traffic alerts disabled.
    // RASTATIME 2026-09-27 — Show-Shift filler playlist (0 = disabled).
    // See Application_Service_ShowShiftService::fillShiftedTail().
    public static function getShowShiftFillerPlaylistId()
    {
        return (int) self::getValue('show_shift_filler_playlist_id');
    }

    public static function setShowShiftFillerPlaylistId($value)
    {
        self::setValue('show_shift_filler_playlist_id', (int) $value);
    }

    // RASTATIME 2026-11-13 - day teasers "soon" / "now"
    // (Block::teaserCriterionSql).  A "soon" jingle fits when the announced
    // show starts within TeaserSoonMinutes, or when exactly one show lies in
    // between and it starts within TeaserSoonOneShowMinutes.  0 switches the
    // rule off.
    public const TEASER_SOON_MINUTES_DEFAULT = 15;
    public const TEASER_SOON_ONE_SHOW_MINUTES_DEFAULT = 60;
    public const TEASER_MINUTES_MAX = 1440;

    private static function teaserMinutes($key, $default)
    {
        $raw = self::getValue($key);
        if ($raw === '' || $raw === null || !is_numeric($raw)) {
            return $default;
        }

        return max(0, min(self::TEASER_MINUTES_MAX, (int) $raw));
    }

    public static function getTeaserSoonMinutes()
    {
        return self::teaserMinutes('teaser_soon_minutes', self::TEASER_SOON_MINUTES_DEFAULT);
    }

    public static function setTeaserSoonMinutes($value)
    {
        self::setValue('teaser_soon_minutes', max(0, min(self::TEASER_MINUTES_MAX, (int) $value)));
    }

    public static function getTeaserSoonOneShowMinutes()
    {
        return self::teaserMinutes('teaser_soon_one_show_minutes', self::TEASER_SOON_ONE_SHOW_MINUTES_DEFAULT);
    }

    public static function setTeaserSoonOneShowMinutes($value)
    {
        self::setValue('teaser_soon_one_show_minutes', max(0, min(self::TEASER_MINUTES_MAX, (int) $value)));
    }

    /**
     * RASTATIME 2026-12-09 - Settings -> General -> Minimum Password Length
     * (Application_Model_PasswordPolicy); unset or not a number = 12, always
     * kept within 8..64.
     */
    public static function getPasswordMinLength(): int
    {
        $raw = self::getValue('password_min_length');
        if ($raw === '' || $raw === null || !is_numeric($raw)) {
            return Application_Model_PasswordPolicy::MIN_LENGTH_DEFAULT;
        }

        return Application_Model_PasswordPolicy::clampMinLength((int) $raw);
    }

    public static function setPasswordMinLength($value)
    {
        self::setValue('password_min_length', Application_Model_PasswordPolicy::clampMinLength((int) $value));
    }

    /**
     * RASTATIME 2026-12-16 - Settings -> General -> Add/Edit Show: the fields
     * of the show form (What) that must be filled in besides the name
     * (Application_Form_AddShowWhat; ARCHITECTURE 23.166).  Keys in this
     * order; stored as a comma list, unknown keys are dropped.
     */
    public const SHOW_REQUIRABLE_FIELDS = ['url', 'genre', 'type', 'category', 'description'];

    public static function getShowRequiredFields(): array
    {
        $set = array_map('trim', explode(',', (string) self::getValue('show_required_fields')));

        return array_values(array_intersect(self::SHOW_REQUIRABLE_FIELDS, $set));
    }

    public static function setShowRequiredFields($list)
    {
        $set = array_map('strval', is_array($list) ? $list : []);
        self::setValue('show_required_fields', implode(',', array_values(array_intersect(self::SHOW_REQUIRABLE_FIELDS, $set))));
    }

    public static function getTrafficAlertBlockId()
    {
        return (int) self::getValue('traffic_alert_block_id');
    }

    public static function setTrafficAlertBlockId($value)
    {
        self::setValue('traffic_alert_block_id', (int) $value);
    }

    public static function getTrafficAlertLastRun()
    {
        return self::getValue('traffic_alert_last_run');
    }

    public static function setTrafficAlertLastRun($value)
    {
        self::setValue('traffic_alert_last_run', $value);
    }

    // RASTATIME 2026-06-07 - Song Requests: last-run timestamp for the
    // RequestShowFillTask (incremental just-in-time fill of request shows).
    public static function getRequestShowFillLastRun()
    {
        return self::getValue('request_show_fill_last_run');
    }

    public static function setRequestShowFillLastRun($value)
    {
        self::setValue('request_show_fill_last_run', $value);
    }

    // RASTATIME 2026-06-07 - Song Requests, Phase 6b: last-run timestamp for
    // the RequestPlayedTask (marks aired 'queued' requests as 'played').
    public static function getRequestPlayedLastRun()
    {
        return self::getValue('request_played_last_run');
    }

    public static function setRequestPlayedLastRun($value)
    {
        self::setValue('request_played_last_run', $value);
    }

    // RASTATIME 2026-06-07 - Song Requests, Phase 6c: last-run timestamp for
    // the RequestExpiryTask (expires stale 'pending' requests after the TTL).
    public static function getRequestExpiryLastRun()
    {
        return self::getValue('request_expiry_last_run');
    }

    public static function setRequestExpiryLastRun($value)
    {
        self::setValue('request_expiry_last_run', $value);
    }

    // RASTATIME 2026-06-15 - Show-Shift / "Allow delayed start", Phase 3a:
    // last-run timestamp for the ShowShiftTask interval gate.
    public static function getShowShiftLastRun()
    {
        return self::getValue('show_shift_last_run');
    }

    public static function setShowShiftLastRun($value)
    {
        self::setValue('show_shift_last_run', $value);
    }

    // RASTATIME 2026-05-15 - GetFeaturePreviewMode/SetFeaturePreviewMode removed:
    // the cc_pref key 'feature_preview_mode' was stored but never consumed by any
    // code path (no feature ever gated on it). Form element + render + save line
    // also deleted. cc_pref row left in place (non-destructive).

    /*
     * Stores liquidsoap status if $boot_time > save time.
     * save time is the time that user clicked save on stream setting page
     */
    public static function setLiquidsoapError($stream_id, $msg, $boot_time = null)
    {
        // RASTATIME 2026-11-02 - the playout posts "OK" on connect and otherwise
        // Liquidsoap's connection error (e.g. "Connection failed: 401, ...");
        // Settings -> Streams shows it in the status box.  A message without
        // boot_time is always stored; with a boot_time only when that engine
        // started after the operator's last save, so an engine still running
        // the old configuration cannot overwrite a fixed one.
        $update_time = (int) Application_Model_Preference::GetStreamUpdateTimestemp();

        if ($boot_time === null || $boot_time === '' || (int) $boot_time > $update_time) {
            $stream_id = trim((string) $stream_id, 's');
            self::setValue("stream_liquidsoap_status:{$stream_id}", (string) $msg);
        }
    }

    public static function getLiquidsoapError($stream_id)
    {
        $result = self::getValue("stream_liquidsoap_status:{$stream_id}");

        return ($result !== false) ? $result : null;
    }

    /**
     * RASTATIME 2026-11-02 - forget the stored Liquidsoap connection
     * messages of all three streams; called when the operator saves
     * Settings -> Streams, so a stale error does not outlive a fixed
     * configuration.
     */
    public static function clearLiquidsoapErrors()
    {
        for ($i = 1; $i <= 3; ++$i) {
            self::setValue("stream_liquidsoap_status:{$i}", '');
        }
    }

    public static function GetAllListenerStatErrors()
    {
        $sql = <<<'SQL'
SELECT *
FROM cc_pref
WHERE keystr LIKE 'stream_stats_status:%'
SQL;

        return Application_Common_Database::prepareAndExecute($sql, []);
    }

    public static function SetListenerStatError($stream_id, $value)
    {
        $stream_id = trim($stream_id, 's');
        self::setValue("stream_stats_status:{$stream_id}", $value);
    }

    /**
     * RASTATIME 2026-12-02 (§23.144) - Analytics -> Listener Stats: the
     * external mount points (JSON list of {url, type, enabled}; '' = never
     * saved) and the user agents not counted on the local mount points (one
     * per line).  Read by the playout's listener statistics
     * (history/stats.py, keys listener_stats_external /
     * listener_stats_relay_agents); see Application_Model_ListenerStat.
     */
    public static function GetListenerStatsExternal(): string
    {
        return (string) self::getValue('listener_stats_external');
    }

    public static function GetListenerStatsRelayAgents(): string
    {
        return (string) self::getValue('listener_stats_relay_agents');
    }

    public static function SetListenerStatsExternal(string $json, string $agents): void
    {
        self::setValue('listener_stats_external', $json);
        self::setValue('listener_stats_relay_agents', $agents);
    }

    // -------------------------------------------------------------------------
    // RASTATIME: Icecast Output Stream settings stored in cc_pref as JSON.
    // Keys: stream_output_1, stream_output_2, stream_output_3
    // -------------------------------------------------------------------------

    /**
     * Returns all editable settings for output stream N (1-3) as an array.
     * Falls back to safe defaults when no value has been saved yet.
     *
     * @param int $n stream index (1, 2, or 3)
     */
    public static function GetStreamOutput(int $n): array
    {
        $raw = self::getValue('stream_output_' . $n);
        if (!empty($raw)) {
            $decoded = json_decode($raw, true);
            if (is_array($decoded)) {
                return $decoded;
            }
        }

        return [
            'enable'      => 'false',
            'output'      => 'icecast',
            'host'        => 'localhost',
            'port'        => '8000',
            'mount'       => '',
            'user'        => 'source',
            'pass'        => '',
            'admin_user'  => 'admin',
            'admin_pass'  => '',
            'channels'    => 'stereo',
            'bitrate'     => '128',
            'type'        => 'mp3',
            'name'        => '',
            'description' => '',
            'genre'       => '',
            'url'         => '',
            'mobile'      => 'false',
        ];
    }

    /**
     * Persists all editable settings for output stream N to cc_pref.
     *
     * @param int   $n    stream index (1, 2, or 3)
     * @param array $data associative array of stream settings
     */
    public static function SetStreamOutput(int $n, array $data): void
    {
        self::setValue('stream_output_' . $n, json_encode($data));
    }
}
