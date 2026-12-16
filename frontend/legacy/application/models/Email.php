<?php

/**
 * RASTATIME 2026-12-16 (operator Go, §23.168) - e-mail from the legacy UI
 * goes out over the SMTP server of Settings -> Alerts: the API sends it
 * with the Python sender of the alerts and the CBA link mail (STARTTLS/SSL,
 * login, certifi).  The upstream mail() reached for localhost:25, where no
 * mail server runs; the warning became an ErrorException and "Forgot your
 * password?" ended with HTTP 500.
 */
class Application_Model_Email
{
    private const API_URL = 'http://127.0.0.1:8765/api/v2/auth/password-reset-mail';

    public const SENT = 'sent';
    public const NO_EMAIL = 'no-email';
    public const NOT_CONFIGURED = 'not-configured';
    public const FAILED = 'send-failed';

    /**
     * The password reset mail to the address stored on the account (the API
     * looks it up - it never mails an address the caller names).
     *
     * @return string self::SENT, NO_EMAIL, NOT_CONFIGURED or FAILED (also
     *                when the API is not reachable or does not know the route
     *                yet - before its restart)
     */
    public static function sendPasswordReset(int $userId, string $subject, string $body): string
    {
        $curl = curl_init(self::API_URL);
        curl_setopt_array($curl, [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => json_encode(['user_id' => $userId, 'subject' => $subject, 'body' => $body]),
            CURLOPT_HTTPHEADER => [
                'Authorization: Api-Key ' . (string) Config::get('general.api_key'),
                'Content-Type: application/json',
                'Accept: application/json',
            ],
            CURLOPT_CONNECTTIMEOUT => 3,
            // the API waits up to 15 s for the SMTP server
            CURLOPT_TIMEOUT => 25,
        ]);
        $resp = curl_exec($curl);
        $status = (int) curl_getinfo($curl, CURLINFO_HTTP_CODE);
        curl_close($curl);
        $data = is_string($resp) ? json_decode($resp, true) : null;
        $error = is_array($data) ? (string) ($data['error'] ?? '') : '';

        if ($status === 200 && is_array($data) && !empty($data['ok'])) {
            return self::SENT;
        }
        if ($status === 422 && $error === self::NO_EMAIL) {
            return self::NO_EMAIL;
        }
        if ($status === 503 && $error === self::NOT_CONFIGURED) {
            return self::NOT_CONFIGURED;
        }
        Logging::warn(sprintf('password reset mail for user %d: API answered %d %s', $userId, $status, $error));

        return self::FAILED;
    }
}
