<?php

/**
 * Navigation container (config/array).
 *
 * Each element in the array will be passed to
 * Zend_Navigation_Page::factory() when constructing
 * the navigation container below.
 *
 * RASTATIME 2026-05-15 - Labels are stored as plain English source
 * strings.  This file is loaded from Bootstrap.php BEFORE
 * PageLayoutInitPlugin runs configureLocalization(), so any _() call
 * here would translate against whatever locale state the Apache/fcgid
 * worker happened to carry from a previous request - on a recycled
 * worker that produces a "frozen" label in the container ("Kalender"
 * even after the operator switched the UI to English), and menu.phtml's
 * later _($page->getLabel()) call cannot reverse-translate it because
 * gettext msgid keys are always English.
 *
 * Translation happens at render time inside views/scripts/menu.phtml
 * via _($page->getLabel()).  The strings here are still referenced from
 * other .phtml templates and the .po extraction tools pick them up
 * there, so no separate xgettext marker is needed.
 */
$pages = [];
// RASTATIME 2026-06-01 — "My Podcast" (station podcast) was disabled upstream
// (libretime#1320, feature incomplete).  It works in RASTATIME (migrated off
// AngularJS to vanilla JS) and is re-enabled as a top-level main-menu entry
// directly above Calendar (see below).
$pages[] = [
    'label' => 'Radio Page',
    'uri' => '/',
    'resource' => '',
    'class' => '<i class="icon-globe icon-white"></i>',
    'pages' => [],
    'visible' => false,
];
$pages[] = [
    // RASTATIME 2026-06-01 — station podcast page in the main menu, above
    // Calendar (operator placement).  2026-10-25 (role audit R8): visible
    // with the page's own 'podcast' ACL - Program Managers and Admins.
    'label' => 'My Podcast',
    'module' => 'default',
    'controller' => 'podcast',
    'action' => 'station',
    'resource' => 'podcast',
    'class' => '<i class="icon-bullhorn icon-white"></i>',
];
$pages[] = [
    'label' => 'Calendar',
    'module' => 'default',
    'controller' => 'schedule',
    'action' => 'index',
    'resource' => 'schedule',
    'class' => '<i class="icon-calendar icon-white"></i>',
];
$pages[] = [
    'label' => 'Widgets',
    'module' => 'default',
    'controller' => 'embeddablewidgets',
    'action' => 'player',
    'resource' => 'embeddablewidgets',
    'class' => '<i class="icon-wrench icon-white"></i>',
    'title' => 'Widgets',
    'pages' => [
        [
            'label' => 'Player',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'player',
        ],
        [
            'label' => 'Weekly Schedule',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'schedule',
        ],
        // RASTATIME 2026-05-22 — Multi-View Schedule (FullCalendar
        // Day / 2-Day / Week views).  Sits under Weekly Schedule
        // in the submenu — operator request.
        [
            'label' => 'Multi-View Schedule',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'multi-view-schedule',
        ],
        // RASTATIME 2026-05-22 — Now-Playing widget pair settings page.
        // Single submenu entry for both widgets (Current Show and
        // Current Track) since they share the same configuration
        // surface (empty-state labels, theme defaults, embed-code
        // generation).
        [
            'label' => 'Current Show/Track',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'current-show-track',
        ],
        // RASTATIME 2026-05-22 — Next/Latest Shows widget pair
        // settings page.  Shares the same submenu pattern as
        // Current Show/Track — preview + label customisation +
        // embed-code generation, this time keyed by show-id so
        // the operator picks WHICH show the widget should list.
        [
            'label' => 'Next/Latest Shows',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'next-latest-shows',
        ],
        // RASTATIME 2026-05-22 — On-Air-Today widget settings.
        // Single widget, single empty-state label, preview +
        // embed-code block.  Auto-includes the live schedule
        // (no show-picker required).
        [
            'label' => 'On Air Today',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'on-air-today',
        ],
        // RASTATIME 2026-05-22 — Track History (Wave-3).
        // Recent track playout log, last 7 days, paginated,
        // click-for-modal.  Lives at the bottom of the Widgets
        // submenu next to On Air Today since it's a sibling
        // "live data" widget.
        [
            'label' => 'Track History',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'track-history',
        ],
        // RASTATIME 2026-11-13 - the song request widget (2026-06-07) had no
        // page here; status, preview and embed code
        [
            'label' => 'Song Request',
            'module' => 'default',
            'controller' => 'embeddablewidgets',
            'action' => 'song-request',
        ],
    ],
];
$pages[] = [
    'label' => 'Settings',
    'action' => 'edit-user',
    'module' => 'default',
    'controller' => 'user',
    'class' => '<i class="icon-cog icon-white"></i>',
    'title' => 'Settings',
    'pages' => [
        [
            // RASTATIME 2026-11-15 - first entry (operator); Streams and Local
            // Machine below Users, Auto DJ below Track Types
            'label' => 'My Profile',
            'controller' => 'user',
            'action' => 'edit-user',
        ],
        [
            'label' => 'General',
            'module' => 'default',
            'controller' => 'preference',
            'resource' => 'preference',
        ],
        [
            'label' => 'Users',
            'module' => 'default',
            'controller' => 'user',
            'action' => 'add-user',
            'resource' => 'user',
        ],
        [
            'label' => 'Streams',
            'module' => 'default',
            'controller' => 'preference',
            'action' => 'stream-setting',
            'resource' => 'preference',
        ],
        [
            // RASTATIME 2026-05-16 - Renamed from "Soundcard" to "Local Machine".
            // The page now covers both audio devices (output/input) and the
            // Local Import Folder feature (drop-folder for the analyzer).
            // The controller action stays "soundcard-setting" so existing
            // bookmarks/links keep working without a route rewrite.
            'label' => 'Local Machine',
            'module' => 'default',
            'controller' => 'preference',
            'action' => 'local-machine',
            'resource' => 'preference',
        ],
        [
            'label' => 'Track Types',
            'module' => 'default',
            'controller' => 'tracktype',
            'action' => 'add-tracktype',
            'resource' => 'tracktype',
        ],
        [
            // RASTATIME 2026-11-16 - the show types (cc_show_types, migration
            // 0088): their own page below Track Types (operator)
            'label' => 'Show Types',
            'module' => 'default',
            'controller' => 'tracktype',
            'action' => 'show-types',
            'resource' => 'tracktype',
        ],
        [
            // RASTATIME 2026-05-21 — Auto-DJ settings page
            // (Section 23.20).  Master switch + filler-playlist
            // selection + default show name / logo for automatic
            // gap filling.
            'label' => 'Auto DJ',
            'module' => 'default',
            'controller' => 'preference',
            'action' => 'auto-dj',
            'resource' => 'preference',
            // RASTATIME 2026-10-25 - also Program Managers (ACL privilege)
            'privilege' => 'auto-dj',
        ],
        [
            // RASTATIME 2026-05-19 — Show-Template management page
            // (Section 23.16).  CRUD for cc_show_template rows.
            'label' => 'Show Templates',
            'module' => 'default',
            'controller' => 'preference',
            'action' => 'show-templates',
            'resource' => 'preference',
            // RASTATIME 2026-10-25 - also Program Managers (ACL privilege)
            'privilege' => 'show-templates',
        ],
        [
            // RASTATIME 2026-11-03 - archiving: the editorial teams (Program
            // Managers and Admins) and, for admins, the CBA accounts on one
            // page (operator 2026-11-03, before: two entries)
            'label' => 'Archiving',
            'module' => 'default',
            'controller' => 'archiving',
            'action' => 'settings',
            'resource' => 'archiving',
            'privilege' => 'settings',
        ],
        [
            // RASTATIME 2026-11-03 - alerts stage 1: e-mail and Telegram for
            // dead air, services down and pre-flight warnings (admins);
            // below Local Machine 2026-11-04, stays above Import / Export
            // since Local Machine moved up 2026-11-15 (operator)
            'label' => 'Alerts',
            'module' => 'default',
            'controller' => 'alerts',
            'action' => 'settings',
            'resource' => 'alerts',
        ],
        [
            // RASTATIME 2026-10-13 — Import/Export of shows, playlists,
            // smart blocks, webstreams and podcast subscriptions
            // (Section 23.56): CSV/JSON bundle with a preview step.
            // Sits right above Backup (operator 2026-10-20); spaced
            // "Import / Export" since 2026-10-24 (operator).
            'label' => 'Import / Export',
            'module' => 'default',
            'controller' => 'importexport',
            'action' => 'index',
            'resource' => 'importexport',
        ],
        [
            // RASTATIME 2026-09-16 - manual backup of database + config
            // (work-order point 10, stage 1).  Restore stays a documented
            // offline procedure (docs/operator/BACKUP.md).
            'label' => 'Backup',
            'module' => 'default',
            'controller' => 'preference',
            'action' => 'backup',
            'resource' => 'preference',
        ],
        // RASTATIME 2026-05-12 - Phase A.4 cleanup.
        // The settings-side "Line-In" navigation entry was removed.
        // All line-in management is now done in the Media Library
        // (Dashboard -> Line Inputs).  The /linein/index controller
        // route remains in place so existing /linein/* AJAX endpoints
        // used by the Library still work.
        [
            'label' => 'Status',
            'module' => 'default',
            'controller' => 'systemstatus',
            'action' => 'index',
            'resource' => 'systemstatus',
        ],
    ],
];
$pages[] = [
    'label' => 'Analytics',
    'module' => 'default',
    'controller' => 'playouthistory',
    'action' => 'index',
    'resource' => 'playouthistory',
    'class' => '<i class="icon-signal icon-white"></i>',
    'title' => 'Analytics',
    'pages' => [
        [
            'label' => 'Playout History',
            'module' => 'default',
            'controller' => 'playouthistory',
            'action' => 'index',
            'resource' => 'playouthistory',
        ],
        [
            'label' => 'History Templates',
            'module' => 'default',
            'controller' => 'playouthistorytemplate',
            'action' => 'index',
            'resource' => 'playouthistorytemplate',
        ],
        [
            'label' => 'Listener Stats',
            'module' => 'default',
            'controller' => 'listenerstat',
            'action' => 'index',
            'resource' => 'listenerstat',
        ],
        [
            'label' => 'Show Listener Stats',
            'module' => 'default',
            'controller' => 'listenerstat',
            'action' => 'show',
            'resource' => 'showlistenerstat',
        ],
        [
            // RASTATIME 2026-12-10 - the listening figures of the catch-up
            // player RASTAREWIND (23.160); menu.phtml shows it only while
            // Settings -> Local Machine -> Catch-up Export -> Statistics is on.
            'label' => 'Listen Again',
            'id' => 'listen_again',
            'module' => 'default',
            'controller' => 'listenagain',
            'action' => 'index',
            'resource' => 'listenagain',
        ],
        [
            // RASTATIME 2026-11-08 - the music quota: plays and minutes of the
            // music per country (Program Managers and Admins, like
            // Programme Minutes).  Order Music by Country, Programme
            // Minutes, People Involved since 2026-11-10 (operator).
            'label' => 'Music by Country',
            'module' => 'default',
            'controller' => 'yearlyreport',
            'action' => 'country',
            'resource' => 'yearlyreport',
        ],
        [
            'label' => 'Programme Minutes',
            'module' => 'default',
            'controller' => 'yearlyreport',
            'action' => 'index',
            'resource' => 'yearlyreport',
        ],
        [
            // RASTATIME 2026-11-04 - the "Yearly Report" of 2026-11-03 split in
            // two entries (operator): the people involved in the own
            // productions and their programme minutes (Program Managers and
            // Admins)
            'label' => 'People Involved',
            'module' => 'default',
            'controller' => 'archiving',
            'action' => 'participants',
            'resource' => 'archiving',
            'privilege' => 'participants',
        ],
        [
            // RASTATIME 2026-11-04 - archive status: uploads to cba.media,
            // what the automatic archiving has ahead, problems, history
            // (Program Managers and Admins)
            'label' => 'Archive Status',
            'module' => 'default',
            'controller' => 'archiving',
            'action' => 'status',
            'resource' => 'archiving',
            'privilege' => 'status',
        ],
    ],
];
$pages[] = [
    'label' => 'Help',
    'controller' => 'dashboard',
    'action' => 'help',
    'resource' => 'dashboard',
    'class' => '<i class="icon-question-sign icon-white"></i>',
    'title' => 'Help',
    'pages' => [
        [
            'label' => 'Getting Started',
            'module' => 'default',
            'controller' => 'dashboard',
            'action' => 'help',
            'resource' => 'dashboard',
        ],
        // RASTATIME 2026-10-01 - the help menu points at RASTATIME only
        // (operator): the manual is served in-app, the LibreTime forum
        // entry is gone, contribute / what's new go to the GitHub project.
        [
            'label' => 'User Manual',
            'module' => 'default',
            'controller' => 'manual',
            'action' => 'index',
            'resource' => 'manual',
        ],
        [
            'label' => 'Contribute to RASTATIME',
            'uri' => RASTATIME_GITHUB_URL,
            'target' => '_blank',
        ],
        [
            'label' => 'What\'s New?',
            'uri' => RASTATIME_RELEASES_URL,
            'target' => '_blank',
        ],
    ],
];

// Create container from array
$container = new Zend_Navigation($pages);
$container->id = 'nav';

// store it in the registry:
Zend_Registry::set('Zend_Navigation', $container);
