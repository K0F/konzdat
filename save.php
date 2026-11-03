<?php
header('Content-Type: application/json; charset=utf-8');

$input = json_decode(file_get_contents('php://input'), true);
if (!$input || empty($input['html'])) {
    http_response_code(400);
    echo json_encode(['status' => 'error', 'message' => 'No HTML content received.']);
    exit;
}

$html = $input['html'];

// Paths
$dir = __DIR__;
$issue_file = $dir . '/issue.html';
$index_file = $dir . '/index.html';

// Backup original before write
if (file_exists($issue_file)) {
    @copy($issue_file, $issue_file . '.bak');
}

$path = isset($input['path']) ? $input['path'] : '';
$saved = false;

// If path specifies an issue subfolder (e.g. Log_26_W45, 2026_W45, W45)
if (preg_match('/(Log_\d+_[W\d]+|\d{4}_W\d+|W\d+)/i', $path, $m)) {
    $sub = $m[1];
    $target_dir = $dir . '/' . $sub;
    if (is_dir($target_dir)) {
        @file_put_contents($target_dir . '/index.html', $html);
        @file_put_contents($target_dir . '/issue.html', $html);
        $saved = true;
    }
}

if (file_put_contents($issue_file, $html) !== false) {
    @file_put_contents($index_file, $html);
    $saved = true;
}

if ($saved) {
    echo json_encode(['status' => 'ok', 'message' => 'Vydání bylo úspěšně uloženo na disk.', 'bytes' => strlen($html), 'time' => date('Y-m-d H:i:s')]);
} else {
    http_response_code(500);
    echo json_encode(['status' => 'error', 'message' => 'Nepodařilo se zapsat soubor na disk (zkontrolujte oprávnění).']);
}
