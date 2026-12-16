<?php

class LoginController extends Zend_Controller_Action
{
    public function init()
    {
        $baseUrl = Config::getBasePath();

        // RASTATIME 2026-05-15 - Custom favicon override (same as PageLayoutInitPlugin).
        $customFavicon = Application_Model_Preference::GetStationFaviconHref();
        $faviconHref = $customFavicon !== null ? $customFavicon : ($baseUrl . 'favicon.ico');
        $faviconMime = $customFavicon !== null ? Application_Model_Preference::GetStationFaviconMime() : 'image/x-icon';

        $this->view->headLink(['rel' => 'icon', 'href' => $faviconHref, 'type' => $faviconMime], 'PREPEND')
            ->appendStylesheet(Assets::url('css/bootstrap.css'))
            ->appendStylesheet(Assets::url('css/redmond-1.13/jquery-ui.min.css'))
            ->appendStylesheet(Assets::url('css/styles.css'));
    }

    public function indexAction()
    {
        $CC_CONFIG = Config::getConfig();

        $request = $this->getRequest();
        $response = $this->getResponse();

        // Enable AJAX requests from www.airtime.pro for the sign-in process.
        CORSHelper::enableCrossOriginRequests($request, $response);

        // RASTATIME 2026-12-16 - the cookie only when it names a known language
        Application_Model_Locale::configureLocalization(Application_Model_Locale::cookieLocale());

        if (Zend_Session::isStarted()) {
            // Open the session for writing, because we close it for writing by default in Bootstrap.php as an optimization.
            SessionHelper::reopenSessionForWriting();

            $auth = Zend_Auth::getInstance();
            $auth->getStorage();

            if ($auth->hasIdentity()) {
                $this->_redirect('showbuilder');
            }
        }

        // uses separate layout without a navigation.
        $this->_helper->layout->setLayout('login');

        $this->view->error = false;

        $form = new Application_Form_Login();

        $authAdapter = Application_Model_Auth::getAuthAdapter();

        // RASTATIME 2026-10-06 - brute-force brake: a blocked address or a
        // braked user name gets 429 before any password is checked
        // (Application_Model_LoginAttempts, thresholds in constants.php).
        $remoteIp = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '';
        $loginBlocked = false;
        if ($request->isPost()) {
            $blocked = Application_Model_LoginAttempts::blockedSecondsForIp($remoteIp);
            $postedUser = (string) $request->getPost('username', '');
            if (!$blocked && $postedUser !== '') {
                $blocked = Application_Model_LoginAttempts::blockedSecondsForUser($postedUser);
            }
            if ($blocked > 0) {
                $loginBlocked = true;
                $minutes = max(1, (int) ceil($blocked / 60));
                $response->setHttpResponseCode(429);
                $response->setHeader('Retry-After', (string) $blocked);
                $this->view->message = sprintf(
                    _('Too many failed login attempts. Please try again in %d minute(s).'),
                    $minutes
                );
                $this->view->error = true;
                Logging::warn("login: blocked attempt for user '{$postedUser}' from {$remoteIp} ({$blocked} s left)");
            }
        }

        if ($loginBlocked) {
            // fresh form (new CSRF hash), no password check - fall through to
            // the common view setup below
        } elseif ($authAdapter instanceof Rastatime_Auth_Adaptor_Header || ($request->isPost() && $form->isValid($request->getPost()))) {
            // get the username and password from the form
            $username = $form->getValue('username');
            $password = $form->getValue('password');
            $locale = $form->getValue('locale');

            // pass to the adapter the submitted username and password
            $authAdapter->setIdentity($username)
                ->setCredential($password);

            $result = $auth->authenticate($authAdapter);
            if ($result->isValid()) {
                Zend_Session::regenerateId();
                // all info about this user from the login table omit only the password
                $userInfo = $authAdapter->getResultRowObject(null, 'password');

                // the default storage is a session with namespace Zend_Auth
                $authStorage = $auth->getStorage();
                $authStorage->write($userInfo);

                Application_Model_LoginAttempts::resetAttempts($_SERVER['REMOTE_ADDR']);
                Application_Model_Subjects::resetLoginAttempts($username);

                // RASTATIME 2026-12-16 (§23.167) - the account's language changes
                // only when a language was chosen in the login form ("Account
                // language" = keep); this browser remembers the account's
                // language for its next login page
                if (is_string($locale) && isset(Application_Model_Locale::getLocales()[$locale])) {
                    Application_Model_Preference::SetUserLocale($locale);
                }
                Application_Model_Locale::rememberLocale(Application_Model_Preference::GetUserLocale());

                $this->_redirect('showbuilder');
            } else {
                $form = $this->loginError($username);
            }
        }

        $this->view->form = $form;
        $this->view->airtimeVersion = $CC_CONFIG['airtime_version'];
        $this->view->airtimeCopyright = AIRTIME_COPYRIGHT_DATE;
        if (isset($CC_CONFIG['demo'])) {
            $this->view->demo = $CC_CONFIG['demo'];
        }
    }

