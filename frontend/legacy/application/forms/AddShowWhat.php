<?php

class Application_Form_AddShowWhat extends Zend_Form_SubForm
{
    public function init()
    {
        $notEmptyValidator = Application_Form_Helper_ValidationTypes::overrideNotEmptyValidator();
        // retrieves the length limit for each char field
        // and store to assoc array
        $maxLens = Application_Model_Show::getMaxLengths();

        // Hidden element to indicate whether the show is new or
        // whether we are updating an existing show.
        $this->addElement('hidden', 'add_show_id', [
            'decorators' => ['ViewHelper'],
        ]);

        // Hidden element to indicate the instance id of the show
        // being edited.
        $this->addElement('hidden', 'add_show_instance_id', [
            'decorators' => ['ViewHelper'],
        ]);

        // Add name element
        $this->addElement('text', 'add_show_name', [
            'label' => _('Name:'),
            'class' => 'input_text',
            'required' => true,
            'filters' => ['StringTrim'],
            'value' => _('Untitled Show'),
            'validators' => [$notEmptyValidator, ['StringLength', false, [0, $maxLens['name']]]],
        ]);

        // Add URL element
        $this->addElement('text', 'add_show_url', [
            'label' => _('URL:'),
            'class' => 'input_text',
            'required' => false,
            'filters' => ['StringTrim'],
            'validators' => [$notEmptyValidator, ['StringLength', false, [0, $maxLens['url']]]],
        ]);

        // Add genre element
        $this->addElement('text', 'add_show_genre', [
            'label' => _('Genre:'),
            'class' => 'input_text',
            'required' => false,
            'filters' => ['StringTrim'],
            'validators' => [['StringLength', false, [0, $maxLens['genre']]]],
            // RASTATIME 2026-11-10 - suggestions from the values in use (add-show.js)
            'data-rt-suggest' => json_encode(Application_Service_YearlyReportService::suggestions('genre'), JSON_UNESCAPED_UNICODE),
            'autocomplete' => 'off',
        ]);

        // RASTATIME 2026-11-16 - show type (operator): one of the types under
        // Settings -> Show Types (cc_show_types, migration 0088).
        // Analytics -> Programme Minutes counts a show as a repeat when its
        // type is marked "counts as repeat" and adds up minutes per type.
        // The field shows once the table exists.
        if (Application_Model_Showtype::ready()) {
            $this->addElement('select', 'add_show_type', [
                'label' => _('Show Type:'),
                'required' => false,
                'multiOptions' => ['' => _('(none)')] + Application_Model_Showtype::options(),
                'description' => _('Chosen from the list under Settings → Show Types. Analytics → Programme Minutes adds up the minutes per show type and counts a show as a repeat when its type is marked "Counts as repeat".'),
                'decorators' => [['ViewScript', ['viewScript' => 'form/add-show-tip-row.phtml', 'class' => 'rt-show-type']]],
                // 2026-11-24 the colours of the types: choosing one fills the
                // show's colours (add-show.js; migration 0090)
                'data-rt-colors' => json_encode(Application_Model_Showtype::colorMap(), JSON_FORCE_OBJECT),
                // 2026-12-16 the boxes a type ticks when chosen by hand:
                // "Own production" / "Record this show" (add-show.js; migration 0095)
                'data-rt-auto' => json_encode(Application_Model_Showtype::autoMap(), JSON_FORCE_OBJECT),
                // 2026-12-20 the types whose shows need no category (add-show.js
                // drops the asterisk; isValid() the rule; migration 0097)
                'data-rt-category-optional' => json_encode(Application_Model_Showtype::categoryOptionalIds()),
            ]);
        }

        // RASTATIME 2026-11-10 - category (operator): free text with
        // suggestions, evaluated in Analytics -> Programme Minutes per genre,
        // per category and per genre x category (cc_show.category, raw SQL,
        // migration 0082; the field shows once the column exists, so nothing
        // typed in is dropped before the migration ran)
        if (Application_Service_YearlyReportService::categoryReady()) {
            $this->addElement('text', 'add_show_category', [
                'label' => _('Category:'),
                'class' => 'input_text',
                'required' => false,
                'filters' => ['StringTrim'],
                'validators' => [['StringLength', false, [0, 255]]],
                'data-rt-suggest' => json_encode(Application_Service_YearlyReportService::suggestions('category'), JSON_UNESCAPED_UNICODE),
                'autocomplete' => 'off',
            ]);
        }

        // RASTATIME 2026-11-03 - yearly report: the station's own production
        // (counted in Analytics -> Programme Minutes and People Involved).
        // 2026-11-04 (operator): help icon right of the label; the number of
        // people involved moved here from Archiving and shows only while the
        // box is ticked (add-show.js syncOwnProduction).  Stored in
        // cc_show_archiving.participants (ArchivingService::saveParticipants).
        $this->addElement('checkbox', 'add_show_own_production', [
            'label' => _('Own production:'),
            'description' => _('The station makes this show itself. Its aired minutes count in Analytics → Programme Minutes, its people in Analytics → People Involved.'),
            'required' => false,
            'decorators' => [['ViewScript', ['viewScript' => 'form/add-show-tip-row.phtml', 'class' => 'rt-own-production']]],
        ]);
        // RASTATIME 2026-11-24 (operator Go option B, §23.133) - the names of
        // the hosts out of one register (cc_person, migration 0089), with
        // suggestions; a person in several shows counts once per year.  Posted
        // as a JSON list (add-show.js setupHostNames builds the name chips);
        // with names, "Hosts involved" below is their count.  Shows once the
        // tables exist.
        if (Application_Service_ArchivingService::peopleReady()) {
            $this->addElement('text', 'add_show_people', [
                'label' => _('Host names:'),
                'description' => _('The names of the hosts who take part in every episode. Pick a name from the suggestions or type a new one and press Enter. A person who hosts several shows then counts only once in Analytics → People Involved. With names, "Hosts involved" is their number. The list of all names: Analytics → People Involved → Host Names.'),
                'required' => false,
                'validators' => [['Callback', false, [
                    'callback' => static fn ($v) => Application_Service_ArchivingService::parseNames($v)[1] === null,
                    'messages' => [Zend_Validate_Callback::INVALID_VALUE => sprintf(
                        _('Please check the host names: at most %d names of up to %d characters.'),
                        Application_Service_ArchivingService::SHOW_PEOPLE_MAX,
                        Application_Service_ArchivingService::PERSON_NAME_MAX
                    )],
                ]]],
                'data-rt-people' => json_encode(Application_Service_ArchivingService::allPeopleNames(), JSON_UNESCAPED_UNICODE),
                'decorators' => [['ViewScript', ['viewScript' => 'form/add-show-people-row.phtml', 'class' => 'rt-people-row']]],
            ]);
        }
        // 2026-11-07 (operator): "Hosts involved" - the hosts who are the
        // same in every episode, counted once per show and year; the guests
        // of a single episode are added on top (Archive Online).
        $this->addElement('text', 'add_show_participants', [
            'label' => _('Hosts involved:'),
            'description' => _('How many hosts take part in every episode. Counted once per year in Analytics → People Involved, however many episodes aired. Guests of a single episode: Extras → People Involved in the calendar.'),
            'class' => 'input_text',
            'required' => false,
            'filters' => ['StringTrim'],
            'validators' => [['Regex', false, [
                'pattern' => '/^\d{1,3}$/',
                'messages' => [Zend_Validate_Regex::NOT_MATCH => _('Please enter a whole number between 0 and 999.')],
            ]]],
            'decorators' => [['ViewScript', ['viewScript' => 'form/add-show-tip-row.phtml', 'class' => 'rt-participants-row']]],
        ]);

        // Add the description element
        $this->addElement('textarea', 'add_show_description', [
            'label' => _('Description:'),
            'required' => false,
            'class' => 'input_text_area',
            'validators' => [['StringLength', false, [0, $maxLens['description']]]],
        ]);

        $descText = $this->getElement('add_show_description');

        $descText->setDecorators([['ViewScript', [
            'viewScript' => 'form/add-show-block.phtml',
            'class' => 'block-display',
        ]]]);

        // Add the instance description
        $this->addElement('textarea', 'add_show_instance_description', [
            'label' => _('Episode Description:'),
            'required' => false,
            'class' => 'input_text_area',
            'validators' => [['StringLength', false, [0, $maxLens['description']]]],
        ]);

        $instanceDesc = $this->getElement('add_show_instance_description');

        $instanceDesc->setDecorators([['ViewScript', [
            'viewScript' => 'form/add-show-block.phtml',
            'class' => 'block-display',
        ]]]);
        $instanceDesc->setAttrib('disabled', 'disabled');

        $this->applyShowRules();
    }

