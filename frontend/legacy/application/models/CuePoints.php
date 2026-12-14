<?php

/**
 * RASTATIME 2026-09-30 - cue points of a file: detection from the audio,
 * validation against the file length, and propagation into the rows of
 * the upcoming shows.
 *
 * Why: since the crossfade per track type lays jingles out with no
 * overlap, every silent tail is heard as a pause.  The analyzer detects
 * cue points only at import (ffmpeg silencedetect), the track editor
 * accepted any cue-out (6.90 s on a 5.97 s file), and the schedule keeps
 * its own copy of the cue points from the moment a row was inserted -
 * a cue change used to need every show refilled by hand.
 */
class Application_Model_CuePoints
{
    /** Same parameters as the analyzer (analyzer/pipeline/_ffmpeg.py). */
    public const SILENCE_NOISE_DB = -60;
    public const SILENCE_MIN_SECONDS = 0.3;

    /** Files longer than this are skipped by the library action (a full
     *  decode of an hour-long show takes ~10 s; the action is for jingles). */
    public const DETECT_MAX_SECONDS = 900;

    /*
     * RASTATIME 2026-11-28 - cue points at the on-air level (BACKLOG dead air
     * 2026-11-27, option C-a).  A long fade-out stays above the -60 dB peak
     * of the silence detection for many seconds while its RMS + gain is
     * already under the dead-air detector's -50 dB (blank.detect, 8 s): the
     * 3 s crossfade cannot hide it and the detector raised short alarms.
     * On top of the silence detection's cue points: cue out = end of the
     * last 100 ms window at >= -50 dB on air + 1 s, cue in = start of the
     * first one - 0.5 s; only for a move > 3 s, and not beyond 30 s (end) /
     * 15 s (top) - a longer quiet passage may be meant and is reported.
     * Twin of backend/shared/rastatime_shared/cue_levels.py; both answer the
     * cases in backend/shared/tests/cue_level_cases.json
     * (scripts/cue_levels_check.php runs them here).
     */
    public const LEVEL_THRESHOLD_DB = -50.0;
    public const LEVEL_WINDOW_S = 0.1;
    public const CUE_OUT_MARGIN_S = 1.0;
    public const CUE_IN_MARGIN_S = 0.5;
    public const LEVEL_MIN_MOVE_S = 3.0;
    public const LEVEL_MAX_TRIM_OUT_S = 30.0;
    public const LEVEL_MAX_TRIM_IN_S = 15.0;
    public const LEVEL_MIN_CLIP_S = 1.0;
    public const LEVEL_RATE = 22050;
    /** The playout's REPLAYGAIN_REFERENCE_LUFS (player/schedule.py). */
    public const REPLAYGAIN_REFERENCE_LUFS = -18.0;
    private const LEVEL_EPS = 1e-6;

    /**
     * The ffmpeg binary: FFMPEG_PATH (the analyzer's variable), else the
     * Windows install location, else whatever is on the PATH.
     */
    public static function ffmpegBinary()
    {
        $env = getenv('FFMPEG_PATH');
        if ($env && is_file($env)) {
            return $env;
        }
        foreach (['C:/ffmpeg/bin/ffmpeg.exe', '/usr/bin/ffmpeg'] as $candidate) {
            if (is_file($candidate)) {
                return $candidate;
            }
        }

        return 'ffmpeg';
    }

    /**
     * Seconds as the cc_files interval columns store them.
     *
     * RASTATIME 2026-12-14 - "%F", not "%f": PHP's "%f" follows the numeric
     * locale, and under a German, French or Spanish interface it wrote
     * "00:00:00,000000" - PostgreSQL refused the interval and every save of
     * the track editor failed with 500 ("The metadata could not be saved").
     */
    public static function formatSeconds($seconds)
    {
        $seconds = max(0.0, (float) $seconds);
        $hours = floor($seconds / 3600);
        $seconds -= $hours * 3600;
        $minutes = floor($seconds / 60);
        $seconds -= $minutes * 60;

        return sprintf('%02d:%02d:%09.6F', $hours, $minutes, $seconds);
    }

