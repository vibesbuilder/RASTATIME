<?php

/**
 * RASTATIME 2026-11-03 - archiving stage 1 (CBA archiving, migrations
 * 0074 and 0075): editorial team profiles, per-show archiving defaults, per-episode
 * data (episode = show instance) with an optional image, and the yearly
 * participants overview (Analytics → People Involved).
 *
 * Propel classes are not generated for the four tables; everything here is
 * raw SQL like Application_Service_RepeatFillService, and every reader
 * returns empty defaults while the tables are missing (tablesReady()).
 */
class Application_Service_ArchivingService
{
    public const EPISODE_IMAGE_MAX_BYTES = 10485760;   // 10 MiB

    private const IMAGE_TYPES = ['image/jpeg' => 'jpg', 'image/png' => 'png'];

    private static $ready;

    private static $regionsReady;

    public static function tablesReady(): bool
    {
        if (self::$ready === null) {
            $n = Propel::getConnection()->query(
                "SELECT count(*) FROM information_schema.tables
                  WHERE table_schema = current_schema()
                    AND table_name IN ('cc_editor_profile', 'cc_show_editor_profile', 'cc_show_archiving', 'cc_episode',
                                       'cc_cba_account', 'cc_cba_upload')"
            )->fetchColumn();
            self::$ready = ((int) $n === 6);
        }

        return self::$ready;
    }

    /**
     * RASTATIME 2026-12-06 (§23.149) - migration 0091: the sections table
     * of an episode and its columns on cc_episode, cc_show_archiving and
     * cc_cba_upload.  Until then nothing about sections is shown or stored.
     */
    public static function regionsReady(): bool
    {
        if (self::$regionsReady === null) {
            $n = self::tablesReady() ? Propel::getConnection()->query(
                "SELECT count(*) FROM information_schema.columns
                  WHERE table_schema = current_schema()
                    AND ((table_name = 'cc_episode_region' AND column_name = 'start_sec')
                      OR (table_name = 'cc_episode' AND column_name = 'regions_saved_at')
                      OR (table_name = 'cc_show_archiving' AND column_name = 'log_regions')
                      OR (table_name = 'cc_cba_upload' AND column_name = 'regions_source'))"
            )->fetchColumn() : 0;
            self::$regionsReady = ((int) $n === 4);
        }

        return self::$regionsReady;
    }

    /**
     * CBA licence keys of the zipupload API (meta "license"; "image_license"
     * takes any text, the same list is offered) => label.  Stage 2: the list
     * of the API specification (no "cc by-sa"; "cc sampling+" added).
     */
    public static function licenseOptions(): array
    {
        return [
            '' => _('(not set)'),
            'copyright' => _('All rights reserved'),
            'cc by' => 'CC BY',
            'cc by-nc' => 'CC BY-NC',
            'cc by-nd' => 'CC BY-ND',
            'cc by-nc-nd' => 'CC BY-NC-ND',
            'cc zero' => 'CC0',
            'cc sampling+' => 'CC Sampling+',
            'pd' => _('Public domain'),
        ];
    }

    /**
     * Help for the licence choice (operator 2026-11-03): which licence
     * answers the questions of the CBA web form - attribution, commercial
     * use, adaptations.  HTML for rtTooltip.
     */
    public static function licenseMatrixHtml(): string
    {
        $h = fn ($v) => htmlspecialchars((string) $v, ENT_QUOTES);
        $yes = $h(_('yes'));
        $no = $h(_('no'));
        $rows = [
            ['CC BY', $yes, $yes, $yes],
            ['CC BY-NC', $yes, $no, $yes],
            ['CC BY-ND', $yes, $yes, $no],
            ['CC BY-NC-ND', $yes, $no, $no],
            ['CC0', $no, $yes, $yes],
        ];
        $html = '<table class="rt-license-matrix"><tr><th>' . $h(_('Licence')) . '</th><th>' . $h(_('Credit the author?'))
            . '</th><th>' . $h(_('Commercial use?')) . '</th><th>' . $h(_('Adaptations?')) . '</th></tr>';
        foreach ($rows as $r) {
            $html .= '<tr><td>' . implode('</td><td>', $r) . '</td></tr>';
        }

        return $html . '</table><p>' . $h(_('All rights reserved: none of it is allowed without asking. CC Sampling+: samples may be reused, the whole work only non-commercially. Public domain: no rights at all.')) . '</p>';
    }

    /** Language codes the CBA accepts (API specification 2026-11). */
    public const CBA_LANGUAGES = ['de', 'en', 'fr', 'sl', 'tr', 'da', 'es', 'cs', 'pt', 'ar', 'sr', 'hr', 'pl', 'it', 'et',
        'ce', 'lv', 'fi', 'ro', 'ru', 'hu', 'lt', 'nl', 'zh', 'fa', 'rm', 'yi', 'th', 'he', 'bg', 'is', 'no', 'bs', 'sv',
        'el', 'sq', 'az', 'ja', 'ko', 'ku', 'sk', 'mk', 'am', 'si', 'ur', 'so', 'uk', 'eo'];

    /** Visibility of an archived episode on cba.media (meta "status"). */
    public static function statusOptions(): array
    {
        return [
            'publish' => _('Public'),
            'unlisted' => _('Unlisted'),
            'private' => _('Private'),
        ];
    }

    /** Audio formats the CBA takes in the ZIP (and RASTATIME can name). */
    public const AUDIO_EXTENSIONS = ['mp3', 'ogg', 'opus'];

    private static function query(string $sql, array $params = []): array
    {
        $st = Propel::getConnection()->prepare($sql);
        $st->execute($params);

        return $st->fetchAll(PDO::FETCH_ASSOC);
    }

    private static function exec(string $sql, array $params = []): int
    {
        $st = Propel::getConnection()->prepare($sql);
        $st->execute($params);

        return $st->rowCount();
    }

    private static function intOrNull($v): ?int
    {
        $v = trim((string) $v);

        return $v === '' ? null : (int) $v;
    }

    // ------------------------------------------------------------------
    // Editorial team profiles
    // ------------------------------------------------------------------

    /** All profiles with their login (if linked) and the number of shows. */
    public static function profiles(): array
    {
        if (!self::tablesReady()) {
            return [];
        }

        return self::query(
            'SELECT p.id, p.name, p.email, p.subjs_id, s.login, p.active,
                    (SELECT count(*) FROM cc_show_editor_profile se WHERE se.profile_id = p.id) AS shows
               FROM cc_editor_profile p
               LEFT JOIN cc_subjs s ON s.id = p.subjs_id
              ORDER BY lower(p.name), p.id'
        );
    }

    /**
     * Create (id 0) or update a profile.
     *
     * @return array [int id, ?string error]
     */
    public static function saveProfile(int $id, string $name, string $email, int $subjsId, bool $active): array
    {
        $name = trim($name);
        $email = trim($email);
        if ($name === '') {
            return [0, _('Please enter a name.')];
        }
        if (mb_strlen($name) > 255) {
            return [0, _('The name is too long (255 characters at most).')];
        }
        if ($email !== '' && (mb_strlen($email) > 255 || !filter_var($email, FILTER_VALIDATE_EMAIL))) {
            return [0, _('Please enter a valid email address or leave the field empty.')];
        }
        if ($subjsId > 0 && !self::query('SELECT 1 FROM cc_subjs WHERE id = ?', [$subjsId])) {
            return [0, _('The chosen user does not exist any more.')];
        }
        $params = [$name, $email === '' ? null : $email, $subjsId > 0 ? $subjsId : null, $active ? 't' : 'f'];
        if ($id > 0) {
            $params[] = $id;
            if (!self::exec('UPDATE cc_editor_profile SET name = ?, email = ?, subjs_id = ?, active = ? WHERE id = ?', $params)) {
                return [0, _('The producer does not exist any more.')];
            }

            return [$id, null];
        }
        $row = self::query('INSERT INTO cc_editor_profile (name, email, subjs_id, active) VALUES (?, ?, ?, ?) RETURNING id', $params);

        return [(int) $row[0]['id'], null];
    }

    public static function deleteProfile(int $id): bool
    {
        return self::exec('DELETE FROM cc_editor_profile WHERE id = ?', [$id]) > 0;
    }

    /** Options for the show form: active profiles plus inactive ones still linked to the show. */
    public static function profileOptions(int $showId = 0): array
    {
        if (!self::tablesReady()) {
            return [];
        }
        $rows = self::query(
            'SELECT p.id, p.name, p.active FROM cc_editor_profile p
              WHERE p.active OR p.id IN (SELECT profile_id FROM cc_show_editor_profile WHERE show_id = ?)
              ORDER BY lower(p.name), p.id',
            [$showId]
        );
        $options = [];
        foreach ($rows as $r) {
            $options[(int) $r['id']] = $r['active'] ? $r['name'] : sprintf(_('%s (inactive)'), $r['name']);
        }

        return $options;
    }

    public static function showProfiles(int $showId): array
    {
        if (!self::tablesReady()) {
            return [];
        }

        return self::query(
            'SELECT p.id, p.name FROM cc_show_editor_profile se
               JOIN cc_editor_profile p ON p.id = se.profile_id
              WHERE se.show_id = ? ORDER BY lower(p.name), p.id',
            [$showId]
        );
    }

    // ------------------------------------------------------------------
    // Per-show archiving defaults (Edit Show → Archiving)
    // ------------------------------------------------------------------

    public static function showSettings(int $showId): array
    {
        $defaults = [
            'participants' => null,
            'cba_series_id' => null,
            'license' => '',
            'category_id' => null,
            'languages' => '',
            'tags' => '',
            'teaser' => '',
            'contains_copyright' => false,
            'cba_account_id' => null,
            'cba_status' => 'publish',
            'auto_archive' => false,
            'auto_since' => null,
            'log_regions' => false,
        ];
        if (!self::tablesReady() || $showId <= 0) {
            return $defaults;
        }
        $rows = self::query('SELECT * FROM cc_show_archiving WHERE show_id = ?', [$showId]);
        if (!$rows) {
            return $defaults;
        }
        $r = $rows[0];

        return [
            'cba_account_id' => $r['cba_account_id'] === null ? null : (int) $r['cba_account_id'],
            'cba_status' => (string) $r['cba_status'],
            'participants' => $r['participants'] === null ? null : (int) $r['participants'],
            'cba_series_id' => $r['cba_series_id'] === null ? null : (int) $r['cba_series_id'],
            'license' => (string) $r['license'],
            'category_id' => $r['category_id'] === null ? null : (int) $r['category_id'],
            'languages' => (string) $r['languages'],
            'tags' => (string) $r['tags'],
            'teaser' => (string) $r['teaser'],
            'contains_copyright' => (bool) $r['contains_copyright'],
            // stage 3 (migration 0076); auto_since is UTC like cc_show_instances.ends
            'auto_archive' => !empty($r['auto_archive']),
            'auto_since' => $r['auto_since'] ?? null,
            // §23.149, migration 0091
            'log_regions' => !empty($r['log_regions']),
        ];
    }

    /** "de, EN;fr" → "de,en,fr"; null when a code is not one the CBA takes or there are more than three. */
    public static function normalizeLanguages(string $value): ?string
    {
        $codes = [];
        foreach (preg_split('/[\s,;]+/', strtolower(trim($value)), -1, PREG_SPLIT_NO_EMPTY) as $code) {
            if (!in_array($code, self::CBA_LANGUAGES, true)) {
                return null;
            }
            $codes[$code] = true;
        }

        return count($codes) > 3 ? null : implode(',', array_keys($codes));
    }

    /**
     * Whether the form post carries the Archiving section: its selects are
     * always posted when it is rendered and enabled (Edit Instance shows it
     * disabled, missing tables render no fields).
     */
    public static function sectionPosted(array $data): bool
    {
        return array_key_exists('add_show_cba_status', $data);
    }

    /**
     * Field errors of the Archiving section (form field name => message).
     * Used by ShowFormService::validateShowForms().
     */
    public static function validateShowData(array $data): array
    {
        $errors = [];
        foreach (['add_show_cba_series_id', 'add_show_cba_category_id'] as $field) {
            $v = trim((string) ($data[$field] ?? ''));
            if ($v !== '' && (!ctype_digit($v) || (int) $v > 2147483647 || (int) $v === 0)) {
                $errors[$field] = _('Please enter the number shown on cba.media, or leave the field empty.');
            }
        }
        if (self::normalizeLanguages((string) ($data['add_show_cba_languages'] ?? '')) === null) {
            $errors['add_show_cba_languages'] = _('Up to three language codes the CBA knows, such as "de, en".');
        }
        $account = (int) ($data['add_show_cba_account'] ?? 0);
        if ($account > 0 && !self::query('SELECT 1 FROM cc_cba_account WHERE id = ?', [$account])) {
            $errors['add_show_cba_account'] = _('The chosen CBA account does not exist any more.');
        }
        if (!array_key_exists((string) ($data['add_show_cba_status'] ?? 'publish'), self::statusOptions())) {
            $errors['add_show_cba_status'] = _('Unknown visibility.');
        }
        if (!array_key_exists((string) ($data['add_show_cba_license'] ?? ''), self::licenseOptions())) {
            $errors['add_show_cba_license'] = _('Unknown licence.');
        }
        if (mb_strlen((string) ($data['add_show_cba_tags'] ?? '')) > 512) {
            $errors['add_show_cba_tags'] = _('The tags are too long (512 characters at most).');
        }
        if (mb_strlen((string) ($data['add_show_cba_teaser'] ?? '')) > 2048) {
            $errors['add_show_cba_teaser'] = _('The teaser is too long (2048 characters at most).');
        }
        // the automatic run cannot ask: what every episode needs must be set here
        if (!empty($data['add_show_cba_auto']) && (
            (int) ($data['add_show_cba_account'] ?? 0) <= 0
            || trim((string) ($data['add_show_cba_category_id'] ?? '')) === ''
            || trim((string) ($data['add_show_cba_languages'] ?? '')) === ''
            || trim((string) ($data['add_show_cba_license'] ?? '')) === ''
        )) {
            $errors['add_show_cba_auto'] = _('Automatic archiving needs a CBA account, a topic, a language and a licence.');
        }

        return $errors;
    }