    /**
     * RASTATIME 2026-12-16 - the fields Settings -> General -> Add/Edit Show
     * can make required (keys of Application_Model_Preference::
     * SHOW_REQUIRABLE_FIELDS => element).
     */
    private const REQUIRABLE = [
        'url' => 'add_show_url',
        'genre' => 'add_show_genre',
        'type' => 'add_show_type',
        'category' => 'add_show_category',
        'description' => 'add_show_description',
    ];

    /** Elements made required by applyShowRules(): name => whether it added a NotEmpty validator. */
    private $rtRequired = [];

    /**
     * RASTATIME 2026-12-16 (operator Go, ARCHITECTURE 23.166) - the rules of
     * a whole show (New Show, Edit Show, show import): the fields chosen
     * under Settings -> General -> Add/Edit Show are required (a field the
     * form does not have yet, or "Show Type" while no type exists, stays
     * optional) and the name must not be the "Untitled Show" placeholder.
     * Editing a single episode drops them again (relaxShowRules), or an
     * episode could not be saved while its show lacks a value.
     *
     * @param null|string[] $required keys of SHOW_REQUIRABLE_FIELDS; null =
     *                                the stored setting (init() does that)
     */
    public function applyShowRules(?array $required = null): void
    {
        $this->relaxShowRules();
        foreach ($required ?? Application_Model_Preference::getShowRequiredFields() as $key) {
            if (!isset(self::REQUIRABLE[$key])) {
                continue;
            }
            $el = $this->getElement(self::REQUIRABLE[$key]);
            if ($el === null || ($key === 'type' && !Application_Model_Showtype::options())) {
                continue;
            }
            $el->setRequired(true);
            $added = !$el->getValidator('NotEmpty');
            if ($added) {
                $el->addValidator(Application_Form_Helper_ValidationTypes::overrideNotEmptyValidator(), true);
            }
            $this->rtRequired[$el->getName()] = $added;
        }

        $placeholders = array_unique([mb_strtolower('Untitled Show'), mb_strtolower(_('Untitled Show'))]);
        $untitled = new Zend_Validate_Callback(static function ($value) use ($placeholders) {
            return !in_array(mb_strtolower(trim((string) $value)), $placeholders, true);
        });
        $untitled->setMessage(_('Please enter the name of the show - "Untitled Show" is only the placeholder.'), Zend_Validate_Callback::INVALID_VALUE);
        $this->getElement('add_show_name')->addValidator($untitled, true);
    }

