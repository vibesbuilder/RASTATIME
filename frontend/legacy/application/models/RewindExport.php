<?php

/**
 * RASTATIME 2026-12-06 - catch-up export to RASTAREWIND (ARCHITECTURE
 * 23.151): validation of the settings and the SSH key pair.
 *
 * The key pair lives in <config dir>/rewind/ next to rastatime.conf
 * (outside git).  The web server creates it with ssh-keygen and restricts
 * the private key to SYSTEM and the Administrators - OpenSSH refuses a key
 * others may read, and RASTATIME-WORKER (SYSTEM, like the web server) uses
 * it for sftp.  RASTATIME never reads, logs or shows the private key; the
 * page shows the public key, which goes to the RASTAREWIND operator.
 */
class Application_Model_RewindExport
{
    public const KEY_NAME = 'id_ed25519';
    public const KEY_COMMENT = 'rastatime-export';

    /** the same tests as rastatime_worker/rewind_export.py */
    public const HOST_PATTERN = '/^[A-Za-z0-9.-]{1,253}$/';
    public const USER_PATTERN = '/^[A-Za-z0-9._-]{1,64}$/';
    public const FINGERPRINT_PATTERN = '/^SHA256:[A-Za-z0-9+\/]{43}=?$/';
    public const UNSAFE_PATTERN = '/["\\\\*?\[\]\x00-\x1f]/';

    /**
     * RASTATIME 2026-12-18 - the stretch of the schedule RASTAREWIND holds
     * in full (catch-up links of the Latest Shows widget, ARCHITECTURE
     * 23.175): an episode counts when it starts at or after the window start
     * (00:00 station time, N days before today - contract section 2) and
     * ends at or before `delivered_until` (section 7, the worker's report).
     * null while the export is off or has not delivered anything.
     *
     * `current` (§23.176): `delivered_until` is at most
     * RANGE_CURRENT_SECONDS behind now.  It lags about an hour in normal
     * running (a 60-minute part is sent after it ended); much more means an
     * outage or a backfill after the window was raised - the worker then
     * reports the start of the oldest hour still due.
     *
     * @param ?DateTime $now for tests; default the current time
     *
     * @return ?array{from: DateTime, until: DateTime, current: bool} both in UTC
     */
    public static function deliveredRange(?DateTime $now = null): ?array
    {
        $settings = Application_Model_Preference::getRewindExportSettings();
        if (!$settings['enabled']) {
            return null;
        }
        $status = Application_Model_Preference::getRewindExportStatus();
        if (empty($status['delivered_until'])) {
            return null;
        }
        $utc = new DateTimeZone('UTC');
        try {
            $until = new DateTime($status['delivered_until']);
            $until->setTimezone($utc);
            $zone = new DateTimeZone((string) (Application_Model_Preference::GetDefaultTimezone() ?: 'UTC'));
        } catch (Exception $e) {
            return null;
        }
        // the window of the worker's last run (what RASTAREWIND was told),
        // else the setting
        $days = $status['window_days'] ?? $settings['window_days'];
        $days = max(1, min(Application_Model_Preference::REWIND_WINDOW_MAX, (int) $days));
        $now = $now ? clone $now : new DateTime('now', $utc);
        $from = clone $now;
        $from->setTimezone($zone);
        $from->setTime(0, 0, 0);
        $from->modify('-' . $days . ' days');
        $from->setTimezone($utc);
        $current = $until->getTimestamp() >= $now->getTimestamp() - self::RANGE_CURRENT_SECONDS;

        return ['from' => $from, 'until' => $until, 'current' => $current];
    }

    /** how far `delivered_until` may lag behind now and still count as current */
    public const RANGE_CURRENT_SECONDS = 7200;

    /** days the calendar is filled beyond "Days ahead", so that the fill runs about once a week */
    public const FILL_RESERVE_DAYS = 7;

