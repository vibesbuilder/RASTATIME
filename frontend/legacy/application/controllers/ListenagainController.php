<?php

// A new service file: the Zend module autoloader knows services/, the
// classmap of the live machine does not yet - load it here to be sure.
require_once __DIR__ . '/../services/ListenAgainService.php';

/**
 * RASTATIME 2026-12-10 - Analytics -> Listen Again (operator Go
 * 2026-12-10, ARCHITECTURE 23.160): the listening figures of the catch-up
 * player RASTAREWIND, fetched by the export (Settings -> Local Machine ->
 * Catch-up Export -> "Fetch the listening figures").  Read only; the same
 * roles as Listener Stats (ACL resource 'listenagain').  The menu entry
 * shows only while the switch is on; the page itself stays reachable and
 * shows the figures kept so far.
 */
class ListenagainController extends Zend_Controller_Action
{
    public function indexAction()
    {
        Zend_Layout::getMvcInstance()->assign('parent_page', 'Analytics');
        $this->view->headScript()->appendFile(Assets::url('js/flot/jquery.flot.js'), 'text/javascript');

        $span = Application_Service_ListenAgainService::span($this->_getParam('days'));
        $this->view->span = $span;
        $this->view->spans = Application_Service_ListenAgainService::SPANS;
        $this->view->ready = Application_Service_ListenAgainService::ready();
        $this->view->enabled = Application_Model_Preference::getRewindStatsEnabled();
        $this->view->state = Application_Service_ListenAgainService::state();
        $this->view->report = Application_Service_ListenAgainService::report($span);
        $this->view->tz = new DateTimeZone(Application_Model_Preference::GetDefaultTimezone() ?: 'UTC');
    }
}
