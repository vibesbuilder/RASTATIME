<?php

class Application_Model_ListenerStat
{
    public function __construct() {}

    public static function getDataPointsWithinRange($p_start, $p_end)
    {
        $sql = <<<'SQL'
SELECT mount_name, count(*)
    FROM cc_listener_count AS lc
    INNER JOIN cc_timestamp AS ts ON (lc.timestamp_id = ts.ID)
    INNER JOIN cc_mount_name AS mn ON (lc.mount_name_id = mn.ID)
WHERE (ts.timestamp >=:p1 AND ts.timestamp <=:p2)
group by mount_name
SQL;
        $data = Application_Common_Database::prepareAndExecute(
            $sql,
            ['p1' => $p_start, 'p2' => $p_end]
        );
        $out = [];

        foreach ($data as $d) {
            $jump = intval($d['count'] / 1000);
            $jump = max(1, $jump);
            $remainder = $jump == 1 ? 0 : 1;

            $sql = <<<'SQL'
SELECT *
FROM
    (SELECT lc.id, ts.timestamp, lc.listener_count, mn.mount_name,
        ROW_NUMBER() OVER (ORDER BY timestamp) as rownum
    FROM cc_listener_count AS lc
    INNER JOIN cc_timestamp AS ts ON (lc.timestamp_id = ts.ID)
    INNER JOIN cc_mount_name AS mn ON (lc.mount_name_id = mn.ID)
    WHERE (ts.timestamp >=:p1 AND ts.timestamp <= :p2) AND mount_name=:p3) as temp
WHERE (temp.rownum%:p4) = :p5;
SQL;
            $result = Application_Common_Database::prepareAndExecute(
                $sql,
                ['p1' => $p_start, 'p2' => $p_end, 'p3' => $d['mount_name'], 'p4' => $jump, 'p5' => $remainder]
            );

            $utcTimezone = new DateTimeZone('UTC');
            $displayTimezone = new DateTimeZone(Application_Model_Preference::GetUserTimezone());

            foreach ($result as $r) {
                $t = new DateTime($r['timestamp'], $utcTimezone);
                $t->setTimezone($displayTimezone);
                // tricking javascript so it thinks the server timezone is in UTC
                $dt = new DateTime($t->format(DEFAULT_TIMESTAMP_FORMAT), $utcTimezone);

                $r['timestamp'] = $dt->format('U');
                $out[$r['mount_name']][] = $r;
            }
        }

        // RASTATIME 2026-12-02 (§23.144, operator) - with more than one mount
        // point a "Total" line: the listeners of all mounts per poll (the
        // collector pushes every mount of a poll with the same timestamp)
        if (count($out) > 1) {
            $total = self::totalWithinRange($p_start, $p_end);
            if ($total) {
                $out[_('Total')] = $total;
            }
        }

        return $out;
    }

    /** The sum over all mount points per poll, thinned out like the mounts. */
    private static function totalWithinRange($p_start, $p_end): array
    {
        $rows = Application_Common_Database::prepareAndExecute(
            'SELECT ts.timestamp, SUM(lc.listener_count) AS listener_count
               FROM cc_listener_count AS lc
               INNER JOIN cc_timestamp AS ts ON (lc.timestamp_id = ts.id)
              WHERE ts.timestamp >= :p1 AND ts.timestamp <= :p2
              GROUP BY ts.timestamp
              ORDER BY ts.timestamp',
            ['p1' => $p_start, 'p2' => $p_end]
        );
        $jump = max(1, intval(count($rows) / 1000));
        $utcTimezone = new DateTimeZone('UTC');
        $displayTimezone = new DateTimeZone(Application_Model_Preference::GetUserTimezone());
        $out = [];
        foreach ($rows as $i => $r) {
            if ($jump > 1 && ($i + 1) % $jump !== 1) {
                continue;
            }
            $t = new DateTime($r['timestamp'], $utcTimezone);
            $t->setTimezone($displayTimezone);
            // the same trick as above: the server time shown as UTC
            $dt = new DateTime($t->format(DEFAULT_TIMESTAMP_FORMAT), $utcTimezone);
            $out[] = ['timestamp' => $dt->format('U'), 'listener_count' => (int) $r['listener_count'], 'mount_name' => _('Total')];
        }

        return $out;
    }

    // ------------------------------------------------------------------
    // RASTATIME 2026-12-02 (§23.144) - external mount points (admins,
    // Analytics -> Listener Stats).  The playout's collector reads the same
    // cc_pref values (history/stats.py): externalName() must give the name
    // it stores in cc_mount_name (external_mount()).
    // ------------------------------------------------------------------

    public const EXTERNAL_MAX = 10;
    public const EXTERNAL_URL_MAX = 500;
    public const RELAY_AGENTS_MAX = 20;
    public const RELAY_AGENT_LEN = 100;