    /**
     * RASTATIME 2026-12-22 (23.181) - the instant (UTC) up to which the dates
     * of repeated shows still have to be made, so that the list of planned
     * episodes reaches the end of the "Days ahead"; null when nothing is to
     * do (export or list off, or the calendar reaches that far already).
     * Used by CalendarFillTask; the worker only reads the dates.
     */
    public static function calendarFillTarget(array $settings, ?DateTime $filledUntil, string $zone, ?DateTime $now = null): ?DateTime
    {
        if (!$settings['enabled'] || $settings['upcoming_days'] < 1) {
            return null;
        }
        // 00:00 station time of the day after the last day ahead
        $need = $now ? clone $now : new DateTime('now');
        $need->setTimezone(new DateTimeZone($zone ?: 'UTC'));
        $need->setTime(0, 0, 0);
        $need->modify('+' . ($settings['upcoming_days'] + 1) . ' days');
        if ($filledUntil !== null && $filledUntil->getTimestamp() >= $need->getTimestamp()) {
            return null;
        }
        $need->modify('+' . self::FILL_RESERVE_DAYS . ' days');
        $need->setTimezone(new DateTimeZone('UTC'));

        return $need;
    }

    /** <config dir>/rewind - the folder of rastatime.conf, as the worker sees it */
    public static function keyDir(): string
    {
        $conf = (string) ($_SERVER['RASTATIME_CONFIG_FILEPATH'] ?? RASTATIME_CONFIG_FILEPATH);

        return dirname($conf) . DIRECTORY_SEPARATOR . 'rewind';
    }

    public static function hasKey(?string $dir = null): bool
    {
        $dir = $dir ?? self::keyDir();

        return is_file($dir . DIRECTORY_SEPARATOR . self::KEY_NAME)
            && is_file($dir . DIRECTORY_SEPARATOR . self::KEY_NAME . '.pub');
    }

    /** The public key line ("ssh-ed25519 AAAA... rastatime-export"), or null. */
    public static function publicKey(?string $dir = null): ?string
    {
        $dir = $dir ?? self::keyDir();
        $line = @file_get_contents($dir . DIRECTORY_SEPARATOR . self::KEY_NAME . '.pub');
        if ($line === false) {
            return null;
        }
        $line = trim($line);

        return preg_match('/^ssh-ed25519 [A-Za-z0-9+\/=]+( \S+)?$/', $line) ? $line : null;
    }

    /** OpenSSH SHA256 fingerprint of a public key line, or null. */
    public static function fingerprint(?string $publicKey): ?string
    {
        $parts = preg_split('/\s+/', trim((string) $publicKey));
        $blob = isset($parts[1]) ? base64_decode($parts[1], true) : false;
        if ($blob === false || $blob === '') {
            return null;
        }

        return 'SHA256:' . rtrim(base64_encode(hash('sha256', $blob, true)), '=');
    }

