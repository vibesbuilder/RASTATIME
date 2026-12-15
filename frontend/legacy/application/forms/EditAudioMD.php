<?php

class Application_Form_EditAudioMD extends Zend_Form
{
    /** RASTATIME 2026-10-16 - the file's current teaser shows, kept in the select even without upcoming instances */
    public $teaserCurrentShowIds = [];

    /**
     * RASTATIME 2026-10-16 - shows without a teaser type are incomplete
     * (a "today" wording filed as a show teaser would play any day).
     */
    public function isValid($data)
    {
        $ok = parent::isValid($data);
        $shows = array_filter((array) ($data['teaser_show_id'] ?? []), static fn ($v) => $v !== '' && $v !== 'none');
        if ($shows && trim((string) ($data['teaser_type'] ?? '')) === '') {
            $this->getElement('teaser_type')->addError(_('Choose a teaser type before you pick shows'));
            $ok = false;
        }
        // RASTATIME 2026-11-08 - "Track disabled" unticked with an expiry date
        // that has passed: the track would stay disabled (and the hourly
        // expiry run disables it anyway), so the save is refused.
        if (self::enableWithPassedExpiry($data)) {
            $this->getElement('expires_at')->addError(self::passedExpiryMessage());
            $ok = false;
        }
        // RASTATIME 2026-11-08 - the same for an enable date still ahead, and
        // an enable date on or after the expiry date never lets the track play
        if ($this->getElement('enabled_from')) {
            if (self::enableWithPendingDate($data)) {
                $this->getElement('enabled_from')->addError(self::pendingEnableMessage());
                $ok = false;
            }
            if (!self::datesInOrder($data)) {
                $this->getElement('enabled_from')->addError(self::datesOrderMessage());
                $ok = false;
            }
        }

        return $ok;
    }

    /**
     * RASTATIME 2026-11-08 - true when $data enables the track ('disabled'
     * posted and off) while its enable date (posted) still lies ahead.
     *
     * @param array       $data
     * @param null|string $today YYYY-MM-DD, the database's date by default
     *
     * @return bool
     */
    public static function enableWithPendingDate(array $data, $today = null)
    {
        if (!array_key_exists('disabled', $data) || Application_Model_StoredFile::flagValue($data['disabled'])) {
            return false;
        }
        $enable = trim((string) ($data['enabled_from'] ?? ''));
        if ($enable === '') {
            return false;
        }

        return Application_Model_StoredFile::enableAhead($enable, $today ?? Application_Model_StoredFile::expiryToday());
    }

    /**
     * RASTATIME 2026-11-08 - false when both dates are posted and the enable
     * date is not before the expiry date.  Pure.
     *
     * @param array $data
     *
     * @return bool
     */
    public static function datesInOrder(array $data)
    {
        $enable = trim((string) ($data['enabled_from'] ?? ''));
        $expiry = trim((string) ($data['expires_at'] ?? ''));
        $isDate = static fn ($v) => preg_match('/^\d{4}-\d{2}-\d{2}$/', $v) === 1;

        return !($isDate($enable) && $isDate($expiry) && strcmp($enable, $expiry) >= 0);
    }

    /** RASTATIME 2026-11-08 - shared by the single and the bulk editor */
    public static function pendingEnableMessage()
    {
        return _('The enable date lies ahead, so the track would stay disabled. Empty the field or set an earlier date.');
    }

    /** RASTATIME 2026-11-08 - shared by the single and the bulk editor */
    public static function datesOrderMessage()
    {
        return _('The enable date must lie before the expiry date.');
    }

    /**
     * RASTATIME 2026-11-08 - true when $data enables the track ('disabled'
     * posted and off) while its expiry date (posted) has passed.
     *
     * @param array       $data
     * @param null|string $today YYYY-MM-DD, the database's date by default
     *
     * @return bool
     */
    public static function enableWithPassedExpiry(array $data, $today = null)
    {
        if (!array_key_exists('disabled', $data) || Application_Model_StoredFile::flagValue($data['disabled'])) {
            return false;
        }
        $expiry = trim((string) ($data['expires_at'] ?? ''));
        if ($expiry === '') {
            return false;
        }

        return Application_Model_StoredFile::expiryPassed($expiry, $today ?? Application_Model_StoredFile::expiryToday());
    }

    /** RASTATIME 2026-11-08 - shared by the single and the bulk editor */
    public static function passedExpiryMessage()
    {
        return _('The expiry date has passed, so the track would stay disabled. Set a later date or empty the field.');
    }