    /**
     * Cue in / cue out against the file length: cue in never below 0, cue
     * out never past the end, and at least a moment of audio between them
     * (otherwise the whole file).  Returns [cuein, cueout] in seconds.
     */
    public static function clamp($cueinSeconds, $cueoutSeconds, $lengthSeconds)
    {
        $length = max(0.0, (float) $lengthSeconds);
        $cuein = max(0.0, (float) $cueinSeconds);
        $cueout = (float) $cueoutSeconds;
        if ($length > 0 && $cueout > $length) {
            $cueout = $length;
        }
        if ($cueout <= 0 && $length > 0) {
            $cueout = $length;
        }
        if ($cuein >= $cueout - 0.05) {
            $cuein = 0.0;
            $cueout = $length > 0 ? $length : $cueout;
        }

        return [$cuein, $cueout];
    }

    /**
     * Detect the cue points of an audio file with ffmpeg's silencedetect
     * (the analyzer's parameters).  Cue in = end of a silence that starts
     * at the top, cue out = start of a silence that runs to the end.
     * With $gainDb (the file's on-air gain, see onAirGainForFile) the
     * on-air level rule moves them further (levelCues).
     * Returns [cuein, cueout] in seconds, or null when ffmpeg is not
     * available or said nothing usable.
     *
     * @param string     $absolutePath
     * @param float      $lengthSeconds the file length from cc_files
     * @param null|float $gainDb        null: silence detection only (as before 2026-11-28)
     */
    public static function detect($absolutePath, $lengthSeconds, $gainDb = null)
    {
        $result = self::detectDetailed($absolutePath, $lengthSeconds, $gainDb);

        return $result === null ? null : $result['cues'];
    }

    /** The silence detection filter (the analyzer's parameters). */
    public static function silenceFilter()
    {
        return sprintf(
            'highpass=frequency=80,silencedetect=noise=%ddB:duration=%s',
            self::SILENCE_NOISE_DB,
            rtrim(rtrim(number_format(self::SILENCE_MIN_SECONDS, 2, '.', ''), '0'), '.')
        );
    }

    /**
     * RASTATIME 2026-11-28 - one decode, two branches: the silence
     * detection (mapped output [out]) and the RMS level per 100 ms (both
     * channels, full-scale square = 0 dB), both reported on stderr.  Same
     * string as cue_levels.measure_filter_graph() in Python.
     */
    public static function measureFilterGraph()
    {
        $samples = (int) round(self::LEVEL_RATE * self::LEVEL_WINDOW_S);

        return '[0:a]asplit=2[s][l];'
            . '[s]' . self::silenceFilter() . '[out];'
            . '[l]aresample=' . self::LEVEL_RATE . ',asetnsamples=n=' . $samples . ':p=0,'
            . 'astats=metadata=1:reset=1:measure_perchannel=none:measure_overall=RMS_level,'
            . 'ametadata=mode=print:key=lavfi.astats.Overall.RMS_level,anullsink';
    }

    /**
     * ffmpeg's stderr for $absolutePath with the given filter arguments, or
     * null when ffmpeg could not start or failed.
     *
     * @param string[] $filterArgs
     */
    private static function runFfmpeg($absolutePath, array $filterArgs)
    {
        // RASTATIME 2026-11-01 - no shell: escapeshellarg() replaces "!" and
        // "%" with spaces on Windows, so every path with one of them failed
        // (383 of 24,857 library files in the first full dry run).  The
        // array form of proc_open quotes the arguments itself.
        $null = PHP_OS_FAMILY === 'Windows' ? 'NUL' : '/dev/null';
        $command = array_merge(
            [self::ffmpegBinary(), '-hide_banner', '-nostats', '-i', $absolutePath, '-vn'],
            $filterArgs,
            ['-f', 'null', $null]
        );
        // the filters report on stderr.  RASTATIME 2026-11-28 - into a
        // temporary file, not a pipe: PHP reads a Windows pipe in small
        // polled steps, and the ~600 KB of level lines of a 6-minute track
        // took 2.3 s through a pipe against 0.87 s through a file.
        $errFile = @tempnam(sys_get_temp_dir(), 'rtcue');
        if ($errFile === false) {
            Logging::warn('CuePoints::detect: no temporary file for ' . $absolutePath);

            return null;
        }
        $descriptors = [0 => ['file', $null, 'r'], 1 => ['file', $null, 'w'], 2 => ['file', $errFile, 'w']];
        $pipes = [];
        $process = @proc_open($command, $descriptors, $pipes);
        if (!is_resource($process)) {
            @unlink($errFile);
            Logging::warn('CuePoints::detect: could not start ffmpeg for ' . $absolutePath);

            return null;
        }
        $code = proc_close($process);
        $stderr = @file_get_contents($errFile);
        @unlink($errFile);
        if ($code !== 0 || $stderr === false) {
            Logging::warn('CuePoints::detect: ffmpeg exited ' . $code . ' for ' . $absolutePath);

            return null;
        }

        return (string) $stderr;
    }

