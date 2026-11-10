<?php
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate');

$dir = __DIR__;
$clanky_dir = $dir . '/clanky';
$app_file = $clanky_dir . '/approved.json';

if (!is_dir($clanky_dir)) {
    @mkdir($clanky_dir, 0775, true);
}

$map = [];
if (file_exists($app_file)) {
    $decoded = json_decode(file_get_contents($app_file), true);
    if (is_array($decoded)) {
        foreach ($decoded as $k => $v) {
            $map[$k] = (bool)$v;
        }
    }
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    $slug = isset($_GET['slug']) ? trim($_GET['slug']) : '';
    $res = ['status' => 'ok', 'map' => $map];
    if ($slug !== '') {
        $res['slug'] = $slug;
        $res['approved'] = !empty($map[$slug]);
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

    $cur = !empty($map[$slug]);
    if (!empty($input['toggle'])) {
        $newVal = !$cur;
    } elseif (isset($input['approved'])) {
        $newVal = (bool)$input['approved'];
    } else {
        $newVal = !$cur;
    }

    $map[$slug] = $newVal;
    ksort($map);

    if (@file_put_contents($app_file, json_encode($map, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE)) === false) {
        http_response_code(500);
        echo json_encode(['status' => 'error', 'message' => 'Nelze zapsat clanky/approved.json.'], JSON_UNESCAPED_UNICODE);
        exit;
    }
    @chmod($app_file, 0666);

    // Immediately rebuild current issue HTML/MD/TXT on boxC
    $rebuild_script = $dir . '/lib/rebuild_issue_fast.py';
    if (file_exists($rebuild_script)) {
        $cmd = '/usr/bin/python3 ' . escapeshellarg($rebuild_script) . ' W46 2>&1';
        @shell_exec($cmd);
    }

    echo json_encode([
        'status' => 'ok',
        'slug' => $slug,
        'approved' => $newVal,
        'map' => $map
    ], JSON_UNESCAPED_UNICODE);
    exit;
}

http_response_code(405);
echo json_encode(['status' => 'error', 'message' => 'Method not allowed.']);
