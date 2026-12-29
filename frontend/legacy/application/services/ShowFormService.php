<?php

class Application_Service_ShowFormService
{
    private $ccShow;
    private $instanceId;

    public function __construct($showId = null, $instanceId = null)
    {
        if (!is_null($showId)) {
            $this->ccShow = CcShowQuery::create()->findPk($showId);
        }

        $this->instanceId = $instanceId;
    }

    /**
     * @return array of show forms
     */
    public function createShowForms()
    {
        $formWhat = new Application_Form_AddShowWhat();
        $formAutoPlaylist = new Application_Form_AddShowAutoPlaylist();
        $formWho = new Application_Form_AddShowWho();
        $formWhen = new Application_Form_AddShowWhen();
        $formRepeats = new Application_Form_AddShowRepeats();
        $formStyle = new Application_Form_AddShowStyle();
        $formLive = new Application_Form_AddShowLiveStream();
        $formRecord = new Application_Form_AddShowRR();
        $formAbsoluteRebroadcast = new Application_Form_AddShowAbsoluteRebroadcastDates();
        $formRebroadcast = new Application_Form_AddShowRebroadcastDates();
        // RASTATIME 2026-11-03 - archiving stage 1 (editorial team, CBA defaults)
        $formArchiving = new Application_Form_AddShowArchiving();

        $formWhat->removeDecorator('DtDdWrapper');
        $formAutoPlaylist->removeDecorator('DtDdWrapper');
        $formWho->removeDecorator('DtDdWrapper');
        $formWhen->removeDecorator('DtDdWrapper');
        $formRepeats->removeDecorator('DtDdWrapper');
        $formStyle->removeDecorator('DtDdWrapper');
        $formLive->removeDecorator('DtDdWrapper');
        $formRecord->removeDecorator('DtDdWrapper');
        $formAbsoluteRebroadcast->removeDecorator('DtDdWrapper');
        $formRebroadcast->removeDecorator('DtDdWrapper');
        $formArchiving->removeDecorator('DtDdWrapper');

        $forms = [];
        $forms['what'] = $formWhat;
        $forms['autoplaylist'] = $formAutoPlaylist;
        $forms['who'] = $formWho;
        $forms['when'] = $formWhen;
        $forms['repeats'] = $formRepeats;
        $forms['style'] = $formStyle;
        $forms['live'] = $formLive;
        $forms['record'] = $formRecord;
        $forms['abs_rebroadcast'] = $formAbsoluteRebroadcast;
        $forms['rebroadcast'] = $formRebroadcast;
        $forms['archiving'] = $formArchiving;

        return $forms;
    }

    /**
     * Popluates the what, autoplaylist, when, and repeat forms
     * with default values.
     *
     * @param mixed $formWhat
     * @param mixed $formWhen
     * @param mixed $formRepeats
     */
    public function populateNewShowForms($formWhat, $formWhen, $formRepeats)
    {
        $formWhat->populate(
            [
                'add_show_id' => '-1',
                'add_show_instance_id' => '-1',
            ]
        );

        $formWhen->populate(
            [
                'add_show_start_date' => date('Y-m-d'),
                'add_show_start_time' => '00:00',
                'add_show_end_date_no_repeate' => date('Y-m-d'),
                'add_show_end_time' => '01:00',
                'add_show_duration' => '01h 00m',
            ]
        );

        $formRepeats->populate(['add_show_end_date' => date('Y-m-d')]);
    }

