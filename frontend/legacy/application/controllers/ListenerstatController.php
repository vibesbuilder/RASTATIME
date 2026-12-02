<?php

class ListenerstatController extends Zend_Controller_Action
{
    public function init()
    {
        $ajaxContext = $this->_helper->getHelper('AjaxContext');
        $ajaxContext
            ->addActionContext('get-data', 'json')
            ->initContext();
    }

    public function indexAction()
    {
        $request = $this->getRequest();

        Zend_Layout::getMvcInstance()->assign('parent_page', 'Analytics');

        // RASTATIME 2026-11-11 - Flot 4.2.6 bundle (time axis, hover, legend
        // included) instead of Flot 0.8.3 + time / crosshair / resize plugins.
        $this->view->headScript()->appendFile(Assets::url('js/flot/jquery.flot.js'), 'text/javascript');
        $this->view->headScript()->appendFile(Assets::url('js/airtime/listenerstat/listenerstat.js'), 'text/javascript');
        $this->view->headScript()->appendFile(Assets::url('js/airtime/buttons/buttons.js'), 'text/javascript');
        $this->view->headScript()->appendFile(Assets::url('js/airtime/utilities/utilities.js'), 'text/javascript');

        [$startsDT, $endsDT] = Application_Common_HTTPHelper::getStartEndFromRequest($request);
        $userTimezone = new DateTimeZone(Application_Model_Preference::GetUserTimezone());
        $startsDT->setTimezone($userTimezone);
        $endsDT->setTimezone($userTimezone);

        $form = new Application_Form_DateRange();
        $form->populate([
            'his_date_start' => $startsDT->format('Y-m-d'),
            'his_time_start' => $startsDT->format('H:i'),
            'his_date_end' => $endsDT->format('Y-m-d'),
            'his_time_end' => $endsDT->format('H:i'),
        ]);

        $this->view->errorStatus = self::collectionStatus($userTimezone);
        $this->view->date_form = $form;

        // RASTATIME 2026-12-02 (§23.144) - the "External Mount Points" box,
        // admins only (operator: here rather than Settings -> Streams, whose
        // save re-renders the playout script)
        $user = Application_Model_User::getCurrentUser();
        $this->view->canEditExternal = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN]);
        if ($this->view->canEditExternal) {
            $ns = new Zend_Session_Namespace('csrf_namespace');
            if (empty($ns->authtoken)) {
                $ns->authtoken = sha1(uniqid((string) mt_rand(), true));
            }
            $this->view->csrf = $ns->authtoken;
            $this->view->external = array_map(
                static fn ($e) => ['url' => $e['url'], 'type' => $e['type'], 'enabled' => $e['enabled']],
                Application_Model_ListenerStat::externalEntries()
            );
            $this->view->externalTypes = Application_Model_ListenerStat::externalTypes();
            $this->view->relayAgents = Application_Model_ListenerStat::relayAgentsText();
        }
    }

    /**
     * RASTATIME 2026-12-02 (§23.144) - POST external (JSON list of {url,
     * type, enabled}) + relay_agents (one per line); admins only, CSRF.
     */
    public function externalSaveAction()
    {
        $this->view->layout()->disableLayout();
        $this->_helper->viewRenderer->setNoRender(true);
        if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
            $this->getResponse()->setHttpResponseCode(405);
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'method-not-allowed']);

            return;
        }
        if (!SecurityHelper::verifyCSRFToken($this->_getParam('csrf_token'))) {
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'csrf']);

            return;
        }
        if (!Application_Model_User::getCurrentUser()->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN])) {
            $this->getResponse()->setHttpResponseCode(403);
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'forbidden']);

            return;
        }
        $entries = json_decode((string) $this->_getParam('external', '[]'), true);
        if (!is_array($entries)) {
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'invalid']);

            return;
        }
        $error = Application_Model_ListenerStat::saveExternal($entries, (string) $this->_getParam('relay_agents', ''));
        $this->_helper->json->sendJson(['ok' => $error === null, 'error' => $error]);
    }

    /**
     * RASTATIME 2026-10-26 - the "Stream Data Collection Status" box: one
     * line per ENABLED stream, in stream order, with the real cause.  Every
     * failure used to read "check admin user/password", and an error stayed
     * after Icecast had recovered (the collector never reported "OK"; fixed
     * in history/stats.py, which now writes "kind|UTC time|detail").
     *
     * @return array[] label, ok (bool), text
     */
    private static function collectionStatus(DateTimeZone $userTimezone)
    {
        $statuses = [];
        foreach (Application_Model_Preference::GetAllListenerStatErrors() as $row) {
            $parts = explode(':', $row['keystr']);
            // "1".."3" for the streams, since 2026-12-02 "ext<N>" for the
            // external mount points
            $statuses[(string) ($parts[1] ?? '')] = (string) $row['valstr'];
        }

        $out = [];
        for ($n = 1; $n <= 3; ++$n) {
            $stream = Application_Model_Preference::GetStreamOutput($n);
            if (strtolower((string) ($stream['enable'] ?? '')) !== 'true') {
                continue;
            }
            $mount = ltrim((string) ($stream['mount'] ?? ''), '/');
            $label = sprintf(_('Stream %d'), $n) . ($mount !== '' ? " ({$mount})" : '');

            if (trim((string) ($stream['admin_pass'] ?? '')) === '') {
                $out[] = ['label' => $label, 'ok' => false,
                    'text' => _('No admin password on Settings -> Streams: listener statistics are not collected.')];

                continue;
            }

            $status = $statuses[(string) $n] ?? null;
            if ($status === null) {
                $out[] = ['label' => $label, 'ok' => true, 'text' => _('Waiting for the first query.')];
            } elseif ($status === 'OK') {
                $out[] = ['label' => $label, 'ok' => true, 'text' => _('OK')];
            } else {
                $out[] = ['label' => $label, 'ok' => false, 'text' => self::statusText($status, $userTimezone)];
            }
        }

        // RASTATIME 2026-12-02 (§23.144) - one line per active external mount point
        foreach (Application_Model_ListenerStat::externalEntries() as $e) {
            if (!$e['enabled']) {
                continue;
            }
            $label = sprintf(_('External: %s'), $e['name'] ?? $e['url']);
            if ($e['name'] === null) {
                $out[] = ['label' => $label, 'ok' => false, 'text' => _('The address does not fit its type: not collected.')];

                continue;
            }
            $status = $statuses[$e['status_id']] ?? null;
            if ($status === null) {
                $out[] = ['label' => $label, 'ok' => true, 'text' => _('Waiting for the first query.')];
            } elseif ($status === 'OK') {
                $out[] = ['label' => $label, 'ok' => true, 'text' => _('OK')];
            } else {
                $out[] = ['label' => $label, 'ok' => false, 'text' => self::externalStatusText($status, $userTimezone)];
            }
        }

        return $out;
    }

    /** RASTATIME 2026-12-02 - the "kind|UTC time|detail" of an external mount point. */
    private static function externalStatusText(string $status, DateTimeZone $userTimezone): string
    {
        $parts = explode('|', $status, 3);
        if (count($parts) < 3) {
            return sprintf(_('Collection failed: %s'), $status);
        }
        [$kind, $when, $detail] = $parts;
        try {
            $since = (new DateTime($when, new DateTimeZone('UTC')))->setTimezone($userTimezone)->format('Y-m-d H:i');
        } catch (Exception $e) {
            $since = $when;
        }

        switch ($kind) {
            case 'missing':
                return sprintf(_('The server has not listed this mount point since %s.'), $since);

            case 'unreachable':
                return sprintf(_('The server has not been reachable since %s.'), $since);

            case 'timeout':
                return sprintf(_('The server has not answered in time since %s.'), $since);

            case 'invalid':
                return sprintf(_('The server has sent no readable statistics since %s.'), $since);

            case 'auth':
                return sprintf(_('The server has refused the statistics since %s.'), $since);

            default:
                return sprintf(_('The server has answered with an error since %s: %s'), $since, $detail);
        }
    }

    private static function statusText(string $status, DateTimeZone $userTimezone): string
    {
        $parts = explode('|', $status, 3);
        if (count($parts) < 3) {
            // written before 2026-10-26: the raw exception text
            return strpos($status, '401') !== false
                ? _('Please make sure admin user/password is correct on Settings->Streams page.')
                : sprintf(_('Collection failed: %s'), $status);
        }
        [$kind, $when, $detail] = $parts;
        try {
            $since = (new DateTime($when, new DateTimeZone('UTC')))->setTimezone($userTimezone)->format('Y-m-d H:i');
        } catch (Exception $e) {
            $since = $when;
        }

        switch ($kind) {
            case 'auth':
                return sprintf(_('Icecast has rejected the admin user/password since %s. Please check them on Settings -> Streams.'), $since);

            case 'unreachable':
                return sprintf(_('Icecast has not been reachable since %s.'), $since);

            case 'timeout':
                return sprintf(_('Icecast has not answered in time since %s.'), $since);

            case 'invalid':
                return sprintf(_('Icecast has sent an unreadable statistics page since %s.'), $since);

            default:
                return sprintf(_('Icecast has answered with an error since %s: %s'), $since, $detail);
        }
    }

    public function showAction()
    {
        $request = $this->getRequest();
        $headScript = $this->view->headScript();
        AirtimeTableView::injectTableJavaScriptDependencies($headScript);
        Zend_Layout::getMvcInstance()->assign('parent_page', 'Analytics');
        $this->view->headScript()->appendFile(Assets::url('js/airtime/buttons/buttons.js'), 'text/javascript');
        $this->view->headScript()->appendFile(Assets::url('js/airtime/utilities/utilities.js'), 'text/javascript');
        $this->view->headScript()->appendFile(Assets::url('js/airtime/listenerstat/showlistenerstat.js'), 'text/javascript');

        AirtimeTableView::injectTableCssDependencies($this->view->headLink());
        $this->view->headLink()->appendStylesheet(Assets::url('css/show_analytics.css'));

        $user = Application_Model_User::getCurrentUser();
        if ($user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER])) {
            $this->view->showAllShows = true;
        }
        $data = [];
        $this->view->showData = $data;

        $form = new Application_Form_ShowListenerStat();

        [$startsDT, $endsDT] = Application_Common_HTTPHelper::getStartEndFromRequest($request);
        $userTimezone = new DateTimeZone(Application_Model_Preference::GetUserTimezone());
        $startsDT->setTimezone($userTimezone);
        $endsDT->setTimezone($userTimezone);
        $form->populate([
            'his_date_start' => $startsDT->format('Y-m-d'),
            'his_time_start' => $startsDT->format('H:i'),
            'his_date_end' => $endsDT->format('Y-m-d'),
            'his_time_end' => $endsDT->format('H:i'),
        ]);

        $this->view->date_form = $form;
    }

    public function getDataAction()
    {
        [$startsDT, $endsDT] = Application_Common_HTTPHelper::getStartEndFromRequest($this->getRequest());
        $data = Application_Model_ListenerStat::getDataPointsWithinRange(
            $startsDT->format(DEFAULT_TIMESTAMP_FORMAT),
            $endsDT->format(DEFAULT_TIMESTAMP_FORMAT)
        );
        $this->_helper->json->sendJson($data);
    }

    public function getShowDataAction()
    {
        [$startsDT, $endsDT] = Application_Common_HTTPHelper::getStartEndFromRequest($this->getRequest());
        $show_id = $this->getRequest()->getParam('show_id', null);
        $data = Application_Model_ListenerStat::getShowDataPointsWithinRange(
            $startsDT->format(DEFAULT_TIMESTAMP_FORMAT),
            $endsDT->format(DEFAULT_TIMESTAMP_FORMAT),
            $show_id
        );
        $this->_helper->json->sendJson($data);
    }

    public function getAllShowData()
    {
        [$startsDT, $endsDT] = Application_Common_HTTPHelper::getStartEndFromRequest($this->getRequest());

        return Application_Model_ListenerStat::getAllShowDataPointsWithinRange(
            $startsDT->format(DEFAULT_TIMESTAMP_FORMAT),
            $endsDT->format(DEFAULT_TIMESTAMP_FORMAT)
        );
    }

    public function getAllShowDataAction()
    {
        [$startsDT, $endsDT] = Application_Common_HTTPHelper::getStartEndFromRequest($this->getRequest());
        $show_id = $this->getRequest()->getParam('show_id', null);
        $data = Application_Model_ListenerStat::getAllShowDataPointsWithinRange(
            $startsDT->format(DEFAULT_TIMESTAMP_FORMAT),
            $endsDT->format(DEFAULT_TIMESTAMP_FORMAT)
        );
        $this->_helper->json->sendJson($data);
    }
}
