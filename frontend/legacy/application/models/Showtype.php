<?php

/**
 * RASTATIME 2026-11-16 - show types (ARCHITECTURE 23.120).
 *
 * A show has one type out of a list kept under Settings -> Show Types
 * (cc_show_types, migration 0088).  Analytics -> Programme Minutes counts a
 * show as a repeat when its type is marked "counts as repeat".  Raw SQL like
 * the other late columns: the readers check the table first and read
 * cc_show.show_type_id through to_jsonb(), so nothing breaks before the
 * migration ran (no types, no field in the show form).
 *
 * 2026-11-24 (migration 0090, ARCHITECTURE 23.135): a type may carry a
 * background and a text colour (hex without "#", like cc_show).  Choosing
 * the type in the show form fills the show's colours (add-show.js); the
 * show keeps its own colours as before, applyColors() recolours every show
 * of a type on request.
 *
 * 2026-12-16 (migration 0095, ARCHITECTURE 23.166): a type may tick "Own
 * production" and / or "Record this show" of its own accord when it is
 * chosen in the show form (auto_own_production / auto_record, add-show.js;
 * never unticks); applyOwnProduction() gives every show of a type the
 * own-production tick on request.
 *
 * 2026-12-20 (migration 0097, ARCHITECTURE 23.180): while "Category" is a
 * required field of a show (Settings -> General -> Add/Edit Show), a type
 * with category_required = FALSE lets its shows be saved without one
 * (Application_Form_AddShowWhat::isValid, add-show.js).  Default TRUE.
 */
class Application_Model_Showtype
{
    private static $ready;
    private static $colorsReady;
    private static $autoReady;
    private static $categoryReady;

    /** True once migration 0088 created cc_show_types (and cc_show.show_type_id). */
    public static function ready(): bool
    {
        if (self::$ready === null) {
            try {
                $row = Application_Common_Database::prepareAndExecute(
                    "SELECT 1 AS ok FROM information_schema.tables WHERE table_name = 'cc_show_types'",
                    [],
                    Application_Common_Database::SINGLE
                );
                self::$ready = !empty($row);
            } catch (Exception $e) {
                self::$ready = false;
            }
        }

        return self::$ready;
    }

    /** True once migration 0090 added the colour columns of cc_show_types. */
    public static function colorsReady(): bool
    {
        if (self::$colorsReady === null) {
            self::$colorsReady = false;
            if (self::ready()) {
                try {
                    $row = Application_Common_Database::prepareAndExecute(
                        "SELECT 1 AS ok FROM information_schema.columns WHERE table_name = 'cc_show_types' AND column_name = 'background_color'",
                        [],
                        Application_Common_Database::SINGLE
                    );
                    self::$colorsReady = !empty($row);
                } catch (Exception $e) {
                    self::$colorsReady = false;
                }
            }
        }

        return self::$colorsReady;
    }

    /** True once migration 0095 added auto_own_production / auto_record (2026-12-16). */
    public static function autoReady(): bool
    {
        if (self::$autoReady === null) {
            self::$autoReady = false;
            if (self::ready()) {
                try {
                    $row = Application_Common_Database::prepareAndExecute(
                        "SELECT 1 AS ok FROM information_schema.columns WHERE table_name = 'cc_show_types' AND column_name = 'auto_record'",
                        [],
                        Application_Common_Database::SINGLE
                    );
                    self::$autoReady = !empty($row);
                } catch (Exception $e) {
                    self::$autoReady = false;
                }
            }
        }

        return self::$autoReady;
    }

    /** True once migration 0097 added category_required (2026-12-20). */
    public static function categoryReady(): bool
    {
        if (self::$categoryReady === null) {
            self::$categoryReady = false;
            if (self::ready()) {
                try {
                    $row = Application_Common_Database::prepareAndExecute(
                        "SELECT 1 AS ok FROM information_schema.columns WHERE table_name = 'cc_show_types' AND column_name = 'category_required'",
                        [],
                        Application_Common_Database::SINGLE
                    );
                    self::$categoryReady = !empty($row);
                } catch (Exception $e) {
                    self::$categoryReady = false;
                }
            }
        }

        return self::$categoryReady;
    }

    /** A boolean as PostgreSQL / to_jsonb hands it out. */
    private static function flag($v): bool
    {
        return in_array($v, [true, 't', '1', 1, 'true'], true);
    }