    public function delegateShowInstanceFormPopulation($forms)
    {
        $this->populateFormWhat($forms['what']);
        $this->populateInstanceFormWhen($forms['when']);
        $this->populateFormWho($forms['who']);
        $this->populateFormLive($forms['live']);
        $this->populateFormStyle($forms['style']);

        /* Only the field on the 'when' form will get updated so we should
         * make all other forms disabled or readonly
         *
         * 'what' needs to be readonly because zendform will not validate
         * if they are disabled
         *
         * All other forms can be disabled because we do not update those values
         * when the user edits a repeating instance
         */
        $forms['what']->makeReadonly();
        // RASTATIME 2026-12-16 - no required fields / name rule for an episode
        $forms['what']->relaxShowRules();
        // RASTATIME 2026-11-03 - archiving stage 2 (operator): the episode
        // description is edited in the calendar's "Archive Online" dialog only;
        // ShowService keeps the stored text when the field is absent
        $forms['what']->removeElement('add_show_instance_description');
        // RASTATIME 2026-11-03 - autoloading per episode (operator go, rule
        // "only before the fill"): the section stays editable for an instance
        $this->populateInstanceFormAutoPlaylist($forms['autoplaylist']);
        $forms['repeats']->disable();
        $forms['who']->disable();
        $forms['style']->disable();
        // Hide the show logo fields when users are editing a single instance
        $forms['style']->hideShowLogo();
        $forms['live']->disable();
        $forms['record']->disable();
        $forms['rebroadcast']->disable();
        $forms['abs_rebroadcast']->disable();
        // RASTATIME 2026-11-03 - show-level; since 2026-11-04 shown read-only
        // with the show's values (operator), episode data lives in the
        // calendar's "Archive Online" dialog.  Disabled fields are not
        // posted, so ScheduleController::saveArchiving() leaves it alone.
        $forms['archiving']->populateFromShow((int) $this->ccShow->getDbId());
        $forms['archiving']->disable();
    }

    /**
     * Delegates populating each show form with the appropriate
     * data of the current show being edited.
     *
     * @param mixed $forms
     */
    public function delegateShowFormPopulation($forms)
    {
        $this->populateFormWhat($forms['what']);
        // local show start DT
        $this->populateFormAutoPlaylist($forms['autoplaylist']);
        $showStart = $this->populateFormWhen($forms['when']);
        $this->populateFormRepeats($forms['repeats'], $showStart);
        $this->populateFormWho($forms['who']);
        $this->populateFormStyle($forms['style']);
        $this->populateFormLive($forms['live']);
        $this->populateFormRecord($forms['record']);
        $this->populateFormRebroadcastRelative($forms['rebroadcast']);
        $this->populateFormRebroadcastAbsolute($forms['abs_rebroadcast']);
        // RASTATIME 2026-11-03 - archiving stage 1
        $forms['archiving']->populateFromShow((int) $this->ccShow->getDbId());
    }

    private function populateFormWhat($form)
    {
        $ccShowInstance = CcShowInstancesQuery::create()->findPk($this->instanceId);

        $form->populate(
            [
                'add_show_instance_id' => $this->instanceId,
                'add_show_id' => $this->ccShow->getDbId(),
                'add_show_name' => $this->ccShow->getDbName(),
                'add_show_url' => $this->ccShow->getDbUrl(),
                'add_show_genre' => $this->ccShow->getDbGenre(),
                // RASTATIME 2026-11-10 - category (raw SQL, migration 0082)
                'add_show_category' => Application_Service_YearlyReportService::category($this->ccShow->getDbId()),
                // RASTATIME 2026-11-16 - show type (raw SQL, migration 0088)
                'add_show_type' => (string) (Application_Model_Showtype::forShow($this->ccShow->getDbId()) ?? ''),
                'add_show_description' => $this->ccShow->getDbDescription(),
                'add_show_instance_description' => $ccShowInstance->getDbDescription(),
                // RASTATIME 2026-11-03 - yearly report
                'add_show_own_production' => Application_Service_YearlyReportService::ownProduction($this->ccShow->getDbId()) ? 1 : 0,
                // RASTATIME 2026-11-04 - moved here from Archiving (operator)
                'add_show_participants' => Application_Service_ArchivingService::showSettings((int) $this->ccShow->getDbId())['participants'],
                // RASTATIME 2026-11-24 - host names (migration 0089), a JSON list
                'add_show_people' => json_encode(Application_Service_ArchivingService::showPeople((int) $this->ccShow->getDbId()), JSON_UNESCAPED_UNICODE),
            ]
        );
    }