    public function init() {}

    public function startForm($p_id)
    {
        // Set the method for the display form to POST
        $this->setMethod('post');
        $this->setAttrib('id', 'track_edit_' . $p_id);

        $file_id = new Zend_Form_Element_Hidden('file_id');
        $file_id->setValue($p_id);
        $file_id->setDecorators(['ViewHelper']);
        $file_id->addDecorator('HtmlTag', ['tag' => 'div', 'style' => 'display:none']);
        $file_id->removeDecorator('Label');
        $file_id->setAttrib('class', 'obj_id');
        $this->addElement($file_id);

        // Add artwork hidden field
        $artwork = new Zend_Form_Element_Hidden('artwork');
        $artwork->class = 'input_text artwork_' . $p_id;
        $artwork->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 2048]),
            ]);
        $artwork->addDecorator('HtmlTag', ['tag' => 'div', 'style' => 'display:none']);
        $artwork->removeDecorator('Label');
        $artwork->setAttrib('class', 'artwork');
        $this->addElement($artwork);

        // Set artwork hidden field.
        // RASTATIME bug fix: the upstream code first sets `->class = 'set_artwork_<id>'`
        // and then overwrites it with `->setAttrib('class', 'set_artwork')` — that
        // wipes out the per-track id-suffixed selector that library.js targets via
        // `$('.set_artwork_' + id)`.  Without the id-suffix, the JS never finds the
        // hidden input and the chosen artwork data-URI is never written into the
        // form, so save submits an empty value.  We collapse both into a single
        // setAttrib call that contains every class library.js / CSS may need.
        $set_artwork = new Zend_Form_Element_Hidden('set_artwork');
        $set_artwork->addDecorator('HtmlTag', ['tag' => 'div', 'style' => 'display:none']);
        $set_artwork->removeDecorator('Label');
        $set_artwork->setAttrib('class', 'input_text set_artwork set_artwork_' . $p_id);
        $this->addElement($set_artwork);

        // Remove artwork hidden field — same upstream class-overwrite bug as above.
        $remove_artwork = new Zend_Form_Element_Hidden('remove_artwork');
        $remove_artwork->addDecorator('HtmlTag', ['tag' => 'div', 'style' => 'display:none']);
        $remove_artwork->removeDecorator('Label');
        $remove_artwork->setAttrib('class', 'input_text remove_artwork remove_artwork_' . $p_id);
        $this->addElement($remove_artwork);

        // Add title field
        $track_title = new Zend_Form_Element_Text('track_title');
        $track_title->class = 'input_text';
        $track_title->setLabel(_('Title:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($track_title);

        // Add artist field
        $artist_name = new Zend_Form_Element_Text('artist_name');
        $artist_name->class = 'input_text';
        $artist_name->setLabel(_('Creator:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($artist_name);

        // Add album field
        $album_title = new Zend_Form_Element_Text('album_title');
        $album_title->class = 'input_text';
        $album_title->setLabel(_('Album:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($album_title);

        // Add album field
        $user_options = [];
        $users = Application_Model_User::getNonGuestUsers();

        foreach ($users as $host) {
            $user_options[$host['index']] = $host['label'];
        }

        $owner_id = new Zend_Form_Element_Select('owner_id');
        $owner_id->class = 'input_text';
        $owner_id->setLabel(_('Owner:'));
        $owner_id->setMultiOptions($user_options);
        $this->addelement($owner_id);

        // Add track type dropdown
        $track_type_options = [];
        $track_types = Application_Model_Tracktype::getTracktypes();

        array_multisort(array_map(function ($element) {
            return $element['type_name'];
        }, $track_types), SORT_ASC, $track_types);

        $track_type_options[''] = _('Select a Type');
        foreach ($track_types as $key => $tt) {
            $track_type_options[$tt['id']] = $tt['type_name'];
        }

        $track_type_id = new Zend_Form_Element_Select('track_type_id');
        $track_type_id->class = 'input_text';
        $track_type_id->setLabel(_('Track Type:'));
        $track_type_id->setMultiOptions($track_type_options);
        $this->addelement($track_type_id);

        // Description field
        $description = new Zend_Form_Element_Textarea('description');
        $description->class = 'input_text';
        $description->setLabel(_('Description:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($description);

        // Add track number field
        $track_number = new Zend_Form_Element('track_number');
        $track_number->class = 'input_text';
        $track_number->setLabel(_('Track Number:'))
            ->setFilters(['StringTrim'])
            ->setValidators([new Zend_Validate_Int()]);
        $this->addElement($track_number);

        // Add genre field
        $genre = new Zend_Form_Element('genre');
        $genre->class = 'input_text';
        $genre->setLabel(_('Genre:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 64]),
            ]);
        $this->addElement($genre);

        // Add year field
        $year = new Zend_Form_Element_Text('year');
        $year->class = 'input_text';
        $year->setLabel(_('Year:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 10]),
                Application_Form_Helper_ValidationTypes::overrrideDateValidator('YYYY-MM-DD'),
                Application_Form_Helper_ValidationTypes::overrrideDateValidator('YYYY-MM'),
                Application_Form_Helper_ValidationTypes::overrrideDateValidator('YYYY'),
            ]);
        $this->addElement($year);

        // Add label field
        $label = new Zend_Form_Element('label');
        $label->class = 'input_text';
        $label->setLabel(_('Label:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($label);

        // Add composer field
        $composer = new Zend_Form_Element('composer');
        $composer->class = 'input_text';
        $composer->setLabel(_('Composer:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($composer);

        // Add conductor field
        $conductor = new Zend_Form_Element('conductor');
        $conductor->class = 'input_text';
        $conductor->setLabel(_('Conductor:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($conductor);

        // Add mood field
        $mood = new Zend_Form_Element('mood');
        $mood->class = 'input_text';
        $mood->setLabel(_('Mood:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 64]),
            ]);
        $this->addElement($mood);

        // Add bmp field
        $bpm = new Zend_Form_Element_Text('bpm');
        $bpm->class = 'input_text';
        $bpm->setLabel(_('BPM:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['min' => 0, 'max' => 8]),
                new Zend_Validate_Digits(),
            ]);
        $this->addElement($bpm);

        // RASTATIME 2026-11-15 - tempo / key (migration 0086): measured by the
        // task RASTATIME-AudioFeatures with librosa; the tempo goes into BPM,
        // the key is a Camelot code shown as "8A · Am".  A value entered here
        // (or a BPM tag of the file) differs from the measured one and stays.
        if (Application_Model_StoredFile::fileColumnReady('musical_key')) {
            $tk = Application_Model_StoredFile::tempoKeyOf(Propel::getConnection(), (int) $p_id);
            $bpm->setDescription(
                _('Beats per minute, measured automatically a few minutes after the upload when the track type has Analyze audio features (Music). The measurement counts the strongest pulse, so reggae, for example, usually comes out at double time. A value you enter, or a BPM tag of the file, replaces the measurement and stays. Empty = no value.')
                . ' ' . ($tk['measured_bpm'] === null
                    ? _('Not measured yet.')
                    : sprintf(_('Measured: %s.'), sprintf('%d (%.1f)', $tk['measured_bpm'], (float) $tk['measured_tempo'])))
            );
            $keyOptions = ['' => ''];
            foreach (array_keys(Application_Model_StoredFile::MUSICAL_KEYS) as $code) {
                $keyOptions[$code] = Application_Model_StoredFile::musicalKeyLabel($code);
            }
            $musicalKey = new Zend_Form_Element_Select('musical_key');
            $musicalKey->class = 'input_text';
            $musicalKey->setLabel(_('Key:'))
                ->setMultiOptions($keyOptions)
                ->setDescription(
                    _('Musical key as Camelot code and chord name: A = minor, B = major (8A · Am = A minor, 8B · C = C major). Keys with the same number, or one number up or down, sound well together. Measured automatically a few minutes after the upload when the track type has Analyze audio features (Music); a key you pick replaces the measurement and stays. Empty = no key.')
                    . ' ' . ($tk['measured_key'] === null
                        ? _('Not measured yet.')
                        : sprintf(_('Measured: %s.'), Application_Model_StoredFile::musicalKeyLabel($tk['measured_key'])))
                );
            $this->addElement($musicalKey);
        }

        // RASTATIME 2026-11-14 - energy / brightness 1..10 (migration 0085):
        // measured by the task RASTATIME-AudioFeatures (manage.py
        // analyze_audio_features), editable; a value entered here differs
        // from the measured one and is never replaced.  Raw SQL in StoredFile.
        if (Application_Model_StoredFile::fileColumnReady('energy')) {
            $measured = Application_Model_StoredFile::audioFeaturesOf(Propel::getConnection(), (int) $p_id);
            $levels = [
                'energy' => [
                    _('Energy:'),
                    _('1 = calm ... 10 = very energetic, compared with the rest of the library. Measured automatically a few minutes after the upload when the track type has Analyze audio features (Music); a value you enter replaces the measurement and stays. Empty = no value.'),
                ],
                'brightness' => [
                    _('Brightness:'),
                    _('1 = dark (warm, little treble) ... 10 = bright (much treble), compared with the rest of the library. Measured automatically a few minutes after the upload when the track type has Analyze audio features (Music); a value you enter replaces the measurement and stays. Empty = no value.'),
                ],
            ];
            foreach ($levels as $name => [$label, $help]) {
                $value = $measured['measured_' . $name];
                $help .= ' ' . ($value === null ? _('Not measured yet.') : sprintf(_('Measured: %d.'), $value));
                $element = new Zend_Form_Element_Text($name);
                $element->class = 'input_text';
                $element->setLabel($label)
                    ->setFilters(['StringTrim'])
                    ->setValidators([
                        new Zend_Validate_Digits(),
                        new Zend_Validate_Between(['min' => 1, 'max' => 10, 'inclusive' => true]),
                    ])
                    ->setAttrib('inputmode', 'numeric')
                    ->setAttrib('maxlength', '2')
                    ->setDescription($help);
                $this->addElement($element);
            }
        }

        // Add copyright field
        $copyright = new Zend_Form_Element('copyright');
        $copyright->class = 'input_text';
        $copyright->setLabel(_('Copyright:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($copyright);

        // Add isrc number field
        $isrc_number = new Zend_Form_Element('isrc_number');
        $isrc_number->class = 'input_text';
        $isrc_number->setLabel(_('ISRC Number:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($isrc_number);

        // Add website field
        $info_url = new Zend_Form_Element('info_url');
        $info_url->class = 'input_text';
        $info_url->setLabel(_('Website:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($info_url);

        // Add language field
        $language = new Zend_Form_Element('language');
        $language->class = 'input_text';
        $language->setLabel(_('Language:'))
            ->setFilters(['StringTrim'])
            ->setValidators([
                new Zend_Validate_StringLength(['max' => 512]),
            ]);
        $this->addElement($language);

        // RASTATIME 2026-11-08 - country (cc_files.country, migration 0081,
        // raw SQL in StoredFile): read from the COUNTRY tag on import, the
        // base of Analytics -> Music by Country.  Suggestions from the values
        // in use (datalist in edit-file-md.phtml).
        if (Application_Model_StoredFile::fileColumnReady('country')) {
            $country = new Zend_Form_Element_Text('country');
            $country->class = 'input_text';
            $country->setLabel(_('Country:'))
                ->setFilters(['StringTrim'])
                ->setValidators([new Zend_Validate_StringLength(['max' => 64])])
                ->setAttrib('list', 'rt-country-list-' . (int) $p_id)
                ->setAttrib('autocomplete', 'off');
            $this->addElement($country);
        }

        $validCuePattern = '/^(?:[0-9]{1,2}:)?(?:[0-9]{1,2}:)?[0-9]{1,6}(\.\d{1,6})?$/';

        $cueIn = new Zend_Form_Element_Text('cuein');
        $cueIn->class = 'input_text cuein_' . $p_id;
        $cueIn->setLabel(_('Cue In:'));
        $cueInValidator = Application_Form_Helper_ValidationTypes::overrideRegexValidator(
            $validCuePattern,
            sprintf(_('Specify cue in time in the format %s'), '(hh:mm:)ss(.dddddd)')
        );
        $cueIn->setValidators([$cueInValidator]);
        $this->addElement($cueIn);

        $cueOut = new Zend_Form_Element_Text('cueout');
        $cueOut->class = 'input_text cueout_' . $p_id;
        $cueOut->setLabel(_('Cue Out:'));
        $cueOutValidator = Application_Form_Helper_ValidationTypes::overrideRegexValidator(
            $validCuePattern,
            sprintf(_('Specify cue out time in the format %s'), '(hh:mm:)ss(.dddddd)')
        );
        $cueOut->setValidators([$cueOutValidator]);
        $this->addElement($cueOut);

        // RASTATIME 2026-11-08 - "Enabled From" (cc_files.enabled_from,
        // migration 0080, raw SQL in StoredFile): the track stays disabled
        // until 00:00 of that day.  Also read from the "Enable Date" tag on
        // import.  Not offered before the migration ran.
        if (Application_Model_StoredFile::trackDatesReady()) {
            $enabledFrom = new Zend_Form_Element_Text('enabled_from');
            $enabledFrom->class = 'input_text';
            $enabledFrom->setLabel(_('Enabled From:'));
            $enabledFrom->setDescription(_('Format: YYYY-MM-DD.  The track stays disabled until this day.  Empty = no enable date.'));
            $enabledFrom->setFilters(['StringTrim']);
            $enabledFrom->setValidators([
                Application_Form_Helper_ValidationTypes::overrideRegexValidator(
                    '/^(\d{4}-\d{2}-\d{2})?$/',
                    _('Enable date must be in YYYY-MM-DD format or empty.')
                ),
            ]);
            $this->addElement($enabledFrom);
        }

        // RASTATIME 2026-05-16 - Track Expiry: manual override of the
        // expires_at value.  Accepts ISO 8601 date (YYYY-MM-DD) or empty
        // (clears the expiry).  Auto-Expiry from a parent podcast will
        // also write to this column at import time (precedence decision
        // B); the operator can override either at edit time.
        $expiresAt = new Zend_Form_Element_Text('expires_at');
        $expiresAt->class = 'input_text';
        $expiresAt->setLabel(_('Expiry Date:'));
        $expiresAt->setDescription(_('Format: YYYY-MM-DD.  Empty = no expiry.'));
        $expiresAt->setFilters(['StringTrim']);
        $expiresAt->setValidators([
            Application_Form_Helper_ValidationTypes::overrideRegexValidator(
                '/^(\d{4}-\d{2}-\d{2})?$/',
                _('Expiry date must be in YYYY-MM-DD format or empty.')
            ),
        ]);
        $this->addElement($expiresAt);

        // RASTATIME 2026-11-08 - "Track disabled" (operator; cc_files.disabled,
        // raw SQL in StoredFile): tick it by hand, or the hourly expiry run
        // ticks it once the expiry date is reached.  The dialog script in
        // edit-file-md.phtml keeps it and the expiry date in step; Zend
        // renders the unchecked value as a hidden input, so the POST always
        // carries the key.
        $disabled = new Zend_Form_Element_Checkbox('disabled');
        $disabled->setLabel(_('Track disabled:'));
        if (Application_Model_StoredFile::trackDatesReady()) {
            $disabled->setDescription(_('A disabled track is no longer picked by smart blocks. Shows that already have it keep playing it, and it can still be scheduled by hand. Ticked automatically while the enable date lies ahead and once the expiry date is reached. Changing or clearing these dates enables the track again, unless it was disabled by hand.'));
        } else {
            $disabled->setDescription(_('A disabled track is no longer picked by smart blocks. Shows that already have it keep playing it, and it can still be scheduled by hand. Ticked automatically when the expiry date is reached. Moving the expiry date ahead or clearing it enables the track again, unless it was disabled by hand.'));
        }
        $this->addElement($disabled);

        // RASTATIME 2026-11-08 - who ticked the box (cc_files.disabled_by_hand,
        // migration 0080): kept by the dialog script in edit-file-md.phtml,
        // since a box the dates ticked looks the same as one ticked by hand
        if (Application_Model_StoredFile::trackDatesReady()) {
            $byHand = new Zend_Form_Element_Hidden('disabled_by_hand');
            $byHand->setDecorators(['ViewHelper']);
            $this->addElement($byHand);
        }

        // RASTATIME 2026-09-27 - "No Fade during Crossover" (cc_files.
        // no_fade_crossfade, migrations 0059/0060, raw SQL in StoredFile).
        // A flagged track keeps the crossfade overlap but is not faded
        // itself: it stays at full level while the other track fades in
        // or out.  Zend renders the unchecked value as a hidden input, so
        // the form POST always carries the key.
        // RASTATIME 2026-09-29 - one three-way field: the two per-track
        // exceptions exclude each other (cc_files.no_fade_crossfade and
        // cc_files.exclude_crossfade, migration 0062).
        $crossoverMode = new Zend_Form_Element_Select('crossover_mode');
        $crossoverMode->setLabel(_('Crossover:'));
        $crossoverMode->setMultiOptions([
            'type' => _('As the track type'),
            'nofade' => _('No Fade during Crossover'),
            'exclude' => _('Exclude from Crossover'),
        ]);
        $crossoverMode->setDescription(_('As the track type: the track overlaps and fades with its neighbours as its track type says (or the house value), including the type\'s "No Fade during Crossover" preset. No Fade during Crossover: the overlap stays, but this track keeps its full level while the other one fades. Exclude from Crossover: this track never overlaps a neighbour - it starts at the end of the previous track and the next one starts at its end.'));
        $this->addElement($crossoverMode);

        // RASTATIME 2026-10-14 - "Stream Metadata" (cc_files.icy_forward,
        // migration 0068, raw SQL in StoredFile): whether this track's
        // artist / title reach the listeners' players and the Live Text.
        $icyMode = new Zend_Form_Element_Select('icy_mode');
        $icyMode->setLabel(_('Stream Metadata:'));
        $icyMode->setMultiOptions([
            'type' => _('As the track type'),
            'forward' => _('Forward to the stream'),
            'hide' => _('Do not forward'),
        ]);
        $icyMode->setDescription(_('Whether artist and title of this track are shown in the listeners\' players and in the Live Text. As the track type: the preset of Settings → Track Types. Do not forward: the stream shows "Station name - Show name" while this track plays (jingles, station IDs, promos).'));
        $this->addElement($icyMode);

        // RASTATIME 2026-10-16 - teaser automation (cc_files.teaser_show_id /
        // teaser_type, migration 0069, raw SQL in StoredFile): the show this
        // jingle announces and how.  The show list holds the shows with an
        // upcoming instance plus the file's current one; the in-array check
        // is off because StoredFile verifies the show itself.
        // RASTATIME 2026-10-16 (operator): the type comes first - the shows list
        // is enabled only once a type is chosen (edit-file-md.phtml), and the
        // validator refuses shows without a type
        $teaserType = new Zend_Form_Element_Select('teaser_type');
        $teaserType->class = 'input_text';
        $teaserType->setLabel(_('Teaser type:'));
        $teaserType->setMultiOptions(['' => _('None')] + Application_Model_StoredFile::teaserTypeLabels());
        $this->addElement($teaserType);
        // one jingle may announce several shows (migration 0070): a multiselect;
        // the hidden marker tells the save that the (possibly empty) list was posted
        // RASTATIME 2026-10-16 (operator): a checkbox per show, like the
        // Song-Request Pool under Settings -> General; the dd scrolls
        $teaserShow = new Zend_Form_Element_MultiCheckbox('teaser_show_id');
        $teaserShow->setLabel(_('Teaser for shows:'));
        $teaserShow->setRegisterInArrayValidator(false);
        $teaserShow->setMultiOptions(Application_Model_StoredFile::teaserShows($this->teaserCurrentShowIds));
        $teaserShow->setDescription(_('The shows this jingle announces (tick one or several, none ticked = no teaser). Smart blocks with the criterion "Teaser: fits the schedule" play it only when one of these shows airs at the right time: a "today" teaser on the day of the show, a "tomorrow" teaser the day before, a "soon" teaser shortly before the show, a "now" teaser as the last item before it, a show teaser any day - never for a show that is over for today, and never inside the show itself.'));
        $this->addElement($teaserShow);
        $teaserSent = new Zend_Form_Element_Hidden('teaser_shows_sent');
        $teaserSent->setValue('1')->setDecorators(['ViewHelper']);
        $this->addElement($teaserSent);


        // Add the cancel button
        $this->addElement('button', 'editmdcancel', [
            'ignore' => true,
            'class' => 'btn md-cancel',
            'label' => _('Cancel'),
            'decorators' => [
                'ViewHelper',
            ],
        ]);

        // Add the submit button
        $this->addElement('button', 'editmdsave', [
            'ignore' => true,
            'class' => 'btn md-save',
            'label' => _('Save'),
            'decorators' => [
                'ViewHelper',
            ],
        ]);

        // Button to open the publish dialog
        $this->addElement('button', 'publishdialog', [
            'ignore' => true,
            'class' => 'btn md-publish',
            'label' => _('Publish...'),
            'decorators' => [
                'ViewHelper',
            ],
        ]);

        $this->addDisplayGroup(['publishdialog', 'editmdsave', 'editmdcancel'], 'submitButtons', [
            'decorators' => [
                'FormElements',
                'DtDdWrapper',
            ],
        ]);
    }

    public function makeReadOnly()
    {
        foreach ($this as $element) {
            $element->setAttrib('readonly', 'readonly');
        }
    }

    public function removeOwnerEdit()
    {
        $this->removeElement('owner_id');
    }

    public function removeActionButtons()
    {
        $this->removeElement('editmdsave');
        $this->removeElement('editmdcancel');
    }
}