    /** A colour as stored: six lower-case hex digits, '' for none, null when invalid. */
    public static function normalizeColor($value): ?string
    {
        $v = strtolower(ltrim(trim((string) $value), '#'));
        if ($v === '') {
            return '';
        }

        return preg_match('/^[0-9a-f]{6}$/', $v) ? $v : null;
    }

    /**
     * All types in their order, each with the number of shows using it.
     *
     * @return array[] id, code, type_name, counts_as_repeat (bool), sort_order, shows,
     *                 background_color, color ('' = none; 2026-11-24),
     *                 auto_own_production, auto_record (bool; 2026-12-16),
     *                 category_required (bool, true before migration 0097; 2026-12-20)
     */
    public static function all(): array
    {
        if (!self::ready()) {
            return [];
        }
        $rows = Application_Common_Database::prepareAndExecute(
            "SELECT t.id, t.code, t.type_name, t.counts_as_repeat, t.sort_order,
                    (to_jsonb(t) ->> 'background_color') AS background_color, (to_jsonb(t) ->> 'color') AS color,
                    (to_jsonb(t) ->> 'auto_own_production') AS auto_own_production, (to_jsonb(t) ->> 'auto_record') AS auto_record,
                    (to_jsonb(t) ->> 'category_required') AS category_required,
                    (SELECT count(*) FROM cc_show s WHERE (to_jsonb(s) ->> 'show_type_id')::int = t.id) AS shows
             FROM cc_show_types t
             ORDER BY t.sort_order, lower(t.type_name), t.id"
        );

        return array_map(static function ($r) {
            return [
                'id' => (int) $r['id'],
                'code' => (string) $r['code'],
                'type_name' => (string) $r['type_name'],
                'counts_as_repeat' => self::flag($r['counts_as_repeat']),
                'sort_order' => (int) $r['sort_order'],
                'shows' => (int) $r['shows'],
                'background_color' => (string) self::normalizeColor($r['background_color']),
                'color' => (string) self::normalizeColor($r['color']),
                'auto_own_production' => self::flag($r['auto_own_production']),
                'auto_record' => self::flag($r['auto_record']),
                'category_required' => $r['category_required'] === null || self::flag($r['category_required']),
            ];
        }, $rows ?: []);
    }

    /** [id => label] for the show form's dropdown, in the list order. */
    public static function options(): array
    {
        $out = [];
        foreach (self::all() as $t) {
            $out[$t['id']] = $t['type_name'];
        }

        return $out;
    }

    /**
     * The colours of the types that have some, for the show form:
     * [id => ['bg' => 'rrggbb' or '', 'text' => 'rrggbb' or '']].
     */
    public static function colorMap(): array
    {
        $out = [];
        foreach (self::all() as $t) {
            if ($t['background_color'] !== '' || $t['color'] !== '') {
                $out[$t['id']] = ['bg' => $t['background_color'], 'text' => $t['color']];
            }
        }

        return $out;
    }

    /**
     * 2026-12-16 - the types that tick boxes of the show form when chosen:
     * [id => ['own' => bool, 'rec' => bool]] (add-show.js; only types with a
     * tick are listed).
     */
    public static function autoMap(): array
    {
        $out = [];
        foreach (self::all() as $t) {
            if ($t['auto_own_production'] || $t['auto_record']) {
                $out[$t['id']] = ['own' => $t['auto_own_production'], 'rec' => $t['auto_record']];
            }
        }

        return $out;
    }

    /**
     * 2026-12-20 - ids of the types whose shows need no category (for the
     * show form: add-show.js drops the asterisk of "Category").
     *
     * @return int[]
     */
    public static function categoryOptionalIds(): array
    {
        $out = [];
        foreach (self::all() as $t) {
            if (!$t['category_required']) {
                $out[] = $t['id'];
            }
        }

        return $out;
    }

    /** 2026-12-20 - true when the type (id as submitted) needs no category; false for none / unknown. */
    public static function categoryOptional($id): bool
    {
        if (!is_scalar($id) || !preg_match('/^\d+$/', (string) $id)) {
            return false;
        }

        return in_array((int) $id, self::categoryOptionalIds(), true);
    }

    /**
     * 2026-12-16 - tick "Own production" for every show of the type that is
     * not ticked yet (never unticks; only for a type marked "Own
     * production").  Changes the figures of past years in Analytics too.
     * Returns the number of shows changed.
     */
    public static function applyOwnProduction($id): int
    {
        $t = self::autoReady() ? self::get($id) : null;
        if ($t === null || !$t['auto_own_production'] || !Application_Service_YearlyReportService::columnReady()) {
            return 0;
        }
        $con = Propel::getConnection();
        $stmt = $con->prepare(
            'UPDATE cc_show SET own_production = TRUE WHERE show_type_id = :id AND own_production IS NOT TRUE'
        );
        $stmt->execute([':id' => $t['id']]);

        return $stmt->rowCount();
    }