    /**
     * RASTATIME 2026-11-03 - "Edit Instance": the show's values, overlaid by
     * the instance's own settings when it has any; "Repeat of show" stays
     * show-level; a filled instance is read-only with a note.
     */
    private function populateInstanceFormAutoPlaylist($form)
    {
        $this->populateFormAutoPlaylist($form);
        $form->setAttrib('rtInstanceEdit', 1);
        $form->getElement('add_show_repeat_of')->setAttrib('disabled', 'disabled');
        $ov = AutoPlaylistManager::instanceOverride((int) $this->instanceId);
        $inherit = $form->getElement('add_show_autoplaylist_inherit');
        if ($ov !== null && $ov['override']) {
            $inherit->setChecked(false);
            $form->populate([
                'add_show_has_autoplaylist' => $ov['auto'] ? 1 : 0,
                'add_show_autoplaylist_id' => $ov['auto'] ?: '',
                'add_show_autoplaylist_repeat' => $ov['repeat'] ? 1 : 0,
                'add_show_intro_playlist_id' => $ov['intro'] ?: 0,
                'add_show_outro_playlist_id' => $ov['outro'] ?: 0,
            ]);
        } else {
            $inherit->setChecked(true);
        }
        if ($ov !== null && $ov['built']) {
            $form->setAttrib('rtInstanceBuilt', 1);
            $form->disable();
        }
    }

    private function populateFormAutoPlaylist($form)
    {
        $ccShowInstance = CcShowInstancesQuery::create()->findPk($this->instanceId);

        $form->populate(
            [
                'add_show_has_autoplaylist' => $this->ccShow->getDbHasAutoPlaylist() ? 1 : 0,
                'add_show_autoplaylist_id' => $this->ccShow->getDbAutoPlaylistId(),
                'add_show_autoplaylist_repeat' => $this->ccShow->getDbAutoPlaylistRepeat(),
                'add_show_intro_playlist_id' => $this->ccShow->getDbOverrideIntroPlaylist() ? $this->ccShow->getDbIntroPlaylistId() : 0,
                'add_show_outro_playlist_id' => $this->ccShow->getDbOverrideOutroPlaylist() ? $this->ccShow->getDbOutroPlaylistId() : 0,
            ]
        );
        // RASTATIME 2026-10-18 - "Repeat of show": the list without the show
        // itself, the stored source selected (and listed even if it would
        // no longer be offered, 2026-10-27)
        $el = $form->getElement('add_show_repeat_of');
        if ($el) {
            $stored = Application_Service_RepeatFillService::getRepeatOf($this->ccShow->getDbId()) ?: 0;
            $el->setMultiOptions(Application_Service_RepeatFillService::sourceOptions($this->ccShow->getDbId(), $stored));
            $el->setValue($stored);
        }
    }

    private function populateFormWhen($form)
    {
        if ($this->ccShow->isRepeating()) {
            $ccShowDay = $this->ccShow->getFirstRepeatingCcShowDay();
        } else {
            $ccShowDay = $this->ccShow->getFirstCcShowDay();
        }

        $showStart = $ccShowDay->getLocalStartDateAndTime();
        $showEnd = $ccShowDay->getLocalEndDateAndTime();

        // check if the first show is in the past
        if ($ccShowDay->isShowStartInPast()) {
            // for a non-repeating show, we should never allow user to change the start time.
            // for a repeating show, we should allow because the form works as repeating template form
            if (!$ccShowDay->isRepeating()) {
                $form->disableStartDateAndTime();
            } else {
                $showStartAndEnd = $this->getNextFutureRepeatShowTime();
                if (!is_null($showStartAndEnd)) {
                    $showStart = $showStartAndEnd['starts'];
                    $showEnd = $showStartAndEnd['ends'];
                }
                if ($this->hasShowStarted($showStart)) {
                    $form->disableStartDateAndTime();
                }
            }
        }

        // RASTATIME 2026-12-29 - "changes apply from the edited episode on":
        // opened from a later upcoming episode of the series, the dialog shows
        // that episode's date (with the series' times).  A change of date,
        // time, length or repeats applies from the start date on, upcoming
        // episodes before it stay as they are (ShowService::
        // delegateInstanceCleanup); a save that leaves these fields alone is
        // no change of the series (ShowService::normalizeEditStart).
        if ($ccShowDay->isRepeating()) {
            $startElement = $form->getElement('add_show_start_date');
            if (!$startElement->getAttrib('disabled')) {
                $clicked = Application_Service_ShowService::clickedEpisodeForForm($this->ccShow, $this->instanceId);
                if ($clicked && $clicked['starts'] > $showStart) {
                    $showStart = $clicked['starts'];
                    $showEnd = $clicked['ends'];
                }
                $startElement->setDescription(
                    _('Changes to date, time, length or repeats apply from this start date on. Upcoming episodes before it stay as they are.')
                );
            }
        }

        // Disable starting a show 'now' when editing an existing show.
        $form->getElement('add_show_start_now')->setAttrib('disable', ['now']);

        $form->populate(
            [
                'add_show_start_date' => $showStart->format('Y-m-d'),
                'add_show_start_time' => $showStart->format('H:i'),
                'add_show_end_date_no_repeat' => $showEnd->format('Y-m-d'),
                'add_show_end_time' => $showEnd->format('H:i'),
                'add_show_duration' => $ccShowDay->formatDuration(true),
                'add_show_timezone' => $ccShowDay->getDbTimezone(),
                'add_show_repeats' => $ccShowDay->isRepeating() ? 1 : 0,
                'add_show_allow_delayed_start' => $this->getAllowDelayedStart($this->ccShow->getDbId()),
            ]
        );

        return $showStart;
    }