    /**
     * The number of hosts involved (What, below "Own production", since
     * 2026-11-04; "Hosts involved" since 2026-11-07, counted once per show
     * and year), kept in cc_show_archiving next to the archiving defaults.
     * Kept when "Own production" is cleared - it only stops counting.
     */
    public static function saveParticipants(int $showId, $value): void
    {
        if (!self::tablesReady() || $showId <= 0) {
            return;
        }
        self::exec(
            'INSERT INTO cc_show_archiving (show_id, participants, updated_at) VALUES (?, ?, now())
             ON CONFLICT (show_id) DO UPDATE SET participants = EXCLUDED.participants, updated_at = now()',
            [$showId, self::intOrNull($value)]
        );
    }

    /** Store the Archiving section of the show form (after validateShowData()). */
    public static function saveShow(int $showId, array $data): void
    {
        if (!self::tablesReady() || $showId <= 0) {
            return;
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            self::exec(
                'INSERT INTO cc_show_archiving
                        (show_id, cba_series_id, license, category_id, languages, tags, teaser, contains_copyright,
                         cba_account_id, cba_status, auto_archive, auto_since, updated_at)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CASE WHEN ? THEN now() AT TIME ZONE \'UTC\' END, now())
                 ON CONFLICT (show_id) DO UPDATE SET
                        cba_series_id = EXCLUDED.cba_series_id,
                        license = EXCLUDED.license, category_id = EXCLUDED.category_id,
                        languages = EXCLUDED.languages, tags = EXCLUDED.tags, teaser = EXCLUDED.teaser,
                        contains_copyright = EXCLUDED.contains_copyright, cba_account_id = EXCLUDED.cba_account_id,
                        cba_status = EXCLUDED.cba_status, auto_archive = EXCLUDED.auto_archive,
                        auto_since = CASE WHEN NOT EXCLUDED.auto_archive THEN NULL
                                          WHEN cc_show_archiving.auto_archive THEN cc_show_archiving.auto_since
                                          ELSE EXCLUDED.auto_since END,
                        updated_at = now()',
                [
                    $showId,
                    self::intOrNull($data['add_show_cba_series_id'] ?? ''),
                    trim((string) ($data['add_show_cba_license'] ?? '')) ?: null,
                    self::intOrNull($data['add_show_cba_category_id'] ?? ''),
                    self::normalizeLanguages((string) ($data['add_show_cba_languages'] ?? '')) ?: null,
                    trim((string) ($data['add_show_cba_tags'] ?? '')) ?: null,
                    trim((string) ($data['add_show_cba_teaser'] ?? '')) ?: null,
                    empty($data['add_show_cba_contains_copyright']) ? 'f' : 't',
                    (int) ($data['add_show_cba_account'] ?? 0) ?: null,
                    array_key_exists((string) ($data['add_show_cba_status'] ?? ''), self::statusOptions())
                        ? (string) $data['add_show_cba_status'] : 'publish',
                    // switched on now: from now on; still on: unchanged (ON CONFLICT); off: forgotten
                    empty($data['add_show_cba_auto']) ? 'f' : 't',
                    empty($data['add_show_cba_auto']) ? 'f' : 't',
                ]
            );
            // §23.149 - rendered (and posted) only once migration 0091 is in
            if (self::regionsReady() && array_key_exists('add_show_cba_log_regions', $data)) {
                self::exec(
                    'UPDATE cc_show_archiving SET log_regions = ? WHERE show_id = ?',
                    [empty($data['add_show_cba_log_regions']) ? 'f' : 't', $showId]
                );
            }
            self::exec('DELETE FROM cc_show_editor_profile WHERE show_id = ?', [$showId]);
            $ids = array_unique(array_filter(array_map('intval', (array) ($data['add_show_editor_profiles'] ?? []))));
            foreach ($ids as $profileId) {
                self::exec(
                    'INSERT INTO cc_show_editor_profile (show_id, profile_id)
                     SELECT ?, id FROM cc_editor_profile WHERE id = ?',
                    [$showId, $profileId]
                );
            }
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }
    }

    // ------------------------------------------------------------------
    // Episodes (calendar context menu → Archive Online)
    // ------------------------------------------------------------------

    /**
     * Everything the episode dialog shows: the stored episode row (or
     * defaults), the show's defaults it falls back to, and the instance.
     * Null when the instance does not exist.
     */
    public static function episode(int $instanceId): ?array
    {
        // RASTATIME 2026-11-16 - a repeat by its show type (operator), see
        // Application_Model_Showtype::repeatSql
        $rows = self::query(
            'SELECT si.id, si.show_id, si.starts, si.ends, si.description, si.file_id, si.rebroadcast,
                    s.name AS show_name, ' . Application_Model_Showtype::repeatSql('s') . ' AS is_repeat_show
               FROM cc_show_instances si JOIN cc_show s ON s.id = si.show_id
              WHERE si.id = ?',
            [$instanceId]
        );
        if (!$rows) {
            return null;
        }
        $i = $rows[0];
        $tz = new DateTimeZone(Application_Model_Preference::GetTimezone());
        $starts = new DateTime($i['starts'], new DateTimeZone('UTC'));
        $starts->setTimezone($tz);
        $ep = [];
        if (self::tablesReady()) {
            $ep = self::query('SELECT * FROM cc_episode WHERE instance_id = ?', [$instanceId])[0] ?? [];
        }
        $show = self::showSettings((int) $i['show_id']);

        return [
            'instance_id' => (int) $i['id'],
            'show_id' => (int) $i['show_id'],
            'show_name' => (string) $i['show_name'],
            'starts_local' => $starts->format('Y-m-d H:i'),
            'aired' => strtotime($i['ends'] . ' UTC') <= time(),
            'recording_file_id' => $i['file_id'] === null ? null : (int) $i['file_id'],
            'rebroadcast' => (int) $i['rebroadcast'] > 0,
            'description' => (string) $i['description'],
            'title' => (string) ($ep['title'] ?? ''),
            'default_title' => $i['show_name'] . ' ' . $starts->format('Y-m-d'),
            'teaser' => (string) ($ep['teaser'] ?? ''),
            'default_teaser' => $show['teaser'],
            'image_path' => (string) ($ep['image_path'] ?? ''),
            'image_license' => (string) ($ep['image_license'] ?? ''),
            'image_caption' => (string) ($ep['image_caption'] ?? ''),
            'participants' => isset($ep['participants']) ? (int) $ep['participants'] : null,
            'show_participants' => $show['participants'],
            'show_people' => self::showPeople((int) $i['show_id']),  // RASTATIME 2026-11-24
            'show_settings' => $show,
            'profiles' => self::showProfiles((int) $i['show_id']),
            // archiving stage 2
            'starts_utc' => $i['starts'],
            'broadcast_date' => $starts->format('Y-m-d'),
            'production_date' => (string) ($ep['production_date'] ?? ''),
            'no_archive' => !empty($ep['no_archive']),
            'cba_post_id' => isset($ep['cba_post_id']) ? (int) $ep['cba_post_id'] : null,
            'cba_archived_at' => (string) ($ep['cba_archived_at'] ?? ''),
            'show_description' => (string) self::query('SELECT description FROM cc_show WHERE id = ?', [(int) $i['show_id']])[0]['description'],
            'account_label' => $show['cba_account_id']
                ? (string) (self::query('SELECT label FROM cc_cba_account WHERE id = ?', [$show['cba_account_id']])[0]['label'] ?? '')
                : '',
            'job' => self::latestJob($instanceId),
            // archiving stage 3
            'ends_utc' => $i['ends'],
            'repeat_show' => in_array($i['is_repeat_show'], [true, 't', '1', 1, 'true'], true),
            // §23.149 - sections (empty lists before migration 0091)
            'slot_secs' => (float) (strtotime($i['ends'] . ' UTC') - strtotime($i['starts'] . ' UTC')),
            'recording_secs' => $i['file_id'] === null ? null
                : (float) (self::query('SELECT EXTRACT(EPOCH FROM length) AS s FROM cc_files WHERE id = ?', [(int) $i['file_id']])[0]['s'] ?? 0),
            'regions' => self::regionsReady() ? self::episodeRegions($instanceId) : [],
            'regions_saved' => !empty($ep['regions_saved_at']),
            'remove_copyright' => !empty($ep['remove_copyright']),
        ];
    }

    // ------------------------------------------------------------------
    // Sections of an episode (§23.149, operator Go 2026-12-06)
    // ------------------------------------------------------------------

    /** Section types of the CBA regions => label. */
    public static function regionTypeOptions(): array
    {
        return ['music' => _('Music'), 'spokenword' => _('Spoken word')];
    }

    /** The most sections one episode may have. */
    public const REGIONS_MAX = 500;

    /** The saved sections of an episode, in order (start / end as floats). */
    public static function episodeRegions(int $instanceId): array
    {
        if (!self::regionsReady()) {
            return [];
        }
        $rows = self::query(
            'SELECT start_sec, end_sec, type, license, title, author, description
               FROM cc_episode_region WHERE instance_id = ? ORDER BY position, start_sec, id',
            [$instanceId]
        );

        return array_map(static fn ($r) => [
            'start' => (float) $r['start_sec'],
            'end' => (float) $r['end_sec'],
            'type' => (string) $r['type'],
            'license' => (string) $r['license'],
            'title' => (string) $r['title'],
            'author' => (string) $r['author'],
            'description' => (string) $r['description'],
        ], $rows);
    }

    /**
     * Check the sections posted by the dialog (list of arrays start, end,
     * type, license, title, author, description; times in seconds of the
     * recording).  $maxSecs: the length of the recording (or of the slot),
     * null = unknown.
     *
     * @return array [array clean sections sorted by start, null|string error]
     */
    public static function validateRegions($regions, ?float $maxSecs): array
    {
        if (!is_array($regions)) {
            return [[], _('The sections could not be read - please reload the dialog.')];
        }
        if (count($regions) > self::REGIONS_MAX) {
            return [[], sprintf(_('At most %s sections.'), self::REGIONS_MAX)];
        }
        $licenses = self::licenseOptions();
        unset($licenses['']);
        $clean = [];
        foreach (array_values($regions) as $i => $r) {
            $n = $i + 1;
            if (!is_array($r) || !is_numeric($r['start'] ?? null) || !is_numeric($r['end'] ?? null)) {
                return [[], sprintf(_('Section %s: please enter start and end as minutes:seconds.'), $n)];
            }
            $start = round((float) $r['start'], 3);
            $end = round((float) $r['end'], 3);
            if ($start < 0 || $end <= $start) {
                return [[], sprintf(_('Section %s: the end must come after the start.'), $n)];
            }
            if ($maxSecs !== null && $maxSecs > 0 && $end > $maxSecs + 1) {
                return [[], sprintf(_('Section %s ends after the recording.'), $n)];
            }
            $type = (string) ($r['type'] ?? '');
            if (!array_key_exists($type, self::regionTypeOptions())) {
                return [[], sprintf(_('Section %s: unknown type.'), $n)];
            }
            $license = (string) ($r['license'] ?? '');
            if (!array_key_exists($license, $licenses)) {
                return [[], sprintf(_('Section %s: please choose a licence.'), $n)];
            }
            $title = trim((string) ($r['title'] ?? ''));
            $author = trim((string) ($r['author'] ?? ''));
            $description = trim((string) ($r['description'] ?? ''));
            if (mb_strlen($title) > 255 || mb_strlen($author) > 255) {
                return [[], sprintf(_('Section %s: title and creator take 255 characters at most.'), $n)];
            }
            if (mb_strlen($description) > 1000) {
                return [[], sprintf(_('Section %s: the description takes 1000 characters at most.'), $n)];
            }
            $clean[] = compact('start', 'end', 'type', 'license', 'title', 'author', 'description');
        }
        usort($clean, static fn ($a, $b) => [$a['start'], $a['end']] <=> [$b['start'], $b['end']]);
        for ($i = 1; $i < count($clean); ++$i) {
            if ($clean[$i]['start'] < $clean[$i - 1]['end'] - 0.0005) {
                return [[], sprintf(_('Sections overlap at %s.'), self::clock($clean[$i]['start']))];
            }
        }

        return [$clean, null];
    }

