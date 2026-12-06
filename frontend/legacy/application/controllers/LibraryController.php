<?php

class LibraryController extends Zend_Controller_Action
{
    /**
     * RASTATIME 2026-05-14 — Base URL for the Django REST API.  Used by
     * the Library deleteAction() so that ``linein`` items (which are
     * persisted in the new ``rastatime_linein`` table, not in any of the
     * Propel-mapped legacy tables) can be removed through their own
     * DELETE endpoint.  Mirrors :const:`LineinController::API_BASE`.
     */
    private const RASTATIME_API_BASE = 'http://localhost:8765/';

    public function init()
    {
        $ajaxContext = $this->_helper->getHelper('AjaxContext');
        $ajaxContext->addActionContext('contents-feed', 'json')
            ->addActionContext('delete', 'json')
            ->addActionContext('playlist-usage', 'json')
            ->addActionContext('duplicate', 'json')
            ->addActionContext('duplicate-block', 'json')
            // RASTATIME 2026-12-03 (§23.146)
            ->addActionContext('duplicate-webstream', 'json')
            ->addActionContext('duplicate-linein', 'json')
            ->addActionContext('delete-group', 'json')
            ->addActionContext('context-menu', 'json')
            ->addActionContext('get-file-metadata', 'html')
            ->addActionContext('set-num-entries', 'json')
            ->addActionContext('edit-file-md', 'json')
            ->addActionContext('publish-dialog', 'html')
            ->addActionContext('redetect-cue-points', 'json')
            ->addActionContext('reread-tags', 'json') // RASTATIME 2026-10-21
            ->initContext();
    }

    public function indexAction()
    {
        $this->_redirect('showbuilder');
    }

    protected function playlistNotFound($p_type)
    {
        $this->view->error = sprintf(_('%s not found'), $p_type);

        Logging::info("{$p_type} not found");
        Application_Model_Library::changePlaylist(null, $p_type);
        $this->createFullResponse(null);
    }

    protected function playlistUnknownError($e)
    {
        $this->view->error = _('Something went wrong.');
        Logging::info($e->getMessage());
    }

    protected function createFullResponse($obj = null, $isJson = false)
    {
        $isBlock = false;
        $viewPath = 'playlist/playlist.phtml';
        if ($obj instanceof Application_Model_Block) {
            $isBlock = true;
            $viewPath = 'playlist/smart-block.phtml';
        }

        if (isset($obj)) {
            $formatter = new LengthFormatter($obj->getLength());
            $this->view->length = $formatter->format();

            if ($isBlock) {
                $form = new Application_Form_SmartBlockCriteria();
                $form->removeDecorator('DtDdWrapper');
                $form->startForm($obj->getId());

                $this->view->form = $form;
                $this->view->obj = $obj;
                $this->view->id = $obj->getId();
                if ($isJson) {
                    return $this->view->render($viewPath);
                }
                $this->view->html = $this->view->render($viewPath);
            } else {
                $this->view->obj = $obj;
                $this->view->id = $obj->getId();
                $this->view->html = $this->view->render($viewPath);
                unset($this->view->obj);
            }
        } else {
            $this->view->html = $this->view->render($viewPath);
        }
    }