    /**
     * Read cc_show.allow_delayed_start for the given show id.
     *
     * The column was added by raw-SQL migration 0056 and has no Propel
     * accessor, so it is read directly here.  Cast to ::int in SQL to stay
     * independent of how the pgsql PDO driver renders booleans across
     * versions (bool vs. 't'/'f').
     *
     * @param int $showId
     *
     * @return int 1 if delayed start is allowed, 0 otherwise
     */
    private function getAllowDelayedStart($showId)
    {
        $val = Application_Common_Database::prepareAndExecute(
            'SELECT allow_delayed_start::int FROM cc_show WHERE id = :id',
            [':id' => (int) $showId],
            Application_Common_Database::COLUMN
        );

        return ((int) $val) === 1 ? 1 : 0;
    }

    public function getNextFutureRepeatShowTime()
    {
        // RASTATIME 2026-12-10 (B2) - the next episode of the repeating series
        // at the series time; the save compares the start date with the same
        // value (ShowService::formStartReference)
        return Application_Service_ShowService::nextEpisodeForForm($this->ccShow);
    }

    private function populateInstanceFormWhen($form)
    {
        $ccShowInstance = CcShowInstancesQuery::create()->findPk($this->instanceId);

        // get timezone the show is created in
        $timezone = $ccShowInstance->getCcShow()->getFirstCcShowDay()->getDbTimezone();
        // $timezone = new DateTimeZone(Application_Model_Preference::GetDefaultTimezone());

        // DateTime object in UTC
        $showStart = $ccShowInstance->getDbStarts(null);
        $showStart->setTimezone(new DateTimeZone($timezone));

        $showEnd = $ccShowInstance->getDbEnds(null);
        $showEnd->setTimezone(new DateTimeZone($timezone));

        // if the show has started, do not allow editing on the start time
        if ($showStart->getTimestamp() <= time()) {
            $form->disableStartDateAndTime();
        }

        // Disable starting a show 'now' when editing an existing show.
        $form->getElement('add_show_start_now')->setAttrib('disable', ['now']);

        $form->populate(
            [
                'add_show_start_now' => 'future',
                'add_show_start_date' => $showStart->format('Y-m-d'),
                'add_show_start_time' => $showStart->format('H:i'),
                'add_show_end_date_no_repeat' => $showEnd->format('Y-m-d'),
                'add_show_end_time' => $showEnd->format('H:i'),
                'add_show_duration' => $this->calculateDuration(
                    $showStart->format(DEFAULT_TIMESTAMP_FORMAT),
                    $showEnd->format(DEFAULT_TIMESTAMP_FORMAT),
                    $timezone
                ),
                'add_show_timezone' => $timezone,
                'add_show_repeats' => 0,
                'add_show_allow_delayed_start' => $this->getAllowDelayedStart($ccShowInstance->getCcShow()->getDbId()),
            ]
        );

        $form->getElement('add_show_repeats')->setOptions(['disabled' => true]);
    }

