<?php
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate');

$dir = __DIR__;
$clanky_dir = $dir . '/clanky';
$trash_dir  = $clanky_dir . '/.trash';
$app_file   = $clanky_dir . '/approved.json';

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['status' => 'error', 'message' => 'Method not allowed.']);
    exit;
}

$raw = file_get_contents('php://input');
$input = json_decode($raw, true);
if (!is_array($input)) {
    $input = $_POST;
}

$slug = isset($input['slug']) ? trim($input['slug']) : '';

// Validation: prevent traversal and malformed slug
if (!preg_match('/^[0-9]{2}_[a-zA-Z0-9_\-]+$/', $slug)) {
    http_response_code(400);
    echo json_encode(['status' => 'error', 'message' => 'Neplatný název článku.'], JSON_UNESCAPED_UNICODE);
    exit;
}

if (strpos($slug, '00_') === 0) {
    http_response_code(400);
    echo json_encode(['status' => 'error', 'message' => 'Perex (00_...) je systémovou součástí vydání a nelze jej smazat.'], JSON_UNESCAPED_UNICODE);
    exit;
}

$target_dir = $clanky_dir . '/' . $slug;
if (!is_dir($target_dir)) {
    http_response_code(404);
    echo json_encode(['status' => 'error', 'message' => 'Adresář článku nebyl nalezen: ' . $slug], JSON_UNESCAPED_UNICODE);
    exit;
}

if (!is_dir($trash_dir)) {
    @mkdir($trash_dir, 0775, true);
}

$timestamp = date('Ymd_His');
$dest_dir = $trash_dir . '/' . $slug . '_' . $timestamp;

if (!@rename($target_dir, $dest_dir)) {
    // Fallback: try copy + delete if cross-device or permission issue
    http_response_code(500);
    echo json_encode(['status' => 'error', 'message' => 'Nepodařilo se přesunout článek do koše.'], JSON_UNESCAPED_UNICODE);
    exit;
}

// Remove from approved.json
$map = [];
if (file_exists($app_file)) {
    $decoded = json_decode(file_get_contents($app_file), true);
    if (is_array($decoded)) {
        $map = $decoded;
        if (isset($map[$slug])) {
            unset($map[$slug]);
            @file_put_contents($app_file, json_encode($map, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
        }
    }
}

// Rebuild clanky index catalog
$rebuild_clanky = $dir . '/lib/rebuild_all_clanky.py';
if (file_exists($rebuild_clanky)) {
    @shell_exec('/usr/bin/python3 ' . escapeshellarg($rebuild_clanky) . ' 2>&1');
}

// Rebuild current/upcoming issue
$rebuild_issue = $dir . '/lib/rebuild_issue_fast.py';
if (file_exists($rebuild_issue)) {
    @shell_exec('/usr/bin/python3 ' . escapeshellarg($rebuild_issue) . ' 2>&1');
}

echo json_encode([
    'status' => 'ok',
    'slug' => $slug,
    'message' => 'Článek byl bezpečně smazán a přesunut do koše (.trash).',
    'trash_path' => $dest_dir,
    'map' => $map
], JSON_UNESCAPED_UNICODE);
