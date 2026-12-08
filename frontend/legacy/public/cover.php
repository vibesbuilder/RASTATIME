<?php

/**
 * RASTATIME 2026-12-08 - a library cover without the application.
 *
 * Answers the signed URLs of Application_Common_CoverUrl from the file
 * alone: no Zend bootstrap, no session, no database connection (the
 * library/artwork action held two connections per cover, and a page of
 * 2000 rows filled the database - see CoverUrl.php).  Apache serves this
 * file directly: the front-controller rewrite passes existing files
 * through.
 *
 * Never a 4xx: the firewall watcher blocks an address after 50 4xx in an
 * hour, and one table page asks for up to 2000 covers.  A URL that does
 * not check out (wrong MAC, missing file) gets the no-cover image, as
 * library/artwork does - never an empty 200 either, which leaves an <img>
 * hanging.
 */
$path = null;

try {
    require_once dirname(__DIR__) . '/application/configs/conf.php';

    require_once dirname(__DIR__) . '/application/common/CoverUrl.php';
    $path = Application_Common_CoverUrl::resolve(
        $_GET['r'] ?? null,
        $_GET['f'] ?? null,
        $_GET['v'] ?? null,
        $_GET['t'] ?? null,
        $_GET['s'] ?? 32
    );
} catch (Throwable $e) {
    $path = null;
}

if ($path === null) {
    // short-lived: the track may get a cover later
    $path = __DIR__ . '/css/images/no-cover.jpg';
    $cacheControl = 'private, max-age=3600';
} else {
    $cacheControl = 'private, max-age=31536000, immutable';
}

header_remove('X-Powered-By');
header('Cache-Control: ' . $cacheControl);
header('X-Content-Type-Options: nosniff');

$mtime = @filemtime($path) ?: time();
$since = $_SERVER['HTTP_IF_MODIFIED_SINCE'] ?? '';
if ($since !== '' && strtotime($since) >= $mtime) {
    http_response_code(304);

    exit;
}

header('Content-Type: image/jpeg');
header('Last-Modified: ' . gmdate('D, d M Y H:i:s', $mtime) . ' GMT');
header('Content-Length: ' . (string) filesize($path));
readfile($path);