    /**
     * Enter description here ...
     *
     * @param DateTime $nextFutureShowStart user's local timezone
     * @param mixed    $form
     */
    private function populateFormRepeats($form, $nextFutureShowStart)
    {
        if ($this->ccShow->isRepeating()) {
            $ccShowDays = $this->ccShow->getRepeatingCcShowDays();
        } else {
            $ccShowDays = $this->ccShow->getCcShowDayss();
        }

        $days = [];
        foreach ($ccShowDays as $ccShowDay) {
            $showStart = $ccShowDay->getLocalStartDateAndTime();
            array_push($days, $showStart->format('w'));
        }

        $service_show = new Application_Service_ShowService($this->ccShow->getDbId());
        $repeatEndDate = $service_show->getRepeatingEndDate();
        // end dates are stored non-inclusively so we need to
        // subtract one day
        if (!is_null($repeatEndDate)) {
            $repeatEndDate->sub(new DateInterval('P1D'));
        }

        // default monthly repeat type
        $monthlyRepeatType = 2;
        $repeatType = $ccShowDays[0]->getDbRepeatType();
        if ($repeatType == REPEAT_MONTHLY_WEEKLY) {
            $monthlyRepeatType = $repeatType;
            // a repeat type of 2 means the show is repeating monthly
            $repeatType = 2;
        } elseif ($repeatType == REPEAT_MONTHLY_MONTHLY) {
            $monthlyRepeatType = $repeatType;
        }

        $form->populate(
            [
                'add_show_linked' => $this->ccShow->getDbLinked(),
                'add_show_repeat_type' => $repeatType,
                'add_show_day_check' => $days,
                'add_show_end_date' => (!is_null($repeatEndDate)) ? $repeatEndDate->format('Y-m-d') : null,
                'add_show_no_end' => is_null($repeatEndDate),
                'add_show_monthly_repeat_type' => $monthlyRepeatType,
                // RASTATIME 2026-10-14 - month selection of a monthly repeat
                'add_show_month_check' => Application_Service_ShowService::monthsFromMask(
                    Application_Service_ShowService::getMonthMask($ccShowDays[0]->getDbId())
                ),
            ]
        );

        if (!$this->ccShow->isLinkable() || $this->ccShow->isRecorded()) {
            $form->getElement('add_show_linked')->setOptions(['disabled' => true]);
        }

        /* Because live editing of a linked show is disabled, we will make
         * the linking option readonly if the current show is being edited. We
         * dont' want the user to suddenly not be able to edit the current show
         *
         * Readonly does not work with checkboxes but we can't disable it
         * because the value won't get posted. In add-show.js we stop the
         * onclick event from firing by returning false
         */
        if ($this->hasShowStarted($nextFutureShowStart)) {
            $form->getElement('add_show_linked')->setAttrib('readonly', 'readonly');
        }
    }

    private function populateFormWho($form)
    {
        $ccShowHosts = $this->ccShow->getCcShowHostss();

        $hosts = [];
        foreach ($ccShowHosts as $ccShowHost) {
            array_push($hosts, $ccShowHost->getDbHost());
        }

        $form->populate(['add_show_hosts' => $hosts]);
    }

    private function populateFormStyle($form)
    {
        $src = $this->ccShow->getDbImagePath() ?
            $this->imagePathToDataUri(Application_Common_Storage::toAbsolute($this->ccShow->getDbImagePath())) : '';

        $form->populate(
            [
                'add_show_background_color' => $this->ccShow->getDbBackgroundColor(),
                'add_show_color' => $this->ccShow->getDbColor(),
                'add_show_logo_current' => $src,
            ]
        );
    }

    /**
     * Convert a static image from disk to a base64 data URI.
     *
     * @param unknown $path
     *                      - the path to the image on the disk
     *
     * @return string
     *                - the data URI representation of the image
     */
    private function imagePathToDataUri($path)
    {
        $imageData = null;
        $bytesRead = 0;

        try {
            ob_start();
            header('Content-type: image/*');
            $bytesRead = @readfile($path);
            $imageData = base64_encode(ob_get_contents());
            ob_end_clean();
            if ($bytesRead === false) {
                $imageData = null;
            }
        } catch (Exception $e) {
            Logging::error('Failed to read image: ' . $path);
            $imageData = null;
        }

        // return the data URI - data:{mime};base64,{data}
        return ($imageData === null || $imageData === '') ?
            '' : 'data: ' . mime_content_type($path) . ';base64,' . $imageData;
    }

