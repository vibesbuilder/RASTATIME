/*
 * RASTATIME widgets: automatic height for the /embed/ iframes.
 *
 * Put this script once on a page that embeds RASTATIME widgets (every
 * embed code from Widgets -> ... carries it; including it several times
 * is harmless).  Each widget iframe from the same server then grows and
 * shrinks with its content instead of keeping the fixed height of its
 * height attribute, which stays the fallback for visitors without
 * JavaScript and for widgets that keep a fixed size (the player bar).
 *
 *   <iframe src="https://radio.example.org/embed/weekly-program"
 *           width="100%" height="670" style="border: 0; max-width: 670px;"
 *           scrolling="no"></iframe>
 *   <script src="https://radio.example.org/embed/widgets.js" async=""></script>
 *
 * Opt one iframe out with data-rt-autoheight="off".
 *
 * Colours (RASTATIME 2026-12-18): a widget with theme=auto (the default)
 * follows this page - light text where the page behind the iframe is
 * dark, dark text where it is light.  The script reads the first
 * background colour that is not see-through, from the iframe up, and
 * tells the widget; when the page switches between light and dark
 * (a class or style changes), the widget follows at once.  Where no
 * colour is found (a picture only), the visitor's browser setting
 * decides as before.  data-rt-scheme="dark" or "light" on the iframe
 * overrides the measurement.  theme=dark / theme=light stay fixed.
 *
 * Only messages from the server this script was loaded from are read,
 * and only for iframes on this page that show that server's widgets.
 * The script sets nothing but the iframe height; it reads no cookies
 * and sends nothing anywhere except the visible part of each widget
 * and the light/dark of the page behind it back to that widget (so its
 * dialogs open where the visitor looks and its text stays readable).
 *
 * RASTATIME 2026-11-12.
 */