    /** 754.2 → "12:34.2", 3754 → "1:02:34". */
    public static function clock(float $secs): string
    {
        $tenths = (int) round($secs * 10);
        $s = intdiv($tenths, 10);
        $frac = $tenths % 10;
        $out = $s >= 3600
            ? sprintf('%d:%02d:%02d', intdiv($s, 3600), intdiv($s % 3600, 60), $s % 60)
            : sprintf('%d:%02d', intdiv($s, 60), $s % 60);

        return $frac ? $out . '.' . $frac : $out;
    }

    /**
     * Replace the sections of an episode by checked ones (validateRegions())
     * and mark them saved - an empty list too: the automatic upload then
     * sends none instead of the broadcast log's.
     */
    public static function saveEpisodeRegions(int $instanceId, array $clean): ?string
    {
        if (!self::regionsReady()) {
            return _('The sections need the database migration 0091 first.');
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            if (!self::query('SELECT 1 FROM cc_show_instances WHERE id = ?', [$instanceId])) {
                $con->rollBack();

                return _('The episode does not exist any more.');
            }
            self::exec('DELETE FROM cc_episode_region WHERE instance_id = ?', [$instanceId]);
            foreach ($clean as $pos => $r) {
                self::exec(
                    'INSERT INTO cc_episode_region (instance_id, position, start_sec, end_sec, type, license, title, author, description)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
                    [$instanceId, $pos, $r['start'], $r['end'], $r['type'], $r['license'], $r['title'], $r['author'], $r['description']]
                );
            }
            self::exec(
                'INSERT INTO cc_episode (instance_id, regions_saved_at, updated_at) VALUES (?, now(), now())
                 ON CONFLICT (instance_id) DO UPDATE SET regions_saved_at = now(), updated_at = now()',
                [$instanceId]
            );
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }

        return null;
    }

    /** Forget the saved sections: the automatic upload may use the broadcast log again. */
    public static function forgetEpisodeRegions(int $instanceId): void
    {
        if (!self::regionsReady()) {
            return;
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            self::exec('DELETE FROM cc_episode_region WHERE instance_id = ?', [$instanceId]);
            self::exec('UPDATE cc_episode SET regions_saved_at = NULL, updated_at = now() WHERE instance_id = ?', [$instanceId]);
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }
    }

    // ------------------------------------------------------------------
    // P3 B (§23.153, operator Go 2026-12-06): the music sections ARE the
    // rows of the broadcast log; cc_episode_region keeps the spoken-word
    // sections and, per history row, what the log has no field for.
    // ------------------------------------------------------------------

    private static $historyLinkReady;

    /** Migration 0093: history_id / hidden on the sections, by_hand on the history rows. */
    public static function historyLinkReady(): bool
    {
        if (self::$historyLinkReady === null) {
            $n = self::regionsReady() ? Propel::getConnection()->query(
                "SELECT count(*) FROM information_schema.columns
                  WHERE table_schema = current_schema()
                    AND ((table_name = 'cc_episode_region' AND column_name = 'history_id')
                      OR (table_name = 'cc_episode_region' AND column_name = 'hidden')
                      OR (table_name = 'cc_playout_history' AND column_name = 'by_hand'))"
            )->fetchColumn() : 0;
            self::$historyLinkReady = ((int) $n === 3);
        }

        return self::$historyLinkReady;
    }

    /** The broadcast log keeps title and creator in 128 characters (cc_playout_history_metadata.value). */
    public const HISTORY_TEXT_MAX = 128;

    /**
     * The sections block of the dialog as the API computes it
     * (rastatime_api.archiving_regions.episode_sections - the code the
     * upload runs): reason, linked, offset, length, saved, sections,
     * log_words.  Null when the API did not answer.
     */
    public static function episodeSections(int $instanceId): ?array
    {
        $curl = curl_init(self::API_BASE . 'api/v2/archiving/episodes/' . $instanceId . '/sections');
        curl_setopt_array($curl, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15]);
        $body = curl_exec($curl);
        $status = (int) curl_getinfo($curl, CURLINFO_HTTP_CODE);
        curl_close($curl);
        $json = json_decode($body ?: 'null', true);
        if (!is_array($json) || !isset($json['sections']) || ($status !== 200 && $status !== 404)) {
            if (!self::historyLinkReady()) {
                // before migration 0093 (or before the API knows the route):
                // the free sections as in §23.149, read here
                return self::unlinkedSections($instanceId);
            }
            Logging::warn(sprintf('archiving: sections of episode %d - API answered %d', $instanceId, $status));

            return null;
        }

