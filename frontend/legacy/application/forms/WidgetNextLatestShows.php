<?php

/**
 * RASTATIME 2026-05-22 — Settings form for the Next-Shows /
 * Latest-Shows public embed widgets.
 *
 * Two text inputs (one per empty-state label) plus a dropdown of
 * existing shows so the operator can pick the show the embed code
 * (rendered separately in the view) should be pre-filled for.
 *
 * The dropdown is informational only — it drives the preview iframes
 * and the embed-code blocks below the form; the actual data
 * persistence covers just the two labels.
 */
class Application_Form_WidgetNextLatestShows extends Zend_Form
{
    public function init()
    {
        $this->setMethod('post');
        $this->setAttrib('id', 'widget_next_latest_shows_form');

        // Show picker.  Populated from cc_show in the controller via
        // setMultiOptions before the form renders; the form layer
        // only declares the element so the view can render it.
        $show = new Zend_Form_Element_Select('preview_show_id');
        $show->setLabel(_('Preview show:'))
             ->setAttrib('class', 'input_select widget-show-select')
             ->setAttrib('style', 'width: 18em;')
             ->setAttrib('title', _('Pick a show from the live database.  '
                . 'If both this dropdown and the manual name below are set, '
                . 'the dropdown wins (same precedence as ?show_id vs ?show '
                . 'on the public widget URL).'))
             ->setRequired(false)
             ->setAllowEmpty(true)
             ->setRegisterInArrayValidator(false);
        $this->addElement($show);

        // RASTATIME 2026-05-22 — manual show-name input.  Lets the
        // operator generate an embed snippet for a show that isn't
        // (yet) in the database, or for a name they want to point at
        // by string rather than id.  Lower precedence than the
        // dropdown: when both are filled, the dropdown wins (matches
        // the show_id > show fallback rule the public widget
        // already implements at the URL level).
        $showName = new Zend_Form_Element_Text('manual_show_name');
        $showName->setLabel(_('Show name:'))
                 ->setAttrib('class', 'input_text widget-show-name')
                 ->setAttrib('maxlength', 200)
                 ->setAttrib('placeholder', _('e.g. Morning Show'))
                 ->setAttrib('style', 'width: 18em;')
                 ->setAttrib('title', _('Manually type a cc_show.name to '
                    . 'filter on.  The chosen show from the dropdown above '
                    . 'takes precedence over this field, matching the '
                    . '?show_id > ?show rule the public widget URL uses.'))
                 ->setRequired(false)
                 ->setAllowEmpty(true);
        $this->addElement($showName);

        $fields = [
            [
                'name'    => 'widget_no_next_shows',
                'label'   => _('No upcoming shows:'),
                'default' => 'No upcoming shows',
            ],
            [
                'name'    => 'widget_no_latest_shows',
                'label'   => _('No past shows:'),
                'default' => 'No past shows',
            ],
        ];

        foreach ($fields as $f) {
            $el = new Zend_Form_Element_Text($f['name']);
            $el->setLabel($f['label'])
               ->setAttrib('class', 'input_text widget-label-input')
               ->setAttrib('maxlength', 80)
               ->setAttrib('placeholder', $f['default'])
               ->setAttrib('style', 'width: 18em;')
               ->setRequired(false)
               ->setAllowEmpty(true);
            $this->addElement($el);
        }

        // RASTATIME 2026-12-18 (§23.177) - number of episodes per widget
        // (blank = 4 / 3); ?limit= per iframe
        foreach (['next' => _('Number of episodes (Next Shows):'),
                  'latest' => _('Number of episodes (Latest Shows):')] as $dir => $label) {
            $default = Application_Model_Preference::DefaultWidgetShowsLimit($dir);
            $limit = new Zend_Form_Element_Text('widget_shows_' . $dir . '_limit');
            $limit->setLabel($label)
                  ->setDescription(sprintf(_('1 to 20, blank = %d.  ?limit= in an embed overrides this.'), $default))
                  ->setAttrib('class', 'input_text')
                  ->setAttrib('type', 'number')
                  ->setAttrib('min', 1)
                  ->setAttrib('max', Application_Model_Preference::WIDGET_SHOWS_LIMIT_MAX)
                  ->setAttrib('step', 1)
                  ->setAttrib('placeholder', (string) $default)
                  ->setAttrib('style', 'width: 6em;')
                  ->setRequired(false)
                  ->setAllowEmpty(true);
            $this->addElement($limit);
        }

        // RASTATIME 2026-11-10 - date format of both widgets; the options
        // (format => example in the station language) come from the
        // controller via setMultiOptions.
        $dateFormat = new Zend_Form_Element_Select('widget_shows_date_format');
        $dateFormat->setLabel(_('Date format:'))
                   ->setAttrib('class', 'input_select')
                   ->setAttrib('style', 'width: 18em;')
                   ->setRequired(false)
                   ->setAllowEmpty(true);
        $this->addElement($dateFormat);

        // RASTATIME 2026-11-10 - show name as heading + font size (defaults
        // for every embed; ?title=0|1 and ?size=N override them per iframe)
        $showTitle = new Zend_Form_Element_Checkbox('widget_shows_show_title');
        // RASTATIME 2026-12-18 (§23.177) - the heading shows the show name
        // or the own heading text below
        $showTitle->setLabel(_('Show a heading:'))
                  ->setDescription(_('The heading shows the show name, or the heading text below.  '
                      . '?title=0 or ?title=1 in an embed overrides this.'))
                  ->setRequired(false);
        $this->addElement($showTitle);

        // RASTATIME 2026-12-18 (§23.177) - own heading text per widget
        // ('' = the show name, {show} inserts it); ?heading= per iframe
        foreach (['next' => _('Heading text (Next Shows):'),
                  'latest' => _('Heading text (Latest Shows):')] as $dir => $label) {
            $heading = new Zend_Form_Element_Text('widget_shows_' . $dir . '_heading');
            $heading->setLabel($label)
                    ->setDescription(_('Blank = the show name.  {show} inserts the show name, e.g. '
                        . '"Next dates - {show}".  ?heading= in an embed overrides this.'))
                    ->setAttrib('class', 'input_text')
                    ->setAttrib('maxlength', Application_Model_Preference::WIDGET_SHOWS_HEADING_MAX)
                    ->setAttrib('placeholder', _('the show name'))
                    ->setAttrib('style', 'width: 18em;')
                    ->setRequired(false)
                    ->setAllowEmpty(true)
                    ->addFilter('StringTrim');
            $this->addElement($heading);
        }

        $fontSize = new Zend_Form_Element_Text('widget_shows_font_size');
        $fontSize->setLabel(_('Font size (px):'))
                 ->setAttrib('class', 'input_text')
                 ->setAttrib('type', 'number')
                 ->setAttrib('min', Application_Model_Preference::WIDGET_SHOWS_FONT_SIZE_MIN)
                 ->setAttrib('max', Application_Model_Preference::WIDGET_SHOWS_FONT_SIZE_MAX)
                 ->setAttrib('step', 1)
                 ->setAttrib('placeholder', (string) Application_Model_Preference::WIDGET_SHOWS_FONT_SIZE_DEFAULT)
                 ->setAttrib('style', 'width: 6em;')
                 ->setRequired(false)
                 ->setAllowEmpty(true);
        $this->addElement($fontSize);

        // RASTATIME 2026-11-10 - font (?font=<key> per iframe)
        $fontOptions = [];
        foreach (Application_Model_Preference::WIDGET_FONTS as $key => $def) {
            $fontOptions[$key] = _($def[0]);
        }
        $font = new Zend_Form_Element_Select('widget_shows_font');
        $font->setLabel(_('Font:'))
             ->setAttrib('class', 'input_select')
             ->setAttrib('style', 'width: 18em;')
             ->setMultiOptions($fontOptions)
             ->setRequired(false)
             ->setAllowEmpty(true);
        $this->addElement($font);

        // RASTATIME 2026-11-10 - bold text (?bold=0|1 per iframe)
        $bold = new Zend_Form_Element_Checkbox('widget_shows_bold');
        $bold->setLabel(_('Bold text:'))
             ->setRequired(false);
        $this->addElement($bold);

        // RASTATIME 2026-11-10 - text colour (#rrggbb; empty = the theme
        // colours); the view adds a colour picker and a clear button
        $textColor = new Zend_Form_Element_Text('widget_shows_text_color');
        $textColor->setLabel(_('Text color:'))
                  ->setAttrib('class', 'input_text')
                  ->setAttrib('maxlength', 7)
                  ->setAttrib('placeholder', _('theme'))
                  ->setAttrib('style', 'width: 6em;')
                  ->setRequired(false)
                  ->setAllowEmpty(true)
                  ->addFilter('StringTrim')
                  ->addValidator('Regex', false, [
                      'pattern'  => '/^#[0-9a-fA-F]{6}$/',
                      'messages' => _('Please enter a color as #rrggbb (e.g. #ff5d1a).'),
                  ]);
        $this->addElement($textColor);

        // RASTATIME 2026-11-10 - background colour (#rrggbb; empty =
        // transparent); the view adds a colour picker and a clear button
        $bgColor = new Zend_Form_Element_Text('widget_shows_bg_color');
        $bgColor->setLabel(_('Background color:'))
                ->setAttrib('class', 'input_text')
                ->setAttrib('maxlength', 7)
                ->setAttrib('placeholder', _('transparent'))
                ->setAttrib('style', 'width: 6em;')
                ->setRequired(false)
                ->setAllowEmpty(true)
                ->addFilter('StringTrim')
                ->addValidator('Regex', false, [
                    'pattern'  => '/^#[0-9a-fA-F]{6}$/',
                    'messages' => _('Please enter a color as #rrggbb (e.g. #ff5d1a).'),
                ]);
        $this->addElement($bgColor);

        // RASTATIME 2026-12-18 (§23.174) - Next Shows: the dates of the shows
        // that repeat the show ("Repeat of"); ?repeats=0|1 per iframe
        $repeats = new Zend_Form_Element_Checkbox('widget_shows_repeats');
        $repeats->setLabel(_('Show repeat dates (Next Shows):'))
                ->setDescription(_('Next Shows also lists the episodes of the shows that repeat this one '
                    . '(Edit Show -> Autoloading -> Repeat of show), marked with the label below.  '
                    . 'The limit counts them too.  ?repeats=0 or ?repeats=1 in an embed overrides this.'))
                ->setRequired(false);
        $this->addElement($repeats);

        $repeatLabel = new Zend_Form_Element_Text('widget_shows_repeat_label');
        $repeatLabel->setLabel(_('Repeat label:'))
                    ->setDescription(_('Text next to the date of a repeat.  Blank = "Repeat" in the station language.'))
                    ->setAttrib('class', 'input_text')
                    ->setAttrib('maxlength', Application_Model_Preference::WIDGET_SHOWS_LABEL_MAX)
                    ->setAttrib('placeholder', _('Repeat'))
                    ->setAttrib('style', 'width: 18em;')
                    ->setRequired(false)
                    ->setAllowEmpty(true)
                    ->addFilter('StringTrim');
        $this->addElement($repeatLabel);

        // RASTATIME 2026-12-18 (§23.175) - Latest Shows: link the episodes
        // RASTAREWIND holds to the player page of the website; ?rewind=0 per iframe
        $rewindUrl = new Zend_Form_Element_Text('widget_shows_rewind_url');
        $rewindUrl->setLabel(_('Catch-up page (RASTAREWIND):'))
                  ->setDescription(_('Address of the page of your website that carries the RASTAREWIND player.  '
                      . 'Latest Shows then links every episode RASTAREWIND holds in full to that page, and the player '
                      . 'opens the episode (same window).  Needs Settings -> Local Machine -> Catch-up Export.  '
                      . 'Blank = no links; ?rewind=0 in an embed turns them off.'))
                  ->setAttrib('class', 'input_text')
                  ->setAttrib('maxlength', Application_Model_Preference::WIDGET_SHOWS_REWIND_URL_MAX)
                  ->setAttrib('placeholder', 'https://')
                  ->setAttrib('style', 'width: 24em;')
                  ->setRequired(false)
                  ->setAllowEmpty(true)
                  ->addFilter('StringTrim')
                  ->addValidator('Callback', false, [
                      'callback' => function ($value) {
                          return Application_Model_Preference::NormalizeWidgetRewindUrl($value) !== '';
                      },
                      'messages' => _('Please enter the address of the page, starting with https:// or http://.'),
                  ]);
        $this->addElement($rewindUrl);

        $rewindLabel = new Zend_Form_Element_Text('widget_shows_rewind_label');
        $rewindLabel->setLabel(_('Catch-up link text:'))
                    ->setDescription(_('Text of the link.  Blank = "Listen again" in the station language.'))
                    ->setAttrib('class', 'input_text')
                    ->setAttrib('maxlength', Application_Model_Preference::WIDGET_SHOWS_LABEL_MAX)
                    ->setAttrib('placeholder', _('Listen again'))
                    ->setAttrib('style', 'width: 18em;')
                    ->setRequired(false)
                    ->setAllowEmpty(true)
                    ->addFilter('StringTrim');
        $this->addElement($rewindLabel);

        // RASTATIME 2026-12-18 (§23.176) - Latest Shows: only the episodes
        // RASTAREWIND holds; ?rewind=only|1|0 per iframe
        $rewindOnly = new Zend_Form_Element_Checkbox('widget_shows_rewind_only');
        $rewindOnly->setLabel(_('Only episodes playable in RASTAREWIND (Latest Shows):'))
                   ->setDescription(_('Latest Shows lists only the past episodes RASTAREWIND holds in full, each with '
                       . 'its catch-up link.  Needs the catch-up page above.  While RASTATIME does not know what '
                       . 'RASTAREWIND holds (export off, or its report more than two hours old), the widget shows the '
                       . 'normal list.  ?rewind=only, ?rewind=1 or ?rewind=0 in an embed overrides this.'))
                   ->setRequired(false);
        $this->addElement($rewindOnly);

        $noRewind = new Zend_Form_Element_Text('widget_shows_no_rewind_label');
        $noRewind->setLabel(_('Text when nothing can be heard again:'))
                 ->setDescription(_('Shown by Latest Shows in this mode when no episode can be heard again.  '
                     . 'Blank = "Nothing to listen again right now" in the station language.'))
                 ->setAttrib('class', 'input_text')
                 ->setAttrib('maxlength', Application_Model_Preference::WIDGET_SHOWS_EMPTY_MAX)
                 ->setAttrib('placeholder', _('Nothing to listen again right now'))
                 ->setAttrib('style', 'width: 24em;')
                 ->setRequired(false)
                 ->setAllowEmpty(true)
                 ->addFilter('StringTrim');
        $this->addElement($noRewind);

        $submit = new Zend_Form_Element_Submit('submit');
        $submit->setLabel(_('Save'))
               ->setAttrib('class', 'btn');
        $this->addElement($submit);

        // RASTATIME 2026-10-27 (role audit R12, CSRF phase 2) - a plain
        // form post, so the session token travels as the hidden field 'csrf'
        $csrf = new Zend_Form_Element_Hidden('csrf');
        $csrf->setValue((new Zend_Session_Namespace('csrf_namespace'))->authtoken)
             ->setDecorators(['ViewHelper']);
        $this->addElement($csrf);
    }
}