    /**
     * RASTATIME 2026-11-28 - detect() with the details the bulk script
     * reports: ['base' => [in, out] of the silence detection, 'cues' =>
     * [in, out] after the level rule, 'note' => the rule's note ("" when
     * it changed nothing, see levelCues; "levels-failed" when only the
     * silence detection could run), 'gain' => $gainDb, 'windows' => number
     * of level windows].  Null when ffmpeg is not available or failed.
     *
     * @param string     $absolutePath
     * @param float      $lengthSeconds
     * @param null|float $gainDb
     */
    public static function detectDetailed($absolutePath, $lengthSeconds, $gainDb = null)
    {
        if (!is_file($absolutePath)) {
            return null;
        }
        $length = (float) $lengthSeconds;
        $note = '';
        $levels = [];
        $stderr = null;
        if ($gainDb !== null) {
            $stderr = self::runFfmpeg($absolutePath, ['-filter_complex', self::measureFilterGraph(), '-map', '[out]']);
            if ($stderr === null) {
                // never worse than before: fall back to the silence detection alone
                $note = 'levels-failed';
            } else {
                $levels = self::parseLevels($stderr);
            }
        }
        if ($stderr === null) {
            $stderr = self::runFfmpeg($absolutePath, ['-filter', self::silenceFilter()]);
            if ($stderr === null) {
                return null;
            }
        }
        $base = self::cuesFromSilences(self::parseSilences($stderr), $length);
        $cues = $base;
        if ($gainDb !== null && $note === '') {
            $rule = self::levelCues($levels, (float) $gainDb, $base[0], $base[1]);
            $cues = self::clamp($rule[0], $rule[1], $length);
            $note = $rule[2];
        }

        return ['base' => $base, 'cues' => $cues, 'note' => $note, 'gain' => $gainDb, 'windows' => count($levels)];
    }

    /** "-inf", "nan" and anything unreadable count as digital silence. */
    private static function levelDb($raw)
    {
        $raw = trim((string) $raw);
        if (!is_numeric($raw)) {
            return -INF;
        }
        $value = (float) $raw;

        return is_nan($value) ? -INF : $value;
    }

    /**
     * RASTATIME 2026-11-28 - ffmpeg's stderr -> RMS level (dBFS) per window,
     * index i = the window starting at i * 0.1 s; a window ffmpeg skipped
     * stays at -INF.  Twin of cue_levels.parse_levels().
     *
     * @return float[]
     */
    public static function parseLevels($ffmpegOutput)
    {
        $levels = [];
        if (!preg_match_all(
            '/pts_time:(-?[0-9.]+)[^\n]*\n[^\n]*lavfi\.astats\.Overall\.RMS_level=(\S+)/',
            (string) $ffmpegOutput,
            $m,
            PREG_SET_ORDER
        )) {
            return [];
        }
        foreach ($m as $hit) {
            if (!is_numeric($hit[1])) {
                continue;
            }
            $index = (int) round((float) $hit[1] / self::LEVEL_WINDOW_S);
            if ($index < 0) {
                continue;
            }
            for ($i = count($levels); $i < $index; ++$i) {
                $levels[$i] = -INF;
            }
            $levels[$index] = self::levelDb($hit[2]);
        }
        ksort($levels);

        return array_values($levels);
    }