    private function populateFormLive($form)
    {
        // RASTATIME 2026-10-25 (role audit S6) - the password element renders
        // its value (renderPassword), and the show form is served to every
        // role (read-only below Program Manager): only those who may edit
        // the show get the custom live password.
        try {
            $mayEdit = (new Application_Service_UserService())->getCurrentUser()->isAdminOrPM();
        } catch (Exception $e) {
            $mayEdit = false;                           // no logged-in user (CLI)
        }
        $form->populate(
            [
                'cb_airtime_auth' => $this->ccShow->getDbLiveStreamUsingAirtimeAuth(),
                'cb_custom_auth' => $this->ccShow->getDbLiveStreamUsingCustomAuth(),
                'custom_username' => $this->ccShow->getDbLiveStreamUser(),
                'custom_password' => $mayEdit ? $this->ccShow->getDbLiveStreamPass() : '',
            ]
        );
    }

    private function populateFormRecord($form)
    {
        $form->populate(
            [
                'add_show_record' => $this->ccShow->isRecorded(),
                'add_show_rebroadcast' => $this->ccShow->isRebroadcast(),
            ]
        );

        // RASTATIME 2026-05-17 - Phase B: record-per-show semantic
        // (Section 23.13).  Upstream disabled the checkbox once the
        // show existed so the Liquidsoap linein-recording mode could
        // not be toggled mid-flight.  No longer applies — the
        // output-tap recorder is a parallel concern; the operator
        // can flip it on or off freely between shows.
    }

    private function populateFormRebroadcastRelative($form)
    {
        $relativeRebroadcasts = $this->ccShow->getRebroadcastsRelative();

        $formValues = [];
        $i = 1;
        foreach ($relativeRebroadcasts as $rr) {
            $formValues["add_show_rebroadcast_date_{$i}"] = $rr->getDbDayOffset();
            $formValues["add_show_rebroadcast_time_{$i}"] = Application_Common_DateHelper::removeSecondsFromTime(
                $rr->getDbStartTime()
            );
            ++$i;
        }

        $form->populate($formValues);
    }

    private function populateFormRebroadcastAbsolute($form)
    {
        $absolutRebroadcasts = $this->ccShow->getRebroadcastsAbsolute();
        $timezone = $this->ccShow->getFirstCcShowDay()->getDbTimezone();

        $formValues = [];
        $i = 1;
        foreach ($absolutRebroadcasts as $ar) {
            // convert dates to user's local time
            $start = new DateTime($ar->getDbStarts(), new DateTimeZone('UTC'));
            $start->setTimezone(new DateTimeZone($timezone));
            $formValues["add_show_rebroadcast_date_absolute_{$i}"] = $start->format('Y-m-d');
            $formValues["add_show_rebroadcast_time_absolute_{$i}"] = $start->format('H:i');
            ++$i;
        }

        $form->populate($formValues);
    }

    /**
     * Enter description here ...
     *
     * @param mixed $p_showStart
     */
    private function hasShowStarted($p_showStart)
    {
        $showStart = clone $p_showStart;
        $showStart->setTimeZone(new DateTimeZone('UTC'));

        if ($showStart->format('Y-m-d H:i:s') < gmdate('Y-m-d H:i:s')) {
            return true;
        }

        return false;
    }

    /**
     * Before we send the form data in for validation, there
     * are a few fields we may need to adjust first.
     *
     * @param mixed $formData
     */
    public function preEditShowValidationCheck($formData)
    {
        // If the start date or time were disabled, don't validate them
        $validateStartDate = $formData['start_date_disabled'] === 'false';
        $validateStartTime = $formData['start_time_disabled'] === 'false';

        // CcShowDays object of the show currently being edited
        $currentShowDay = $this->ccShow->getFirstCcShowDay();

        // DateTime object
        $dt = $currentShowDay->getLocalStartDateAndTime();
        $formData['add_show_record'] = $currentShowDay->getDbRecord();

        // if the show is repeating, set the start date to the next
        // repeating instance in the future
        $originalShowStartDateTime = $this->getCurrentOrNextInstanceStartTime();
        if (!$originalShowStartDateTime) {
            $originalShowStartDateTime = $dt;
        }

        return [$formData, $validateStartDate, $validateStartTime, $originalShowStartDateTime];
    }

