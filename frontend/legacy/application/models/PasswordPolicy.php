<?php

/**
 * RASTATIME 2026-12-09 - what a new password of a user account has to meet
 * (operator Go: minimum 12 characters, evaluation 2026-12-09).
 *
 * Checked wherever a password is SET: Settings -> Users (AddUser), My
 * profile (EditUser), the reset link (PasswordChange) and the users.csv
 * import.  Passwords already stored stay valid; the login never checks them.
 *
 * - at least Settings -> General -> Minimum Password Length characters
 *   (default 12, 8..64); no rules about digits / capitals / symbols, spaces
 *   are allowed (pass phrases);
 * - at most 72 bytes: bcrypt reads only the first 72 bytes - PHP's
 *   password_hash cuts the rest silently, Python bcrypt 5 (the API's Basic
 *   Auth) refuses longer input, so such an account would work in the web
 *   login but not through the API;
 * - not one of the 19,640 common passwords Django ships (data/, BSD), also
 *   not one with digits or symbols merely added at the start or end
 *   ("password1234");
 * - not the login, the first or last name or the name part of the e-mail
 *   address (each from 4 characters on, case-insensitive);
 * - at least 5 different characters, not digits only, not one run like
 *   "abcdefghijkl", not a short part repeated ("abcabcabcabc").
 *
 * problems() returns the translated reasons; an empty list = acceptable.
 * The password itself is never logged or returned.
 */
class Application_Model_PasswordPolicy
{
    public const MIN_LENGTH_DEFAULT = 12;
    public const MIN_LENGTH_LOW = 8;
    public const MIN_LENGTH_HIGH = 64;
    public const MAX_BYTES = 72;
    public const MIN_DISTINCT = 5;
    private const CONTEXT_MIN_CHARS = 4;

    /** @var null|array<string, true> lowercased common passwords */
    private static $common;

    public static function clampMinLength(int $value): int
    {
        return max(self::MIN_LENGTH_LOW, min(self::MIN_LENGTH_HIGH, $value));
    }

    public static function minLength(): int
    {
        return Application_Model_Preference::getPasswordMinLength();
    }

    /**
     * @param array $context the account: login, first_name, last_name, email
     *
     * @return string[] translated reasons, empty when the password is fine
     */
    public static function problems(string $password, array $context = [], ?int $minLength = null): array
    {
        $min = self::clampMinLength($minLength ?? self::minLength());
        $problems = [];

        $chars = mb_strlen($password, 'UTF-8');
        if ($chars < $min) {
            $problems[] = sprintf(_('The password needs at least %d characters.'), $min);
        }
        if (strlen($password) > self::MAX_BYTES) {
            $problems[] = sprintf(
                _('The password may be at most %d bytes long (umlauts and other special characters count as two or more).'),
                self::MAX_BYTES
            );
        }
        if ($password === '') {
            return $problems;
        }

        $lower = mb_strtolower($password, 'UTF-8');
        $core = self::core($lower);
        if (self::isCommon($lower)) {
            $problems[] = _('This password is one of the most common passwords.');
        } elseif ($core !== $lower && mb_strlen($core, 'UTF-8') >= self::CONTEXT_MIN_CHARS && self::isCommon($core)) {
            $problems[] = _('This password is a common password with digits or characters added.');
        }

        if (self::containsContext($lower, $context)) {
            $problems[] = _('The password must not contain the login, the first or last name or the name part of the e-mail address.');
        }

        $letters = mb_str_split($lower, 1, 'UTF-8');
        if (count(array_unique($letters)) < self::MIN_DISTINCT) {
            $problems[] = sprintf(_('The password needs at least %d different characters.'), self::MIN_DISTINCT);
        } elseif (ctype_digit($password)) {
            $problems[] = _('A password of digits only is not allowed.');
        } elseif (self::isRun($letters)) {
            $problems[] = _('A run of consecutive characters (like abcdef or 123456) is not allowed.');
        } elseif (self::isRepetition($letters)) {
            $problems[] = _('A short part repeated (like abcabc) is not allowed.');
        }

        return $problems;
    }

    /** The lowercased password without digits, symbols and spaces at both ends. */
    private static function core(string $lower): string
    {
        return (string) preg_replace('/^[^\p{L}]+|[^\p{L}]+$/u', '', $lower);
    }

    private static function isCommon(string $lower): bool
    {
        if ($lower === '') {
            return false;
        }
        if (self::$common === null) {
            self::$common = [];
            $file = dirname(__DIR__) . '/data/common-passwords.txt.gz';
            $lines = is_file($file) ? @gzfile($file) : false;
            if ($lines === false) {
                Logging::warn('password policy: common-password list not readable: ' . $file);
            } else {
                foreach ($lines as $line) {
                    $entry = trim($line);
                    if ($entry !== '') {
                        self::$common[$entry] = true;
                    }
                }
            }
        }

        return isset(self::$common[trim($lower)]);
    }

    private static function containsContext(string $lower, array $context): bool
    {
        foreach (['login', 'first_name', 'last_name', 'email'] as $key) {
            $value = trim((string) ($context[$key] ?? ''));
            if ($key === 'email' && strpos($value, '@') !== false) {
                $value = substr($value, 0, strpos($value, '@'));
            }
            $value = mb_strtolower($value, 'UTF-8');
            if (mb_strlen($value, 'UTF-8') >= self::CONTEXT_MIN_CHARS && mb_strpos($lower, $value, 0, 'UTF-8') !== false) {
                return true;
            }
        }

        return false;
    }

    /** Every character one up (or one down) from the one before: "abcdef", "987654". */
    private static function isRun(array $letters): bool
    {
        $step = null;
        for ($i = 1, $n = count($letters); $i < $n; ++$i) {
            $diff = mb_ord($letters[$i], 'UTF-8') - mb_ord($letters[$i - 1], 'UTF-8');
            if (abs($diff) !== 1 || ($step !== null && $diff !== $step)) {
                return false;
            }
            $step = $diff;
        }

        return true;
    }

    /** The whole password is one shorter part repeated: "abcabcabcabc". */
    private static function isRepetition(array $letters): bool
    {
        $n = count($letters);
        for ($unit = 1; $unit <= intdiv($n, 2); ++$unit) {
            if ($n % $unit !== 0) {
                continue;
            }
            $part = array_slice($letters, 0, $unit);
            $same = true;
            for ($i = $unit; $i < $n; ++$i) {
                if ($letters[$i] !== $part[$i % $unit]) {
                    $same = false;

                    break;
                }
            }
            if ($same) {
                return true;
            }
        }

        return false;
    }
}
