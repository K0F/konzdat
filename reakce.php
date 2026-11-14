<?php
header('Content-Type: application/json; charset=utf-8');

$dir = __DIR__;
$file = $dir . '/reakce.json';

// Ensure file exists
if (!file_exists($file)) {
    file_put_contents($file, json_encode([], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
}

// GET request: list reactions
if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    $content = file_get_contents($file);
    echo $content ?: '[]';
    exit;
}

// POST request: add reaction
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $is_json = false;
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true);
    if ($input) {
        $is_json = true;
    } else {
        $input = $_POST;
    }

    $jmeno   = trim($input['jmeno'] ?? '');
    $odkud   = trim($input['odkud'] ?? '');
    $vzkaz   = trim($input['vzkaz'] ?? '');
    $raw_c   = trim($input['captcha'] ?? '');
    $captcha = function_exists('mb_strtolower') ? mb_strtolower($raw_c, 'UTF-8') : strtolower($raw_c);

    // Web 1.0 Captcha verification: "3 + 4 = ?" or "napište slovo: konzdat"
    $valid_captcha = in_array($captcha, ['7', 'sedm', 'sedum', 'konzdat', 'samizdat'], true);

    if (!$valid_captcha) {
        http_response_code(400);
        $err = ['status' => 'error', 'message' => 'Špatná kontrolní otázka (captcha). Zkuste to prosím znovu (např. 3 + 4 = 7).'];
        if ($is_json) {
            echo json_encode($err, JSON_UNESCAPED_UNICODE);
        } else {
            header('Location: ' . ($_SERVER['HTTP_REFERER'] ?? 'index.html') . '?chyba=captcha#reakce');
        }
        exit;
    }

    if (empty($jmeno) || empty($vzkaz)) {
        http_response_code(400);
        $err = ['status' => 'error', 'message' => 'Jméno a vzkaz nesmí být prázdné.'];
        if ($is_json) {
            echo json_encode($err, JSON_UNESCAPED_UNICODE);
        } else {
            header('Location: ' . ($_SERVER['HTTP_REFERER'] ?? 'index.html') . '?chyba=prazdne#reakce');
        }
        exit;
    }

    $sub_fn = function_exists('mb_substr') ? 'mb_substr' : 'substr';

    // Sanitize
    $entry = [
        'cas'   => date('Y-m-d H:i'),
        'jmeno' => htmlspecialchars($sub_fn($jmeno, 0, 80)),
        'odkud' => htmlspecialchars($sub_fn($odkud ?: 'Anonym', 0, 80)),
        'vzkaz' => htmlspecialchars($sub_fn($vzkaz, 0, 1000))
    ];

    // Atomic write with lock
    $fp = fopen($file, 'c+');
    if ($fp && flock($fp, LOCK_EX)) {
        $size = filesize($file);
        $content = $size > 0 ? fread($fp, $size) : '[]';
        $data = json_decode($content, true) ?: [];
        $data[] = $entry;
        ftruncate($fp, 0);
        rewind($fp);
        fwrite($fp, json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
        fflush($fp);
        flock($fp, LOCK_UN);
        fclose($fp);

        // Also duplicate to inbox for samizdat generator
        $inbox_dir = $dir . '/inbox';
        if (is_dir($inbox_dir)) {
            $draft_id = date('Ymd_His') . '_reakce_' . substr(md5($jmeno . time()), 0, 6);
            $draft_file = $inbox_dir . '/' . $draft_id . '.json';
            @file_put_contents($draft_file, json_encode([
                'id' => $draft_id,
                'created_at' => date('Y-m-d H:i:s'),
                'author' => $entry['jmeno'] . ' // ' . $entry['odkud'],
                'raw_text' => $entry['vzkaz'],
                'issue' => 'Log_' . date('y') . '_W' . date('W'),
                'rubric' => 'very_early_and_late_submissions',
                'status' => 'draft'
            ], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
        }

        if ($is_json) {
            echo json_encode(['status' => 'ok', 'message' => 'Vzkaz byl úspěšně zaznamenán. Děkujeme!'], JSON_UNESCAPED_UNICODE);
        } else {
            header('Location: ' . ($_SERVER['HTTP_REFERER'] ?? 'index.html') . '?reakce=ok#reakce');
        }
        exit;
    } else {
        http_response_code(500);
        $err = ['status' => 'error', 'message' => 'Chyba při zápisu do knihy vzkazů.'];
        if ($is_json) {
            echo json_encode($err, JSON_UNESCAPED_UNICODE);
        } else {
            header('Location: ' . ($_SERVER['HTTP_REFERER'] ?? 'index.html') . '?chyba=zapis#reakce');
        }
        exit;
    }
}