    /**
     * Returns a DateTime object, in the user's local time,
     * of the current or next show instance start time.
     *
     * Returns null if there is no next future repeating show instance
     */
    public function getCurrentOrNextInstanceStartTime()
    {
        $ccShowInstance = CcShowInstancesQuery::create()
            ->filterByDbShowId($this->ccShow->getDbId())
            ->filterByDbModifiedInstance(false)
            ->filterByDbStarts(gmdate('Y-m-d H:i:s'), Criteria::GREATER_EQUAL)
            ->orderByDbStarts()
            ->findOne();

        if (!$ccShowInstance) {
            return null;
        }

        $starts = new DateTime($ccShowInstance->getDbStarts(), new DateTimeZone('UTC'));
        $showTimezone = $this->ccShow->getFirstCcShowDay()->getDbTimezone();

        $starts->setTimezone(new DateTimeZone($showTimezone));

        return $starts;
    }

    /**
     * Validates show forms.
     *
     * @param mixed      $forms
     * @param mixed      $formData
     * @param mixed      $validateStartDate
     * @param null|mixed $originalStartDate
     * @param mixed      $editShow
     * @param null|mixed $instanceId
     *
     * @return bool
     */
    public function validateShowForms(
        $forms,
        $formData,
        $validateStartDate = true,
        $originalStartDate = null,
        $editShow = false,
        $instanceId = null
    ) {
        $what = $forms['what']->isValid($formData);
        $autoplaylist = $forms['autoplaylist']->isValid($formData);
        // RASTATIME 2026-10-18 - "Repeat of show": no self, no loop, not with
        // "Link" (linked instances would receive the copy several times)
        $repeatOf = (int) ($formData['add_show_repeat_of'] ?? 0);
        if ($repeatOf > 0) {
            $showId = (int) ($formData['add_show_id'] ?? -1);
            $err = null;
            if (!Application_Service_RepeatFillService::showExists($repeatOf)) {
                $err = _('The chosen source show does not exist any more.');
            } elseif ($showId > 0 && $repeatOf === $showId) {
                $err = _('A show cannot be the repeat of itself.');
            } elseif ($showId > 0 && Application_Service_RepeatFillService::wouldLoop($showId, $repeatOf)) {
                $err = _('Repeat chains must not loop: the chosen source already repeats this show.');
            } elseif (!empty($formData['add_show_linked'])) {
                $err = _('"Repeat of show" cannot be combined with "Link".');
            }
            if ($err !== null) {
                $forms['autoplaylist']->getElement('add_show_repeat_of')->addError($err);
                $autoplaylist = false;
            }
        }
        $live = $forms['live']->isValid($formData);
        $record = $forms['record']->isValid($formData);
        $who = $forms['who']->isValid($formData);
        // RASTATIME 2026-11-03 - archiving stage 1: the section is checked
        // only when its fields came along (Edit Instance shows it disabled,
        // nothing is posted); populate() keeps the input when another
        // section refuses the save
        $archiving = true;
        if (Application_Service_ArchivingService::sectionPosted($formData)) {
            $forms['archiving']->populate($formData);
            $archiving = $forms['archiving']->applyErrors(
                Application_Service_ArchivingService::validateShowData($formData)
            );
        }

        /*
         * hack to prevent validating the file upload field since it
         * isn't passed into $data
         */
        $upload = $forms['style']->getElement('add_show_logo');
        $forms['style']->removeElement('add_show_logo');

        $style = $forms['style']->isValid($formData);

        // re-add the upload element
        $forms['style']->addElement($upload);

        $when = $forms['when']->isWhenFormValid(
            $formData,
            $validateStartDate,
            $originalStartDate,
            $editShow,
            $instanceId
        );

        $repeats = true;
        if ($formData['add_show_repeats']) {
            $repeats = $forms['repeats']->isValid($formData);

            /*
             * Make the absolute rebroadcast form valid since
             * it does not get used if the show is repeating
             */
            $forms['abs_rebroadcast']->reset();
            $absRebroadcast = true;

            $rebroadcast = true;
            if (isset($formData['add_show_rebroadcast']) && $formData['add_show_rebroadcast']) {
                $formData['add_show_duration'] = Application_Service_ShowService::formatShowDuration(
                    $formData['add_show_duration']
                );
                $rebroadcast = $forms['rebroadcast']->isValid($formData);
            }
        } else {
            /*
             * Make the rebroadcast form valid since it does
             * not get used if the show is not repeating.
             * Instead, we use the absolute rebroadcast form
             */
            $forms['rebroadcast']->reset();
            $rebroadcast = true;

            $absRebroadcast = true;
            if (isset($formData['add_show_rebroadcast']) && $formData['add_show_rebroadcast']) {
                $formData['add_show_duration'] = Application_Service_ShowService::formatShowDuration(
                    $formData['add_show_duration']
                );
                $absRebroadcast = $forms['abs_rebroadcast']->isValid($formData);
            }
        }

        // RASTATIME 2026-05-17 — sub-form-level diagnostic.  When the
        // edit-show form refused a save, the operator log only showed
        // "validateShowForms returned FALSE" with no clue which field
        // was the problem.  Log the individual results + the offending
        // field messages so the root cause is greppable.
        $result = $what && $autoplaylist && $live && $record && $who && $style && $when
            && $repeats && $absRebroadcast && $rebroadcast && $archiving;
        if (!$result) {
            $bits = [
                'what'           => $what ? '1' : '0',
                'autoplaylist'   => $autoplaylist ? '1' : '0',
                'live'           => $live ? '1' : '0',
                'record'         => $record ? '1' : '0',
                'who'            => $who ? '1' : '0',
                'style'          => $style ? '1' : '0',
                'when'           => $when ? '1' : '0',
                'repeats'        => $repeats ? '1' : '0',
                'absRebroadcast' => $absRebroadcast ? '1' : '0',
                'rebroadcast'    => $rebroadcast ? '1' : '0',
                'archiving'      => $archiving ? '1' : '0',
            ];
            $summary = '';
            foreach ($bits as $name => $val) {
                $summary .= $name . '=' . $val . ' ';
            }
            Logging::warn('validateShowForms FALSE: ' . trim($summary));
            // Dump the offending form's error messages.
            foreach (['what', 'autoplaylist', 'live', 'record', 'who',
                      'style', 'repeats', 'archiving'] as $fkey) {
                if (isset($forms[$fkey]) && method_exists($forms[$fkey], 'getMessages')) {
                    $msgs = $forms[$fkey]->getMessages();
                    if (!empty($msgs)) {
                        Logging::warn(
                            "validateShowForms: $fkey errors = " . json_encode($msgs)
                        );
                    }
                }
            }
        }
        return $result;
    }