    public function logoutAction()
    {
        // Open the session for writing, because we close it for writing by default in Bootstrap.php as an optimization.
        SessionHelper::reopenSessionForWriting();

        $auth = Zend_Auth::getInstance();
        $auth->clearIdentity();
        // Unset all session variables relating to CSRF prevention on logout
        $csrf_namespace = new Zend_Session_Namespace('csrf_namespace');
        $csrf_namespace->unsetAll();
        $this->_redirect('showbuilder/index');
    }

    public function passwordRestoreAction()
    {
        $request = $this->getRequest();
        Application_Model_Locale::configureLocalization(Application_Model_Locale::cookieLocale());

        // uses separate layout without a navigation.
        $this->_helper->layout->setLayout('login');

        $form = new Application_Form_PasswordRestore();

        $request = $this->getRequest();
        if ($request->isPost()) {
            if ($form->isValid($request->getPost())) {
                $query = CcSubjsQuery::create();
                $username = $form->username->getValue();
                $email = $form->email->getValue();

                if (empty($username)) {
                    $query->filterByDbEmail($email);
                } elseif (empty($email)) {
                    $query->filterByDbLogin($username);
                } else {
                    $query->filterByDbEmail($email)
                        ->filterByDbLogin($username);
                }
                $user = $query->findOne();

                if (!empty($user)) {
                    // RASTATIME 2026-12-16 (operator Go, §23.168) - sent over the
                    // SMTP server of Settings -> Alerts; every outcome is a
                    // message on the page, never an HTTP 500
                    try {
                        $auth = new Application_Model_Auth();
                        $status = $auth->sendPasswordRestoreLink($user, $this->view);
                    } catch (Throwable $e) {
                        Logging::warn('password reset mail: ' . get_class($e) . ': ' . $e->getMessage());
                        $status = Application_Model_Email::FAILED;
                    }
                    if ($status === Application_Model_Email::SENT) {
                        $this->_helper->redirector('password-restore-after', 'login');
                    } elseif ($status === Application_Model_Email::NO_EMAIL) {
                        $form->email->addError(_('This account has no e-mail address. Please ask an administrator to set a new password.'));
                    } elseif ($status === Application_Model_Email::NOT_CONFIGURED) {
                        $form->email->addError(_('No mail server is set up for this station yet. Please ask an administrator to set a new password.'));
                    } else {
                        $form->email->addError(_('The e-mail could not be sent. Please try again later or ask an administrator.'));
                    }
                } else {
                    $form->email->addError($this->view->translate(_('That username or email address could not be found.')));
                }
            } else { // Form is not valid
                $form->email->addError($this->view->translate(_('There was a problem with the username or email address you entered.')));
            }
        }

        $this->view->form = $form;
    }

    public function passwordRestoreAfterAction()
    {
        $request = $this->getRequest();
        Application_Model_Locale::configureLocalization(Application_Model_Locale::cookieLocale());

        // uses separate layout without a navigation.
        $this->_helper->layout->setLayout('login');
    }

    public function passwordChangeAction()
    {
        // uses separate layout without a navigation.
        $this->_helper->layout->setLayout('login');

        $request = $this->getRequest();
        $token = $request->getParam('token', false);
        $user_id = $request->getParam('user_id', 0);

        $form = new Application_Form_PasswordChange();
        $auth = new Application_Model_Auth();
        $user = CcSubjsQuery::create()->findPK($user_id);

        Application_Model_Locale::configureLocalization(Application_Model_Locale::cookieLocale());

        // check validity of token
        if (!$auth->checkToken($user_id, $token, 'password.restore')) {
            Logging::debug('token not valid');
            $this->_helper->redirector('index', 'login');
        }

        $form->setAccount($user);
        if ($request->isPost() && $form->isValid($request->getPost())) {
            $user->setDbPass(Application_Model_Password::hash((string) $form->password->getValue()));
            $user->save();

            $auth->invalidateTokens($user, 'password.restore');

            $zend_auth = Zend_Auth::getInstance();
            $zend_auth->clearIdentity();

            $authAdapter = Application_Model_Auth::getAuthAdapter();
            $authAdapter->setIdentity($user->getDbLogin())
                ->setCredential($form->password->getValue());

            $zend_auth->authenticate($authAdapter);

            // all info about this user from the login table omit only the password
            $userInfo = $authAdapter->getResultRowObject(null, 'password');

            // the default storage is a session with namespace Zend_Auth
            $authStorage = $zend_auth->getStorage();
            $authStorage->write($userInfo);

            $this->_helper->redirector('index', 'showbuilder');
        }

        $this->view->form = $form;
    }

    /**
     * populates view with results from a login error and adds a new form.
     *
     * @param string $username user that failed to login
     *
     * @return new form
     */
    private function loginError($username)
    {
        $this->view->message = _('Wrong username or password provided. Please try again.');
        Application_Model_Subjects::increaseLoginAttempts($username);
        Application_Model_LoginAttempts::increaseAttempts($_SERVER['REMOTE_ADDR']);
        $form = new Application_Form_Login();
        $this->view->error = true;

        return $form;
    }
}
