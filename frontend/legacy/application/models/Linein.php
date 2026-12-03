<?php

/**
 * Application_Model_Linein — thin PHP wrapper around a single line-in row.
 *
 * Mirrors the role of :class:`Application_Model_Webstream` for the new
 * Media-Library Line-In feature (Phase A, RASTATIME 2026-05-12).
 *
 * Unlike Webstream — which is backed by a Propel-generated CcWebstream
 * Active Record — line-ins live in the Django-managed
 * ``rastatime_linein`` table.  This wrapper therefore takes a plain
 * associative array (typically the JSON body returned by
 * ``GET /api/v2/audio/linein[/<linein_id>]``) and exposes the small
 * set of getters that the linein.phtml view template needs.
 *
 * Why no Propel mapping
 * ---------------------
 * Adding rastatime_linein to schema.xml would mean teaching Propel
 * about a non-cc_* table on a non-Propel migration cadence.  Net cost
 * exceeds benefit — all line-in persistence happens through the
 * Django REST API already, and the PHP side only needs read/format
 * access for the edit dialog.
 */
class Application_Model_Linein
{
    /** @var array Linein record as returned by the Django API. */
    private $data;

    /**
     * Default Library duration if the operator hasn't set one.
     * Matches the Webstream Library default of 30 minutes.
     */
    private const DEFAULT_LENGTH_SECONDS = 1800;

    /**
     * @param array $data  Decoded JSON dict from the Django Line-In API.
     *                     Required keys (when editing): id, name, device_id.
     *                     Optional keys: description, length_seconds,
     *                     channel_mapping, enabled, priority,
     *                     input_gain_db.
     *                     Pass an empty array for a "new" stub.
     */
    public function __construct(array $data = [])
    {
        $this->data = array_merge([
            'id'              => '',
            'name'            => _('Untitled Line-In'),
            'description'     => '',
            'device_id'       => '',
            'length_seconds'  => null,
            'enabled'         => true,
            'priority'        => 0,
            'channel_mapping' => [0, 1],
            'input_gain_db'   => 0.0,
        ], $data);
    }

    /** Domain UUID (empty string for an unsaved stub). */
    public function getId(): string
    {
        return (string) $this->data['id'];
    }

    public function getName(): string
    {
        return (string) $this->data['name'];
    }

    public function getDescription(): string
    {
        return (string) ($this->data['description'] ?? '');
    }

    /** Stable audio-endpoint ID currently selected for this line-in. */
    public function getDeviceId(): string
    {
        return (string) ($this->data['device_id'] ?? '');
    }

    /**
     * Default Library duration formatted as ``HH:MM:SS`` for the form
     * input (matches Webstream's ``$obj->getDefaultLength()``).
     */
    public function getDefaultLength(): string
    {
        $sec = $this->data['length_seconds'];
        if (!is_int($sec) || $sec < 0) {
            $sec = self::DEFAULT_LENGTH_SECONDS;
        }
        return gmdate('H:i:s', $sec);
    }

    /** Raw seconds value (or ``null`` for "use default at consumption"). */
    public function getLengthSeconds(): ?int
    {
        $sec = $this->data['length_seconds'] ?? null;
        return is_int($sec) ? $sec : null;
    }

    public function getChannelMapping(): array
    {
        $m = $this->data['channel_mapping'] ?? [0, 1];
        return is_array($m) ? $m : [0, 1];
    }

    /**
     * RASTATIME 2026-10-02 - static input gain in dB (0 = unchanged),
     * the counterpart of Application_Model_Webstream::getInputGainDbForId.
     */
    public function getInputGainDb(): float
    {
        $g = $this->data['input_gain_db'] ?? 0.0;
        return is_numeric($g) ? (float) $g : 0.0;
    }

    /** The Django REST API on localhost (same as LineinController::API_BASE). */
    private const API_BASE = 'http://localhost:8765/';

    /**
     * RASTATIME 2026-12-03 (§23.146) - Library → Duplicate Line Input: a new
     * line-in with every setting of ``$id`` (the library row's pk or the
     * UUID) under the name "Copy of …".  Through the same API as the edit
     * dialog (LineinController::saveAction).
     *
     * @return array{ok: bool, id: string, name: string, error: ?string, status: int}
     */
    public static function duplicate(string $id): array
    {
        [$status, $src] = self::apiRequest('GET', 'api/v2/audio/linein/' . rawurlencode($id));
        if ($status === 404) {
            return ['ok' => false, 'id' => '', 'name' => '', 'error' => _('This item does not exist any more.'), 'status' => 404];
        }
        if ($status !== 200 || !is_array($src) || empty($src['device_id'])) {
            return ['ok' => false, 'id' => '', 'name' => '', 'error' => sprintf(_('The line input could not be duplicated: %s'), $src['error'] ?? "HTTP {$status}"), 'status' => 502];
        }
        $name = mb_substr(sprintf(_('Copy of %s'), (string) ($src['name'] ?? '')), 0, 128);
        $payload = [
            'name'            => $name,
            'device_id'       => (string) $src['device_id'],
            'device_name'     => (string) ($src['device_name'] ?? ''),
            'description'     => (string) ($src['description'] ?? ''),
            'length_seconds'  => isset($src['length_seconds']) && is_int($src['length_seconds']) ? $src['length_seconds'] : null,
            'channel_mapping' => is_array($src['channel_mapping'] ?? null) ? array_values($src['channel_mapping']) : [0, 1],
            'input_gain_db'   => is_numeric($src['input_gain_db'] ?? null) ? (float) $src['input_gain_db'] : 0.0,
            'enabled'         => (bool) ($src['enabled'] ?? true),
            'priority'        => (int) ($src['priority'] ?? 0),
        ];
        [$status, $created] = self::apiRequest('POST', 'api/v2/audio/linein', $payload);
        if ($status >= 400 || !is_array($created) || empty($created['id'])) {
            return ['ok' => false, 'id' => '', 'name' => '', 'error' => sprintf(_('The line input could not be duplicated: %s'), $created['error'] ?? "HTTP {$status}"), 'status' => 502];
        }

        return ['ok' => true, 'id' => (string) $created['id'], 'name' => $name, 'error' => null, 'status' => 200];
    }

    /** @return array{0: int, 1: mixed} HTTP status and the decoded body */
    private static function apiRequest(string $method, string $path, ?array $payload = null): array
    {
        $curl = curl_init(self::API_BASE . $path);
        $options = [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_CUSTOMREQUEST  => $method,
            CURLOPT_TIMEOUT        => 10,
        ];
        if ($payload !== null) {
            $options[CURLOPT_POSTFIELDS] = json_encode($payload);
            $options[CURLOPT_HTTPHEADER] = ['Content-Type: application/json'];
        }
        curl_setopt_array($curl, $options);
        $body = curl_exec($curl);
        $status = (int) curl_getinfo($curl, CURLINFO_HTTP_CODE);
        curl_close($curl);

        return [$status, json_decode($body ?: 'null', true)];
    }
}
