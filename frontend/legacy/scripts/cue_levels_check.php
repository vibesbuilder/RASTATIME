<?php
/**
 * RASTATIME 2026-11-28 - checks the PHP twin of the on-air level cue rule
 * (Application_Model_CuePoints::levelCues / onAirGainDb / parseLevels /
 * measureFilterGraph) against the cases the Python module answers
 * (backend/shared/tests/cue_level_cases.json, cue_levels_test.py).
 * No database, no bootstrap.
 *
 * Usage (from the repo root):  php frontend\legacy\scripts\cue_levels_check.php
 * Exit 0 when every case passes, 1 otherwise.
 */

declare(strict_types=1);

if (PHP_SAPI !== 'cli') {
    fwrite(STDERR, "command line only\n");
    exit(2);
}

$repoRoot = realpath(__DIR__ . '/../../..');
require $repoRoot . '/frontend/legacy/application/models/CuePoints.php';

$cases = json_decode((string) file_get_contents($repoRoot . '/backend/shared/tests/cue_level_cases.json'), true);
if (!is_array($cases)) {
    fwrite(STDERR, "cannot read cue_level_cases.json\n");
    exit(2);
}

function caseDb($value): float
{
    return $value === '-inf' ? -INF : (float) $value;
}

$failed = 0;
$passed = 0;
$report = function (bool $ok, string $what) use (&$failed, &$passed): void {
    if ($ok) {
        ++$passed;
    } else {
        ++$failed;
        echo "FAIL $what\n";
    }
};

foreach ($cases['level_cues'] as $case) {
    $levels = [];
    foreach ($case['levels'] as [$count, $value]) {
        for ($i = 0; $i < (int) $count; ++$i) {
            $levels[] = caseDb($value);
        }
    }
    [$in, $out, $note] = Application_Model_CuePoints::levelCues($levels, $case['gain'], $case['base_in'], $case['base_out']);
    $want = $case['expect'];
    $ok = abs($in - (float) $want['cue_in']) < 1e-9 && abs($out - (float) $want['cue_out']) < 1e-9 && $note === $want['note'];
    $report($ok, sprintf('level_cues "%s": got %.3f / %.3f "%s", want %.3f / %.3f "%s"',
        $case['name'], $in, $out, $note, $want['cue_in'], $want['cue_out'], $want['note']));
}

foreach ($cases['on_air_gain'] as $case) {
    $got = Application_Model_CuePoints::onAirGainDb($case['mode'], $case['args']);
    $report(abs($got - (float) $case['expect']) < 1e-9, sprintf('on_air_gain "%s": got %.2f, want %.2f', $case['name'], $got, $case['expect']));
}

foreach ($cases['parse_levels'] as $case) {
    $got = Application_Model_CuePoints::parseLevels($case['output']);
    $want = array_map('caseDb', $case['expect']);
    $ok = count($got) === count($want);
    foreach ($want as $i => $value) {
        $ok = $ok && (is_infinite($value) ? is_infinite($got[$i]) && $got[$i] < 0 : abs($got[$i] - $value) < 1e-9);
    }
    $report($ok, sprintf('parse_levels "%s": got [%s]', $case['name'], implode(', ', $got)));
}

// the filter graph must be the one the Python side builds (measure_filter_graph())
$graph = Application_Model_CuePoints::measureFilterGraph();
$report(
    $graph === '[0:a]asplit=2[s][l];[s]highpass=frequency=80,silencedetect=noise=-60dB:duration=0.3[out];'
        . '[l]aresample=22050,asetnsamples=n=2205:p=0,astats=metadata=1:reset=1:measure_perchannel=none:'
        . 'measure_overall=RMS_level,ametadata=mode=print:key=lavfi.astats.Overall.RMS_level,anullsink',
    'measureFilterGraph: ' . $graph
);

printf("%d passed, %d failed\n", $passed, $failed);
exit($failed ? 1 : 0);