    /**
     * RASTATIME 2026-12-20 (ARCHITECTURE 23.180) - a show type can free its
     * shows from a required "Category" (Settings -> Show Types, "Category
     * required" unticked; migration 0097).  The rule depends on the type
     * submitted with the form, so it is dropped for this one validation and
     * put back afterwards (a form shown again with errors keeps the asterisk;
     * add-show.js follows the chosen type).  Covers New Show, Edit Show and
     * the show import (all validate through here).
     *
     * @param array $data
     *
     * @return bool
     */
    public function isValid($data)
    {
        $cat = $this->getElement('add_show_category');
        $type = is_array($data) ? ($data['add_show_type'] ?? ($data[$this->getName()]['add_show_type'] ?? null)) : null;
        if ($cat === null || !isset($this->rtRequired['add_show_category']) || !Application_Model_Showtype::categoryOptional($type)) {
            return parent::isValid($data);
        }
        $added = $this->rtRequired['add_show_category'];
        $cat->setRequired(false);
        if ($added) {
            $cat->removeValidator('NotEmpty');
        }

        try {
            return parent::isValid($data);
        } finally {
            $cat->setRequired(true);
            if ($added) {
                $cat->addValidator(Application_Form_Helper_ValidationTypes::overrideNotEmptyValidator(), true);
            }
        }
    }

    /**
     * RASTATIME 2026-12-16 - Edit Episode: the What fields are read-only and
     * belong to the show, so the rules of a whole show do not apply.
     */
    public function relaxShowRules(): void
    {
        foreach ($this->rtRequired as $name => $added) {
            $el = $this->getElement($name);
            if ($el === null) {
                continue;
            }
            $el->setRequired(false);
            if ($added) {
                $el->removeValidator('NotEmpty');
            }
        }
        $this->rtRequired = [];
        $name = $this->getElement('add_show_name');
        if ($name !== null) {
            $name->removeValidator('Callback');
        }
    }

    /**
     * Enable the instance description when editing a show instance.
     */
    public function enableInstanceDesc()
    {
        $el = $this->getElement('add_show_instance_description');
        $el->setAttrib('disabled', null);
        $el->setAttrib('readonly', null);
    }

    public function disable()
    {
        $elements = $this->getElements();
        foreach ($elements as $element) {
            if ($element->getType() != 'Zend_Form_Element_Hidden') {
                $element->setAttrib('disabled', 'disabled');
            }
        }
    }

    public function makeReadonly()
    {
        // RASTATIME 2026-05-18 — every "What" field stays read-only in
        // the per-instance edit dialog, including add_show_name.  The
        // show name lives on cc_show (one row per show), not on the
        // per-instance cc_show_instances row, so renaming from this
        // dialog would silently rename ALL instances of the series —
        // confusing because the operator only opened the dialog for
        // one specific instance.  The straightforward UX answer is to
        // grey out the field here and let the operator use the
        // separate "Edit Show" menu entry for a series-wide rename.
        //
        // (An earlier interim fix in this file tried to keep
        // add_show_name editable here, but the resulting "rename all
        // instances by editing one" semantics were equally
        // confusing.  The reverted behaviour matches upstream
        // LibreTime and the operator's explicit decision
        // 2026-05-18.)
        $elements = $this->getElements();
        foreach ($elements as $element) {
            if ($element->getType() != 'Zend_Form_Element_Hidden') {
                $element->setAttrib('readonly', 'readonly');
            }
        }
    }
}
