<?php
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store, no-cache, must-revalidate');

$dir = __DIR__;
$sub_file = $dir . '/subscribers.json';

// Initialize file if not exists
if (!file_exists($sub_file)) {
    @file_put_contents($sub_file, json_encode([], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
    @chmod($sub_file, 0664);
}

function load_subscribers($file) {
    if (!file_exists($file)) return [];
    $data = @file_get_contents($file);
    $arr = json_decode($data, true);
    return is_array($arr) ? $arr : [];
}

function save_subscribers($file, $subscribers) {
    return @file_put_contents($file, json_encode($subscribers, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE), LOCK_EX);
}

if ($_SERVER['REQUEST_METHOD'] === 'GET') {
    $subs = load_subscribers($sub_file);
    $active = array_filter($subs, function($s) { return !empty($s['active']); });
    
    // Full list allowed only from localhost / private LAN / fleet VPN
    $remote = $_SERVER['REMOTE_ADDR'] ?? '';
    $isLocal = ($remote === '127.0.0.1' || $remote === '::1' || strpos($remote, '192.168.1.') === 0 || strpos($remote, '10.39.10.') === 0);
    $isAdmin = $isLocal && isset($_GET['list']) && $_GET['list'] === '1';
    if ($isAdmin) {
        echo json_encode([
            'status' => 'ok',
            'count' => count($active),
            'total' => count($subs),
            'subscribers' => array_values($subs)
        ], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE);
    } else {
        echo json_encode([
            'status' => 'ok',
            'count' => count($active)
        ], JSON_UNESCAPED_UNICODE);
    }
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $raw = file_get_contents('php://input');
    $input = json_decode($raw, true);
    if (!is_array($input)) {
        $input = $_POST;
    }

    $email = isset($input['email']) ? trim(strtolower($input['email'])) : '';

    if (empty($email) || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
        http_response_code(400);
        echo json_encode(['status' => 'error', 'message' => 'Zadejte prosím platnou e-mailovou adresu.'], JSON_UNESCAPED_UNICODE);
        exit;
    }

    $subs = load_subscribers($sub_file);
    $found = false;
    $reactivated = false;

    foreach ($subs as &$s) {
        if (isset($s['email']) && strtolower($s['email']) === $email) {
            $found = true;
            if (empty($s['active'])) {
                $s['active'] = true;
                $s['reactivated_at'] = date('Y-m-d H:i:s');
                $reactivated = true;
            }
            break;
        }
    }

    if (!$found) {
        $subs[] = [
            'email' => $email,
            'subscribed_at' => date('Y-m-d H:i:s'),
            'active' => true,
            'source' => isset($input['source']) ? substr(trim($input['source']), 0, 32) : 'web'
        ];
    }

    save_subscribers($sub_file, $subs);

    $msg = $found && !$reactivated 
        ? 'Tento e-mail již v seznamu odběratelů je. Každé nové číslo obdržíte v PDF.' 
        : 'Děkujeme! Váš e-mail byl úspěšně zařazen k odběru tiskového PDF Samizdatu.';

    echo json_encode([
        'status' => 'ok',
        'message' => $msg,
        'email' => $email,
        'active_count' => count(array_filter($subs, function($x) { return !empty($x['active']); }))
    ], JSON_UNESCAPED_UNICODE);
    exit;
}