    /**
     * Normalised settings from the posted values plus the first problem
     * (translated), null when they may be stored.
     *
     * @param array $in      the posted strings
     * @param bool  $hasKey  whether the key pair exists
     * @param string $folder the 24/7 recording folder
     *
     * @return array{0: array, 1: ?string}
     */
    public static function validate(array $in, bool $hasKey, string $folder): array
    {
        $v = [
            'enabled' => !empty($in['enabled']),
            'host' => trim((string) ($in['host'] ?? '')),
            'port' => trim((string) ($in['port'] ?? '')),
            'user' => trim((string) ($in['user'] ?? '')),
            'inbox' => rtrim(trim((string) ($in['inbox'] ?? '')), '/'),
            'host_key' => trim((string) ($in['host_key'] ?? '')),
            'window_days' => trim((string) ($in['window_days'] ?? '')),
            'kbit' => trim((string) ($in['kbit'] ?? '')),
            'show_images' => !empty($in['show_images']),
            'track_covers' => !empty($in['track_covers']),
            'stats' => !empty($in['stats']),
            'upcoming_days' => trim((string) ($in['upcoming_days'] ?? '')),
        ];
        $v['port'] = $v['port'] === '' ? 22 : $v['port'];
        $v['window_days'] = $v['window_days'] === '' ? Application_Model_Preference::REWIND_WINDOW_DEFAULT : $v['window_days'];
        $v['kbit'] = $v['kbit'] === '' ? 0 : $v['kbit'];
        $v['upcoming_days'] = $v['upcoming_days'] === '' ? 0 : $v['upcoming_days'];

        $error = null;
        if ($v['host'] !== '' && !preg_match(self::HOST_PATTERN, $v['host'])) {
            $error = _('SFTP server: enter a host name or IP address (letters, digits, dots and hyphens).');
        } elseif (!ctype_digit((string) $v['port']) || (int) $v['port'] < 1 || (int) $v['port'] > 65535) {
            $error = _('Port: a number from 1 to 65535.');
        } elseif ($v['user'] !== '' && !preg_match(self::USER_PATTERN, $v['user'])) {
            $error = _('User name: letters, digits, dots, hyphens and underscores, at most 64.');
        } elseif ($v['inbox'] !== '' && (strlen($v['inbox']) > 200 || preg_match(self::UNSAFE_PATTERN, $v['inbox'])
                || in_array('..', explode('/', $v['inbox']), true))) {
            $error = _('Inbox folder: a path on the server with forward slashes, without quotes, backslashes, wildcards or "..".');
        } elseif ($v['host_key'] !== '' && !preg_match(self::FINGERPRINT_PATTERN, $v['host_key'])) {
            $error = _('Host key fingerprint: the SHA256 form, for example SHA256:abc... (43 characters after the colon).');
        } elseif (!ctype_digit((string) $v['window_days']) || (int) $v['window_days'] < 1
                || (int) $v['window_days'] > Application_Model_Preference::REWIND_WINDOW_MAX) {
            $error = sprintf(_('Window: a number of days from 1 to %d.'), Application_Model_Preference::REWIND_WINDOW_MAX);
        } elseif (!ctype_digit((string) $v['upcoming_days'])
                || (int) $v['upcoming_days'] > Application_Model_Preference::REWIND_UPCOMING_MAX) {
            $error = sprintf(_('Days ahead: a number of days from 0 to %d.'), Application_Model_Preference::REWIND_UPCOMING_MAX);
        } elseif (!ctype_digit((string) $v['kbit']) || (int) $v['kbit'] > Application_Model_Preference::REWIND_KBIT_MAX) {
            $error = _('Upload limit: a number of kbit/s, 0 = no limit.');
        } elseif ($v['enabled']) {
            if ($v['host'] === '' || $v['user'] === '' || $v['host_key'] === '') {
                $error = _('To switch the export on, enter the SFTP server, the user name and the host key fingerprint.');
            } elseif (!$hasKey) {
                $error = _('To switch the export on, create the key pair first and give the public key to RASTAREWIND.');
            } elseif (trim($folder) === '') {
                $error = _('To switch the export on, set the folder of the 24/7 recording first.');
            }
        }
        foreach (['port', 'window_days', 'kbit', 'upcoming_days'] as $key) {
            $v[$key] = (int) $v[$key];
        }

        return [$v, $error];
    }