        return $json;
    }

    /** The saved free sections in the shape of episodeSections() (nothing linked to the log). */
    private static function unlinkedSections(int $instanceId): ?array
    {
        $ep = self::episode($instanceId);
        if ($ep === null) {
            return null;
        }
        $sections = array_map(static fn ($r) => $r + [
            'history_id' => null, 'hidden' => false, 'overlapped' => false,
            'raw_start' => null, 'raw_end' => null, 'origin' => '', 'own' => false,
        ], $ep['regions']);

        return [
            'reason' => $ep['recording_file_id'] === null ? 'no-recording' : '',
            'linked' => false,
            'offset' => 0.0,
            'starts_utc' => $ep['starts_utc'],
            'length' => $ep['recording_secs'] ?? $ep['slot_secs'],
            'saved' => $ep['regions_saved'],
            'sections' => $sections,
            'log_words' => [],
        ];
    }

    /**
     * Check the sections of a linked episode as the dialog posts them
     * against the log of the moment ($model = episodeSections()).  A row:
     * history_id (null = a free section), start, end, type, license, title,
     * author, description, hidden; a row of the log also times_changed,
     * text_changed and orig (raw_start, raw_end, title, author as the
     * dialog loaded them - a difference means someone changed the log in
     * the meantime).
     *
     * @param array $client ['offset' => float, 'linked' => bool] the dialog loaded
     *
     * @return array [array clean rows, null|string error]
     */
    public static function validateSections($rows, array $model, array $client, ?DateTime $now = null): array
    {
        $reload = _('The broadcast log of this episode was changed in the meantime - please close the dialog and open it again.');
        if (!is_array($rows)) {
            return [[], _('The sections could not be read - please reload the dialog.')];
        }
        if (count($rows) > self::REGIONS_MAX) {
            return [[], sprintf(_('At most %s sections.'), self::REGIONS_MAX)];
        }
        if (empty($model['linked']) || empty($client['linked'])
            || abs((float) $model['offset'] - (float) ($client['offset'] ?? 0)) > 0.0005) {
            return [[], $reload];
        }
        $now = $now ?? new DateTime('now', new DateTimeZone('UTC'));
        $origin = self::sectionOrigin($model);
        $length = (float) $model['length'];
        $current = [];
        foreach ($model['sections'] as $s) {
            if ($s['history_id'] !== null) {
                $current[(int) $s['history_id']] = $s;
            }
        }
        $licenses = self::licenseOptions();
        unset($licenses['']);
        $clean = [];
        $seen = [];
        foreach (array_values($rows) as $i => $r) {
            $n = $i + 1;
            if (!is_array($r) || !is_numeric($r['start'] ?? null) || !is_numeric($r['end'] ?? null)) {
                return [[], sprintf(_('Section %s: please enter start and end as minutes:seconds.'), $n)];
            }
            $hid = isset($r['history_id']) && $r['history_id'] !== null && $r['history_id'] !== '' ? (int) $r['history_id'] : null;
            $license = (string) ($r['license'] ?? '');
            if (!array_key_exists($license, $licenses)) {
                return [[], sprintf(_('Section %s: please choose a licence.'), $n)];
            }
            $description = trim((string) ($r['description'] ?? ''));
            if (mb_strlen($description) > 1000) {
                return [[], sprintf(_('Section %s: the description takes 1000 characters at most.'), $n)];
            }
            $title = trim((string) ($r['title'] ?? ''));
            $author = trim((string) ($r['author'] ?? ''));
            $start = round((float) $r['start'], 3);
            $end = round((float) $r['end'], 3);

            if ($hid !== null) {
                // a row of the broadcast log
                $cur = $current[$hid] ?? null;
                $orig = is_array($r['orig'] ?? null) ? $r['orig'] : [];
                if ($cur === null || isset($seen[$hid])
                    || !is_numeric($orig['raw_start'] ?? null) || !is_numeric($orig['raw_end'] ?? null)
                    || abs((float) $orig['raw_start'] - (float) $cur['raw_start']) > 0.0005
                    || abs((float) $orig['raw_end'] - (float) $cur['raw_end']) > 0.0005
                    || (string) ($orig['title'] ?? '') !== (string) $cur['title']
                    || (string) ($orig['author'] ?? '') !== (string) $cur['author']) {
                    return [[], $reload];
                }
                $seen[$hid] = true;
                $timesChanged = !empty($r['times_changed']);
                $textChanged = !empty($r['text_changed']);
                $hidden = !empty($r['hidden']);
                if ($timesChanged) {
                    if (empty($cur['own'])) {
                        return [[], sprintf(_('Section %s is an entry of another episode in the broadcast log - change its times there.'), $n)];
                    }
                    if ($start < 0 || $end <= $start) {
                        return [[], sprintf(_('Section %s: the end must come after the start.'), $n)];
                    }
                    if ($end > $length + 1) {
                        return [[], sprintf(_('Section %s ends after the recording.'), $n)];
                    }
                } else {
                    $start = (float) $cur['start'];
                    $end = (float) $cur['end'];
                }
                if ($textChanged) {
                    if (empty($cur['own']) || ($cur['origin'] ?? '') !== 'hand') {
                        return [[], sprintf(_('Section %s: title and creator come from the library file - change them in the library.'), $n)];
                    }
                    if ($title === '') {
                        return [[], sprintf(_('Section %s: a music section is an entry of the broadcast log - please enter its title.'), $n)];
                    }
                    if (mb_strlen($title) > self::HISTORY_TEXT_MAX || mb_strlen($author) > self::HISTORY_TEXT_MAX) {
                        return [[], sprintf(_('Section %s: the broadcast log takes title and creator in %s characters at most.'), $n, self::HISTORY_TEXT_MAX)];
                    }
                } else {
                    $title = (string) $cur['title'];
                    $author = (string) $cur['author'];
                }
                $clean[] = [
                    'history_id' => $hid, 'start' => $start, 'end' => $end, 'type' => 'music', 'license' => $license,
                    'title' => $title, 'author' => $author, 'description' => $description, 'hidden' => $hidden,
                    'times_changed' => $timesChanged, 'text_changed' => $textChanged,
                    // a title the next one overlaps almost completely is no chapter (and keeps its times)
                    'skip_overlap' => $hidden || (!$timesChanged && !empty($cur['overlapped'])),
                ];

                continue;
            }

            // a free section; a new music section becomes an entry of the broadcast log
            $type = (string) ($r['type'] ?? '');
            if (!array_key_exists($type, self::regionTypeOptions())) {
                return [[], sprintf(_('Section %s: unknown type.'), $n)];
            }
            if ($start < 0 || $end <= $start) {
                return [[], sprintf(_('Section %s: the end must come after the start.'), $n)];
            }
            if ($end > $length + 1) {
                return [[], sprintf(_('Section %s ends after the recording.'), $n)];
            }
            if ($type === 'music') {
                if ($title === '') {
                    return [[], sprintf(_('Section %s: a music section is an entry of the broadcast log - please enter its title.'), $n)];
                }
                if (mb_strlen($title) > self::HISTORY_TEXT_MAX || mb_strlen($author) > self::HISTORY_TEXT_MAX) {
                    return [[], sprintf(_('Section %s: the broadcast log takes title and creator in %s characters at most.'), $n, self::HISTORY_TEXT_MAX)];
                }
                if (self::sectionTime($origin, $start) > $now) {
                    return [[], sprintf(_('Section %s lies in the future - a music section becomes an entry of the broadcast log once it was played.'), $n)];
                }
            } elseif (mb_strlen($title) > 255 || mb_strlen($author) > 255) {
                return [[], sprintf(_('Section %s: title and creator take 255 characters at most.'), $n)];
            }
            $clean[] = [
                'history_id' => null, 'start' => $start, 'end' => $end, 'type' => $type, 'license' => $license,
                'title' => $title, 'author' => $author, 'description' => $description, 'hidden' => false,
                'times_changed' => false, 'text_changed' => false, 'skip_overlap' => false,
            ];
        }
        $visible = array_values(array_filter($clean, static fn ($c) => !$c['skip_overlap']));
        usort($visible, static fn ($a, $b) => [$a['start'], $a['end']] <=> [$b['start'], $b['end']]);
        for ($i = 1; $i < count($visible); ++$i) {
            if ($visible[$i]['start'] < $visible[$i - 1]['end'] - 0.0005) {
                return [[], sprintf(_('Sections overlap at %s.'), self::clock($visible[$i]['start']))];
            }
        }

        return [$clean, null];
    }

    /** UTC time of second 0 of the recording: the show's start plus "Record Start". */
    private static function sectionOrigin(array $model): DateTime
    {
        $d = new DateTime((string) $model['starts_utc'], new DateTimeZone('UTC'));
        $ms = (int) round((float) $model['offset'] * 1000);
        if ($ms !== 0) {
            $d->modify(($ms > 0 ? '+' : '-') . abs($ms) . ' milliseconds');
        }

        return $d;
    }

    private static function sectionTime(DateTime $origin, float $secs): DateTime
    {
        $d = clone $origin;
        $ms = (int) round($secs * 1000);
        if ($ms !== 0) {
            $d->modify(($ms > 0 ? '+' : '-') . abs($ms) . ' milliseconds');
        }

        return $d;
    }

    /**
     * Store checked sections of a linked episode (validateSections()) in one
     * transaction: changed times and texts into the rows of the broadcast
     * log, a new music section as a new log entry of this episode (typed in
     * by hand), the spoken-word sections and the marks of the log rows into
     * cc_episode_region.  A removed music section only gets the mark
     * "hidden" - its log entry stays.
     *
     * @return array [null|string error, array counts (times, texts, added)]
     */
    public static function saveEpisodeSections(int $instanceId, array $clean, array $model): array
    {
        $counts = ['times' => 0, 'texts' => 0, 'added' => 0];
        if (!self::historyLinkReady()) {
            return [_('The sections need the database migration 0093 first.'), $counts];
        }
        $origin = self::sectionOrigin($model);
        $fmt = static fn (DateTime $d) => $d->format('Y-m-d H:i:s.v');
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            if (!self::query('SELECT 1 FROM cc_show_instances WHERE id = ?', [$instanceId])) {
                $con->rollBack();

                return [_('The episode does not exist any more.'), $counts];
            }
            $overrides = [];
            $free = [];
            foreach ($clean as $r) {
                $hid = $r['history_id'];
                if ($hid !== null) {
                    if ($r['times_changed']) {
                        self::exec(
                            'UPDATE cc_playout_history SET starts = ?, ends = ? WHERE id = ? AND instance_id = ?',
                            [$fmt(self::sectionTime($origin, $r['start'])), $fmt(self::sectionTime($origin, $r['end'])), $hid, $instanceId]
                        );
                        ++$counts['times'];
                    }
                    if ($r['text_changed']) {
                        self::setHistoryText($hid, $r['title'], $r['author']);
                        ++$counts['texts'];
                    }
                } elseif ($r['type'] === 'music') {
                    $hid = (int) self::query(
                        'INSERT INTO cc_playout_history (starts, ends, instance_id, by_hand) VALUES (?, ?, ?, TRUE) RETURNING id',
                        [$fmt(self::sectionTime($origin, $r['start'])), $fmt(self::sectionTime($origin, $r['end'])), $instanceId]
                    )[0]['id'];
                    self::setHistoryText($hid, $r['title'], $r['author']);
                    ++$counts['added'];
                } else {
                    $free[] = $r;

                    continue;
                }
                if ($r['hidden'] || $r['license'] !== 'copyright' || $r['description'] !== '') {
                    $overrides[$hid] = $r;
                }
            }
            self::exec('DELETE FROM cc_episode_region WHERE instance_id = ?', [$instanceId]);
            $pos = 0;
            usort($free, static fn ($a, $b) => [$a['start'], $a['end']] <=> [$b['start'], $b['end']]);
            foreach ($free as $r) {
                self::exec(
                    'INSERT INTO cc_episode_region (instance_id, position, start_sec, end_sec, type, license, title, author, description)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
                    [$instanceId, $pos++, $r['start'], $r['end'], $r['type'], $r['license'], $r['title'], $r['author'], $r['description']]
                );
            }
            foreach ($overrides as $hid => $r) {
                self::exec(
                    'INSERT INTO cc_episode_region (instance_id, position, history_id, hidden, type, license, description)
                     VALUES (?, ?, ?, ?, ?, ?, ?)',
                    [$instanceId, $pos++, $hid, $r['hidden'] ? 't' : 'f', 'music', $r['license'], $r['description']]
                );
            }
            self::exec(
                'INSERT INTO cc_episode (instance_id, regions_saved_at, updated_at) VALUES (?, now(), now())
                 ON CONFLICT (instance_id) DO UPDATE SET regions_saved_at = now(), updated_at = now()',
                [$instanceId]
            );
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }

        return [null, $counts];
    }

    /** Title and creator of a log row without a file (cc_playout_history_metadata), as the history editor keeps them. */
    private static function setHistoryText(int $historyId, string $title, string $author): void
    {
        foreach (['track_title' => $title, 'artist_name' => $author] as $key => $value) {
            $value = mb_substr($value, 0, self::HISTORY_TEXT_MAX);
            if (!self::exec('UPDATE cc_playout_history_metadata SET value = ? WHERE history_id = ? AND key = ?', [$value, $historyId, $key])) {
                self::exec('INSERT INTO cc_playout_history_metadata (history_id, key, value) VALUES (?, ?, ?)', [$historyId, $key, $value]);
            }
        }
    }

    /** The Django API on this machine (as Application_Model_Linein). */
    private const API_BASE = 'http://localhost:8765/';

    /**
     * The sections the broadcast log gives for the episode (the API computes
     * them - the same code the automatic upload runs).
     *
     * @return array [array sections, string reason ('' = ok, a code, or 'api' when the API did not answer)]
     */
    public static function logRegions(int $instanceId): array
    {
        $curl = curl_init(self::API_BASE . 'api/v2/archiving/episodes/' . $instanceId . '/log-regions');
        curl_setopt_array($curl, [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15]);
        $body = curl_exec($curl);
        $status = (int) curl_getinfo($curl, CURLINFO_HTTP_CODE);
        curl_close($curl);
        $json = json_decode($body ?: 'null', true);
        if (!is_array($json) || !isset($json['regions']) || ($status !== 200 && $status !== 404)) {
            Logging::warn(sprintf('archiving: log regions of episode %d - API answered %d', $instanceId, $status));

            return [[], 'api'];
        }

        return [(array) $json['regions'], (string) ($json['reason'] ?? '')];
    }

    /** "Y-m-d H:i" in station time for a UTC timestamp string from the database. */
    public static function utcToLocal(string $utc): string
    {
        $d = new DateTime($utc, new DateTimeZone('UTC'));
        $d->setTimezone(new DateTimeZone(Application_Model_Preference::GetTimezone()));

        return $d->format('Y-m-d H:i');
    }

    /** Minutes between the end of an episode and its automatic upload (Settings → Archiving). */
    public static function autoDelayMin(): int
    {
        $v = self::pref('cba_auto_delay_min');

        return $v === null || !is_numeric($v) ? 30 : max(0, min(1440, (int) $v));
    }

    public static function setAutoDelayMin(int $minutes): void
    {
        $minutes = (string) max(0, min(1440, $minutes));
        if (!self::exec('UPDATE cc_pref SET valstr = ? WHERE keystr = ? AND subjid IS NULL', [$minutes, 'cba_auto_delay_min'])) {
            self::exec('INSERT INTO cc_pref (keystr, valstr) VALUES (?, ?)', ['cba_auto_delay_min', $minutes]);
        }
    }

    /**
     * Archiving stage 3: what the automatic run does with this episode, for
     * the episode dialog (the rules of rastatime_worker/archive_auto.py).
     * state: off | archived | job | never | excluded | before | scheduled | waiting;
     * scheduled: due_local; waiting: until_local and short_recording ("12 / 60" minutes).
     */
    public static function autoState(array $ep): array
    {
        $show = $ep['show_settings'];
        if (!$show['auto_archive'] || $show['auto_since'] === null) {
            return ['state' => 'off'];
        }
        if ($ep['cba_post_id']) {
            return ['state' => 'archived'];
        }
        if ($ep['job']) {
            return ['state' => 'job', 'trigger' => $ep['job']['trigger']];
        }
        if ($ep['rebroadcast'] || $ep['repeat_show']) {
            return ['state' => 'never'];
        }
        if ($ep['no_archive']) {
            return ['state' => 'excluded'];
        }
        $ends = strtotime($ep['ends_utc'] . ' UTC');
        if ($ends < strtotime($show['auto_since'] . ' UTC')) {
            return ['state' => 'before'];
        }
        $due = $ends + 60 * self::autoDelayMin();
        if (time() < $due) {
            return ['state' => 'scheduled', 'due_local' => self::utcToLocal(gmdate('Y-m-d H:i:s', $due))];
        }
        $short = null;
        if ($ep['recording_file_id']) {
            $secs = (float) (self::query('SELECT EXTRACT(EPOCH FROM length) AS s FROM cc_files WHERE id = ?', [$ep['recording_file_id']])[0]['s'] ?? 0);
            $slot = $ends - strtotime($ep['starts_utc'] . ' UTC');
            if ($slot > 0 && $secs < 0.5 * $slot) {
                $short = round($secs / 60) . ' / ' . round($slot / 60);
            }
        }

        return [
            'state' => 'waiting',
            'until_local' => self::utcToLocal(gmdate('Y-m-d H:i:s', $due + 86400)),
            'short_recording' => $short,
        ];
    }

    /** The newest upload job of an instance (or null), with the file name it sends. */
    public static function latestJob(int $instanceId): ?array
    {
        if (!self::tablesReady()) {
            return null;
        }
        $row = self::query(
            "SELECT j.id, j.status, j.trigger, j.attempts, j.last_error, j.post_id, j.bytes_total, j.bytes_sent, j.file_id,
                    to_char(j.created_at AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS created_utc,
                    to_char(j.next_attempt_at AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS next_attempt_utc,
                    to_char(j.finished_at AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS finished_utc,
                    f.track_title, f.artist_name,
                    to_jsonb(j) ->> 'regions_sent' AS regions_sent, to_jsonb(j) ->> 'regions_source' AS regions_source
               FROM cc_cba_upload j LEFT JOIN cc_files f ON f.id = j.file_id
              WHERE j.instance_id = ? ORDER BY j.id DESC LIMIT 1",
            [$instanceId]
        );

        return $row ? $row[0] : null;
    }

    /**
     * Store the episode dialog (all fields optional).
     *
     * @return null|string error message
     */
    public static function saveEpisode(int $instanceId, array $data): ?string
    {
        if (!self::tablesReady()) {
            return _('The archiving tables are missing - run the database migrations 0074 and 0075 first.');
        }
        $title = trim((string) ($data['title'] ?? ''));
        $teaser = trim((string) ($data['teaser'] ?? ''));
        $caption = trim((string) ($data['image_caption'] ?? ''));
        $license = trim((string) ($data['image_license'] ?? ''));
        // RASTATIME 2026-11-10 - the guests live in the People Involved
        // dialog now (saveEpisodeGuests); kept as they are unless posted.
        $hasParticipants = array_key_exists('participants', $data);
        $participants = trim((string) ($data['participants'] ?? ''));
        $description = trim((string) ($data['description'] ?? ''));
        $production = trim((string) ($data['production_date'] ?? ''));
        if (mb_strlen($title) > 255) {
            return _('The title takes 255 characters at most.');
        }
        if (mb_strlen($caption) > 500) {
            return _('The image caption takes 500 characters at most.');
        }
        if ($production !== '') {
            $d = DateTime::createFromFormat('!Y-m-d', $production);
            if (!$d || $d->format('Y-m-d') !== $production) {
                return _('Please enter the production date as YYYY-MM-DD, or leave it empty.');
            }
        }
        if (mb_strlen($teaser) > 2048) {
            return _('The teaser is too long (2048 characters at most).');
        }
        if (mb_strlen($description) > 8192) {
            return _('The description is too long (8192 characters at most).');
        }
        if (!array_key_exists($license, self::licenseOptions())) {
            return _('Unknown licence.');
        }
        if ($participants !== '' && (!ctype_digit($participants) || (int) $participants > 999)) {
            return _('Please enter a whole number between 0 and 999.');
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            if (!self::exec('UPDATE cc_show_instances SET description = ? WHERE id = ?', [$description === '' ? null : $description, $instanceId])) {
                $con->rollBack();

                return _('The episode does not exist any more.');
            }
            self::exec(
                'INSERT INTO cc_episode (instance_id, title, teaser, image_license, image_caption, participants,
                                         production_date, no_archive, updated_at)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, now())
                 ON CONFLICT (instance_id) DO UPDATE SET
                        title = EXCLUDED.title, teaser = EXCLUDED.teaser, image_license = EXCLUDED.image_license,
                        image_caption = EXCLUDED.image_caption, '
                        . ($hasParticipants ? 'participants = EXCLUDED.participants, ' : '') . '
                        production_date = EXCLUDED.production_date, no_archive = EXCLUDED.no_archive, updated_at = now()',
                [
                    $instanceId,
                    $title === '' ? null : $title,
                    $teaser === '' ? null : $teaser,
                    $license === '' ? null : $license,
                    $caption === '' ? null : $caption,
                    $participants === '' ? null : (int) $participants,
                    $production === '' ? null : $production,
                    empty($data['no_archive']) ? 'f' : 't',
                ]
            );
            // §23.149 - "Remove copyrighted music from download and RSS"
            if (self::regionsReady() && array_key_exists('remove_copyright', $data)) {
                self::exec(
                    'UPDATE cc_episode SET remove_copyright = ? WHERE instance_id = ?',
                    [empty($data['remove_copyright']) ? 'f' : 't', $instanceId]
                );
            }
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }

        return null;
    }

    /**
     * RASTATIME 2026-11-10 - the guests of one episode (People Involved
     * dialog); only cc_episode.participants is written, the other episode
     * fields stay.  Empty = no guests.
     */
    public static function saveEpisodeGuests(int $instanceId, string $participants): ?string
    {
        if (!self::tablesReady()) {
            return _('The archiving tables are missing - run the database migrations 0074 and 0075 first.');
        }
        $participants = trim($participants);
        if ($participants !== '' && (!ctype_digit($participants) || (int) $participants > 999)) {
            return _('Please enter a whole number between 0 and 999.');
        }
        $exists = self::query('SELECT 1 FROM cc_show_instances WHERE id = ?', [$instanceId]);
        if (!$exists) {
            return _('The episode does not exist any more.');
        }
        self::exec(
            'INSERT INTO cc_episode (instance_id, participants, updated_at) VALUES (?, ?, now())
             ON CONFLICT (instance_id) DO UPDATE SET participants = EXCLUDED.participants, updated_at = now()',
            [$instanceId, $participants === '' ? null : (int) $participants]
        );

        return null;
    }

    /**
     * RASTATIME 2026-12-02 - the People Involved dialog (§23.143): the guests
     * of the episode and, from admins and program managers, the values of
     * its show - own production, hosts involved, host names - also after the
     * show ended (Edit Show is only offered on episodes that have not
     * ended).  They belong to the show: a change applies to all its
     * episodes.  Everything is checked before anything is written.
     *
     * @param ?array $show null = only the guests; otherwise "hosts" (string,
     *                     empty = no value), optional "own_production" (bool)
     *                     and "host_names" (JSON list, null = leave alone)
     */
    public static function saveEpisodePeople(int $instanceId, string $guests, ?array $show): ?string
    {
        if (!self::tablesReady()) {
            return _('The archiving tables are missing - run the database migrations 0074 and 0075 first.');
        }
        $guests = trim($guests);
        if ($guests !== '' && (!ctype_digit($guests) || (int) $guests > 999)) {
            return _('Guests involved') . ': ' . _('Please enter a whole number between 0 and 999.');
        }
        $showId = (int) (self::query('SELECT show_id FROM cc_show_instances WHERE id = ?', [$instanceId])[0]['show_id'] ?? 0);
        if (!$showId) {
            return _('The episode does not exist any more.');
        }
        if ($show !== null) {
            $hosts = trim((string) ($show['hosts'] ?? ''));
            if ($hosts !== '' && !preg_match('/^\d{1,3}$/', $hosts)) {
                return _('Hosts involved:') . ' ' . _('Please enter a whole number between 0 and 999.');
            }
            $names = $show['host_names'] ?? null;
            $withNames = $names !== null && self::peopleReady();
            if ($withNames && ($error = self::parseNames($names)[1]) !== null) {
                return $error;
            }
            if (array_key_exists('own_production', $show)) {
                Application_Service_YearlyReportService::setOwnProduction($showId, (bool) $show['own_production']);
            }
            // the same order as Edit Show (ScheduleController::saveArchiving):
            // with names, "Hosts involved" becomes their count
            self::saveParticipants($showId, $hosts);
            if ($withNames) {
                self::saveShowPeople($showId, $names);
            }
            Logging::info(sprintf(
                'People Involved: show %d set from episode %d - own production %s, hosts involved %s, %s',
                $showId,
                $instanceId,
                array_key_exists('own_production', $show) ? ($show['own_production'] ? 'yes' : 'no') : 'unchanged',
                $hosts === '' ? 'none' : $hosts,
                $withNames ? count(self::showPeople($showId)) . ' host names' : 'host names unchanged'
            ));
        }

        return self::saveEpisodeGuests($instanceId, $guests);
    }

    /** Absolute path of the episode image, null when there is none (or the file is gone). */
    public static function episodeImageFile(int $instanceId): ?string
    {
        if (!self::tablesReady()) {
            return null;
        }
        $rel = self::query('SELECT image_path FROM cc_episode WHERE instance_id = ?', [$instanceId])[0]['image_path'] ?? null;
        if (!$rel) {
            return null;
        }
        $abs = Application_Common_Storage::toAbsolute($rel);

        return is_file($abs) ? $abs : null;
    }

    /**
     * Take an uploaded JPG/PNG as the episode image, replacing an earlier one.
     *
     * @return null|string error message
     */
    public static function setEpisodeImage(int $instanceId, string $tmpPath, int $size): ?string
    {
        if (!self::tablesReady()) {
            return _('The archiving tables are missing - run the database migrations 0074 and 0075 first.');
        }
        if (!self::query('SELECT 1 FROM cc_show_instances WHERE id = ?', [$instanceId])) {
            return _('The episode does not exist any more.');
        }
        if ($size <= 0 || $size > self::EPISODE_IMAGE_MAX_BYTES) {
            return _('The image must not be larger than 10 MB.');
        }
        $mime = (string) finfo_file(finfo_open(), $tmpPath, FILEINFO_MIME_TYPE);
        $ext = self::IMAGE_TYPES[$mime] ?? null;
        if ($ext === null) {
            return _('Please choose a JPG or PNG image.');
        }
        Application_Common_Storage::assertNotMoving();
        $dir = rtrim(Application_Common_Storage::root(), '/\\') . '/imported/episode-images/' . $instanceId;
        if (!is_dir($dir) && !mkdir($dir, 0777, true)) {
            return _('The image folder could not be created.');
        }
        $target = $dir . '/' . date('YmdHis') . '-' . bin2hex(random_bytes(4)) . '.' . $ext;
        if (!move_uploaded_file($tmpPath, $target) && !rename($tmpPath, $target)) {
            return _('The image could not be stored.');
        }
        $old = self::episodeImageFile($instanceId);
        self::exec(
            'INSERT INTO cc_episode (instance_id, image_path, updated_at) VALUES (?, ?, now())
             ON CONFLICT (instance_id) DO UPDATE SET image_path = EXCLUDED.image_path, updated_at = now()',
            [$instanceId, Application_Common_Storage::toRelative($target)]
        );
        if ($old !== null && realpath($old) !== realpath($target)) {
            @unlink($old);
        }

        return null;
    }

    public static function removeEpisodeImage(int $instanceId): void
    {
        $old = self::episodeImageFile($instanceId);
        if (self::tablesReady()) {
            self::exec('UPDATE cc_episode SET image_path = NULL, updated_at = now() WHERE instance_id = ?', [$instanceId]);
        }
        if ($old !== null) {
            @unlink($old);
        }
    }

    /**
     * "Edit Instance" makes a new instance and hides the original
     * (ShowService::editRepeatingShowInstance); the episode data and the
     * archive jobs follow it.
     */
    public static function moveEpisode(int $fromInstanceId, int $toInstanceId): void
    {
        if (!self::tablesReady() || $fromInstanceId === $toInstanceId) {
            return;
        }
        self::exec(
            'UPDATE cc_episode SET instance_id = ? WHERE instance_id = ?
                AND NOT EXISTS (SELECT 1 FROM cc_episode WHERE instance_id = ?)',
            [$toInstanceId, $fromInstanceId, $toInstanceId]
        );
        self::exec('UPDATE cc_cba_upload SET instance_id = ? WHERE instance_id = ?', [$toInstanceId, $fromInstanceId]);
        if (self::regionsReady()) {
            self::exec(
                'UPDATE cc_episode_region SET instance_id = ? WHERE instance_id = ?
                    AND NOT EXISTS (SELECT 1 FROM cc_episode_region WHERE instance_id = ?)',
                [$toInstanceId, $fromInstanceId, $toInstanceId]
            );
        }
    }

    // ------------------------------------------------------------------
    // CBA accounts (Settings → Archiving, admins only)
    // ------------------------------------------------------------------

    /** All accounts without their password; has_password tells whether one is set. */
    public static function accounts(): array
    {
        if (!self::tablesReady()) {
            return [];
        }

        return self::query(
            "SELECT a.id, a.label, a.username, (a.app_password <> '') AS has_password,
                    (SELECT count(*) FROM cc_show_archiving s WHERE s.cba_account_id = a.id) AS shows
               FROM cc_cba_account a ORDER BY lower(a.label), a.id"
        );
    }

    public static function accountOptions(): array
    {
        $options = [0 => _('- none -')];
        foreach (self::accounts() as $a) {
            $options[(int) $a['id']] = $a['label'] . ' (' . $a['username'] . ')';
        }

        return $options;
    }

    /**
     * Create (id 0) or update an account.  An empty $password keeps the
     * stored one (the field is write-only); a new account needs one.
     *
     * @return array [int id, ?string error]
     */
    public static function saveAccount(int $id, string $label, string $username, string $password): array
    {
        $label = trim($label);
        $username = trim($username);
        $password = trim($password);
        if ($label === '' || $username === '') {
            return [0, _('Please enter a label and the CBA user name.')];
        }
        if (mb_strlen($label) > 255 || mb_strlen($username) > 255 || mb_strlen($password) > 255) {
            return [0, _('Label, user name and password take 255 characters at most.')];
        }
        if ($id > 0) {
            $n = $password === ''
                ? self::exec('UPDATE cc_cba_account SET label = ?, username = ?, updated_at = now() WHERE id = ?', [$label, $username, $id])
                : self::exec('UPDATE cc_cba_account SET label = ?, username = ?, app_password = ?, updated_at = now() WHERE id = ?',
                    [$label, $username, $password, $id]);

            return $n ? [$id, null] : [0, _('The account does not exist any more.')];
        }
        if ($password === '') {
            return [0, _('Please enter the application password of the CBA user.')];
        }
        $row = self::query('INSERT INTO cc_cba_account (label, username, app_password) VALUES (?, ?, ?) RETURNING id',
            [$label, $username, $password]);

        return [(int) $row[0]['id'], null];
    }

    public static function deleteAccount(int $id): bool
    {
        return self::exec('DELETE FROM cc_cba_account WHERE id = ?', [$id]) > 0;
    }

    /**
     * Ask cba.media who the stored credentials belong to (GET
     * wp/v2/users/me, HTTP Basic).  Nothing is uploaded.
     *
     * @return array [bool ok, string message]
     */
    public static function testAccount(int $id): array
    {
        $acc = self::query('SELECT username, app_password FROM cc_cba_account WHERE id = ?', [$id])[0] ?? null;
        if (!$acc) {
            return [false, _('The account does not exist any more.')];
        }
        if ($acc['app_password'] === '') {
            return [false, _('No application password is stored for this account.')];
        }
        $ch = curl_init(self::CBA_BASE . 'wp/v2/users/me?context=edit&_fields=name,slug,roles');
        curl_setopt_array($ch, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_USERPWD => $acc['username'] . ':' . $acc['app_password'],
            CURLOPT_HTTPAUTH => CURLAUTH_BASIC,
            CURLOPT_CONNECTTIMEOUT => 10,
            CURLOPT_TIMEOUT => 20,
            CURLOPT_USERAGENT => 'RASTATIME',
        ]);
        $body = curl_exec($ch);
        $code = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        $err = curl_error($ch);
        curl_close($ch);
        if ($body === false) {
            return [false, sprintf(_('cba.media could not be reached: %s'), $err)];
        }
        $json = json_decode((string) $body, true);
        if ($code === 401 || $code === 403) {
            return [false, _('cba.media refused the user name or the application password.')];
        }
        if ($code !== 200 || !is_array($json)) {
            return [false, sprintf(_('cba.media answered with HTTP %d.'), $code)];
        }
        $roles = isset($json['roles']) && is_array($json['roles']) ? $json['roles'] : [];
        // the API description writes "stationmanager", cba.media answers "station_manager"
        $plain = array_map(fn ($r) => str_replace(['_', '-'], '', strtolower((string) $r)), $roles);
        $allowed = array_intersect($plain, ['administrator', 'admin', 'author', 'podcaster', 'stationmanager', 'channelmanager']);
        $who = (string) ($json['name'] ?? $json['slug'] ?? $acc['username']);
        if ($roles && !$allowed) {
            return [false, sprintf(_('Signed in as %s, but the role (%s) may not upload.'), $who, implode(', ', $roles))];
        }

        return [true, sprintf(_('Signed in as %s.'), $who) . ($roles ? ' (' . implode(', ', $roles) . ')' : '')];
    }

    public const CBA_BASE = 'https://cba.media/wp-json/';

    /** A station-wide cc_pref value (the worker writes cba_categories_json the same way). */
    private static function pref(string $key): ?string
    {
        $row = self::query('SELECT valstr FROM cc_pref WHERE keystr = ? AND subjid IS NULL ORDER BY id LIMIT 1', [$key]);

        return $row ? $row[0]['valstr'] : null;
    }

    /** Upload bandwidth limit in kbit/s (Settings → Archiving). */
    public static function uploadKbit(): int
    {
        $v = (int) self::pref('cba_upload_kbit');

        return $v > 0 ? $v : 4000;
    }

    public static function setUploadKbit(int $kbit): void
    {
        $v = (string) max(256, min(1000000, $kbit));
        if (!self::exec('UPDATE cc_pref SET valstr = ? WHERE keystr = ? AND subjid IS NULL', [$v, 'cba_upload_kbit'])) {
            self::exec('INSERT INTO cc_pref (keystr, valstr) VALUES (?, ?)', ['cba_upload_kbit', $v]);
        }
    }

    /**
     * RASTATIME 2026-11-24 - the link mail (Settings → Archiving → "Link by
     * e-mail", operator Go 2026-11-24): after a finished upload the
     * background service e-mails the link of the new post to every active
     * producer of the show with an address (rastatime_worker/archive_jobs.py
     * send_link_mail - its defaults are the same texts).  Off by default.
     */
    public const LINK_MAIL_DEFAULTS = [
        'subject' => '{show}: the episode of {date} is online',
        'body' => "Hello {name},\n\nthe episode \"{title}\" of {show} ({date} {time}) is now online on cba.media:\n\n{link}\n\n{station}",
        'private' => 'Note: the post is private - the link works only when logged in with the CBA account of the show.',
    ];

    /** @return array enabled (bool), subject, body, private - the texts with the defaults filled in */
    public static function linkMail(): array
    {
        $v = fn (string $k) => trim((string) self::pref('cba_link_mail_' . $k));
        $out = ['enabled' => in_array(strtolower($v('enabled')), ['1', 'true', 't', 'on'], true)];
        foreach (self::LINK_MAIL_DEFAULTS as $k => $default) {
            $out[$k] = $v($k) !== '' ? $v($k) : $default;
        }

        return $out;
    }

    public static function setLinkMail(bool $enabled, string $subject, string $body, string $private): void
    {
        self::setPref('cba_link_mail_enabled', $enabled ? 'true' : 'false');
        $texts = [
            'subject' => mb_substr(trim(preg_replace('/\s+/u', ' ', $subject)), 0, 200),
            'body' => mb_substr(trim(str_replace(["\r\n", "\r"], "\n", $body)), 0, 5000),
            'private' => mb_substr(trim(str_replace(["\r\n", "\r"], "\n", $private)), 0, 1000),
        ];
        foreach ($texts as $k => $text) {
            // the default is stored empty, so a better default later reaches it
            self::setPref('cba_link_mail_' . $k, $text === self::LINK_MAIL_DEFAULTS[$k] ? '' : $text);
        }
    }

    /** True when Settings → Alerts has an SMTP server and a sender - the link mail needs both. */
    public static function mailServerReady(): bool
    {
        return trim((string) self::pref('alerts_smtp_host')) !== '' && trim((string) self::pref('alerts_mail_from')) !== '';
    }

    private static function setPref(string $key, string $value): void
    {
        if (!self::exec('UPDATE cc_pref SET valstr = ? WHERE keystr = ? AND subjid IS NULL', [$value, $key])) {
            self::exec('INSERT INTO cc_pref (keystr, valstr) VALUES (?, ?)', [$key, $value]);
        }
    }

    /**
     * CBA topics (categories) as id => "Parent › Child", from the list the
     * worker fetches once a day (cc_pref cba_categories_json); empty when
     * it has not run yet - the form then offers the number field.
     */
    public static function categoryOptions(): array
    {
        $list = json_decode((string) self::pref('cba_categories_json'), true);
        if (!is_array($list) || !$list) {
            return [];
        }
        $names = [];
        foreach ($list as $c) {
            $names[(int) $c['id']] = (string) $c['name'];
        }
        $options = [];
        foreach ($list as $c) {
            $parent = (int) ($c['parent'] ?? 0);
            $options[(int) $c['id']] = ($parent && isset($names[$parent]) ? $names[$parent] . ' › ' : '') . $c['name'];
        }
        asort($options, SORT_NATURAL | SORT_FLAG_CASE);

        return $options;
    }

    // ------------------------------------------------------------------
    // Archive online (episode dialog, stage 2; the upload runs in RASTATIME-WORKER)
    // ------------------------------------------------------------------

    /**
     * Library files the dialog may send instead of the recording (formats
     * the CBA takes).  $ownerId: since 2026-12-06 (§23.149) hosts archive
     * too - they see only the files they own.
     */
    public static function archiveFileSearch(string $q, ?int $ownerId = null): array
    {
        $q = trim($q);
        if (mb_strlen($q) < 2) {
            return [];
        }
        $like = '%' . str_replace(['\\', '%', '_'], ['\\\\', '\\%', '\\_'], $q) . '%';
        $params = [$like, $like];
        $own = '';
        if ($ownerId !== null) {
            $own = ' AND owner_id = ?';
            $params[] = $ownerId;
        }

        return self::query(
            "SELECT id, track_title, artist_name, length, lower(substring(filepath from '\\.([^.\\\\/]+)$')) AS ext
               FROM cc_files
              WHERE file_exists AND import_status = 0 AND hidden = FALSE
                AND lower(substring(filepath from '\\.([^.\\\\/]+)$')) IN ('mp3', 'ogg', 'opus')
                AND (track_title ILIKE ? OR artist_name ILIKE ?)" . $own . "
              ORDER BY id DESC LIMIT 30",
            $params
        );
    }

    /** Whether a library file belongs to the user (hosts may archive their own files only). */
    public static function fileOwnedBy(int $fileId, int $userId): bool
    {
        return (bool) self::query('SELECT 1 FROM cc_files WHERE id = ? AND owner_id = ?', [$fileId, $userId]);
    }

    /**
     * Why an instance cannot be archived right now (empty = it can).
     * $fileId 0 = the recording of the instance.  The worker checks again
     * before it sends anything.
     */
    public static function precheck(int $instanceId, int $fileId = 0): array
    {
        $ep = self::episode($instanceId);
        if ($ep === null) {
            return [_('The episode does not exist any more.')];
        }
        $missing = [];
        if (!$ep['aired']) {
            $missing[] = _('The episode has not aired yet.');
        }
        if ($ep['cba_post_id']) {
            $missing[] = _('The episode is archived already.');
        }
        $missing = array_merge($missing, self::showProblems($ep['show_settings']));
        // no description on the episode or the show: the show name is the text (operator 2026-11-03)
        $production = $ep['production_date'] !== '' ? $ep['production_date'] : $ep['broadcast_date'];
        $tz = new DateTimeZone(Application_Model_Preference::GetTimezone());
        if ($production > (new DateTime('now', $tz))->format('Y-m-d')) {
            $missing[] = _('The production date lies in the future.');
        }
        $fid = $fileId > 0 ? $fileId : (int) $ep['recording_file_id'];
        if ($fid <= 0) {
            $missing[] = _('There is no recording of this episode in the library - choose a library file.');
        } else {
            $f = self::query('SELECT filepath, file_exists, import_status FROM cc_files WHERE id = ?', [$fid])[0] ?? null;
            $ext = $f ? strtolower(pathinfo((string) $f['filepath'], PATHINFO_EXTENSION)) : '';
            if (!$f || !$f['file_exists'] || (int) $f['import_status'] !== 0) {
                $missing[] = _('The audio file is missing or not imported yet.');
            } elseif (!in_array($ext, self::AUDIO_EXTENSIONS, true)) {
                $missing[] = sprintf(_('The CBA takes MP3, OGG and Opus, not %s.'), strtoupper($ext));
            }
        }

        return $missing;
    }

    /** What the show's archiving settings lack for any upload (showSettings() array). */
    public static function showProblems(array $show): array
    {
        $missing = [];
        if (!$show['cba_account_id']) {
            $missing[] = _('The show has no CBA account (Edit Show → Archiving).');
        } elseif (!(self::query("SELECT app_password <> '' AS ok FROM cc_cba_account WHERE id = ?", [$show['cba_account_id']])[0]['ok'] ?? false)) {
            $missing[] = _('The CBA account of the show has no application password (Settings → Archiving).');
        }
        if (!$show['category_id']) {
            $missing[] = _('The show has no CBA topic (Edit Show → Archiving).');
        }
        if ($show['languages'] === '') {
            $missing[] = _('The show has no language (Edit Show → Archiving).');
        }
        // without a licence the CBA would publish under CC BY (its default)
        if ($show['license'] === '') {
            $missing[] = _('The show has no licence (Edit Show → Archiving).');
        }

        return $missing;
    }

    /**
     * Queue an upload (manual: admins and program managers; the controller
     * checks the role).  At most one open job per instance (unique index).
     *
     * @return array [int job id, string[] reasons when refused]
     */
    public static function enqueueUpload(int $instanceId, int $fileId, int $userId, string $trigger = 'manual'): array
    {
        if (!self::tablesReady()) {
            return [0, [_('The archiving tables are missing - run the database migrations 0074 and 0075 first.')]];
        }
        $missing = self::precheck($instanceId, $fileId);
        if ($missing) {
            return [0, $missing];
        }
        if (self::query("SELECT 1 FROM cc_cba_upload WHERE instance_id = ? AND status IN ('queued', 'running')", [$instanceId])) {
            return [0, [_('An upload of this episode is already waiting or running.')]];
        }
        $fid = $fileId > 0 ? $fileId : (int) self::episode($instanceId)['recording_file_id'];
        $row = self::query(
            'INSERT INTO cc_cba_upload (instance_id, file_id, trigger, requested_by) VALUES (?, ?, ?, ?) RETURNING id',
            [$instanceId, $fid, $trigger === 'auto' ? 'auto' : 'manual', $userId > 0 ? $userId : null]
        );

        return [(int) $row[0]['id'], []];
    }

    /**
     * Link the episode to a post that exists on cba.media already (number
     * or address), or remove the link with an empty value.
     *
     * @return null|string error
     */
    public static function linkPost(int $instanceId, string $value): ?string
    {
        if (!self::tablesReady()) {
            return _('The archiving tables are missing - run the database migrations 0074 and 0075 first.');
        }
        $value = trim($value);
        $postId = null;
        if ($value !== '') {
            if (preg_match('/^\d+$/', $value)) {
                $postId = (int) $value;
            } elseif (preg_match('/[?&]p=(\d+)/', $value, $m)) {
                $postId = (int) $m[1];
            } else {
                return _('Please enter the number of the post (or an address with ?p=<number>).');
            }
        }
        if (!self::query('SELECT 1 FROM cc_show_instances WHERE id = ?', [$instanceId])) {
            return _('The episode does not exist any more.');
        }
        self::exec(
            'INSERT INTO cc_episode (instance_id, cba_post_id, cba_archived_at, updated_at) VALUES (?, ?, ?, now())
             ON CONFLICT (instance_id) DO UPDATE SET cba_post_id = EXCLUDED.cba_post_id,
                    cba_archived_at = EXCLUDED.cba_archived_at, updated_at = now()',
            [$instanceId, $postId, $postId ? gmdate('Y-m-d H:i:s') . '+00' : null]
        );

        return null;
    }

    // ------------------------------------------------------------------
    // Archive status (Analytics → Archive Status, operator go 2026-11-04)
    // ------------------------------------------------------------------

    /** Status filter of the history; "open" = queued or running. */
    public const JOB_STATUSES = ['open', 'done', 'failed', 'unclear', 'skipped', 'cancelled'];

    private const JOB_SELECT = "SELECT j.id, j.instance_id, j.status, j.trigger, j.attempts, j.last_error, j.post_id,
                    j.bytes_total, j.bytes_sent, (to_jsonb(j) ->> 'link_mail_note') AS link_mail_note,
                    to_char(j.created_at AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS created_utc,
                    to_char(j.next_attempt_at AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS next_attempt_utc,
                    to_char(j.finished_at AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS finished_utc,
                    EXTRACT(EPOCH FROM (j.finished_at - j.started_at)) AS secs,
                    si.starts AS starts_utc, s.name AS show_name, f.track_title, f.artist_name, u.login
               FROM cc_cba_upload j
               JOIN cc_show_instances si ON si.id = j.instance_id
               JOIN cc_show s ON s.id = si.show_id
               LEFT JOIN cc_files f ON f.id = j.file_id
               LEFT JOIN cc_subjs u ON u.id = j.requested_by";

    private static function jobRow(array $r): array
    {
        $local = fn ($utc) => $utc ? self::utcToLocal($utc) : '';
        $total = (int) $r['bytes_total'];

        return [
            'id' => (int) $r['id'],
            'instance_id' => (int) $r['instance_id'],
            'status' => (string) $r['status'],
            'trigger' => (string) $r['trigger'],
            'attempts' => (int) $r['attempts'],
            'error' => (string) $r['last_error'],
            // 2026-11-24 the link mail (migration 0090; empty before it ran)
            'mail_note' => (string) ($r['link_mail_note'] ?? ''),
            'post_id' => $r['post_id'] === null ? null : (int) $r['post_id'],
            'bytes_total' => $total,
            'percent' => $total > 0 ? (int) floor(100 * (int) $r['bytes_sent'] / $total) : null,
            'created_local' => $local($r['created_utc']),
            'next_local' => $local($r['next_attempt_utc']),
            'finished_local' => $local($r['finished_utc']),
            'secs' => $r['secs'] === null ? null : (int) round((float) $r['secs']),
            'show_name' => (string) $r['show_name'],
            'episode_local' => self::utcToLocal($r['starts_utc']),
            'file' => trim($r['track_title'] . ($r['artist_name'] ? ' - ' . $r['artist_name'] : '')),
            'login' => (string) $r['login'],
        ];
    }

    /** Uploads waiting or running: the running one first, then by the time they are due. */
    public static function openJobs(): array
    {
        if (!self::tablesReady()) {
            return [];
        }
        $rows = self::query(self::JOB_SELECT . " WHERE j.status IN ('queued', 'running')
              ORDER BY (j.status = 'running') DESC, j.next_attempt_at, j.id");

        return array_map(fn ($r) => self::jobRow($r), $rows);
    }

    /**
     * Open problems (manual and automatic): the newest upload of an episode
     * failed, stayed unclear or was given up within $days days, and the
     * episode has no post.  Archiving it or linking the post clears the line.
     */
    public static function problemJobs(int $days = 30): array
    {
        if (!self::tablesReady()) {
            return [];
        }
        $rows = self::query(self::JOB_SELECT . " WHERE j.status IN ('failed', 'unclear', 'skipped')
                AND j.finished_at > now() - INTERVAL '" . max(1, $days) . " days'
                AND NOT EXISTS (SELECT 1 FROM cc_cba_upload k WHERE k.instance_id = j.instance_id AND k.id > j.id)
                AND NOT EXISTS (SELECT 1 FROM cc_episode e WHERE e.instance_id = j.instance_id AND e.cba_post_id IS NOT NULL)
              ORDER BY j.finished_at DESC, j.id DESC
              LIMIT 100");

        return array_map(fn ($r) => self::jobRow($r), $rows);
    }

    /**
     * What the automatic archiving has ahead (the rules of
     * rastatime_worker/archive_auto.py): episodes of shows with "Archive
     * automatically" from those still within the 24 hours after they were
     * due to those starting in the next $days days, without post or upload.
     * state: upcoming | scheduled | due (queued at the next check) | waiting
     * | excluded; reasons: what blocks it (for upcoming and scheduled: what
     * the show lacks, the episode is checked once it is due).
     */
    public static function plannedEpisodes(int $days = 7): array
    {
        if (!self::tablesReady()) {
            return [];
        }
        $delay = self::autoDelayMin();
        $rows = self::query(
            "SELECT si.id, si.show_id, si.starts, si.ends, s.name AS show_name, COALESCE(e.no_archive, FALSE) AS no_archive
               FROM cc_show_instances si
               JOIN cc_show s ON s.id = si.show_id
               JOIN cc_show_archiving a ON a.show_id = si.show_id
               LEFT JOIN cc_episode e ON e.instance_id = si.id
              WHERE a.auto_archive AND a.auto_since IS NOT NULL
                AND si.ends >= a.auto_since
                AND si.ends > (now() AT TIME ZONE 'UTC') - INTERVAL '" . ($delay + 1440) . " minutes'
                AND si.starts < (now() AT TIME ZONE 'UTC') + INTERVAL '" . max(1, $days) . " days'
                AND NOT si.modified_instance
                AND COALESCE(si.rebroadcast, 0) = 0
                AND NOT " . Application_Model_Showtype::repeatSql('s') . "
                AND e.cba_post_id IS NULL
                AND NOT EXISTS (SELECT 1 FROM cc_cba_upload j WHERE j.instance_id = si.id)
              ORDER BY si.ends, si.id
              LIMIT 200"
        );
        $now = time();
        $lacks = [];
        $out = [];
        foreach ($rows as $r) {
            $ends = strtotime($r['ends'] . ' UTC');
            $due = $ends + 60 * $delay;
            $showId = (int) $r['show_id'];
            $lacks[$showId] ??= self::showProblems(self::showSettings($showId));
            $reasons = $lacks[$showId];
            if ($r['no_archive']) {
                $state = 'excluded';
                $reasons = [];
            } elseif ($ends > $now) {
                $state = 'upcoming';
            } elseif ($now < $due) {
                $state = 'scheduled';
            } else {
                $reasons = self::precheck((int) $r['id']);
                $ep = self::episode((int) $r['id']);
                $auto = $ep ? self::autoState($ep) : [];
                if (!empty($auto['short_recording'])) {
                    $reasons[] = sprintf(_('The recording covers %s minutes - less than half of the show is not archived automatically.'), $auto['short_recording']);
                }
                $state = $reasons ? 'waiting' : 'due';
            }
            $out[] = [
                'instance_id' => (int) $r['id'],
                'show_name' => (string) $r['show_name'],
                'episode_local' => self::utcToLocal($r['starts']),
                'state' => $state,
                'due_local' => self::utcToLocal(gmdate('Y-m-d H:i:s', $due)),
                'until_local' => self::utcToLocal(gmdate('Y-m-d H:i:s', $due + 86400)),
                'reasons' => $reasons,
            ];
        }

        return $out;
    }

    /** Years with uploads, newest first (at least the current one). */
    public static function jobYears(): array
    {
        $tz = new DateTimeZone(Application_Model_Preference::GetTimezone());
        $now = (int) (new DateTime('now', $tz))->format('Y');
        $first = self::tablesReady()
            ? self::query("SELECT to_char(min(created_at) AT TIME ZONE 'UTC', 'YYYY-MM-DD HH24:MI:SS') AS first FROM cc_cba_upload")[0]['first']
            : null;
        $from = $first ? (int) substr(self::utcToLocal($first), 0, 4) : $now;

        return range($now, min($from, $now));
    }

    /**
     * The uploads queued in $year (station time; $month 1-12, 0 = the whole
     * year), newest first.  $status one of JOB_STATUSES or '' for all,
     * $trigger 'auto' | 'manual' | '', $show part of the show name.  At most
     * $limit rows (0 = all, for the CSV).
     */
    public static function jobHistory(int $year, int $month, string $status, string $trigger, string $show, int $limit = 0): array
    {
        if (!self::tablesReady()) {
            return [];
        }
        $tz = new DateTimeZone(Application_Model_Preference::GetTimezone());
        $utc = new DateTimeZone('UTC');
        $from = new DateTime(sprintf('%04d-%02d-01 00:00:00', $year, $month ?: 1), $tz);
        $to = (clone $from)->modify($month ? '+1 month' : '+1 year');
        $where = ['j.created_at >= ?', 'j.created_at < ?'];
        $params = [$from->setTimezone($utc)->format('Y-m-d H:i:s') . '+00', $to->setTimezone($utc)->format('Y-m-d H:i:s') . '+00'];
        if ($status === 'open') {
            $where[] = "j.status IN ('queued', 'running')";
        } elseif (in_array($status, self::JOB_STATUSES, true)) {
            $where[] = 'j.status = ?';
            $params[] = $status;
        }
        if ($trigger === 'auto' || $trigger === 'manual') {
            $where[] = 'j.trigger = ?';
            $params[] = $trigger;
        }
        if ($show !== '') {
            $where[] = 's.name ILIKE ?';
            $params[] = '%' . addcslashes($show, '%_\\') . '%';
        }
        $rows = self::query(
            self::JOB_SELECT . ' WHERE ' . implode(' AND ', $where) . ' ORDER BY j.id DESC' . ($limit > 0 ? ' LIMIT ' . $limit : ''),
            $params
        );

        return array_map(fn ($r) => self::jobRow($r), $rows);
    }

    /**
     * Cancel an upload that waits; one that runs belongs to the worker.  The
     * worker claims a job with FOR UPDATE SKIP LOCKED, so either it took the
     * row first (running: nothing changes here, false) or it never sees it.
     */
    public static function cancelJob(int $jobId, string $by): bool
    {
        return self::tablesReady() && self::exec(
            "UPDATE cc_cba_upload SET status = 'cancelled', finished_at = now(), last_error = ?
              WHERE id = ? AND status = 'queued'",
            [sprintf('cancelled by %s', $by), $jobId]
        ) > 0;
    }

    /**
     * Start a finished upload again (failed, unclear, skipped or cancelled):
     * a new job by hand with the same audio, the recording when that file is
     * gone.  The page asks first for an unclear one - the post may exist.
     *
     * @return array [int job id, string[] reasons when refused]
     */
    public static function retryJob(int $jobId, int $userId): array
    {
        $job = self::tablesReady() ? (self::query('SELECT instance_id, file_id, status FROM cc_cba_upload WHERE id = ?', [$jobId])[0] ?? null) : null;
        if ($job === null) {
            return [0, [_('The upload does not exist any more.')]];
        }
        if (!in_array($job['status'], ['failed', 'unclear', 'skipped', 'cancelled'], true)) {
            return [0, [_('Only a failed, unclear, given up or cancelled upload can be started again.')]];
        }

        return self::enqueueUpload((int) $job['instance_id'], (int) $job['file_id'], $userId);
    }

    /** The instance of an upload job (0 when it does not exist). */
    public static function jobInstance(int $jobId): int
    {
        return self::tablesReady()
            ? (int) (self::query('SELECT instance_id FROM cc_cba_upload WHERE id = ?', [$jobId])[0]['instance_id'] ?? 0)
            : 0;
    }

    // ------------------------------------------------------------------
    // Host names per show (Edit Show → What, migration 0089)
    // ------------------------------------------------------------------
    //
    // RASTATIME 2026-11-24 (operator Go option B, §23.133): a show gets the
    // names of its hosts out of one register (cc_person); a person hosting
    // several shows counts once per year in Analytics → People Involved.
    // One name = one person (unique on lower(name)).  A show with names
    // stores their count in cc_show_archiving.participants as well, so every
    // reader of "Hosts involved" sees the same number; a show without names
    // keeps counting with its number.

    /** Longest host name (characters). */
    public const PERSON_NAME_MAX = 128;

    /** Most host names per show. */
    public const SHOW_PEOPLE_MAX = 50;

    private static $peopleReady;

    /** cc_person and cc_show_person exist (migration 0089). */
    public static function peopleReady(): bool
    {
        if (self::$peopleReady === null) {
            $n = Propel::getConnection()->query(
                "SELECT count(*) FROM information_schema.tables
                  WHERE table_schema = current_schema() AND table_name IN ('cc_person', 'cc_show_person')"
            )->fetchColumn();
            self::$peopleReady = ((int) $n === 2) && self::tablesReady();
        }

        return self::$peopleReady;
    }

    /** Trimmed, inner whitespace collapsed to one space. */
    public static function normalizeName(string $name): string
    {
        return trim((string) preg_replace('/\s+/u', ' ', $name));
    }

    /**
     * The posted host names: a JSON list (the show form, templates) or a
     * list separated by ";" (import).  Returns [names, error]; empty names
     * are dropped, a name given twice (any case) is kept once, a ";" inside
     * a name splits it.
     *
     * @param mixed $value
     *
     * @return array{0: string[], 1: ?string}
     */
    public static function parseNames($value): array
    {
        if (is_array($value)) {
            $list = $value;
        } else {
            $value = trim((string) $value);
            if ($value === '') {
                return [[], null];
            }
            if ($value[0] === '[') {
                $list = json_decode($value, true);
                if (!is_array($list)) {
                    return [[], _('The host names could not be read.')];
                }
            } else {
                $list = explode(';', $value);
            }
        }
        // ";" separates names everywhere (the import file), so it never stays inside one
        $parts = [];
        foreach ($list as $name) {
            if (is_scalar($name)) {
                array_push($parts, ...explode(';', (string) $name));
            }
        }
        $names = [];
        $seen = [];
        foreach ($parts as $name) {
            $name = self::normalizeName($name);
            if ($name === '') {
                continue;
            }
            if (mb_strlen($name) > self::PERSON_NAME_MAX) {
                return [[], sprintf(_('A host name may have at most %d characters.'), self::PERSON_NAME_MAX)];
            }
            $key = mb_strtolower($name);
            if (!isset($seen[$key])) {
                $seen[$key] = true;
                $names[] = $name;
            }
        }
        if (count($names) > self::SHOW_PEOPLE_MAX) {
            return [[], sprintf(_('A show can have at most %d host names.'), self::SHOW_PEOPLE_MAX)];
        }

        return [$names, null];
    }

    /** The host names of a show in their order. */
    public static function showPeople(int $showId): array
    {
        if (!self::peopleReady() || $showId <= 0) {
            return [];
        }

        return array_column(self::query(
            'SELECT pe.name FROM cc_show_person sp JOIN cc_person pe ON pe.id = sp.person_id
              WHERE sp.show_id = ? ORDER BY sp.sort_order, lower(pe.name)',
            [$showId]
        ), 'name');
    }

    /** Every name of the register, for the suggestions of the show form. */
    public static function allPeopleNames(): array
    {
        if (!self::peopleReady()) {
            return [];
        }

        return array_column(self::query('SELECT name FROM cc_person ORDER BY lower(name), id'), 'name');
    }

    /** The register id of a name; a new name becomes a person. */
    private static function personId(string $name): int
    {
        self::exec('INSERT INTO cc_person (name) VALUES (?) ON CONFLICT ((lower(name))) DO NOTHING', [$name]);

        return (int) self::query('SELECT id FROM cc_person WHERE lower(name) = lower(?)', [$name])[0]['id'];
    }

    /**
     * Store the host names of a show (after the show itself).  With names,
     * "Hosts involved" becomes their count; without, the number stays as
     * posted.  An unchanged list writes nothing (Edit Episode posts the
     * read-only list as it is).
     *
     * @param mixed $value JSON list, ";" list or array
     */
    public static function saveShowPeople(int $showId, $value): ?string
    {
        if (!self::peopleReady() || $showId <= 0) {
            return null;
        }
        [$names, $error] = self::parseNames($value);
        if ($error !== null) {
            return $error;
        }
        if ($names === self::showPeople($showId)) {
            if ($names) {
                self::saveParticipants($showId, count($names));
            }

            return null;
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            self::exec('DELETE FROM cc_show_person WHERE show_id = ?', [$showId]);
            foreach ($names as $i => $name) {
                self::exec(
                    'INSERT INTO cc_show_person (show_id, person_id, sort_order) VALUES (?, ?, ?)
                     ON CONFLICT (show_id, person_id) DO NOTHING',
                    [$showId, self::personId($name), $i]
                );
            }
            if ($names) {
                self::saveParticipants($showId, count($names));
            }
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }

        return null;
    }

    /** After a rename, merge or delete: "Hosts involved" = the names left (none: no value). */
    private static function recountShows(array $showIds): void
    {
        foreach (array_unique(array_map('intval', $showIds)) as $showId) {
            $n = (int) self::query('SELECT count(*) AS n FROM cc_show_person WHERE show_id = ?', [$showId])[0]['n'];
            self::saveParticipants($showId, $n > 0 ? $n : '');
        }
    }

    /** The register: every person with the shows they host. */
    public static function peopleList(): array
    {
        if (!self::peopleReady()) {
            return [];
        }
        $rows = self::query(
            "SELECT pe.id, pe.name, count(sp.show_id) AS shows,
                    COALESCE(string_agg(s.name, ', ' ORDER BY lower(s.name)), '') AS show_names
               FROM cc_person pe
               LEFT JOIN cc_show_person sp ON sp.person_id = pe.id
               LEFT JOIN cc_show s ON s.id = sp.show_id
              GROUP BY pe.id, pe.name
              ORDER BY lower(pe.name), pe.id"
        );
        foreach ($rows as &$r) {
            $r['id'] = (int) $r['id'];
            $r['shows'] = (int) $r['shows'];
        }
        unset($r);

        return $rows;
    }

    private static function personShows(int $personId): array
    {
        return array_column(self::query('SELECT show_id FROM cc_show_person WHERE person_id = ?', [$personId]), 'show_id');
    }

    private static function personExists(int $personId): bool
    {
        return (bool) self::query('SELECT 1 FROM cc_person WHERE id = ?', [$personId]);
    }

    /** Rename a person in every show; a name another person has already is refused (merge instead). */
    public static function renamePerson(int $personId, string $name): ?string
    {
        $name = self::normalizeName($name);
        if ($name === '') {
            return _('Please enter a name.');
        }
        if (strpos($name, ';') !== false) {
            return _('A name cannot contain ";".');
        }
        if (mb_strlen($name) > self::PERSON_NAME_MAX) {
            return sprintf(_('A host name may have at most %d characters.'), self::PERSON_NAME_MAX);
        }
        if (!self::peopleReady() || !self::personExists($personId)) {
            return _('This person does not exist any more.');
        }
        if (self::query('SELECT 1 FROM cc_person WHERE lower(name) = lower(?) AND id <> ?', [$name, $personId])) {
            return sprintf(_('"%s" is already in the list - merge the two instead.'), $name);
        }
        self::exec('UPDATE cc_person SET name = ?, updated_at = now() WHERE id = ?', [$name, $personId]);

        return null;
    }

    /** Merge a person into another: their shows go to the other, the first one is removed. */
    public static function mergePerson(int $fromId, int $intoId): ?string
    {
        if ($fromId === $intoId) {
            return _('Please choose another person.');
        }
        if (!self::peopleReady() || !self::personExists($fromId) || !self::personExists($intoId)) {
            return _('This person does not exist any more.');
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            $shows = self::personShows($fromId);
            self::exec(
                'INSERT INTO cc_show_person (show_id, person_id, sort_order)
                 SELECT show_id, ?, sort_order FROM cc_show_person WHERE person_id = ?
                 ON CONFLICT (show_id, person_id) DO NOTHING',
                [$intoId, $fromId]
            );
            self::exec('DELETE FROM cc_person WHERE id = ?', [$fromId]);
            self::recountShows($shows);
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }

        return null;
    }

    /** Remove a person from the register and from every show. */
    public static function deletePerson(int $personId): ?string
    {
        if (!self::peopleReady() || !self::personExists($personId)) {
            return _('This person does not exist any more.');
        }
        $con = Propel::getConnection();
        $con->beginTransaction();

        try {
            $shows = self::personShows($personId);
            self::exec('DELETE FROM cc_person WHERE id = ?', [$personId]);
            self::recountShows($shows);
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();

            throw $e;
        }

        return null;
    }

    // ------------------------------------------------------------------
    // Participants overview (Analytics → People Involved)
    // ------------------------------------------------------------------

    /** Years from the first instance to the current one, newest first. */
    public static function reportYears(): array
    {
        $tz = new DateTimeZone(Application_Model_Preference::GetTimezone());
        $now = (int) (new DateTime('now', $tz))->format('Y');
        $first = self::query('SELECT min(starts) AS first FROM cc_show_instances')[0]['first'] ?? null;
        $from = $first ? (int) (new DateTime($first, new DateTimeZone('UTC')))->setTimezone($tz)->format('Y') : $now;

        return range($now, min($from, $now));
    }

    /**
     * Per show: the instances that aired in $year (station time, ended by
     * now, not deleted, no rebroadcast), the show's hosts, the guests of
     * its episodes and the people involved; totals below.  Since
     * 2026-11-04 own productions only (operator: the number belongs to
     * "Own production"; every show while migration 0077 is missing).
     *
     * Since 2026-11-07 (operator: the count is about unique persons) the
     * show value (cc_show_archiving.participants, "Hosts involved") counts
     * once per show and year, however many episodes aired, and the episode
     * value (cc_episode.participants, "Guests involved") adds up per
     * episode on top of it - it no longer replaces the show value.  People
     * involved = hosts + guests.  Repeats rebroadcast the same people:
     * listed with their tag, counted with nothing and never "without a
     * value".  Since 2026-11-16 (operator) a repeat is a show whose show
     * type counts as a repeat, no longer a "Repeat of" show (§23.65).
     *
     * Since 2026-11-24 (operator, §23.133) a show with host names counts
     * their number, and the total counts every named person once, however
     * many shows they host; shows without names still add their number.
     * totals: hosts = unique named persons + the numbers of shows without
     * names, hosts_per_show = the old sum (once per show), hosts_once = the
     * difference, unnamed = shows that count with a number only.
     * "several" lists the persons in more than one counted show.
     */
    public static function participantsReport(int $year): array
    {
        $tz = new DateTimeZone(Application_Model_Preference::GetTimezone());
        $utc = new DateTimeZone('UTC');
        $from = (new DateTime(sprintf('%04d-01-01 00:00:00', $year), $tz))->setTimezone($utc)->format('Y-m-d H:i:s');
        $to = (new DateTime(sprintf('%04d-01-01 00:00:00', $year + 1), $tz))->setTimezone($utc)->format('Y-m-d H:i:s');
        $ready = self::tablesReady();
        $epJoin = $ready
            ? 'LEFT JOIN cc_episode e ON e.instance_id = si.id LEFT JOIN cc_show_archiving p ON p.show_id = si.show_id'
            : 'LEFT JOIN (SELECT NULL::int AS instance_id, NULL::smallint AS participants) e ON FALSE
               LEFT JOIN (SELECT NULL::int AS show_id, NULL::smallint AS participants) p ON FALSE';
        $ownOnly = Application_Service_YearlyReportService::columnReady() ? 'WHERE s.own_production' : '';
        $team = $ready
            ? "(SELECT string_agg(ep.name, ', ' ORDER BY lower(ep.name)) FROM cc_show_editor_profile se
                 JOIN cc_editor_profile ep ON ep.id = se.profile_id WHERE se.show_id = s.id)"
            : "''";
        // RASTATIME 2026-11-24 - the host names of the show (migration 0089)
        $people = self::peopleReady()
            ? "(SELECT json_agg(json_build_object('id', pe.id, 'name', pe.name) ORDER BY sp.sort_order, lower(pe.name))
                  FROM cc_show_person sp JOIN cc_person pe ON pe.id = sp.person_id WHERE sp.show_id = s.id)"
            : 'NULL';
        $rows = self::query(
            "WITH inst AS (
                SELECT si.id, si.show_id, p.participants AS hosts, e.participants AS guests
                  FROM cc_show_instances si {$epJoin}
                 WHERE si.modified_instance = FALSE
                   AND COALESCE(si.rebroadcast, 0) = 0
                   AND si.starts >= ? AND si.starts < ?
                   AND si.ends <= (now() AT TIME ZONE 'UTC')
             )
             SELECT s.id, s.name, count(i.id) AS episodes, max(i.hosts) AS hosts,
                    COALESCE(sum(i.guests), 0) AS guests, count(i.guests) AS episodes_with_guests,
                    " . Application_Model_Showtype::repeatSql('s') . " AS is_repeat,
                    {$team} AS team, {$people} AS people_json
               FROM inst i JOIN cc_show s ON s.id = i.show_id
              {$ownOnly}
              GROUP BY s.id, s.name, s.repeat_of_show_id
              ORDER BY lower(s.name), s.id",
            [$from, $to]
        );
        // the producers are not counted (operator 2026-11-03: only the people involved)
        $totals = ['shows' => 0, 'episodes' => 0, 'hosts' => 0, 'guests' => 0, 'people' => 0, 'missing' => 0,
            'hosts_per_show' => 0, 'hosts_once' => 0, 'unnamed' => 0, ];
        $persons = [];      // person id => [name, show names] over the counted shows
        $unnamedHosts = 0;
        foreach ($rows as &$r) {
            $r['id'] = (int) $r['id'];
            $r['episodes'] = (int) $r['episodes'];
            $named = json_decode((string) ($r['people_json'] ?? ''), true);
            $r['names'] = is_array($named) ? array_column($named, 'name') : [];
            unset($r['people_json']);
            // a show with names counts them, one without its number
            $r['hosts'] = $r['names'] ? count($r['names']) : ($r['hosts'] === null ? null : (int) $r['hosts']);
            $r['guests'] = (int) $r['guests'];
            $r['episodes_with_guests'] = (int) $r['episodes_with_guests'];
            $r['is_repeat'] = (bool) $r['is_repeat'];
            $r['team'] = (string) $r['team'];
            // hosts once per show and year, guests per episode; a repeat show counts nothing
            $r['people'] = $r['is_repeat'] ? 0 : (int) $r['hosts'] + $r['guests'];
            $r['missing'] = !$r['is_repeat'] && $r['hosts'] === null;
            ++$totals['shows'];
            $totals['episodes'] += $r['episodes'];
            if (!$r['is_repeat']) {
                $totals['hosts_per_show'] += (int) $r['hosts'];
                $totals['guests'] += $r['guests'];
                if ($r['names']) {
                    foreach ($named as $person) {
                        $persons[(int) $person['id']]['name'] = (string) $person['name'];
                        $persons[(int) $person['id']]['shows'][] = (string) $r['name'];
                    }
                } elseif ((int) $r['hosts'] > 0) {
                    $unnamedHosts += (int) $r['hosts'];
                    ++$totals['unnamed'];
                }
            }
            $totals['missing'] += $r['missing'] ? 1 : 0;
        }
        unset($r);
        // every named person once, however many shows they host
        $totals['hosts'] = count($persons) + $unnamedHosts;
        $totals['hosts_once'] = $totals['hosts_per_show'] - $totals['hosts'];
        $totals['people'] = $totals['hosts'] + $totals['guests'];
        $several = array_values(array_filter($persons, static fn ($p) => count($p['shows']) > 1));
        usort($several, static fn ($a, $b) => strcasecmp($a['name'], $b['name']));

        return ['year' => $year, 'rows' => $rows, 'totals' => $totals, 'several' => $several];
    }
}