    public function contextMenuAction()
    {
        $baseUrl = Config::getBasePath();
        $id = $this->_getParam('id');
        $type = $this->_getParam('type');
        // playlist||timeline
        $screen = $this->_getParam('screen');

        $menu = [];

        $userInfo = Zend_Auth::getInstance()->getStorage()->read();
        $user = new Application_Model_User($userInfo->id);

        // Open a jPlayer window and play the audio clip.
        $menu['play'] = ['name' => _('Preview'), 'icon' => 'play', 'disabled' => false];

        $isAdminOrPM = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER]);

        $obj_sess = new Zend_Session_Namespace(UI_PLAYLISTCONTROLLER_OBJ_SESSNAME);

        if ($type === 'audioclip') {
            $file = Application_Model_StoredFile::RecallById($id);

            $menu['play']['mime'] = $file->getPropelOrm()->getDbMime();

            if (isset($obj_sess->id) && $screen == 'playlist') {
                // if the user is not admin or pm, check the creator and see if this person owns the playlist or Block
                if ($obj_sess->type == 'playlist') {
                    $obj = new Application_Model_Playlist($obj_sess->id);
                } elseif ($obj_sess->type == 'block') {
                    $obj = new Application_Model_Block($obj_sess->id);
                }
                if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                    if ($obj_sess->type === 'playlist') {
                        $menu['pl_add'] = ['name' => _('Add to Playlist'), 'icon' => 'add-playlist', 'icon' => 'copy'];
                    } elseif ($obj_sess->type === 'block' && $obj->isStatic()) {
                        $menu['pl_add'] = ['name' => _('Add to Smart Block'), 'icon' => 'add-playlist', 'icon' => 'copy'];
                    }
                }
            }
            if ($isAdminOrPM || $file->getFileOwnerId() == $user->getId()) {
                $menu['del'] = ['name' => _('Delete'), 'icon' => 'delete', 'url' => $baseUrl . 'library/delete'];
                $menu['edit'] = ['name' => _('Edit...'), 'icon' => 'edit', 'url' => $baseUrl . "library/edit-file-md/id/{$id}"];
                // RASTATIME 2026-05-18 — Publish menu item re-enabled
                // after the PodcastEpisodeService::publish NOT-NULL
                // fix (see CHANGELOG).  Upstream had disabled it
                // following libretime#1320; that root cause does not
                // apply to RASTATIME's standalone station-podcast
                // pipeline (no SoundCloud, no Celery), so the menu
                // entry is safe to expose.
                $menu['publish'] = ['name' => _('Publish...'), 'icon' => 'edit', 'url' => $baseUrl . "library/publish/id/{$id}"];
            }

            $url = $baseUrl . "api/get-media/file/{$id}/download/true";
            $menu['download'] = ['name' => _('Download'), 'icon' => 'download', 'url' => $url];
        } elseif ($type === 'playlist' || $type === 'block') {
            // RASTATIME 2026-12-03 (§23.146, operator) - Duplicate only with
            // the rights of "Edit..." (admins / program managers, or the
            // creator); the actions check the same
            if ($type === 'playlist') {
                $obj = new Application_Model_Playlist($id);
                // RASTATIME 2026-11-21 - own icon (two sheets with a plus) instead of the Edit pencil
                if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                    $menu['duplicate'] = ['name' => _('Duplicate Playlist'), 'icon' => 'duplicate', 'url' => $baseUrl . 'library/duplicate'];
                }
            } elseif ($type === 'block') {
                $obj = new Application_Model_Block($id);
                if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                    $menu['duplicate'] = ['name' => _('Duplicate Smartblock'), 'icon' => 'duplicate', 'url' => $baseUrl . 'library/duplicate-block'];
                }
                if (!$obj->isStatic()) {
                    unset($menu['play']);
                }
                if (($isAdminOrPM || $obj->getCreatorId() == $user->getId()) && $screen == 'playlist') {
                    if ($obj_sess->type === 'playlist') {
                        $menu['pl_add'] = ['name' => _('Add to Playlist'), 'icon' => 'add-playlist', 'icon' => 'copy'];
                    }
                }
            }

            // RASTATIME 2026-10-21 - "Edit..." on every screen (operator: the
            // dashboard's Playlists / Smart Blocks rows had none).  The
            // screen == 'playlist' condition stems from LibreTime's separate
            // playlist-builder page; the dashboard rows say 'timeline', and
            // their toolbar "Edit" opens the same editor
            // (library_showbuilder.js).  The old "not the open playlist"
            // check compared the session's int with the request's string and
            // never matched.
            if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                $menu['edit'] = ['name' => _('Edit...'), 'icon' => 'edit'];
            }

            if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                $menu['del'] = ['name' => _('Delete'), 'icon' => 'delete', 'url' => $baseUrl . 'library/delete'];
            }
        } elseif ($type == 'stream') {
            $webstream = CcWebstreamQuery::create()->findPK($id);
            $obj = new Application_Model_Webstream($webstream);

            $menu['play']['mime'] = $webstream->getDbMime();

            if (isset($obj_sess->id) && $screen == 'playlist') {
                if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                    if ($obj_sess->type === 'playlist') {
                        $menu['pl_add'] = ['name' => _('Add to Playlist'), 'icon' => 'add-playlist', 'icon' => 'copy'];
                    }
                }
            }
            if ($isAdminOrPM || $obj->getCreatorId() == $user->getId()) {
                // RASTATIME 2026-10-21 - on every screen, like playlists above
                // (the JS opens webstream/edit; the url is not used)
                $menu['edit'] = ['name' => _('Edit...'), 'icon' => 'edit'];
                // RASTATIME 2026-12-03 (§23.146) - same rights as Edit
                $menu['duplicate'] = ['name' => _('Duplicate Webstream'), 'icon' => 'duplicate', 'url' => $baseUrl . 'library/duplicate-webstream'];
                $menu['del'] = ['name' => _('Delete'), 'icon' => 'delete', 'url' => $baseUrl . 'library/delete'];
            }
        } elseif ($type == 'linein') {
            // RASTATIME 2026-05-15 — Line-In rows have no Preview entry.
            //
            // Earlier this branch installed a permanently-disabled
            // "Preview (coming in Phase B)" placeholder to signal a
            // planned feature.  Operator product-decision: don't offer
            // Preview for Line-In at all (a meaningful preview would
            // need a per-row Preview-on-Demand FFmpeg-capture mechanism;
            // not worth the complexity vs. the rare "is my mic plugged
            // in?" use-case).  ``unset`` removes the default play entry
            // that was installed at the top of this method.
            unset($menu['play']);

            // RASTATIME 2026-10-21 - a line-in may sit in a playlist (manual
            // LINE_IN 4.2); offered like webstreams while a playlist editor is
            // the active tab
            if (isset($obj_sess->id) && $screen == 'playlist' && $obj_sess->type === 'playlist') {
                try {
                    $targetPl = new Application_Model_Playlist($obj_sess->id);
                    if ($isAdminOrPM || $targetPl->getCreatorId() == $user->getId()) {
                        $menu['pl_add'] = ['name' => _('Add to Playlist'), 'icon' => 'copy'];
                    }
                } catch (Exception $e) {
                    // the playlist of the session is gone - no entry
                }
            }

            if ($isAdminOrPM) {
                $menu['edit'] = ['name' => _('Edit...'), 'icon' => 'edit'];
                // RASTATIME 2026-12-03 (§23.146) - same rights as Edit
                $menu['duplicate'] = ['name' => _('Duplicate Line Input'), 'icon' => 'duplicate', 'url' => $baseUrl . 'library/duplicate-linein'];
                $menu['del']  = ['name' => _('Delete'), 'icon' => 'delete', 'url' => $baseUrl . 'library/delete'];
            }
        }

        if (empty($menu)) {
            $menu['noaction'] = ['name' => _('No action available')];
        }

        $this->view->items = $menu;
    }

    /**
     * RASTATIME 2026-10-28 - GET/POST library/playlist-usage?ids[]=..  Which
     * shows use the playlists as autoloading / intro / outro playlist (and
     * whether one is the station default); the delete dialog asks before
     * the operator confirms.
     */
    public function playlistUsageAction()
    {
        $ids = $this->_getParam('ids', []);
        $ids = is_array($ids) ? $ids : [$ids];
        $this->view->usage = Application_Model_Playlist::usageByShows($ids);
    }

    public function deleteAction()
    {
        // array containing id and type of media to delete.
        $mediaItems = $this->_getParam('media', null);

        $user = Application_Model_User::getCurrentUser();
        // $isAdminOrPM = $user->isUserType(array(UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER));

        $files = [];
        $playlists = [];
        $blocks = [];
        $streams = [];
        // RASTATIME 2026-05-14 — Line-In rows live in rastatime_linein
        // (managed by the Django API), not in any Propel-mapped legacy
        // table.  Collected here and deleted in a separate loop below
        // via DELETE /api/v2/audio/linein/<id>.  Without this branch the
        // Library dashboard's "Delete" button (and the row context menu's
        // "Delete" entry) silently failed for Line-In items — the type
        // simply fell through the foreach with no error and no API call.
        $lineins = [];

        $message = null;
        $noPermissionMsg = _("You don't have permission to delete selected items.");

        // RASTATIME 2026-10-25 (role audit R10) - Line-In sources are
        // managed by Program Managers and Admins (the Line-In editor's ACL);
        // the library delete reached the Django API for every DJ.
        $mayManageLineins = $user !== null && $user->isAdminOrPM();

        foreach ($mediaItems as $media) {
            if ($media['type'] === 'audioclip') {
                $files[] = intval($media['id']);
            } elseif ($media['type'] === 'playlist') {
                $playlists[] = intval($media['id']);
            } elseif ($media['type'] === 'block') {
                $blocks[] = intval($media['id']);
            } elseif ($media['type'] === 'stream') {
                $streams[] = intval($media['id']);
            } elseif ($media['type'] === 'linein') {
                if ($mayManageLineins) {
                    $lineins[] = intval($media['id']);
                } else {
                    $message = $noPermissionMsg;
                }
            }
        }

        try {
            Application_Model_Playlist::deletePlaylists($playlists, $user->getId());
        } catch (PlaylistNoPermissionException $e) {
            $message = $noPermissionMsg;
        }

        try {
            Application_Model_Block::deleteBlocks($blocks, $user->getId());
        } catch (BlockNoPermissionException $e) {
            $message = $noPermissionMsg;
        } catch (Exception $e) {
            // TODO: warn user that not all blocks could be deleted.
        }

        try {
            Application_Model_Webstream::deleteStreams($streams, $user->getId());
        } catch (WebstreamNoPermissionException $e) {
            $message = $noPermissionMsg;
        } catch (Exception $e) {
            // RASTATIME 2026-10-18 - e.g. still needed by a repeat
            $message = $e->getMessage() ?: _('Could not delete webstream(s).');
            Logging::info($e);
        }

        foreach ($files as $id) {
            $file = Application_Model_StoredFile::RecallById($id);
            if (isset($file)) {
                try {
                    $res = $file->delete();
                } catch (FileNoPermissionException $e) {
                    $message = $noPermissionMsg;
                } catch (DeleteScheduledFileException $e) {
                    $message = $e->getMessage() ?: _('Could not delete file because it is scheduled in the future.');
                } catch (Exception $e) {
                    // could throw a scheduled in future exception.
                    $message = _('Could not delete file(s).');
                    Logging::info($message . ': ' . $e->getMessage());
                }
            }
        }

        // RASTATIME 2026-05-14 — Line-In deletion via the Django API.
        // The /api/v2/audio/linein/<id> endpoint accepts either the
        // domain UUID or the numeric DB pk; we send the pk because
        // that's what the Library row carries.  Returns 204 on success,
        // 404 if already gone, anything else gets logged and surfaced
        // as a generic delete-failed message to the operator.
        foreach ($lineins as $id) {
            $url = self::RASTATIME_API_BASE . 'api/v2/audio/linein/' . $id;
            $curl = curl_init($url);
            curl_setopt_array($curl, [
                CURLOPT_RETURNTRANSFER => true,
                CURLOPT_CUSTOMREQUEST  => 'DELETE',
                CURLOPT_TIMEOUT        => 5,
            ]);
            $body   = curl_exec($curl);
            $status = curl_getinfo($curl, CURLINFO_HTTP_CODE);
            $err    = curl_error($curl);
            curl_close($curl);

            if ($status !== 204 && $status !== 404) {
                $message = _('Could not delete some Line-In sources.');
                Logging::info(sprintf(
                    'linein delete failed: pk=%d status=%d body=%s err=%s',
                    $id, $status, (string) $body, $err
                ));
            }
        }

        if (isset($message)) {
            $this->view->message = $message;
        }
    }

    /**
     * RASTATIME 2026-09-30 - library toolbar "Cue Points": detect the cue
     * points of the selected files from their audio (ffmpeg silencedetect,
     * the analyzer's parameters), store them, and copy them into the rows
     * of the upcoming shows, which are laid out again.  Files longer than
     * Application_Model_CuePoints::DETECT_MAX_SECONDS are skipped (the
     * action is meant for jingles; a full decode of an hour is slow).
     */
    /**
     * RASTATIME 2026-10-08 - bulk metadata editor (operator request).
     * GET  library/bulk-edit-file-md?count=N  -> the dialog body
     * POST library/bulk-edit-file-md {ids[], data[]} -> applies every
     * filled field to every selected track the user may edit (owner, or
     * admin / program manager), database only like the single editor.
     */
    public function bulkEditFileMdAction()
    {
        $request = $this->getRequest();
        $user = Application_Model_User::getCurrentUser();
        $isAdminOrPM = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER]);
        $form = new Application_Form_BulkEditAudioMD();
        $form->startForm();

        if (!$request->isPost()) {
            $this->view->layout()->disableLayout();
            $this->view->count = (int) $this->_getParam('count', 0);
            $this->view->form = $form;
            $this->_helper->viewRenderer->setScriptAction('bulk-edit-file-md');

            return;
        }

        $this->view->layout()->disableLayout();
        $this->_helper->viewRenderer->setNoRender(true);

        // RASTATIME 2026-10-09 - `data` arrives as a JSON string and `ids` as
        // a comma-separated string (one input variable each, see library.js:
        // 1,000 ids as an array blew PHP's max_input_vars); the array forms
        // are still accepted.
        $dataParam = $this->_getParam('data', []);
        if (is_string($dataParam)) {
            $dataParam = json_decode($dataParam, true) ?: [];
        }
        $values = [];
        foreach ((array) $dataParam as $pair) {
            if (isset($pair['name'])) {
                // RASTATIME 2026-10-16 - "name[]" (multiselect) collects into a list
                if (substr((string) $pair['name'], -2) === '[]') {
                    $values[substr($pair['name'], 0, -2)][] = trim((string) ($pair['value'] ?? ''));
                } else {
                    $values[$pair['name']] = trim((string) ($pair['value'] ?? ''));
                }
            }
        }
        // only the filled fields travel on
        $changes = [];
        foreach (Application_Form_BulkEditAudioMD::fieldOrder() as $name) {
            if (isset($values[$name]) && $values[$name] !== '') {
                $changes[$name] = $values[$name];
            }
        }
        if (empty($changes)) {
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'nothing-to-change']);

            return;
        }
        // the sanitiser turns any year into an integer ("abc" -> 0): refuse
        // what is not a year before it gets the chance
        if (isset($changes['year']) && !preg_match('/^\d{4}(-\d{2}(-\d{2})?)?$/', $changes['year'])) {
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'invalid', 'messages' => ['year' => ['not a year']]]);

            return;
        }
        FileDataHelper::sanitizeData($changes);
        if (!$form->isValid($changes)) {
            Logging::warn('bulkEditFileMdAction: form INVALID, NOT saving. messages=' . json_encode($form->getMessages()));
            $this->_helper->json->sendJson(['ok' => false, 'error' => 'invalid', 'messages' => $form->getMessages()]);

            return;
        }
        $changes = array_intersect_key($form->getValues(), $changes);
        // expiry: "none" clears (the model clears on an empty string), a
        // date sets; the model also re-enables a track whose date lies ahead
        if (isset($changes['expires_at']) && $changes['expires_at'] === 'none') {
            $changes['expires_at'] = '';
        }
        // RASTATIME 2026-11-08 - the enable date the same way
        if (isset($changes['enabled_from']) && $changes['enabled_from'] === 'none') {
            $changes['enabled_from'] = '';
        }
        // RASTATIME 2026-10-16 - "None" among the selected shows clears the links
        if (isset($changes['teaser_show_id']) && in_array('none', (array) $changes['teaser_show_id'], true)) {
            $changes['teaser_show_id'] = [];
            $changes['teaser_shows_sent'] = '1';
        }

        // RASTATIME 2026-11-08 - "Track disabled: No - enable" clears, per
        // track, an expiry date that has passed and an enable date still
        // ahead when the dialog did not set that date itself (the model
        // would keep such a track disabled, and so would the hourly run)
        $enabling = isset($changes['disabled']) && !Application_Model_StoredFile::flagValue($changes['disabled']);
        $enableClearsExpiry = $enabling && !array_key_exists('expires_at', $changes);
        $enableClearsEnable = $enabling && !array_key_exists('enabled_from', $changes)
            && Application_Model_StoredFile::trackDatesReady();
        $expiryCleared = 0;
        $enableCleared = 0;

        $updated = 0;
        $denied = 0;
        $missing = 0;
        $idsParam = $this->_getParam('ids', []);
        if (is_string($idsParam)) {
            $idsParam = explode(',', $idsParam);
        }
        foreach ((array) $idsParam as $id) {
            $file = Application_Model_StoredFile::RecallById((int) $id);
            if (!$file) {
                ++$missing;

                continue;
            }
            if (!$isAdminOrPM && $file->getFileOwnerId() != $user->getId()) {
                ++$denied;

                continue;
            }
            // one save per track through the single editor's path (it also
            // handles expires_at, which is not a Propel column)
            $trackChanges = $changes;
            if ($enableClearsExpiry || $enableClearsEnable) {
                $state = Application_Model_StoredFile::disabledState(Propel::getConnection(), (int) $id);
                if ($enableClearsExpiry && $state['expired']) {
                    $trackChanges['expires_at'] = '';
                    ++$expiryCleared;
                }
                if ($enableClearsEnable && $state['waiting']) {
                    $trackChanges['enabled_from'] = '';
                    ++$enableCleared;
                }
            }
            $file->setDbColMetadata($trackChanges);
            ++$updated;
        }
        Logging::info(sprintf(
            'bulk-edit: user %s set %s on %d track(s) (%d denied, %d missing%s)',
            $user->getLogin(), implode(',', array_keys($changes)), $updated, $denied, $missing,
            ($expiryCleared ? sprintf(', %d passed expiry date(s) cleared', $expiryCleared) : '')
            . ($enableCleared ? sprintf(', %d pending enable date(s) cleared', $enableCleared) : '')
        ));
        $this->_helper->json->sendJson(['ok' => true, 'updated' => $updated, 'denied' => $denied, 'missing' => $missing, 'expiry_cleared' => $expiryCleared, 'enable_cleared' => $enableCleared, 'fields' => array_keys($changes)]);
    }

    /**
     * RASTATIME 2026-10-21 - "Re-read Tags" (operator go): refresh the
     * tag columns of the selected files from the files on disk.  The work
     * is done by the API (api/v2/files/reread-tags, the analyzer's own tag
     * reader); this action checks the ownership, proxies with the API key
     * and words the report.  RASTATIME-owned columns are never touched.
     */
    public function rereadTagsAction()
    {
        $mediaItems = $this->_getParam('media', null);
        $user = Application_Model_User::getCurrentUser();
        $isAdminOrPM = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER]);
        $ids = [];
        $denied = 0;
        foreach ((array) $mediaItems as $media) {
            if (!isset($media['type']) || $media['type'] !== 'audioclip') {
                continue;
            }
            $file = Application_Model_StoredFile::RecallById((int) $media['id']);
            if (!$file) {
                continue;
            }
            if (!$isAdminOrPM && $file->getFileOwnerId() != $user->getId()) {
                ++$denied;
                continue;
            }
            $ids[] = (int) $media['id'];
        }
        $read = 0;
        $changed = 0;
        $skipped = [];
        $changedTitles = [];
        if ($ids) {
            [$status, $data] = $this->rastatimeApi('POST', 'api/v2/files/reread-tags', ['ids' => $ids]);
            if ($status !== 200) {
                $this->view->message = _('The tags could not be re-read.') . ' ' . implode(' ', (array) ($data['errors'] ?? []));
                $this->view->changed = 0;

                return;
            }
            $read = (int) ($data['read'] ?? 0);
            $changed = (int) ($data['changed'] ?? 0);
            foreach ((array) ($data['files'] ?? []) as $f) {
                if (isset($f['skipped'])) {
                    $skipped[] = (string) ($f['title'] ?? $f['id']);
                } elseif (!empty($f['changes'])) {
                    $changedTitles[] = (string) ($f['title'] ?? $f['id']);
                }
            }
            CcFilesPeer::clearInstancePool();
        }
        $parts = [sprintf(_('%1$s file(s) read, %2$s changed.'), $read, $changed)];
        if ($changedTitles) {
            $parts[] = sprintf(_('Changed: %s'), implode(', ', array_slice($changedTitles, 0, 10)) . (count($changedTitles) > 10 ? ' …' : ''));
        }
        if ($skipped) {
            $parts[] = sprintf(_('Skipped (file missing or not readable): %s'), implode(', ', array_slice($skipped, 0, 10)) . (count($skipped) > 10 ? ' …' : ''));
        }
        if ($denied) {
            $parts[] = _("You don't have permission to change some of the selected files.");
        }
        $this->view->read = $read;
        $this->view->changed = $changed;
        $this->view->message = implode(' ', $parts);
    }

    /** RASTATIME 2026-10-21 - the API on localhost with the API key (never the browser). */
    private function rastatimeApi(string $method, string $path, ?array $body = null): array
    {
        $headers = ['Authorization: Api-Key ' . (string) Config::get('general.api_key'), 'Accept: application/json'];
        $opts = [CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 120, CURLOPT_CONNECTTIMEOUT => 3, CURLOPT_CUSTOMREQUEST => $method];
        if ($body !== null) {
            $opts[CURLOPT_POSTFIELDS] = json_encode($body);
            $headers[] = 'Content-Type: application/json';
        }
        $opts[CURLOPT_HTTPHEADER] = $headers;
        $curl = curl_init('http://127.0.0.1:8765/' . $path);
        curl_setopt_array($curl, $opts);
        $resp = curl_exec($curl);
        $status = (int) curl_getinfo($curl, CURLINFO_HTTP_CODE);
        curl_close($curl);
        $data = is_string($resp) ? (json_decode($resp, true) ?: []) : [];
        if ($status === 0) {
            $status = 502;
            $data = ['errors' => ['The RASTATIME API is not reachable.']];
        }

        return [$status, $data];
    }

    public function redetectCuePointsAction()
    {
        $mediaItems = $this->_getParam('media', null);
        $user = Application_Model_User::getCurrentUser();
        $isAdminOrPM = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER]);

        $measured = 0;
        $changed = 0;
        $skipped = [];
        $denied = 0;
        $instances = [];
        $con = Propel::getConnection(CcFilesPeer::DATABASE_NAME);
        $update = $con->prepare('UPDATE cc_files SET cuein = :cuein, cueout = :cueout, mtime = :mtime WHERE id = :id');
        $started = microtime(true);
        foreach ((array) $mediaItems as $media) {
            if (!isset($media['type']) || $media['type'] !== 'audioclip') {
                continue;
            }
            $id = (int) $media['id'];
            $file = Application_Model_StoredFile::RecallById($id);
            if (!$file) {
                continue;
            }
            if (!$isAdminOrPM && $file->getFileOwnerId() != $user->getId()) {
                ++$denied;

                continue;
            }
            $orm = $file->getPropelOrm();
            $title = $orm->getDbTrackTitle() ?: ('#' . $id);
            $length = Application_Common_DateHelper::playlistTimeToSeconds((string) $orm->getDbLength());
            if ($length > Application_Model_CuePoints::DETECT_MAX_SECONDS) {
                $skipped[] = $title;

                continue;
            }
            $path = $orm->getAbsoluteFilePath();
            if (!is_file($path)) {
                $skipped[] = $title;

                continue;
            }
            // RASTATIME 2026-11-28 - with the file's on-air gain the level rule
            // also trims long fade-outs / fade-ins (BACKLOG dead air 2026-11-27, C-a)
            $result = Application_Model_CuePoints::detectDetailed(
                $path, $length, Application_Model_CuePoints::onAirGainForFile($id)
            );
            if ($result === null) {
                $skipped[] = $title;

                continue;
            }
            $cues = $result['cues'];
            ++$measured;
            $before = [
                Application_Common_DateHelper::playlistTimeToSeconds((string) $orm->getDbCuein()),
                Application_Common_DateHelper::playlistTimeToSeconds((string) $orm->getDbCueout()),
            ];
            if (abs($cues[0] - $before[0]) < 0.005 && abs($cues[1] - $before[1]) < 0.005) {
                continue;
            }
            $update->bindValue(':cuein', Application_Model_CuePoints::formatSeconds($cues[0]));
            $update->bindValue(':cueout', Application_Model_CuePoints::formatSeconds($cues[1]));
            $update->bindValue(':mtime', gmdate('Y-m-d H:i:s'));
            $update->bindValue(':id', $id, PDO::PARAM_INT);
            $update->execute();
            ++$changed;
            Logging::info(sprintf(
                'cue points re-detected for file %d (%s): %.3f-%.3f -> %.3f-%.3f (silence %.3f-%.3f, level rule: %s, gain %s dB)',
                $id, $title, $before[0], $before[1], $cues[0], $cues[1], $result['base'][0], $result['base'][1],
                $result['note'] === '' ? 'no change' : $result['note'],
                $result['gain'] === null ? '-' : sprintf('%.2f', $result['gain'])
            ));
            foreach (Application_Model_CuePoints::applyToFutureRows($id, $con) as $instanceId) {
                $instances[$instanceId] = $instanceId;
            }
        }
        CcFilesPeer::clearInstancePool();
        $relaid = Application_Model_CuePoints::relayoutInstances(array_values($instances));
        Logging::info(sprintf(
            'redetect-cue-points: %d measured, %d changed, %d skipped, %d instance(s) laid out again, %.1f s',
            $measured, $changed, count($skipped), $relaid, microtime(true) - $started
        ));

        $parts = [sprintf(_('%1$s file(s) measured, %2$s changed.'), $measured, $changed)];
        if ($relaid) {
            $parts[] = sprintf(_('%s upcoming show(s) follow the new cue points.'), $relaid);
        }
        if ($skipped) {
            $parts[] = sprintf(_('Skipped (longer than %1$s minutes or not readable): %2$s'),
                (int) (Application_Model_CuePoints::DETECT_MAX_SECONDS / 60), implode(', ', array_slice($skipped, 0, 10))
                . (count($skipped) > 10 ? ' …' : ''));
        }
        if ($denied) {
            $parts[] = _("You don't have permission to change some of the selected files.");
        }
        $this->view->measured = $measured;
        $this->view->changed = $changed;
        $this->view->skipped = count($skipped);
        $this->view->message = implode(' ', $parts);
    }

    /**
     * RASTATIME 2026-12-03 (§23.146, operator) - the duplicate actions answer
     * only POST (the library's context menu posts) and only with the rights
     * of "Edit...".  Sends the refusal as JSON and returns false.
     */
    private function duplicateRequestAllowed(): bool
    {
        if ($this->getRequest()->isPost()) {
            return true;
        }
        $this->getResponse()->setHttpResponseCode(405);
        $this->view->error = 'method-not-allowed';

        return false;
    }

    private function duplicateRefused(int $code, string $error): void
    {
        $this->getResponse()->setHttpResponseCode($code);
        $this->view->error = $error;
    }

    /** Admins and program managers, or the creator of the original. */
    private static function mayDuplicate($creatorId): bool
    {
        $user = Application_Model_User::getCurrentUser();

        return $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER])
            || ($creatorId !== null && (int) $creatorId === (int) $user->getId());
    }

    // duplicate playlist
    public function duplicateAction()
    {
        if (!$this->duplicateRequestAllowed()) {
            return;
        }
        $id = (int) $this->getRequest()->getParam('id');

        try {
            $originalPl = new Application_Model_Playlist($id);
        } catch (Exception $e) {
            $this->duplicateRefused(404, _('This item does not exist any more.'));

            return;
        }
        if (!self::mayDuplicate($originalPl->getCreatorId())) {
            $this->duplicateRefused(403, _("You don't have permission to duplicate this item."));

            return;
        }
        Logging::info(sprintf('Library: playlist %d duplicated by user %d', $id, Application_Model_User::getCurrentUser()->getId()));
        $newPl = new Application_Model_Playlist();

        $contents = $originalPl->getContents();
        foreach ($contents as &$c) {
            if ($c['type'] == '0') {
                $c[1] = 'audioclip';
            } elseif ($c['type'] == '2') {
                $c[1] = 'block';
            } elseif ($c['type'] == '1') {
                $c[1] = 'stream';
            } elseif ($c['type'] == '3') {
                // RASTATIME 2026-10-21 - a line-in row (Section 23.18) was not
                // mapped: buildEntry() hit "Undefined array key 1" and the copy
                // of every playlist with a line-in failed with HTTP 500
                $c[1] = 'linein';
            }
            $c[0] = $c['item_id'];
        }

        $newPl->addAudioClips($contents, null, 'before');

        $newPl->setCreator(Application_Model_User::getCurrentUser()->getId());
        $newPl->setDescription($originalPl->getDescription());

        [$plFadeIn] = $originalPl->getFadeInfo(0);
        [, $plFadeOut] = $originalPl->getFadeInfo($originalPl->getSize() - 1);

        $newPl->setfades($plFadeIn, $plFadeOut);
        $newPl->setName(sprintf(_('Copy of %s'), $originalPl->getName()));
    }

    // duplicate smartblock
    public function duplicateBlockAction()
    {
        if (!$this->duplicateRequestAllowed()) {
            return;
        }
        $id = (int) $this->getRequest()->getParam('id');

        try {
            $originalBl = new Application_Model_Block($id);
        } catch (Exception $e) {
            $this->duplicateRefused(404, _('This item does not exist any more.'));

            return;
        }
        if (!self::mayDuplicate($originalBl->getCreatorId())) {
            $this->duplicateRefused(403, _("You don't have permission to duplicate this item."));

            return;
        }
        Logging::info(sprintf('Library: smart block %d duplicated by user %d', $id, Application_Model_User::getCurrentUser()->getId()));
        // RASTATIME 2026-12-06 (§23.148, operator) - one transaction, so a
        // failure leaves no half copy behind (every write below goes through
        // Propel's default connection, which nests these calls)
        $con = Propel::getConnection(CcBlockPeer::DATABASE_NAME);
        $con->beginTransaction();

        try {
            $newBl = new Application_Model_Block(null, $con);
            $newBl->setCreator(Application_Model_User::getCurrentUser()->getId());
            $newBl->setDescription($originalBl->getDescription());
            if ($originalBl->isStatic()) {
                $newBl->saveType('static');
            } else {
                $newBl->saveType('dynamic');
            }
            // the issue here is that the format that getCriteria provides is different from the format the saveCriteria
            // expects due to the useage of startForm. So we either need to write new code that simply copies the database
            // or figure out a way to instantiate a form inside of here and save it without modifying it.
            // $newBlForm = new Application_Form_SmartBlockCriteria;
            // $newBlForm->startForm($id);
            $criteria = CcBlockcriteriaQuery::create()->orderByDbCriteria()->findByDbBlockId($id);
            foreach ($criteria as &$c) {
                $row = new CcBlockcriteria();
                $row->setDbCriteria($c->getDbCriteria());
                $row->setDbModifier($c->getDbModifier());
                $row->setDbValue($c->getDbValue());
                $row->setDbExtra($c->getDbExtra());
                $row->setDbBlockId($newBl->getId());
                $row->save($con);
            }
            // RASTATIME 2026-12-06 (§23.148) - the tracks came along only as
            // criteria: a static block's copy was empty.  Copied row by row as
            // they are (position, cue in/out, clip length, fades, crossfade
            // offset) - addAudioClips() would take the cue points from the
            // file and the default fades.  Dynamic blocks bring their
            // "Generate" preview along (playout draws them afresh anyway).
            // The length column as the original's: for a static block the sum
            // of the rows, for a dynamic one whatever it held.
            $params = [':new' => (int) $newBl->getId(), ':old' => $id];
            $con->prepare(
                'INSERT INTO cc_blockcontents (block_id, file_id, position, trackoffset, cliplength, cuein, cueout, fadein, fadeout)
                 SELECT :new, file_id, position, trackoffset, cliplength, cuein, cueout, fadein, fadeout
                   FROM cc_blockcontents WHERE block_id = :old ORDER BY position, id'
            )->execute($params);
            $con->prepare('UPDATE cc_block c SET length = o.length FROM cc_block o WHERE c.id = :new AND o.id = :old')
                ->execute($params);
            $newBl->setName(sprintf(_('Copy of %s'), $originalBl->getName()));
            $con->commit();
        } catch (Exception $e) {
            $con->rollBack();
            Logging::warn(sprintf('Library: copy of smart block %d failed: %s', $id, $e->getMessage()));

            throw $e;
        }
    }

    /**
     * RASTATIME 2026-12-03 (§23.146) - duplicate a webstream: every setting
     * (address, description, default length, MIME type, input gain, buffer)
     * under the name "Copy of …", owned by the current user.  Admins /
     * program managers or the creator, as Edit.
     */
    public function duplicateWebstreamAction()
    {
        if (!$this->duplicateRequestAllowed()) {
            return;
        }
        $id = (int) $this->getRequest()->getParam('id');
        $original = CcWebstreamQuery::create()->findPk($id);
        if ($original === null) {
            $this->duplicateRefused(404, _('This item does not exist any more.'));

            return;
        }
        if (!self::mayDuplicate($original->getDbCreatorId())) {
            $this->duplicateRefused(403, _("You don't have permission to duplicate this item."));

            return;
        }
        $user = Application_Model_User::getCurrentUser();
        $now = new DateTime('now', new DateTimeZone('UTC'));
        $copy = $original->copy();
        $copy->setDbName(mb_substr(sprintf(_('Copy of %s'), $original->getDbName()), 0, 255));
        $copy->setDbCreatorId($user->getId());
        $copy->setDbUtime($now);
        $copy->setDbMtime($now);
        $copy->setDbLPtime(null);
        $copy->save();
        $newId = (int) $copy->getDbId();
        // the columns Propel does not know (input gain since 2026-05-16, the
        // buffer since 2026-11-05, migration 0079), as Application_Model_Webstream::save
        $con = Propel::getConnection();
        $con->prepare('UPDATE cc_webstream c SET input_gain_db = o.input_gain_db FROM cc_webstream o WHERE c.id = :new AND o.id = :old')
            ->execute([':new' => $newId, ':old' => $id]);
        try {
            $con->prepare('UPDATE cc_webstream c SET bridge_seconds = o.bridge_seconds, bridge_max_seconds = o.bridge_max_seconds
                             FROM cc_webstream o WHERE c.id = :new AND o.id = :old')
                ->execute([':new' => $newId, ':old' => $id]);
        } catch (Exception $e) {
            Logging::warn('webstream ' . $newId . ': buffer not copied (migration 0079 pending?): ' . $e->getMessage());
        }
        Logging::info(sprintf('Library: webstream %d duplicated as %d by user %d', $id, $newId, $user->getId()));
        $this->view->id = $newId;
    }

    /**
     * RASTATIME 2026-12-03 (§23.146) - duplicate a line input: device,
     * channels, input gain, default length and description under the name
     * "Copy of …" (Application_Model_Linein::duplicate, through the API).
     * Admins and program managers, as Edit.
     */
    public function duplicateLineinAction()
    {
        if (!$this->duplicateRequestAllowed()) {
            return;
        }
        if (!Application_Model_User::getCurrentUser()->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER])) {
            $this->duplicateRefused(403, _("You don't have permission to duplicate this item."));

            return;
        }
        $id = trim((string) $this->getRequest()->getParam('id', ''));
        if ($id === '' || !preg_match('/^[0-9A-Za-z-]{1,36}$/', $id)) {
            $this->duplicateRefused(404, _('This item does not exist any more.'));

            return;
        }
        $result = Application_Model_Linein::duplicate($id);
        if (!$result['ok']) {
            $this->duplicateRefused($result['status'], (string) $result['error']);

            return;
        }
        Logging::info(sprintf('Library: line input %s duplicated as %s by user %d', $id, $result['id'], Application_Model_User::getCurrentUser()->getId()));
        $this->view->id = $result['id'];
    }

    public function contentsFeedAction()
    {
        $params = $this->getRequest()->getParams();

        // RASTATIME 2026-10-16 - the page-length menu offers "All" (operator
        // wish 2026-10-09).  With 21,700 tracks the row array, its escaped
        // copy and the JSON need ~450 MB, more than php.ini's 256 MB: the
        // feed died with "Allowed memory size exhausted" and the library
        // spinner never stopped.  Only this action gets the headroom.
        if ((int) ($params['iDisplayLength'] ?? 0) === -1 || (int) ($params['iDisplayLength'] ?? 0) > 500) {
            ini_set('memory_limit', '1536M');
        }

        // terrible name for the method below. it does not only search files.
        $r = Application_Model_StoredFile::searchLibraryFiles($params);

        $this->view->sEcho = $r['sEcho'];
        $this->view->iTotalDisplayRecords = $r['iTotalDisplayRecords'];
        $this->view->iTotalRecords = $r['iTotalRecords'];
        $this->view->files = SecurityHelper::htmlescape_recursive($r['aaData']);
    }

    /**
     * RASTATIME 2026-11-06 - the cover of a track as a cacheable image
     * (library feed: a URL per row instead of a 3.6 KB Data URI - the Data
     * URIs were 72 % of the feed and travelled again with every draw).
     * ?id=<file id>&size=32|64|128|256|512&v=<hash of path + mtime>; v
     * changes with the cover, so the browser may keep the image for a year.
     * Without a cover file the no-cover image is sent (never an empty 200,
     * which leaves an <img> hanging - see EmbedController).
     */
    public function artworkAction()
    {
        $this->view->layout()->disableLayout();
        $this->_helper->viewRenderer->setNoRender(true);
        $response = $this->getResponse();
        // the session start added "Pragma: no-cache" and "Expires: 1981";
        // with them the browser fetched every cover anew on every draw
        header_remove('Pragma');
        header_remove('Expires');

        $id = (int) $this->_getParam('id', 0);
        $size = (int) $this->_getParam('size', 32);
        if (!in_array($size, [32, 64, 128, 256, 512], true)) {
            $size = 32;
        }

        $path = null;
        if ($id > 0) {
            $file = CcFilesQuery::create()->findPk($id);
            $artwork = $file ? (string) $file->getDbArtwork() : '';
            if ($artwork !== '') {
                $root = realpath(Application_Common_Storage::root());
                $candidate = realpath(FileDataHelper::joinStoragePath(Application_Common_Storage::root(), $artwork . '-' . $size . '.jpg'));
                // the cover lives under the storage root, whatever the column says
                if ($root !== false && $candidate !== false && strpos($candidate, $root) === 0 && is_file($candidate)) {
                    $path = $candidate;
                }
            }
        }

        if ($path === null) {
            // short-lived: the track may get a cover later
            $path = realpath(__DIR__ . '/../../public/css/images/no-cover.jpg');
            $response->setHeader('Cache-Control', 'private, max-age=3600', true);
        } else {
            $response->setHeader('Cache-Control', 'private, max-age=31536000, immutable', true);
        }

        $mtime = @filemtime($path) ?: time();
        $lastModified = gmdate('D, d M Y H:i:s', $mtime) . ' GMT';
        $since = $this->getRequest()->getHeader('If-Modified-Since');
        if ($since && strtotime($since) >= $mtime) {
            $response->setHttpResponseCode(304);

            return;
        }

        $response->setHeader('Content-Type', 'image/jpeg', true)
            ->setHeader('Last-Modified', $lastModified, true)
            ->setHeader('Content-Length', (string) filesize($path), true)
            ->setBody((string) file_get_contents($path));
    }

    public function editFileMdAction()
    {
        $user = Application_Model_User::getCurrentUser();
        $isAdminOrPM = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN, UTYPE_PROGRAM_MANAGER]);
        $isAdmin = $user->isUserType([UTYPE_SUPERADMIN, UTYPE_ADMIN]);

        $request = $this->getRequest();

        $file_id = $this->_getParam('id', null);
        $file = Application_Model_StoredFile::RecallById($file_id);

        $form = new Application_Form_EditAudioMD();
        // RASTATIME 2026-10-16 - keep the file's teased shows selectable
        $form->teaserCurrentShowIds = Application_Model_StoredFile::teaserOf(Propel::getConnection(), $file_id)[0];
        $form->startForm($file_id);
        $form->populate($file->getDbColMetadata());
        // RASTATIME 2026-11-08 - "Track disabled": the dialog script needs the
        // database's date (an expiry date up to today has passed, an enable
        // date after today is still ahead) and, before migration 0080 (no
        // disabled_by_hand field), whether the expiry disabled the track
        $state = Application_Model_StoredFile::disabledState(Propel::getConnection(), (int) $file_id);
        // RASTATIME 2026-11-08 - the countries in use, as suggestions
        $this->view->countries = Application_Model_StoredFile::countriesInUse();
        $form->getElement('disabled')
            ->setAttrib('data-today', $state['today'])
            ->setAttrib('data-by-expiry', ($state['disabled'] && $state['expired']) ? '1' : '0');

        $this->view->permissionDenied = false;
        if (!$isAdminOrPM && $file->getFileOwnerId() != $user->getId()) {
            $form->makeReadOnly();
            $form->removeActionButtons();
            $this->view->permissionDenied = true;
        }
        // only admins should be able to edit the owner of a file
        if (!$isAdmin) {
            $form->removeOwnerEdit();
        }

        if ($request->isPost()) {
            // RASTATIME 2026-10-25 (role audit R6) - the read-only form was
            // cosmetic only: a POST still saved (artwork first, owner_id
            // included).  Owner, Program Managers and Admins change a file;
            // the owner field stays with Admins.
            if ($this->view->permissionDenied) {
                Logging::warn(sprintf(
                    'library/edit-file-md: user %d refused on file %d (owner %d)',
                    $user->getId(),
                    $file_id,
                    $file->getFileOwnerId()
                ));

                throw new Zend_Controller_Action_Exception('only the owner, Program Managers and Admins may change this file', 403);
            }

            $js = $this->_getParam('data');
            $serialized = [];
            // need to convert from serialized jQuery array.
            foreach ($js as $j) {
                // on edit, if no artwork is set and audiofile has image, automatically add it
                if ($j['name'] == 'artwork') {
                    if ($j['value'] == null || $j['value'] == '') {
                        $serialized['artwork'] = FileDataHelper::resetArtwork($file_id);
                    }
                } elseif ($j['name'] == 'set_artwork') {
                    // Upstream had `||` here, which always evaluated true and
                    // sent an empty data-URI through to setArtwork on every
                    // save — silently overwriting the existing artwork file
                    // with an empty file.  We only want to set the artwork
                    // when the user actually chose a new image.
                    if ($j['value'] !== null && $j['value'] !== '') {
                        $serialized['artwork'] = FileDataHelper::setArtwork($file_id, $j['value']);
                    }
                } elseif ($j['name'] == 'remove_artwork') {
                    if ($j['value'] == 1) {
                        $remove_artwork = true;
                        $serialized['artwork'] = FileDataHelper::removeArtwork($file_id);
                    }
                } else {
                    // RASTATIME 2026-10-16 - "name[]" (multiselect) collects into a list
                    if (substr((string) $j['name'], -2) === '[]') {
                        $serialized[substr($j['name'], 0, -2)][] = $j['value'];
                    } else {
                        $serialized[$j['name']] = $j['value'];
                    }
                }
            }

            if (!$isAdmin) {
                unset($serialized['owner_id']);   // role audit R6
            }

            // Sanitize any wildly incorrect metadata before it goes to be validated.
            FileDataHelper::sanitizeData($serialized);

            if ($form->isValid($serialized)) {
                $file->setDbColMetadata($serialized);
                $this->view->status = true;
            } else {
                // RASTATIME 2026-05-18 — keep a WARN-level log of which
                // form-field rejected the save.  Without this, a silent
                // validation failure (like the track_type_id=0 bug that
                // shipped before sanitizeData was fixed) just makes the
                // dialog close as if it had saved, with no breadcrumb in
                // the operator log.
                $msgs = $form->getMessages();
                Logging::warn(
                    'editFileMdAction: form INVALID, NOT saving. messages='
                    . json_encode($msgs)
                );
                $this->view->status = false;
            }
        }

        $this->view->form = $form;
        $this->view->id = $file_id;
        $this->view->title = $file->getPropelOrm()->getDbTrackTitle();
        $this->view->artist_name = $file->getPropelOrm()->getDbArtistName();
        $this->view->artwork = $file->getPropelOrm()->getDbArtwork();
        $this->view->replay_gain = $file->getPropelOrm()->getDbReplayGain();
        $this->view->cuein = $file->getPropelOrm()->getDbCuein();
        $this->view->cueout = $file->getPropelOrm()->getDbCueout();
        $this->view->format = $file->getPropelOrm()->getDbFormat();
        $this->view->bit_rate = $file->getPropelOrm()->getDbBitRate();
        $this->view->sample_rate = $file->getPropelOrm()->getDbSampleRate();
        $filePath = $file->getPropelOrm()->getDbFilepath();
        if ($isAdmin) {
            $this->view->file_name = $filePath;
        } else {
            $fileParts = explode(DIRECTORY_SEPARATOR, $filePath);
            $filename = end($fileParts);
            $this->view->file_name = $filename;
        }
        // 1000 B in KB and 1000 KB in MB and 1000 MB in GB
        $size = $file->getPropelOrm()->getFileSize();
        if ($size < 1000) {
            // Use B up to 1 KB
            $this->view->file_size = $size . ' B';
        } elseif ($size < (500 * 1000)) {
            // Use KB up to 500 KB
            $this->view->file_size = round($size / 1000, 1) . ' KB';
        } elseif ($size < (1 * 1000 * 1000 * 1000)) {
            // Use MB up to 1 GB
            $this->view->file_size = round($size / 1000 / 1000, 1) . ' MB';
        } else {
            $this->view->file_size = round($size / 1000 / 1000 / 1000, 1) . ' GB';
        }
        $this->view->html = $this->view->render('library/edit-file-md.phtml');
    }

    public function getFileMetadataAction()
    {
        $id = $this->_getParam('id');
        $type = $this->_getParam('type');

        try {
            if ($type == 'audioclip') {
                $file = Application_Model_StoredFile::RecallById($id);
                $this->view->type = $type;
                $md = $file->getMetadata();
                $storagePath = Application_Common_Storage::root();

                foreach ($md as $key => $value) {
                    if ($key == 'MDATA_KEY_DIRECTORY' && !is_null($value)) {
                        $md['MDATA_KEY_FILEPATH'] = Application_Common_OsPath::join($storagePath, $md['MDATA_KEY_FILEPATH']);
                    }
                }

                $formatter = new SamplerateFormatter($md['MDATA_KEY_SAMPLERATE']);
                $md['MDATA_KEY_SAMPLERATE'] = $formatter->format();

                $formatter = new BitrateFormatter($md['MDATA_KEY_BITRATE']);
                $md['MDATA_KEY_BITRATE'] = $formatter->format();

                $formatter = new LengthFormatter($md['MDATA_KEY_DURATION']);
                $md['MDATA_KEY_DURATION'] = $formatter->format();

                $this->view->md = $md;
            } elseif ($type == 'playlist') {
                $file = new Application_Model_Playlist($id);
                $this->view->type = $type;
                $md = $file->getAllPLMetaData();

                $formatter = new LengthFormatter($md['dcterms:extent']);
                $md['dcterms:extent'] = $formatter->format();

                $this->view->md = $md;
                $this->view->contents = $file->getContents();
            } elseif ($type == 'block') {
                $block = new Application_Model_Block($id);
                $this->view->type = $type;
                $md = $block->getAllPLMetaData();

                $formatter = new LengthFormatter($md['dcterms:extent']);
                $md['dcterms:extent'] = $formatter->format();

                $this->view->md = $md;
                if ($block->isStatic()) {
                    $this->view->blType = 'Static';
                    $this->view->contents = $block->getContents();
                } else {
                    $this->view->blType = 'Dynamic';
                    $this->view->contents = $block->getCriteria();
                }
                $this->view->block = $block;
            } elseif ($type == 'stream') {
                $webstream = CcWebstreamQuery::create()->findPK($id);
                $ws = new Application_Model_Webstream($webstream);

                $md = $ws->getMetadata();

                $this->view->md = $md;
                $this->view->type = $type;
            }
        } catch (Exception $e) {
            Logging::info($e->getMessage());
        }
    }

    public function publishDialogAction()
    {
        $this->_helper->layout->disableLayout();
        // This just spits out publish-dialog.phtml!
        // RASTATIME 2026-11-14 - earliest "published until" date (station day)
        $this->view->stationToday = Application_Service_PodcastEpisodeService::stationToday();
    }
}