    /** @return array<string, string> type => label */
    public static function externalTypes(): array
    {
        return ['azuracast' => 'AzuraCast', 'icecast' => 'Icecast', 'shoutcast' => 'Shoutcast'];
    }

    /** The user agents suggested before the box was ever saved. */
    public static function defaultRelayAgents(): array
    {
        return ['Liquidsoap'];
    }

    /**
     * The mount name of an external listen address (server[:port] + mount),
     * null when the address does not fit the type.  The PHP twin of
     * history/stats.py external_mount().
     */
    public static function externalName(string $url, string $type): ?string
    {
        $p = parse_url(trim($url));
        if (!is_array($p) || !in_array(strtolower($p['scheme'] ?? ''), ['http', 'https'], true) || empty($p['host'])) {
            return null;
        }
        if (isset($p['user']) || isset($p['pass'])) {
            return null;
        }
        $server = strtolower($p['host']) . (isset($p['port']) ? ':' . (int) $p['port'] : '');
        $path = rtrim($p['path'] ?? '', '/');
        switch ($type) {
            case 'azuracast':
                $segments = array_values(array_filter(explode('/', $path), static fn ($s) => $s !== ''));
                if (count($segments) !== 3 || $segments[0] !== 'listen') {
                    return null;
                }

                return $server . '/' . $segments[2];

            case 'icecast':
                return $path === '' ? null : $server . $path;

            case 'shoutcast':
                return $server . ($path === '' ? '/' : $path);
        }

        return null;
    }

    /**
     * The stored entries with their mount name (null = does not fit) and
     * their status key ("ext<position>", as the collector reports it).
     *
     * @return array[] url, type, enabled, name, status_id
     */
    public static function externalEntries(): array
    {
        $list = json_decode(Application_Model_Preference::GetListenerStatsExternal(), true);
        if (!is_array($list)) {
            return [];
        }
        $out = [];
        foreach (array_values($list) as $i => $e) {
            if (!is_array($e)) {
                continue;
            }
            $url = (string) ($e['url'] ?? '');
            $type = strtolower((string) ($e['type'] ?? ''));
            $out[] = [
                'url' => $url,
                'type' => $type,
                'enabled' => !array_key_exists('enabled', $e) || (bool) $e['enabled'],
                'name' => self::externalName($url, $type),
                'status_id' => 'ext' . ($i + 1),
            ];
        }

        return $out;
    }

    /** The relay user agents as stored; the suggestion before the first save. */
    public static function relayAgentsText(): string
    {
        if (Application_Model_Preference::GetListenerStatsExternal() === '') {
            return implode("\n", self::defaultRelayAgents());
        }

        return Application_Model_Preference::GetListenerStatsRelayAgents();
    }

    /**
     * Check and store the box.  Every entry must fit its type and the names
     * must differ (one series per mount); empty addresses are dropped.
     * Returns an error text or null.
     *
     * @param array $entries list of {url, type, enabled}
     */
    public static function saveExternal(array $entries, string $agents): ?string
    {
        $clean = [];
        $names = [];
        foreach (array_values($entries) as $e) {
            if (!is_array($e)) {
                continue;
            }
            $url = trim((string) ($e['url'] ?? ''));
            if ($url === '') {
                continue;
            }
            $type = strtolower((string) ($e['type'] ?? ''));
            $n = count($clean) + 1;
            if (!array_key_exists($type, self::externalTypes())) {
                return sprintf(_('External mount point %d: please choose a type.'), $n);
            }
            $name = mb_strlen($url) > self::EXTERNAL_URL_MAX ? null : self::externalName($url, $type);
            if ($name === null) {
                return sprintf(_('External mount point %d: the address does not fit the type (AzuraCast: https://server/listen/station/mount; Icecast: http://server:port/mount; Shoutcast: http://server:port/).'), $n);
            }
            if (in_array($name, $names, true)) {
                return sprintf(_('External mount point %d is listed twice.'), $n);
            }
            $names[] = $name;
            $clean[] = ['url' => $url, 'type' => $type, 'enabled' => !empty($e['enabled'])];
        }
        if (count($clean) > self::EXTERNAL_MAX) {
            return sprintf(_('At most %d external mount points.'), self::EXTERNAL_MAX);
        }
        $list = [];
        foreach (preg_split('/[\r\n,]+/', $agents) as $agent) {
            $agent = trim($agent);
            if ($agent !== '' && !in_array($agent, $list, true)) {
                $list[] = $agent;
            }
        }
        if (count($list) > self::RELAY_AGENTS_MAX || array_filter($list, static fn ($a) => mb_strlen($a) > self::RELAY_AGENT_LEN)) {
            return sprintf(_('At most %d user agents of up to %d characters each.'), self::RELAY_AGENTS_MAX, self::RELAY_AGENT_LEN);
        }
        Application_Model_Preference::SetListenerStatsExternal(
            json_encode($clean, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE),
            implode("\n", $list)
        );
        Logging::info(sprintf(
            'Listener Stats: %d external mount point(s) saved (%d active), %d user agent(s) not counted',
            count($clean),
            count(array_filter($clean, static fn ($e) => $e['enabled'])),
            count($list)
        ));

        return null;
    }