    /**
     * RASTATIME 2026-11-28 - the on-air level rule (see the constants above)
     * on top of the silence detection's cue points.  Returns [cuein,
     * cueout, note]; note is "" or "+"-joined: tail, head, tail-over-cap,
     * head-over-cap, no-signal, clip-too-short.  Twin of
     * cue_levels.level_cues().
     *
     * @param float[] $levels RMS dBFS per 100 ms window from the file start
     */
    public static function levelCues(array $levels, $gainDb, $baseIn, $baseOut)
    {
        $baseIn = (float) $baseIn;
        $baseOut = (float) $baseOut;
        $gainDb = (float) $gainDb;
        $first = max(0, (int) ceil($baseIn / self::LEVEL_WINDOW_S - self::LEVEL_EPS));
        $last = min(count($levels), (int) floor($baseOut / self::LEVEL_WINDOW_S + self::LEVEL_EPS)); // exclusive
        $loudFirst = null;
        $loudLast = null;
        for ($i = $first; $i < $last; ++$i) {
            if ($levels[$i] + $gainDb >= self::LEVEL_THRESHOLD_DB) {
                if ($loudFirst === null) {
                    $loudFirst = $i;
                }
                $loudLast = $i;
            }
        }
        if ($loudFirst === null) {
            return [$baseIn, $baseOut, 'no-signal'];
        }
        $notes = [];
        $cuein = $baseIn;
        $cueout = $baseOut;

        $outCandidate = round(($loudLast + 1) / 10 + self::CUE_OUT_MARGIN_S, 3);
        $trim = $baseOut - $outCandidate;
        if ($trim > self::LEVEL_MIN_MOVE_S + self::LEVEL_EPS) {
            if ($trim > self::LEVEL_MAX_TRIM_OUT_S + self::LEVEL_EPS) {
                $notes[] = 'tail-over-cap';
            } else {
                $cueout = $outCandidate;
                $notes[] = 'tail';
            }
        }

        $inCandidate = round($loudFirst / 10 - self::CUE_IN_MARGIN_S, 3);
        $lead = $inCandidate - $baseIn;
        if ($lead > self::LEVEL_MIN_MOVE_S + self::LEVEL_EPS) {
            if ($lead > self::LEVEL_MAX_TRIM_IN_S + self::LEVEL_EPS) {
                $notes[] = 'head-over-cap';
            } else {
                $cuein = $inCandidate;
                $notes[] = 'head';
            }
        }

        if ($cueout - $cuein < self::LEVEL_MIN_CLIP_S) {
            return [$baseIn, $baseOut, 'clip-too-short'];
        }

        return [$cuein, $cueout, implode('+', $notes)];
    }

    /** A finite number or null ("", null, text). */
    private static function numberOrNull($value)
    {
        if ($value === null || $value === '' || !is_numeric($value)) {
            return null;
        }
        $number = (float) $value;

        return is_finite($number) ? $number : null;
    }

    /**
     * RASTATIME 2026-11-28 - the playout's per-track gain (file_gain_db in
     * backend/playout/rastatime_playout/player/schedule.py) for one file.
     * $mode: off | replaygain | r128; $args keys: target_lufs,
     * true_peak_ceiling_dbtp, replay_gain_offset, loudness_lufs,
     * true_peak_dbtp, replay_gain, fixed_gain_db (the track type's fixed
     * gain when its loudness analysis is off, else absent / null).  Twin of
     * cue_levels.on_air_gain_db().
     */
    public static function onAirGainDb($mode, array $args)
    {
        $fixed = self::numberOrNull($args['fixed_gain_db'] ?? null);
        if ($fixed !== null && in_array($mode, ['r128', 'replaygain'], true)) {
            return round($fixed, 2);
        }
        $rg = self::numberOrNull($args['replay_gain'] ?? null) ?? 0.0;
        if ($mode === 'r128') {
            $target = self::numberOrNull($args['target_lufs'] ?? null) ?? -23.0;
            $ceiling = self::numberOrNull($args['true_peak_ceiling_dbtp'] ?? null) ?? -1.0;
            $loudness = self::numberOrNull($args['loudness_lufs'] ?? null);
            if ($loudness === null) {
                return round($rg + ($target - self::REPLAYGAIN_REFERENCE_LUFS), 2);
            }
            $gain = $target - $loudness;
            $peak = self::numberOrNull($args['true_peak_dbtp'] ?? null);
            if ($gain > 0 && $peak !== null && $peak + $gain > $ceiling) {
                $gain = max(0.0, $ceiling - $peak);
            }

            return round($gain, 2);
        }
        if ($mode === 'replaygain') {
            return round($rg + (self::numberOrNull($args['replay_gain_offset'] ?? null) ?? 0.0), 2);
        }

        return 0.0;
    }

