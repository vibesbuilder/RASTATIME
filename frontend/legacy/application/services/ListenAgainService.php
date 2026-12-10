<?php

/**
 * RASTATIME 2026-12-10 - Analytics -> Listen Again (operator Go
 * 2026-12-10, storage option A, ARCHITECTURE 23.160): the listening figures
 * of the catch-up player RASTAREWIND.  RASTATIME-WORKER fetches
 * outbox/stats.json with the hourly export (contract section 14) into
 * cc_rewind_stats_day / cc_rewind_stats_episode (legacy migration 0094) and
 * cc_pref rewind_stats_state; this service only reads.
 *
 * Seconds are delivered audio - an upper bound of what was heard.
 * Listeners and visitors are devices of ONE day: they are shown per day and
 * as an average per day, never added up over days.
 */
class Application_Service_ListenAgainService
{
    public const SPANS = ['7', '30', '90', '365', 'all'];
    public const SPAN_DEFAULT = '30';
    public const TOP_SHOWS = 50;
    public const TOP_EPISODES = 20;
    /** "days after the broadcast" in buckets 0 .. 6 and 7+ */
    public const AFTER_MAX = 7;

    public static function ready(): bool
    {
        try {
            $n = Propel::getConnection()->query(
                "SELECT count(*) FROM information_schema.tables WHERE table_schema = current_schema()
                   AND table_name IN ('cc_rewind_stats_day', 'cc_rewind_stats_episode')"
            )->fetchColumn();
        } catch (Throwable $e) {
            return false;
        }

        return (int) $n === 2;
    }

    /** cc_pref rewind_stats_state, as the worker wrote it (empty array before the first fetch). */
    public static function state(): array
    {
        return Application_Model_Preference::getRewindStatsState();
    }

    public static function span(?string $raw): string
    {
        $raw = (string) $raw;

        return in_array($raw, self::SPANS, true) ? $raw : self::SPAN_DEFAULT;
    }

    /**
     * Everything the page shows for the span ('7', '30', '90', '365' days
     * up to the newest day with figures, or 'all').
     */
    public static function report(string $span): array
    {
        $tzName = Application_Model_Preference::GetDefaultTimezone() ?: 'UTC';
        $out = [
            'first' => null, 'last' => null, 'days' => [], 'shows' => [], 'episodes' => [], 'after' => [],
            'totals' => ['plays' => 0, 'seconds' => 0, 'mobile_plays' => 0, 'days' => 0,
                'avg_listeners' => null, 'max_listeners' => null, 'max_listeners_day' => null],
        ];
        if (!self::ready()) {
            return $out;
        }
        $con = Propel::getConnection();
        $bounds = $con->query('SELECT min(day), max(day) FROM cc_rewind_stats_day')->fetch(PDO::FETCH_NUM);
        if (!$bounds || $bounds[1] === null) {
            return $out;
        }
        $last = new DateTimeImmutable($bounds[1]);
        $first = $span === 'all' ? new DateTimeImmutable($bounds[0])
            : $last->modify('-' . ((int) $span - 1) . ' days');
        $out['first'] = $first->format('Y-m-d');
        $out['last'] = $last->format('Y-m-d');
        $range = ['f' => $out['first'], 'l' => $out['last']];
        $q = function (string $sql, array $params = []) use ($con, $range) {
            $st = $con->prepare($sql);
            $st->execute(array_merge($range, $params));

            return $st->fetchAll(PDO::FETCH_ASSOC);
        };

        $out['days'] = array_map(static fn ($r) => [
            'day' => $r['day'], 'plays' => (int) $r['plays'], 'seconds' => (int) $r['seconds'],
            'mobile_plays' => (int) $r['mobile_plays'], 'listeners' => (int) $r['listeners'],
            'visitors' => (int) $r['visitors'],
        ], $q('SELECT day, plays, seconds, mobile_plays, listeners, visitors FROM cc_rewind_stats_day
               WHERE day BETWEEN :f AND :l ORDER BY day'));
        $t = &$out['totals'];
        $listenerSum = 0;
        foreach ($out['days'] as $d) {
            $t['plays'] += $d['plays'];
            $t['seconds'] += $d['seconds'];
            $t['mobile_plays'] += $d['mobile_plays'];
            $listenerSum += $d['listeners'];
            if ($t['max_listeners'] === null || $d['listeners'] > $t['max_listeners']) {
                $t['max_listeners'] = $d['listeners'];
                $t['max_listeners_day'] = $d['day'];
            }
        }
        $t['days'] = count($out['days']);
        $t['avg_listeners'] = $t['days'] > 0 ? $listenerSum / $t['days'] : null;
        unset($t);

        $out['shows'] = array_map(static fn ($r) => [
            'show_id' => (int) $r['show_id'], 'name' => $r['name'], 'plays' => (int) $r['plays'],
            'seconds' => (int) $r['seconds'], 'episodes' => (int) $r['episodes'],
        ], $q('SELECT e.show_id, s.name, sum(e.plays) AS plays, sum(e.seconds) AS seconds,
                      count(DISTINCT e.episode_id) AS episodes
                 FROM cc_rewind_stats_episode e LEFT JOIN cc_show s ON s.id = e.show_id
                WHERE e.day BETWEEN :f AND :l
                GROUP BY e.show_id, s.name ORDER BY plays DESC, seconds DESC, e.show_id
                LIMIT ' . self::TOP_SHOWS));

        $tz = new DateTimeZone($tzName);
        $out['episodes'] = array_map(static function ($r) use ($tz) {
            $starts = new DateTime($r['starts']);
            $starts->setTimezone($tz);

            return [
                'episode_id' => (int) $r['episode_id'], 'show_id' => (int) $r['show_id'], 'name' => $r['name'],
                'starts' => $starts->format('Y-m-d H:i'), 'plays' => (int) $r['plays'],
                'seconds' => (int) $r['seconds'], 'days' => (int) $r['days'],
            ];
        }, $q('SELECT e.episode_id, e.show_id, s.name, e.starts, sum(e.plays) AS plays, sum(e.seconds) AS seconds,
                      count(DISTINCT e.day) AS days
                 FROM cc_rewind_stats_episode e LEFT JOIN cc_show s ON s.id = e.show_id
                WHERE e.day BETWEEN :f AND :l
                GROUP BY e.episode_id, e.show_id, s.name, e.starts ORDER BY plays DESC, seconds DESC, e.starts DESC
                LIMIT ' . self::TOP_EPISODES));

        // the day of the plays against the day of the broadcast (station days)
        $after = array_fill(0, self::AFTER_MAX + 1, 0);
        foreach ($q('SELECT (e.day - (e.starts AT TIME ZONE :tz)::date) AS d, sum(e.plays) AS plays
                       FROM cc_rewind_stats_episode e WHERE e.day BETWEEN :f AND :l GROUP BY d', ['tz' => $tzName]) as $r) {
            $after[max(0, min(self::AFTER_MAX, (int) $r['d']))] += (int) $r['plays'];
        }
        $out['after'] = $after;

        return $out;
    }
}
