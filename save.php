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
$w44_file = $dir . '/W44/issue.html';

// Backup original before write
if (file_exists($issue_file)) {
    copy($issue_file, $issue_file . '.bak');
}

$saved = false;
if (file_put_contents($issue_file, $html) !== false) {
    @file_put_contents($index_file, $html);
    if (is_dir($dir . '/W44')) {
        @file_put_contents($w44_file, $html);
    }
    $saved = true;
}

if ($saved) {
    echo json_encode(['status' => 'ok', 'message' => 'Vydání bylo úspěšně uloženo na disk.', 'bytes' => strlen($html), 'time' => date('Y-m-d H:i:s')]);
} else {
    http_response_code(500);
    echo json_encode(['status' => 'error', 'message' => 'Nepodařilo se zapsat soubor na disk (zkontrolujte oprávnění).']);
}