    /** The shows of the type that are not ticked "Own production" yet. */
    public static function showsWithoutOwnProduction($id): int
    {
        if (!self::ready() || !Application_Service_YearlyReportService::columnReady()) {
            return 0;
        }
        $row = Application_Common_Database::prepareAndExecute(
            'SELECT count(*) AS n FROM cc_show WHERE show_type_id = :id AND own_production IS NOT TRUE',
            [':id' => (int) $id],
            Application_Common_Database::SINGLE
        );

        return (int) ($row['n'] ?? 0);
    }

    /**
     * Give every show of the type the colours of the type (a colour the type
     * leaves empty stays as the show has it).  Returns the number of shows.
     */
    public static function applyColors($id): int
    {
        $t = self::colorsReady() ? self::get($id) : null;
        if ($t === null || ($t['background_color'] === '' && $t['color'] === '')) {
            return 0;
        }
        $con = Propel::getConnection();
        $stmt = $con->prepare(
            "UPDATE cc_show SET background_color = COALESCE(NULLIF(:bg, ''), background_color),
                                color = COALESCE(NULLIF(:fg, ''), color)
              WHERE show_type_id = :id"
        );
        $stmt->execute([':bg' => $t['background_color'], ':fg' => $t['color'], ':id' => $t['id']]);

        return $stmt->rowCount();
    }

    /** One type or null. */
    public static function get($id): ?array
    {
        foreach (self::all() as $t) {
            if ($t['id'] === (int) $id) {
                return $t;
            }
        }

        return null;
    }

    /**
     * Create (id empty) or update a type.  Returns a list of error messages
     * (empty = saved).  $autoOwn / $autoRecord (2026-12-16) and
     * $categoryRequired (2026-12-20): null keeps the stored value.
     */
    public static function save($id, $code, $name, $countsAsRepeat, $sortOrder, $bgColor = '', $textColor = '', $autoOwn = null, $autoRecord = null, $categoryRequired = null): array
    {
        if (!self::ready()) {
            return [_('The show types are not available yet (database migration 0088 pending).')];
        }
        $code = strtolower(trim((string) $code));
        $name = trim((string) $name);
        $errors = [];
        if ($code === '' || !preg_match('/^[a-z0-9_-]{1,16}$/', $code)) {
            $errors[] = _('Code: 1 to 16 lower-case letters, digits, "-" or "_".');
        }
        if ($name === '' || mb_strlen($name) > 64) {
            $errors[] = _('Label: 1 to 64 characters.');
        }
        $order = trim((string) $sortOrder) === '' ? 0 : $sortOrder;
        if (!preg_match('/^-?\d{1,6}$/', (string) $order)) {
            $errors[] = _('Order: a whole number.');
        }
        // 2026-11-24 colours (empty = none)
        $bg = self::normalizeColor($bgColor);
        $fg = self::normalizeColor($textColor);
        if ($bg === null || $fg === null) {
            $errors[] = _('Colours: six hex digits like 3a7bd5, or empty.');
        }
        $id = (string) $id === '' ? null : (int) $id;
        $dup = Application_Common_Database::prepareAndExecute(
            'SELECT id FROM cc_show_types WHERE lower(code) = lower(:code) AND (:id::int IS NULL OR id <> :id2::int)',
            [':code' => $code, ':id' => $id, ':id2' => $id],
            Application_Common_Database::SINGLE
        );
        if (!empty($dup)) {
            $errors[] = _('Code: another show type uses it already.');
        }
        if ($errors) {
            return $errors;
        }
        $params = [':code' => $code, ':name' => $name, ':rep' => $countsAsRepeat ? 'true' : 'false', ':ord' => (int) $order];
        if ($id === null) {
            $row = Application_Common_Database::prepareAndExecute(
                'INSERT INTO cc_show_types (code, type_name, counts_as_repeat, sort_order) VALUES (:code, :name, :rep::boolean, :ord) RETURNING id',
                $params,
                Application_Common_Database::SINGLE
            );
            $id = (int) $row['id'];
        } else {
            $params[':id'] = $id;
            Application_Common_Database::prepareAndExecute(
                'UPDATE cc_show_types SET code = :code, type_name = :name, counts_as_repeat = :rep::boolean, sort_order = :ord WHERE id = :id',
                $params,
                Application_Common_Database::EXECUTE
            );
        }
        if (self::colorsReady()) {
            Application_Common_Database::prepareAndExecute(
                "UPDATE cc_show_types SET background_color = NULLIF(:bg, ''), color = NULLIF(:fg, '') WHERE id = :id",
                [':bg' => $bg, ':fg' => $fg, ':id' => $id],
                Application_Common_Database::EXECUTE
            );
        }
        // 2026-12-16 the boxes a type ticks in the show form (migration 0095)
        if (self::autoReady() && ($autoOwn !== null || $autoRecord !== null)) {
            Application_Common_Database::prepareAndExecute(
                'UPDATE cc_show_types SET auto_own_production = COALESCE(:own::boolean, auto_own_production),
                                          auto_record = COALESCE(:rec::boolean, auto_record) WHERE id = :id',
                [
                    ':own' => $autoOwn === null ? null : ($autoOwn ? 'true' : 'false'),
                    ':rec' => $autoRecord === null ? null : ($autoRecord ? 'true' : 'false'),
                    ':id' => $id,
                ],
                Application_Common_Database::EXECUTE
            );
        }
        // 2026-12-20 whether a show of the type needs a category (migration 0097)
        if (self::categoryReady() && $categoryRequired !== null) {
            Application_Common_Database::prepareAndExecute(
                'UPDATE cc_show_types SET category_required = :req::boolean WHERE id = :id',
                [':req' => $categoryRequired ? 'true' : 'false', ':id' => $id],
                Application_Common_Database::EXECUTE
            );
        }

        return [];
    }