    /**
     * RASTATIME 2026-11-28 - the on-air gain of a library file with the
     * current Settings -> Streams -> Loudness Normalization; null when the
     * file row cannot be read (the caller then detects without the level
     * rule).
     */
    public static function onAirGainForFile($fileId)
    {
        try {
            $row = Application_Common_Database::prepareAndExecute(
                "SELECT f.loudness_lufs, f.true_peak_dbtp, f.replay_gain,
                        to_jsonb(t) ->> 'analyze_loudness' AS analyze_loudness,
                        to_jsonb(t) ->> 'fixed_gain_db' AS fixed_gain_db
                   FROM cc_files f LEFT JOIN cc_track_types t ON t.id = f.track_type_id
                  WHERE f.id = :id",
                [':id' => (int) $fileId],
                Application_Common_Database::SINGLE
            );
        } catch (Exception $e) {
            Logging::warn('CuePoints::onAirGainForFile ' . (int) $fileId . ': ' . $e->getMessage());

            return null;
        }
        if (!$row) {
            return null;
        }
        $fixed = null;
        if (($row['analyze_loudness'] ?? null) === 'false') {
            // the API's rule (track_type_gain.py): unreadable = 0, at most +-30 dB
            $limit = Application_Model_Tracktype::FIXED_GAIN_LIMIT_DB;
            $fixed = is_numeric($row['fixed_gain_db']) ? max(-$limit, min($limit, (float) $row['fixed_gain_db'])) : 0.0;
        }

        return self::onAirGainDb(Application_Model_Preference::getLoudnessMode(), [
            'target_lufs' => Application_Model_Preference::getLoudnessTargetLufs(),
            'true_peak_ceiling_dbtp' => Application_Model_Preference::getLoudnessTruePeakDbtp(),
            'replay_gain_offset' => Application_Model_Preference::getReplayGainModifier(),
            'loudness_lufs' => $row['loudness_lufs'],
            'true_peak_dbtp' => $row['true_peak_dbtp'],
            'replay_gain' => $row['replay_gain'],
            'fixed_gain_db' => $fixed,
        ]);
    }

    /**
     * silencedetect lines -> list of [start, end]; a silence that runs to
     * the end of the file has no silence_end line and gets INF.
     */
    public static function parseSilences($ffmpegOutput)
    {
        $silences = [];
        $start = null;
        if (preg_match_all('/silence_(start|end): (-?\d+(?:\.\d+)?)/', $ffmpegOutput, $m, PREG_SET_ORDER)) {
            foreach ($m as $hit) {
                if ($hit[1] === 'start') {
                    $start = (float) $hit[2];
                } elseif ($start !== null) {
                    $silences[] = [$start, (float) $hit[2]];
                    $start = null;
                }
            }
        }
        if ($start !== null) {
            $silences[] = [$start, INF];
        }

        return $silences;
    }

    /**
     * The analyzer's rule: only a silence at the very top moves the cue in,
     * only a silence that reaches the end moves the cue out.
     */
    public static function cuesFromSilences(array $silences, $lengthSeconds)
    {
        $length = (float) $lengthSeconds;
        $cuein = 0.0;
        $cueout = $length;
        foreach ($silences as $silence) {
            [$s, $e] = $silence;
            if (abs(max(0.0, $s)) <= 0.1) {
                $cuein = max(0.0, min($e, $length));
            } elseif (abs(min($e, $length) - $length) <= 0.1) {
                $cueout = max(0.0, min($s, $length));
            }
        }

        return self::clamp($cuein, $cueout, $length);
    }

