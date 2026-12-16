<?php

class Application_Model_Auth
{
    public const TOKEN_LIFETIME = 'P2D'; // DateInterval syntax

    private function generateToken($action, $user_id)
    {
        $salt = md5('pro');
        $token = self::generateRandomString();

        $info = new CcSubjsToken();
        $info->setDbUserId($user_id);
        $info->setDbAction($action);
        $info->setDbToken(sha1($token . $salt));
        $info->setDbCreated(gmdate(DEFAULT_TIMESTAMP_FORMAT));
        $info->save();

        // RASTATIME 2026-12-16 (§23.168) - the token itself no longer goes to
        // the log: with it anyone reading the log could set a new password
        Logging::debug("generated {$action} token for user {$user_id}");

        return $token;
    }

    /** RASTATIME 2026-12-16 - drop one token again (its mail did not go out). */
    private function forgetToken($action, $user_id, $token)
    {
        CcSubjsTokenQuery::create()
            ->filterByDbAction($action)
            ->filterByDbUserId($user_id)
            ->filterByDbToken(sha1($token . md5('pro')))
            ->delete();
    }

    /**
     * RASTATIME 2026-12-16 (§23.168) - a token of this kind younger than
     * $minutes exists.  Tokens are kept only for mails that went out, so
     * this is "a reset mail was sent a moment ago".
     */
    private function recentToken($action, $user_id, $minutes)
    {
        return CcSubjsTokenQuery::create()
            ->filterByDbAction($action)
            ->filterByDbUserId($user_id)
            ->filterByDbCreated(gmdate(DEFAULT_TIMESTAMP_FORMAT, time() - $minutes * 60), Criteria::GREATER_EQUAL)
            ->count() > 0;
    }

    /** RASTATIME 2026-12-16 - one reset mail per account and this many minutes */
    public const RESTORE_MAIL_PAUSE_MINUTES = 10;

    /**
     * RASTATIME 2026-12-16 (operator Go, §23.168) - the reset mail goes out
     * over the SMTP server of Settings -> Alerts (Application_Model_Email).
     * Signed with the station name; the support line pointed to the
     * software's issue tracker and is gone.  A second request within
     * RESTORE_MAIL_PAUSE_MINUTES sends nothing (the public form must not
     * become a way to flood an inbox) and answers as if it had.  When the
     * mail does not go out, its token is dropped again.
     *
     * @return string an Application_Model_Email status (SENT also when paused)
     */
    public function sendPasswordRestoreLink($user, $view)
    {
        $userId = (int) $user->getDbId();
        if ($this->recentToken('password.restore', $userId, self::RESTORE_MAIL_PAUSE_MINUTES)) {
            Logging::info("password reset mail for user {$userId}: one went out less than "
                . self::RESTORE_MAIL_PAUSE_MINUTES . ' minutes ago, not sent again');

            return Application_Model_Email::SENT;
        }
        if (trim((string) $user->getDbEmail()) === '') {
            return Application_Model_Email::NO_EMAIL;
        }

        // the route URL already carries the base path: only scheme, host and
        // port come from the public URL (it used to give "//password-change")
        $pu = parse_url((string) Config::getPublicUrl());
        $origin = ($pu['scheme'] ?? 'http') . '://' . ($pu['host'] ?? 'localhost')
            . (isset($pu['port']) ? ':' . $pu['port'] : '');
        $station = trim((string) Application_Model_Preference::GetStationName());
        if ($station === '') {
            $station = SAAS_PRODUCT_BRANDING_NAME;
        }

        $token = $this->generateToken('password.restore', $userId);
        $link_path = $view->url(['user_id' => $userId, 'token' => $token], 'password-change');

        $message = sprintf(_("Hi %s, \n\nPlease click this link to reset your password: "), $user->getDbLogin());
        $message .= $origin . '/' . ltrim((string) $link_path, '/');
        $message .= "\n\n" . _('The link is valid for two days.');
        $message .= "\n\n" . _('If you did not ask for a new password, you can ignore this e-mail.');
        $message .= sprintf(_("\n\nThank you,\nThe %s Team"), $station);

        $subject = sprintf(_('%s Password Reset'), $station);

        $status = Application_Model_Email::sendPasswordReset($userId, $subject, $message);
        if ($status !== Application_Model_Email::SENT) {
            $this->forgetToken('password.restore', $userId, $token);
        }

        return $status;
    }

    public function invalidateTokens($user, $action)
    {
        CcSubjsTokenQuery::create()
            ->filterByDbAction($action)
            ->filterByDbUserId($user->getDbId())
            ->delete();
    }

    public function checkToken($user_id, $token, $action)
    {
        $salt = md5('pro');

        $token_info = CcSubjsTokenQuery::create()
            ->filterByDbAction($action)
            ->filterByDbUserId($user_id)
            ->filterByDbToken(sha1($token . $salt))
            ->findOne();

        if (empty($token_info)) {
            return false;
        }

        $now = new DateTime();
        $token_life = new DateInterval(self::TOKEN_LIFETIME);
        $token_created = new DateTime($token_info->getDbCreated(), new DateTimeZone('UTC'));

        return $now->sub($token_life)->getTimestamp() < $token_created->getTimestamp();
    }

    /**
     * Gets the adapter for authentication against a database table.
     *
     * @return object
     */
    public static function getAuthAdapter()
    {
        $CC_CONFIG = Config::getConfig();
        if ($CC_CONFIG['auth'] !== 'local') {
            return self::getCustomAuthAdapter($CC_CONFIG['auth']);
        }

        // RASTATIME 2026-10-27 - the password is checked in PHP (bcrypt,
        // legacy md5 accepted and re-hashed), no longer by "MD5(?)" in SQL;
        // see Rastatime_Auth_Adaptor_Password / Application_Model_Password.
        return new Rastatime_Auth_Adaptor_Password();
    }

    /**
     * Gets an alternative Adapter that does not need to auth agains a databse table.
     *
     * @param mixed $adaptor
     *
     * @return object
     */
    public static function getCustomAuthAdapter($adaptor)
    {
        return new $adaptor();
    }

    /**
     * Get random string.
     *
     * @param int    $length
     * @param string $allowed_chars
     *
     * @return string
     */
    final public function generateRandomString($length = 12, $allowed_chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
    {
        $string = '';
        for ($i = 0; $i < $length; ++$i) {
            $string .= $allowed_chars[random_int(0, strlen($allowed_chars) - 1)];
        }

        return $string;
    }

    /** It is essential to do this before interacting with Zend_Auth otherwise sessions could be shared between
     *  different copies of Airtime on the same webserver. This essentially pins this session to:
     *   - The server public url.
     *
     * @param Zend_Auth $auth get this with Zend_Auth::getInstance()
     */
    public static function pinSessionToClient($auth)
    {
        $auth->setStorage(new Zend_Auth_Storage_Session('rastatime'));
    }
}