    /**
     * Create the key pair; an existing one is replaced only with $replace.
     * Returns ['ok' => true, 'public_key' => ..., 'fingerprint' => ...] or
     * ['ok' => false, 'error' => ...].
     */
    public static function createKey(bool $replace, ?string $dir = null): array
    {
        $dir = $dir ?? self::keyDir();
        $key = $dir . DIRECTORY_SEPARATOR . self::KEY_NAME;
        if (self::hasKey($dir) && !$replace) {
            return ['ok' => false, 'error' => _('A key pair exists already.')];
        }
        if (!is_dir($dir) && !@mkdir($dir, 0700, true) && !is_dir($dir)) {
            return ['ok' => false, 'error' => sprintf(_('The folder %s could not be created.'), $dir)];
        }
        $new = $key . '.new';
        self::remove($new);
        self::remove($new . '.pub');
        $code = self::run([self::openSshTool('ssh-keygen.exe'), '-q', '-t', 'ed25519', '-N', '', '-C', self::KEY_COMMENT, '-f', $new]);
        if ($code !== 0 || !is_file($new) || !is_file($new . '.pub')) {
            self::remove($new);
            self::remove($new . '.pub');
            Logging::warn('RewindExport::createKey: ssh-keygen exited ' . $code);

            return ['ok' => false, 'error' => _('ssh-keygen could not create the key pair (OpenSSH client installed?).')];
        }
        if (PHP_OS_FAMILY === 'Windows') {
            // only SYSTEM (the services) and the Administrators: OpenSSH
            // refuses a private key that other accounts could read
            $code = self::run(['icacls', $new, '/inheritance:r', '/grant:r', '*S-1-5-18:F', '*S-1-5-32-544:F']);
            if ($code !== 0) {
                self::remove($new);
                self::remove($new . '.pub');
                Logging::warn('RewindExport::createKey: icacls exited ' . $code);

                return ['ok' => false, 'error' => _('The access rights of the new private key could not be restricted - nothing was changed.')];
            }
        }
        self::remove($key);
        self::remove($key . '.pub');
        if (!@rename($new, $key) || !@rename($new . '.pub', $key . '.pub')) {
            return ['ok' => false, 'error' => _('The new key pair could not be put in place.')];
        }
        $public = self::publicKey($dir);
        Logging::info('RewindExport: key pair ' . ($replace ? 'replaced' : 'created') . ' (' . self::fingerprint($public) . ')');

        return ['ok' => true, 'public_key' => $public, 'fingerprint' => self::fingerprint($public)];
    }

    /**
     * Deletes a file when it is there.  A missing one is no error, and
     * @unlink alone is not enough: the legacy shutdown logger reports the
     * suppressed warning as ERR (seen 2026-12-08 on the first key pair).
     */
    private static function remove(string $path): void
    {
        if (is_file($path)) {
            @unlink($path);
        }
    }

    private static function openSshTool(string $exe): string
    {
        if (PHP_OS_FAMILY !== 'Windows') {
            return preg_replace('/\.exe$/', '', $exe);
        }
        $root = getenv('SystemRoot') ?: 'C:\Windows';

        return $root . '\System32\OpenSSH\\' . $exe;
    }

    /** Runs a program without a shell and without its output; its exit code (-1 = not started). */
    private static function run(array $command): int
    {
        $null = PHP_OS_FAMILY === 'Windows' ? 'NUL' : '/dev/null';
        $pipes = [];
        $process = @proc_open(
            $command,
            [0 => ['file', $null, 'r'], 1 => ['file', $null, 'w'], 2 => ['file', $null, 'w']],
            $pipes,
            null,
            self::childEnvironment()
        );

        return is_resource($process) ? proc_close($process) : -1;
    }

    /**
     * RASTATIME 2026-12-08 - environment of ssh-keygen / icacls.  mod_fcgid
     * starts php-cgi with seven variables only (COMSPEC, PATH, PATHEXT,
     * PHPRC, SYSTEMROOT, WINDIR and its shutdown event); Win32-OpenSSH exits
     * 255 without a word when PROGRAMDATA is missing (its configuration lives
     * in %PROGRAMDATA%\ssh).  Only variables of the process itself are passed
     * on (getenv local_only), never the FastCGI request values.  Null = inherit
     * (not Windows).
     */
    private static function childEnvironment(): ?array
    {
        if (PHP_OS_FAMILY !== 'Windows') {
            return null;
        }
        $env = [];
        foreach (['SystemRoot', 'WINDIR', 'SystemDrive', 'PATH', 'PATHEXT', 'COMSPEC', 'TEMP', 'TMP', 'PROGRAMDATA'] as $name) {
            $value = getenv($name, true);
            if (is_string($value) && $value !== '') {
                $env[$name] = $value;
            }
        }
        $env['SystemRoot'] = $env['SystemRoot'] ?? 'C:\Windows';
        $env['PROGRAMDATA'] = $env['PROGRAMDATA'] ?? (substr($env['SystemRoot'], 0, 2) . '\ProgramData');

        return $env;
    }
}
