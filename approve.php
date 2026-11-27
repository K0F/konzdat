<?php
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate');

$dir = __DIR__;
$clanky_dir = $dir . '/clanky';
$app_file = $clanky_dir . '/approved.json';

if (!is_dir($clanky_dir)) {
    @mkdir($clanky_dir, 0775, true);
}

function get_upcoming_issue_info() {
    $dt = new DateTime("now", new DateTimeZone("Europe/Prague"));
    $wday = (int)$dt->format('N'); // 1 (Mon) - 7 (Sun)
    $hour = (int)$dt->format('G');
    // Uzávěrka čísla je každý pátek v 16:00 CET.
    // Pokud je pátek po 16:00, sobota nebo neděle, cílíme na příští páteční číslo!
    if ($wday > 5 || ($wday === 5 && $hour >= 16)) {
        $dt->modify('+7 days');
    }
    $week = (int)$dt->format('W');
    $year = (int)$dt->format('y');
    return [
        'week' => $week,
        'year' => $year,
        'tag' => 'W' . $week,
        'log_code' => sprintf('Log_%02d_W%02d', $year, $week)
    ];
}

$upcoming = get_upcoming_issue_info();

$map = [];
if (file_exists($app_file)) {
    $decoded = json_decode(file_get_contents($app_file), true);
    if (is_array($decoded)) {
        foreach ($decoded as $k => $v) {
            if ($v === false || $v === null) {
                $map[$k] = false;
            } elseif ($v === true) {
                $map[$k] = $upcoming['log_code'];
            } else {
                $map[$k] = (string)$v;
            }
        }
    }
}

if ($_SERVER['REQUEST_METHOD'] === 'GET' || $_SERVER['REQUEST_METHOD'] === 'HEAD') {
    $slug = isset($_GET['slug']) ? trim($_GET['slug']) : '';
    $req_issue = isset($_GET['issue']) ? trim($_GET['issue']) : $upcoming['log_code'];
    if (strpos($req_issue, 'Log_') !== 0 && preg_match('/^W\d+$/i', $req_issue)) {
        $req_issue = sprintf('Log_%02d_%s', $upcoming['year'], strtoupper($req_issue));
    }

    $res = [
        'status' => 'ok',
        'map' => $map,
        'upcoming_issue' => $upcoming['log_code'],
        'upcoming_tag' => $upcoming['tag'],
        'filter_issue' => $req_issue
    ];
    if ($slug !== '') {
        $res['slug'] = $slug;
        $val = isset($map[$slug]) ? $map[$slug] : false;
        $res['approved'] = ($val !== false && $val !== null);
        $res['issue'] = $val;
        $res['in_requested_issue'] = ($val === $req_issue);
    }
    echo json_encode($res, JSON_UNESCAPED_UNICODE);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true);
    if (!is_array($input)) {
        $input = $_POST;
    }
    $slug = isset($input['slug']) ? preg_replace('/[^a-zA-Z0-9_\-]/', '', trim($input['slug'])) : '';
    if ($slug === '' || strpos($slug, '00_') === 0) {
        http_response_code(400);
        echo json_encode(['status' => 'error', 'message' => 'Neplatný identifikátor článku.'], JSON_UNESCAPED_UNICODE);
        exit;
    }

    $target_issue = !empty($input['issue']) ? trim($input['issue']) : $upcoming['log_code'];
    if (strpos($target_issue, 'Log_') !== 0 && preg_match('/^W\d+$/i', $target_issue)) {
        $target_issue = sprintf('Log_%02d_%s', $upcoming['year'], strtoupper($target_issue));
    }

    $cur = isset($map[$slug]) ? $map[$slug] : false;
    $is_cur_app = ($cur !== false && $cur !== null && $cur !== '');

    if (!empty($input['toggle'])) {
        $newVal = $is_cur_app ? false : $target_issue;
    } elseif (isset($input['approved'])) {
        $newVal = !empty($input['approved']) ? $target_issue : false;
    } else {
        $newVal = $is_cur_app ? false : $target_issue;
    }

    $map[$slug] = $newVal;
    ksort($map);

    if (@file_put_contents($app_file, json_encode($map, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE)) === false) {
        http_response_code(500);
        echo json_encode(['status' => 'error', 'message' => 'Nelze zapsat clanky/approved.json.'], JSON_UNESCAPED_UNICODE);
        exit;
    }
    @chmod($app_file, 0666);

    // Rebuild current/upcoming issue HTML/MD/TXT on boxC
    $rebuild_script = $dir . '/lib/rebuild_issue_fast.py';
    if (file_exists($rebuild_script)) {
        $cmd = '/usr/bin/python3 ' . escapeshellarg($rebuild_script) . ' ' . escapeshellarg($upcoming['tag']) . ' 2>&1';
        @shell_exec($cmd);
    }

    // Rebuild clanky index catalog
    $rebuild_clanky = $dir . '/lib/rebuild_all_clanky.py';
    if (file_exists($rebuild_clanky)) {
        @shell_exec('/usr/bin/python3 ' . escapeshellarg($rebuild_clanky) . ' 2>&1');
    }

    echo json_encode([
        'status' => 'ok',
        'slug' => $slug,
        'approved' => ($newVal !== false),
        'issue' => $newVal,
        'upcoming_issue' => $upcoming['log_code'],
        'map' => $map
    ], JSON_UNESCAPED_UNICODE);
    exit;
}

http_response_code(405);
echo json_encode(['status' => 'error', 'message' => 'Method not allowed.']);