    /**
     * Copy the file's cue points into the rows of the upcoming shows that
     * schedule it (rows that have not started; the running row and the
     * past are left alone).  ``ends`` is NOT touched here - the caller
     * lays the instances out again (calculateCrossfades reads clip_length).
     *
     * @return int[] the ids of the instances that changed
     */
    public static function applyToFutureRows($fileId, $con = null)
    {
        $con = $con ?: Propel::getConnection(CcSchedulePeer::DATABASE_NAME);
        $stmt = $con->prepare(
            'UPDATE cc_schedule s SET cue_in = f.cuein, cue_out = f.cueout, clip_length = f.cueout - f.cuein'
            . ' FROM cc_files f, cc_show_instances i'
            . ' WHERE f.id = s.file_id AND i.id = s.instance_id AND s.file_id = :fid'
            . " AND s.starts > (now() at time zone 'utc') AND i.modified_instance = false"
            . ' AND (s.cue_in IS DISTINCT FROM f.cuein OR s.cue_out IS DISTINCT FROM f.cueout)'
            . ' RETURNING s.instance_id'
        );
        $stmt->bindValue(':fid', (int) $fileId, PDO::PARAM_INT);
        $stmt->execute();
        $instances = [];
        foreach ($stmt->fetchAll(PDO::FETCH_COLUMN, 0) as $id) {
            $instances[(int) $id] = (int) $id;
        }

        return array_values($instances);
    }

    /**
     * The same for a webstream's default length (2026-09-30, second half
     * of the day): the rows copy it at insertion, so a longer relay that
     * should fill a show did not reach the shows already built.  Rows
     * that have not started take the new length; the callers lay the
     * instances out again.
     *
     * @return int[] the ids of the instances that changed
     */
    public static function applyWebstreamLengthToFutureRows($streamId, $con = null)
    {
        $con = $con ?: Propel::getConnection(CcSchedulePeer::DATABASE_NAME);
        $stmt = $con->prepare(
            'UPDATE cc_schedule s SET clip_length = w.length, cue_out = w.length'
            . ' FROM cc_webstream w, cc_show_instances i'
            . ' WHERE w.id = s.stream_id AND i.id = s.instance_id AND s.stream_id = :sid'
            . " AND s.starts > (now() at time zone 'utc') AND i.modified_instance = false"
            . ' AND s.clip_length IS DISTINCT FROM w.length'
            . ' RETURNING s.instance_id'
        );
        $stmt->bindValue(':sid', (int) $streamId, PDO::PARAM_INT);
        $stmt->execute();
        $instances = [];
        foreach ($stmt->fetchAll(PDO::FETCH_COLUMN, 0) as $id) {
            $instances[(int) $id] = (int) $id;
        }

        return array_values($instances);
    }

    /**
     * Lay the given instances out again and tell the playout.
     */
    public static function relayoutInstances(array $instanceIds)
    {
        if (!$instanceIds) {
            return 0;
        }
        CcSchedulePeer::clearInstancePool();   // the rows were changed with raw SQL
        $scheduler = new Application_Model_Scheduler(false);
        $done = 0;
        foreach (array_unique($instanceIds) as $id) {
            try {
                $scheduler->calculateCrossfades((int) $id);
                // RASTATIME 2026-10-23 - calculateCrossfades moves the rows but
                // leaves cc_show_instances.time_filled alone; after a cue or
                // webstream-length change the fill bar, "is full", the Auto DJ
                // threshold and the "View" total kept the old laid-out length
                // (seen: BBC News 19:00 at 420.84 s with rows ending 419.84 s).
                $instance = CcShowInstancesQuery::create()->findPk((int) $id);
                if ($instance !== null) {
                    $instance->updateDbTimeFilled(Propel::getConnection());
                }
                ++$done;
            } catch (Exception $e) {
                Logging::warn('CuePoints::relayoutInstances: instance ' . $id . ': ' . $e->getMessage());
            }
        }
        if ($done) {
            Application_Model_RabbitMq::PushSchedule();
        }

        return $done;
    }
}