(function () {
    'use strict';

    var script = document.currentScript;
    if (!script) {
        var all = document.getElementsByTagName('script');
        for (var i = all.length - 1; i >= 0; i--) {
            if (/\/embed\/widgets\.js(\?|#|$)/i.test(all[i].src)) {
                script = all[i];
                break;
            }
        }
    }
    if (!script || !script.src || !window.postMessage) {
        return;
    }
    var a = document.createElement('a');
    a.href = script.src;
    var ORIGIN = a.protocol + '//' + a.host;
    // IE/old Edge add the default port to host; postMessage origins never do.
    ORIGIN = ORIGIN.replace(/:443$/, '').replace(/^(http:\/\/[^\/]+):80$/, '$1');

    var registry = window.RastatimeWidgets = window.RastatimeWidgets || {};
    if (registry[ORIGIN]) {
        return;   // already running for this server
    }
    registry[ORIGIN] = { version: 2 };

    var MIN_HEIGHT = 24;
    var MAX_HEIGHT = 30000;
    var active = [];   // iframes that report their height

    /** an iframe showing a widget of this server (whatever its height) */
    function servesUs(frame) {
        if (!frame) {
            return false;
        }
        var src = frame.getAttribute('src') || '';
        a.href = src;   // resolves relative URLs too
        var origin = (a.protocol + '//' + a.host)
            .replace(/:443$/, '').replace(/^(http:\/\/[^\/]+):80$/, '$1');
        var path = a.pathname.charAt(0) === '/' ? a.pathname : '/' + a.pathname;
        return origin === ORIGIN && /^\/embed\//i.test(path);
    }

    /** ... and one whose height follows its content */
    function isOurs(frame) {
        return servesUs(frame) && frame.getAttribute('data-rt-autoheight') !== 'off';
    }

    // ───── light or dark: the page behind each widget (2026-12-18) ─────

    var probe = null;   // 1x1 canvas that turns any CSS colour into RGBA

    function rgbaOf(css) {
        var m = /^rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:[,\s\/]+([\d.]+)(%?))?\s*\)$/i
            .exec(css || '');
        if (m) {
            var alpha = m[4] === undefined ? 1 : parseFloat(m[4]) / (m[5] ? 100 : 1);
            return [+m[1], +m[2], +m[3], alpha];
        }
        if (!css || css === 'transparent') {
            return [0, 0, 0, 0];
        }
        // other notations (oklch(), color(), ...): the canvas converts them
        try {
            if (!probe) {
                var canvas = document.createElement('canvas');
                canvas.width = canvas.height = 1;
                probe = canvas.getContext('2d', { willReadFrequently: true });
            }
            var unset = 'rgba(1, 2, 3, 0)';
            probe.fillStyle = unset;
            var before = probe.fillStyle;
            probe.fillStyle = css;
            if (probe.fillStyle === before) {
                return [0, 0, 0, 0];   // a colour this browser cannot paint
            }
            probe.clearRect(0, 0, 1, 1);
            probe.fillRect(0, 0, 1, 1);
            var d = probe.getImageData(0, 0, 1, 1).data;
            return [d[0], d[1], d[2], d[3] / 255];
        } catch (e) {
            return [0, 0, 0, 0];
        }
    }

    function luminance(rgba) {
        function lin(v) {
            v = v / 255;
            return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
        }
        return 0.2126 * lin(rgba[0]) + 0.7152 * lin(rgba[1]) + 0.0722 * lin(rgba[2]);
    }

    /** 'dark', 'light' or '' (no colour found: the browser setting decides) */
    function schemeOf(frame) {
        var asked = (frame.getAttribute('data-rt-scheme') || '').toLowerCase();
        if (asked === 'dark' || asked === 'light') {
            return asked;
        }
        for (var el = frame; el && el.nodeType === 1; el = el.parentElement) {
            var rgba = rgbaOf(window.getComputedStyle(el).backgroundColor);
            if (rgba[3] >= 0.5) {
                // 0.18: the background on which the widgets' dark text
                // (#1a1a1a) and light text (#f0f0f0) read equally well
                return luminance(rgba) < 0.18 ? 'dark' : 'light';
            }
        }
        return '';
    }

    function sendScheme(frame, always) {
        var scheme = schemeOf(frame);
        if (!always && frame.rtWidgetScheme === scheme) {
            return;
        }
        frame.rtWidgetScheme = scheme;
        try {
            frame.contentWindow.postMessage({ rtWidget: 1, type: 'scheme', scheme: scheme }, ORIGIN);
        } catch (e) { /* not loaded yet: its ready message asks again */ }
    }

    var checkTimer = null;
    var lateTimer = null;

    function checkAll() {
        checkTimer = null;
        var frames = document.getElementsByTagName('iframe');
        for (var j = 0; j < frames.length; j++) {
            if (servesUs(frames[j])) {
                sendScheme(frames[j], false);
            }
        }
    }

    function checkSoon(delay) {
        if (checkTimer === null) {
            checkTimer = window.setTimeout(checkAll, delay);
        }
    }

    /** the page changed: look now, and again once a colour fade is over */
    function pageChanged() {
        checkSoon(100);
        if (lateTimer === null) {
            lateTimer = window.setTimeout(function () {
                lateTimer = null;
                checkSoon(0);
            }, 800);
        }
    }

    function hello(frame) {
        try {
            frame.contentWindow.postMessage({ rtWidget: 1, type: 'hello' }, ORIGIN);
        } catch (e) { /* not loaded yet: the widget's ready message follows */ }
    }

    function frameFor(source) {
        var frames = document.getElementsByTagName('iframe');
        for (var j = 0; j < frames.length; j++) {
            if (frames[j].contentWindow === source) {
                return frames[j];
            }
        }
        return null;
    }

    function sendViewport(frame) {
        var r = frame.getBoundingClientRect();
        var vh = window.innerHeight || document.documentElement.clientHeight || 0;
        var top = Math.max(0, -r.top);
        var bottom = Math.min(r.height, vh - r.top);
        try {
            frame.contentWindow.postMessage({
                rtWidget: 1,
                type: 'viewport',
                top: Math.round(top),
                height: Math.round(Math.max(0, bottom - top)),
                vh: Math.round(vh)
            }, ORIGIN);
        } catch (e) { /* frame removed */ }
    }

    var pending = false;
    function viewportsSoon() {
        if (pending || !active.length) { return; }
        pending = true;
        var run = function () {
            pending = false;
            for (var k = active.length - 1; k >= 0; k--) {
                if (!document.documentElement.contains(active[k])) {
                    active.splice(k, 1);
                } else {
                    sendViewport(active[k]);
                }
            }
        };
        if (window.requestAnimationFrame) {
            window.requestAnimationFrame(run);
        } else {
            window.setTimeout(run, 50);
        }
    }

    window.addEventListener('message', function (e) {
        if (e.origin !== ORIGIN) { return; }
        var data = e.data;
        if (!data || data.rtWidget !== 1) { return; }
        var frame = frameFor(e.source);
        if (!frame || !servesUs(frame)) { return; }

        if (data.type === 'ready') {
            if (isOurs(frame)) {
                hello(frame);
            }
            sendScheme(frame, true);   // a widget that (re)loaded knows nothing yet
            return;
        }
        if (!isOurs(frame)) { return; }

        if (data.type === 'height') {
            var h = Math.round(Number(data.height) || 0);
            if (h < MIN_HEIGHT) { return; }
            frame.style.height = Math.min(h, MAX_HEIGHT) + 'px';
            if (active.indexOf(frame) === -1) {
                active.push(frame);
            }
            sendViewport(frame);
        } else if (data.type === 'fixed') {
            var idx = active.indexOf(frame);
            if (idx !== -1) { active.splice(idx, 1); }
        }
    });

    window.addEventListener('scroll', viewportsSoon, { passive: true, capture: true });
    window.addEventListener('resize', viewportsSoon);

    function scan() {
        var frames = document.getElementsByTagName('iframe');
        for (var j = 0; j < frames.length; j++) {
            var frame = frames[j];
            if (!servesUs(frame) || frame.getAttribute('data-rt-widgets-seen')) {
                continue;
            }
            frame.setAttribute('data-rt-widgets-seen', '1');
            // A reload inside the frame (week navigation) starts over.
            frame.addEventListener('load', (function (f) {
                return function () {
                    if (isOurs(f)) {
                        hello(f);
                    }
                    sendScheme(f, true);
                };
            })(frame));
            if (isOurs(frame)) {
                hello(frame);
            }
            sendScheme(frame, true);
        }
    }

    // A light/dark switch of the page changes a class or a style somewhere
    // above the widgets; a fade ends with transitionend.  A slow look every
    // few seconds catches the rest (a style sheet swapped in, say).  Only a
    // change of the result reaches the widgets.
    if (window.MutationObserver) {
        new MutationObserver(pageChanged).observe(document.documentElement, {
            attributes: true,
            subtree: true,
            attributeFilter: ['class', 'style', 'data-theme', 'data-bs-theme',
                'data-scheme', 'data-mode', 'data-rt-scheme']
        });
    }
    document.addEventListener('transitionend', pageChanged, true);
    if (window.matchMedia) {
        var dark = window.matchMedia('(prefers-color-scheme: dark)');
        if (dark.addEventListener) {
            dark.addEventListener('change', pageChanged);
        } else if (dark.addListener) {
            dark.addListener(pageChanged);
        }
    }
    window.setInterval(function () { checkSoon(0); }, 5000);

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', scan);
    } else {
        scan();
    }
})();