    public function calculateDuration($start, $end, $timezone)
    {
        try {
            // RASTATIME 2026-10-19 - WALL-CLOCK difference, on a clock without
            // DST rules: a show 00:00-05:00 on the night the clocks go back
            // is "5 h" for the station although 6 real hours pass; the
            // elapsed difference (6 h) was stored as the show's duration and
            // every later instance then ended at 06:00 (ShowService uses
            // wallClockEnd(start, duration)).  The $timezone only matters for
            // the real-time view, which nothing here needs.
            $utc = new DateTimeZone('UTC');
            $startDateTime = new DateTime($start, $utc);
            $endDateTime = new DateTime($end, $utc);

            $duration = $startDateTime->diff($endDateTime);

            $day = intval($duration->format('%d'));
            if ($day > 0) {
                $hour = intval($duration->format('%h'));
                $min = intval($duration->format('%i'));
                $hour += $day * 24;
                $hour = min($hour, 99);
                $sign = $duration->format('%r');

                return sprintf('%s%02dh %02dm', $sign, $hour, $min);
            }

            return $duration->format('%r%Hh %Im');
        } catch (Exception $e) {
            Logging::info($e->getMessage());

            return 'Invalid Date';
        }
    }

    /**
     * When the timezone is changed in add-show form this function
     * applies the new timezone to the start and end time.
     *
     * @param       $date        String
     * @param       $time        String
     * @param mixed $newTimezone
     * @param mixed $oldTimezone
     */
    public static function localizeDateTime($date, $time, $newTimezone, $oldTimezone)
    {
        $dt = new DateTime($date . ' ' . $time, new DateTimeZone($oldTimezone));

        $dt->setTimeZone(new DateTimeZone($newTimezone));

        return [
            'date' => $dt->format('Y-m-d'),
            'time' => $dt->format('H:i'),
        ];
    }
}