    // this will currently log the average number of listeners to a specific show during a certain range
    public static function getShowDataPointsWithinRange($p_start, $p_end, $show_id)
    {
        $showData = [];
        $ccShow = CcShowQuery::create()->findPk($show_id);
        $showName = $ccShow->getDbName();

        // this query selects all show instances that aired in this date range that match the show_id
        $sql = <<<'SQL'
SELECT id, starts, ends FROM cc_show_instances WHERE show_id =:p1
AND starts >=:p2 AND ends <=:p3
SQL;
        $data = Application_Common_Database::prepareAndExecute(
            $sql,
            ['p1' => $show_id, 'p2' => $p_start, 'p3' => $p_end]
        );
        foreach ($data as $d) {
            $sql = <<<'SQL'
SELECT timestamp, SUM(listener_count) AS listeners
    FROM cc_listener_count AS lc
    INNER JOIN cc_timestamp AS ts ON (lc.timestamp_id = ts.ID)
    INNER JOIN cc_mount_name AS mn ON (lc.mount_name_id = mn.ID)
WHERE (ts.timestamp >=:p1 AND ts.timestamp <=:p2)
GROUP BY timestamp
SQL;
            $data = Application_Common_Database::prepareAndExecute(
                $sql,
                ['p1' => $d['starts'], 'p2' => $d['ends']]
            );
            $utcTimezone = new DateTimeZone('UTC');
            $displayTimezone = new DateTimeZone(Application_Model_Preference::GetUserTimezone());
            if (count($data) > 0) {
                $t = new DateTime($data[0]['timestamp'], $utcTimezone);
                $t->setTimezone($displayTimezone);
                // tricking javascript so it thinks the server timezone is in UTC
                $average_listeners = array_sum(array_column($data, 'listeners')) / count($data);
                $max_num_listeners = max(array_column($data, 'listeners'));
                $entry = [
                    'show' => $showName, 'time' => $t->format('Y-m-d H:i:s'), 'average_number_of_listeners' => $average_listeners,
                    'maximum_number_of_listeners' => $max_num_listeners,
                ];
                array_push($showData, $entry);
            }
        }

        return $showData;
    }

    public static function getAllShowDataPointsWithinRange($p_start, $p_end)
    {
        // this query selects the id of all show instances that aired in this date range
        $all_show_data = [];
        $sql = <<<'SQL'
SELECT show_id FROM cc_show_instances
WHERE starts >=:p1 AND ends <=:p2
GROUP BY show_id
SQL;
        $data = Application_Common_Database::prepareAndExecute(
            $sql,
            ['p1' => $p_start, 'p2' => $p_end]
        );

        foreach ($data as $show_id) {
            $all_show_data = array_merge(self::getShowDataPointsWithinRange($p_start, $p_end, $show_id['show_id']), $all_show_data);
        }

        /* option to sort by number of listeners currently commented out
        usort($all_show_data, function($a, $b) {
            return $a['average_number_of_listeners'] - $b['average_number_of_listeners'];
        });
        */
        return $all_show_data;
    }

    public static function insertDataPoints($p_dataPoints)
    {
        $timestamp_sql = 'INSERT INTO cc_timestamp (timestamp) VALUES
            (:ts::TIMESTAMP) RETURNING id;';

        $mount_name_check_sql = 'SELECT id from cc_mount_name WHERE
            mount_name = :mn;';

        $mount_name_insert_sql = 'INSERT INTO cc_mount_name (mount_name) VALUES
                (:mn) RETURNING id;';

        $stats_sql = 'INSERT INTO cc_listener_count (timestamp_id,
            listener_count, mount_name_id) VALUES (:timestamp_id,
            :listener_count, :mount_name_id)';

        foreach ($p_dataPoints as $dp) {
            $timestamp_id = Application_Common_Database::prepareAndExecute(
                $timestamp_sql,
                ['ts' => $dp['timestamp']],
                'column'
            );

            $mount_name_id = Application_Common_Database::prepareAndExecute(
                $mount_name_check_sql,
                ['mn' => $dp['mount_name']],
                'column'
            );

            if (strlen($mount_name_id) == 0) {
                // there is a race condition here where theoretically the row
                // with value "mount_name" could appear, but this is *very*
                // unlikely and won't break anything even if it happens.
                $mount_name_id = Application_Common_Database::prepareAndExecute(
                    $mount_name_insert_sql,
                    ['mn' => $dp['mount_name']],
                    'column'
                );
            }

            Application_Common_Database::prepareAndExecute(
                $stats_sql,
                [
                    'timestamp_id' => $timestamp_id,
                    'listener_count' => $dp['num_listeners'],
                    'mount_name_id' => $mount_name_id,
                ]
            );
        }
    }
}
