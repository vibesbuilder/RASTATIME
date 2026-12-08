<?php

/**
 * RASTATIME 2026-12-08 - library covers without the application.
 *
 * Every row of the library table loads its cover as its own request; a
 * page of 2000 rows asked for up to 136 covers a second over HTTP/2.
 * library/artwork ran the whole application for each of them: one
 * database connection for the session table and a second one for the
 * track lookup.  On 2026-11-15, 2026-11-22 and 2026-12-02 such bursts
 * took every connection the database role may open, and the DJ logins
 * and the API failed with them (legacy.log: "remaining connection slots
 * are reserved for roles with the SUPERUSER attribute").
 *
 * The library feed now hands out a SIGNED cover URL and public/cover.php
 * answers it from the file alone - no Zend bootstrap, no session, no
 * database.  The URL carries the storage root, the artwork path from
 * cc_files and the version (path + mtime, as before), and a MAC over the
 * three: only the server can make one, so the path cannot be chosen by a
 * visitor.  The URL is a capability: whoever has it gets that one cover
 * image (the feed itself still needs a signed-in user).  The key is
 * derived from general.secret_key in rastatime.conf; a new secret key
 * turns every old URL into the no-cover image, and the next draw of the
 * table hands out new ones.
 */
class Application_Common_CoverUrl
{
    /** Cover sizes the analyzer writes (<artwork>-<size>.jpg). */
    public const SIZES = [32, 64, 128, 256, 512];

    /** @var null|string */
    private static $key;

    /**
     * The signed URL of a cover: <base>cover.php?r=<root>&f=<artwork>&v=<version>&t=<mac>.
     *
     * @param string $basePath the application's base path ("/")
     * @param string $root     storage root, as Application_Common_Storage::root() gives it
     * @param string $artwork  cc_files.artwork (relative to the root, without -<size>.jpg)
     * @param string $version  changes with the cover, so the browser may keep the image
     */
    public static function url($basePath, $root, $artwork, $version)
    {
        $query = http_build_query([
            'r' => (string) $root,
            'f' => (string) $artwork,
            'v' => (string) $version,
            't' => self::mac($root, $artwork, $version),
        ], '', '&', PHP_QUERY_RFC3986);
        // "/" and ":" are legal in a query (RFC 3986 3.4): shorter rows in the feed
        $query = str_replace(['%2F', '%3A'], ['/', ':'], $query);

        return $basePath . 'cover.php?' . $query;
    }

    /** 128-bit MAC, base64url, over root, artwork and version. */
    public static function mac($root, $artwork, $version)
    {
        // json_encode keeps the three apart whatever characters they hold
        $data = json_encode([(string) $root, (string) $artwork, (string) $version], JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE);
        $raw = substr(hash_hmac('sha256', (string) $data, self::key(), true), 0, 16);

        return rtrim(strtr(base64_encode($raw), '+/', '-_'), '=');
    }

    /**
     * The cover file a signed URL names, or null: wrong MAC, a path that
     * leaves the root, or no such file.
     *
     * @param mixed $root
     * @param mixed $artwork
     * @param mixed $version
     * @param mixed $mac
     * @param mixed $size
     */
    public static function resolve($root, $artwork, $version, $mac, $size)
    {
        foreach ([$root, $artwork, $version, $mac] as $value) {
            if (!is_string($value) || $value === '' || strpos($value, "\0") !== false) {
                return null;
            }
        }
        if (!hash_equals(self::mac($root, $artwork, $version), $mac)) {
            return null;
        }
        $size = (int) $size;
        if (!in_array($size, self::SIZES, true)) {
            $size = 32;
        }
        $rootReal = realpath($root);
        $candidate = realpath(rtrim($root, '/\\') . '/' . ltrim($artwork, '/\\') . '-' . $size . '.jpg');
        if ($rootReal === false || $candidate === false || !is_file($candidate)) {
            return null;
        }
        // the cover lives under the storage root, whatever the column says
        // (Windows paths ignore case, others do not)
        $prefix = rtrim($rootReal, '/\\') . DIRECTORY_SEPARATOR;
        $inside = DIRECTORY_SEPARATOR === '\\'
            ? strncasecmp($candidate, $prefix, strlen($prefix)) === 0
            : strncmp($candidate, $prefix, strlen($prefix)) === 0;
        if (!$inside) {
            return null;
        }

        return $candidate;
    }

    /** For the probes: forget the derived key (a new secret key in a test). */
    public static function resetKey()
    {
        self::$key = null;
    }

    private static function key()
    {
        if (self::$key === null) {
            $secret = (string) Config::get('general.secret_key');
            if ($secret === '') {
                throw new RuntimeException('general.secret_key is empty - cover URLs cannot be signed');
            }
            // a key of its own: a cover MAC never equals any other use of the secret
            self::$key = hash_hmac('sha256', 'rastatime-library-cover-v1', $secret, true);
        }

        return self::$key;
    }
}