    /** Delete a type; its shows keep no type (ON DELETE SET NULL). */
    public static function delete($id): void
    {
        if (!self::ready()) {
            return;
        }
        Application_Common_Database::prepareAndExecute(
            'DELETE FROM cc_show_types WHERE id = :id',
            [':id' => (int) $id],
            Application_Common_Database::EXECUTE
        );
    }

    /** The type id of a show, or null. */
    public static function forShow($showId): ?int
    {
        if (!self::ready() || !$showId) {
            return null;
        }
        $row = Application_Common_Database::prepareAndExecute(
            "SELECT (to_jsonb(s) ->> 'show_type_id') AS v FROM cc_show s WHERE s.id = :id",
            [':id' => (int) $showId],
            Application_Common_Database::SINGLE
        );
        $v = $row['v'] ?? null;

        return ($v === null || $v === '') ? null : (int) $v;
    }

    /** Set the type of a show (empty / unknown = none). */
    public static function setForShow($showId, $typeId): void
    {
        if (!self::ready() || !$showId) {
            return;
        }
        $typeId = (string) $typeId === '' ? null : (int) $typeId;
        if ($typeId !== null && self::get($typeId) === null) {
            $typeId = null;
        }
        Application_Common_Database::prepareAndExecute(
            'UPDATE cc_show SET show_type_id = :t WHERE id = :id',
            [':t' => $typeId, ':id' => (int) $showId],
            Application_Common_Database::EXECUTE
        );
    }

    /**
     * RASTATIME 2026-11-16 - SQL boolean: is the show $alias (a cc_show row
     * alias) a repeat by its show type ("counts as repeat")?  Used by People
     * Involved and the CBA archiving (operator: repeats by the type, not by
     * "Repeat of another show").  Before migration 0088 there are no types:
     * $fallbackRepeatOf = true keeps the old rule then (so an update never
     * archives repeats by mistake), false means "no repeats".
     */
    public static function repeatSql(string $alias, bool $fallbackRepeatOf = true): string
    {
        if (!preg_match('/^[a-z_][a-z0-9_]*$/i', $alias)) {
            throw new InvalidArgumentException('bad table alias');
        }
        if (self::ready()) {
            return "COALESCE((SELECT rt_st.counts_as_repeat FROM cc_show_types rt_st WHERE rt_st.id = {$alias}.show_type_id), FALSE)";
        }

        return $fallbackRepeatOf ? "({$alias}.repeat_of_show_id IS NOT NULL)" : 'FALSE';
    }

    /** The id of the type whose label or code is $value (case-insensitive), or null. */
    public static function idByLabel($value): ?int
    {
        $value = mb_strtolower(trim((string) $value));
        if ($value === '') {
            return null;
        }
        foreach (self::all() as $t) {
            if (mb_strtolower($t['type_name']) === $value || mb_strtolower($t['code']) === $value) {
                return $t['id'];
            }
        }

        return null;
    }
}
