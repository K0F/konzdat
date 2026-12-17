<?php
header('Content-Type: text/html; charset=utf-8');

$dir = __DIR__;
$active_issue = 'Log_' . date('y') . '_W' . date('W');
if (is_link($dir . '/current')) {
    $target = basename(readlink($dir . '/current'));
    if ($target) $active_issue = $target;
}
$issue_file = $dir . '/issue.html';
$index_file = $dir . '/index.html';
$active_issue_file = is_dir($dir . '/' . $active_issue)
    ? ($dir . '/' . $active_issue . '/issue.html')
    : ($dir . '/issues/' . $active_issue . '/issue.html');
$inbox_dir  = $dir . '/inbox';

if (!is_dir($inbox_dir)) {
    @mkdir($inbox_dir, 0775, true);
}

$msg = '';

function sanitize_id($title) {
    $slug = preg_replace('/[^a-zA-Z0-9]+/', '-', strtolower($title));
    $slug = trim($slug, '-');
    if (empty($slug)) $slug = "depeche";
    return date("Ymd_His") . '_' . substr($slug, 0, 24);
}

function expand_draft_text($title, $raw_text, $author) {
    $lines = array_filter(array_map('trim', explode("\n", $raw_text)));
    if (count($lines) === 1 && mb_strlen($lines[0]) > 150) {
        return [$title, $lines[0]];
    }
    $parts = [];
    foreach ($lines as $line) {
        $cleaned = preg_replace('/^[\-\*\•\d\.\)]\s*/u', '', $line);
        if (!empty($cleaned)) {
            if (!preg_match('/[\.\!\?;\…"“]$/u', $cleaned)) {
                $cleaned .= '.';
            }
            $parts[] = $cleaned;
        }
    }
    if (empty($parts)) {
        $body = "Zápisník zaznamenal jen tichou stopu bez dalších podrobností. I v nedořečeném slovu je však někdy víc skutečnosti než v celém ranním vysílání.";
    } else {
        $body = implode(' ', $parts);
    }
    return [$title, $body];
}

function insert_into_html_file($html_file, $timestamp, $heading, $author, $text) {
    if (!file_exists($html_file)) return false;
    $content = file_get_contents($html_file);
    
    $block = "\n<!-- INBOX SUBMISSION: " . htmlspecialchars($heading) . " -->\n"
           . "<div style='border-top:1px dotted #888; padding-top:4px; margin-top:4px;'>\n"
           . "<div style='font-size:7pt; font-weight:bold;'>[" . htmlspecialchars($timestamp) . "] — " . htmlspecialchars($heading) . "</div>\n"
           . "<div style='font-size:6.5pt; font-style:italic;'>Odesilatel / Místo: " . htmlspecialchars($author) . "</div>\n"
           . "<div style='font-size:7.5pt; line-height:1.25; margin-top:2px;'>" . htmlspecialchars($text) . "</div>\n"
           . "</div>\n";

    // Pokusit se vložit do XVIII. sekce depeší
    $pos = strpos($content, "XVIII. VELMI RANÉ A POZDNÍ PŘÍSPĚVKY");
    if ($pos !== false) {
        $end_box = strpos($content, "</div>\n<div class='box'", $pos);
        if ($end_box === false) {
            $end_box = strpos($content, "</div>\n<!--", $pos);
        }
        if ($end_box !== false) {
            $new_content = substr($content, 0, $end_box) . $block . substr($content, $end_box);
            file_put_contents($html_file, $new_content);
            return true;
        }
    }
    
    // Fallback: před uzavírací sloupec
    $pos_col = strpos($content, "</div> <!-- End right column -->");
    if ($pos_col === false) $pos_col = strpos($content, "</div><!-- End right column -->");
    if ($pos_col !== false) {
        $new_content = substr($content, 0, $pos_col) . "<div class='box' style='border:2px dashed #555555;'>" . $block . "</div>\n" . substr($content, $pos_col);
        file_put_contents($html_file, $new_content);
        return true;
    }
    
    return false;
}

// Zpracování akcí
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['action'])) {
    $action = $_POST['action'];
    
    // 1. ULOŽIT DRAFT NEBO INSTANTNĚ DOKONČIT
    if ($action === 'draft_save' || $action === 'draft_instant') {
        $title    = trim($_POST['title'] ?? '');
        $author   = trim($_POST['author'] ?? 'Kof // Podkroví Žižkov');
        $rubric   = trim($_POST['rubric'] ?? 'very_early_and_late_submissions');
        $raw_text = trim($_POST['raw_text'] ?? '');
        
        if (empty($title)) {
            $title = mb_substr($raw_text, 0, 30);
            if (mb_strlen($raw_text) > 30) $title .= '...';
        }
        if (empty($title)) $title = "Depeše ze schránky";
        
        $draft_id = sanitize_id($title);
        $file_path = $inbox_dir . '/' . $draft_id . '.json';
        $now_str = date('Y-m-d H:i:s');
        
        $data = [
            'id' => $draft_id,
            'created_at' => $now_str,
            'updated_at' => $now_str,
            'title' => $title,
            'author' => $author,
            'rubric' => $rubric,
            'issue' => $active_issue,
            'status' => ($action === 'draft_instant') ? 'finished' : 'pending',
            'raw_text' => $raw_text,
            'finished_heading' => '',
            'finished_text' => ''
        ];
        
        if ($action === 'draft_instant') {
            list($h, $t) = expand_draft_text($title, $raw_text, $author);
            $data['finished_heading'] = $h;
            $data['finished_text'] = $t;
            $ts = date('H:i') . ' CET // DEPEŠE ZE SCHRÁNKY';
            insert_into_html_file($issue_file, $ts, $h, $author, $t);
            insert_into_html_file($index_file, $ts, $h, $author, $t);
            if (file_exists($active_issue_file)) {
                insert_into_html_file($active_issue_file, $ts, $h, $author, $t);
                @copy($active_issue_file, dirname($active_issue_file) . '/index.html');
            }
            $msg = "⚡ Příspěvek <strong>\"" . htmlspecialchars($title) . "\"</strong> byl okamžitě autorsky dokončen a zařazen do vydání " . htmlspecialchars($active_issue) . "!";
        } else {
            $msg = "📥 Koncept <strong>\"" . htmlspecialchars($title) . "\"</strong> byl bezpečně uložen do schránky (ID: <code>$draft_id</code>). Můžete jej nechat dokončit rovnou tlačítkem níže, nebo kdykoli zadat v chatu s asistentem: <code>dodělej koncept $draft_id</code>.";
        }
        
        file_put_contents($file_path, json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
    }
    
    // 2. DOKONČIT EXISTUJÍCÍ KONCEPT ROVNOU
    elseif ($action === 'draft_finish_existing' && isset($_POST['draft_id'])) {
        $draft_id = basename($_POST['draft_id']);
        $file_path = $inbox_dir . '/' . $draft_id . '.json';
        if (file_exists($file_path)) {
            $data = json_decode(file_get_contents($file_path), true);
            list($h, $t) = expand_draft_text($data['title'], $data['raw_text'], $data['author']);
            $data['finished_heading'] = $h;
            $data['finished_text'] = $t;
            $data['status'] = 'finished';
            $data['updated_at'] = date('Y-m-d H:i:s');
            file_put_contents($file_path, json_encode($data, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE));
            
            $ts = date('H:i') . ' CET // DEPEŠE ZE SCHRÁNKY';
            insert_into_html_file($issue_file, $ts, $h, $data['author'], $t);
            insert_into_html_file($index_file, $ts, $h, $data['author'], $t);
            if (file_exists($active_issue_file)) {
                insert_into_html_file($active_issue_file, $ts, $h, $data['author'], $t);
                @copy($active_issue_file, dirname($active_issue_file) . '/index.html');
            }
            $msg = "⚡ Koncept <strong>\"" . htmlspecialchars($data['title']) . "\"</strong> byl dokončen a zařazen do čísla " . htmlspecialchars($active_issue) . "!";
        }
    }
    
    // 3. SMAZAT KONCEPT
    elseif ($action === 'draft_delete' && isset($_POST['draft_id'])) {
        $draft_id = basename($_POST['draft_id']);
        $file_path = $inbox_dir . '/' . $draft_id . '.json';
        if (file_exists($file_path)) {
            @unlink($file_path);
            $msg = "🗑 Koncept <code>$draft_id</code> byl smazán ze schránky.";
        }
    }
    
    // 4. ULOŽENÍ HTML TEXTU
    elseif ($action === 'save' && isset($_POST['html_content'])) {
        $content = $_POST['html_content'];
        if (file_exists($issue_file)) copy($issue_file, $issue_file . '.bak');
        file_put_contents($issue_file, $content);
        file_put_contents($index_file, $content);
        if (file_exists($active_issue_file)) {
            @file_put_contents($active_issue_file, $content);
            @copy($active_issue_file, dirname($active_issue_file) . '/index.html');
        }
        $msg = '✅ Vydání bylo úspěšně uloženo na disk (' . strlen($content) . ' bytů).';
    }
    
    // 5. REBUILD
    elseif ($action === 'rebuild') {
        $rebuild_script = __DIR__ . '/lib/rebuild_issue_fast.py';
        $cmd = 'python3 ' . escapeshellarg($rebuild_script) . ' ' . escapeshellarg($active_issue) . ' 2>&1';
        $output = shell_exec($cmd);
        $msg = '🔨 Rebuild čísla ' . htmlspecialchars($active_issue) . ' dokončen:<br><pre style="background:#222;color:#0f0;padding:8px;font-size:11px;">' . htmlspecialchars($output) . '</pre>';
    }

    // 6. DISTRIBUCE PDF PŘEDPLATITELŮM (MANUALLY APPROVED BY KOF)
    elseif ($action === 'dispatch_subscribers') {
        $confirm = !empty($_POST['confirm_dispatch']);
        if (!$confirm) {
            $msg = '⚠️ Distribuce nebyla potvrzena. Pro odeslání PDF předplatitelům zaškrtněte potvrzovací pole (Ruční schválení Kofem).';
        } else {
            $dispatch_script = __DIR__ . '/lib/dispatch_subscribers.py';
            $cmd = 'python3 ' . escapeshellarg($dispatch_script) . ' --issue ' . escapeshellarg($active_issue) . ' --approve 2>&1';
            $output = shell_exec($cmd);
            $msg = '📬 Distribuce PDF předplatitelům dokončena:<br><pre style="background:#111;color:#38bdf8;padding:10px;font-size:11px;border:1px solid #444;">' . htmlspecialchars($output) . '</pre>';
        }
    }
}

// Načtení všech draftů z inboxu
$draft_files = glob($inbox_dir . '/*.json');
$drafts = [];
if ($draft_files) {
    rsort($draft_files);
    foreach ($draft_files as $df) {
        $d = json_decode(file_get_contents($df), true);
        if ($d) $drafts[] = $d;
    }
}

$current_html = file_exists($issue_file) ? file_get_contents($issue_file) : '';
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>KONZDAT // REDAKČNÍ A SAZEČSKÝ PULT</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: 'IBM Plex Mono', 'Courier New', Courier, monospace;
            background: #dcdcdc;
            color: #555555;
            margin: 0;
            padding: 16px;
            font-size: 13px;
            line-height: 1.45;
        }
        .header {
            border: 3px solid #555555;
            padding: 14px;
            margin-bottom: 16px;
            background: #e3e3e3;
            box-shadow: 4px 4px 0px #555555;
        }
        h1 {
            font-size: 18px;
            margin: 0 0 4px 0;
            letter-spacing: 1px;
            text-transform: uppercase;
            color: #555555;
        }
        .nav {
            margin-top: 10px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        .nav a, .btn {
            color: #555555;
            background: #e3e3e3;
            border: 1px solid #555555;
            padding: 6px 12px;
            text-decoration: none;
            font-weight: bold;
            cursor: pointer;
            font-family: inherit;
            font-size: 11px;
            display: inline-block;
        }
        .nav a:hover, .btn:hover {
            background: #555555;
            color: #e3e3e3;
        }
        .btn-green {
            background: #4a7c59;
            border-color: #386145;
            color: #fff;
        }
        .btn-green:hover {
            background: #386145;
            color: #fff;
        }
        .btn-yellow {
            background: #d4a373;
            border-color: #bc8a5f;
            color: #000;
        }
        .btn-yellow:hover {
            background: #bc8a5f;
            color: #000;
        }
        .btn-red {
            background: #9b2226;
            border-color: #7d1c1f;
            color: #fff;
        }
        .btn-red:hover {
            background: #7d1c1f;
            color: #fff;
        }
        .alert {
            padding: 10px 14px;
            background: #e3e3e3;
            border-left: 5px solid #4a7c59;
            border-right: 1px solid #555555;
            border-top: 1px solid #555555;
            border-bottom: 1px solid #555555;
            margin-bottom: 16px;
            color: #555555;
        }
        .card {
            border: 2px solid #555555;
            padding: 14px;
            margin-bottom: 16px;
            background: #e3e3e3;
            box-shadow: 3px 3px 0px #555555;
        }
        .card h2 {
            font-size: 14px;
            text-transform: uppercase;
            border-bottom: 1px solid #555555;
            padding-bottom: 4px;
            margin-top: 0;
            color: #555555;
            letter-spacing: 0.5px;
        }
        .form-row {
            margin-bottom: 10px;
        }
        .form-row label {
            display: block;
            font-size: 11px;
            font-weight: bold;
            margin-bottom: 3px;
            color: #555555;
            text-transform: uppercase;
        }
        input[type="text"], select, textarea {
            width: 100%;
            background: #dedede;
            color: #555555;
            border: 1px solid #555555;
            padding: 8px;
            font-family: 'IBM Plex Mono', monospace;
            font-size: 12px;
            box-sizing: border-box;
        }
        input[type="text"]:focus, select:focus, textarea:focus {
            border-color: #333333;
            outline: none;
        }
        textarea.raw-input {
            height: 120px;
            resize: vertical;
        }
        .draft-card {
            border: 1px solid #555555;
            background: #dedede;
            padding: 10px;
            margin-bottom: 10px;
            position: relative;
        }
        .badge {
            display: inline-block;
            font-size: 9px;
            font-weight: bold;
            padding: 2px 6px;
            text-transform: uppercase;
            border: 1px solid #555555;
        }
        .badge-pending {
            background: #d4a373;
            color: #000;
        }
        .badge-finished {
            background: #4a7c59;
            color: #fff;
        }
        .iframe-container {
            width: 100%;
            height: 600px;
            border: 1px solid #555555;
            background: #e3e3e3;
            margin-top: 8px;
        }
        iframe {
            width: 100%;
            height: 100%;
            border: none;
        }
    </style>
</head>
<body>

    <div class="header">
        <h1>KONZDAT (CONZINE) — REDAKČNÍ &amp; KOLABORAČNÍ PULT // <?= htmlspecialchars($active_issue) ?></h1>
        <div>Otevřená dílna pro přátele, čtenáře a spolupracovníky: pošlete námět na článek, surovou depeši z terénu, inzerát z budoucnosti nebo recept. Uzávěrka každého čísla: <strong>neděle ve 20:00 CET</strong> (cyklus Po–Ne, POSIX %W).</div>
        <div class="nav">
            <a href="issue.html" target="_blank">🌐 Aktuální vydání (<?= htmlspecialchars($active_issue) ?>)</a>
            <a href="clanky/cislo.php" target="_blank" style="background:#004d40; color:#fff; font-weight:bold;">⭐ Články v čísle (<?= htmlspecialchars($active_issue) ?>)</a>
            <a href="clanky/" target="_blank">🗳️ Katalog traktátů &amp; [APPROVED]</a>
            <a href="perex/" target="_blank">🧭 Perex (Kronika flotily)</a>
            <a href="issue.pdf" target="_blank">📄 Tiskové PDF (600 DPI)</a>
            <a href="issue.txt" target="_blank">📜 Čistý text (ASCII)</a>
            <a href="issue.md" target="_blank">📝 Markdown</a>
        </div>
    </div>

    <?php if ($msg): ?>
        <div class="alert"><?= $msg ?></div>
    <?php endif; ?>

    <!-- 1. NOVÝ PŘÍSPĚVEK (INBOX / ŠTĚRBINA U KAMEN) -->
    <div class="card">
        <h2>📭 1. ŠTĚRBINA U KAMEN // POSLAT NÁMĚT, ČLÁNEK NEBO DEPEŠI DO ZINU</h2>
        <p style="margin: 4px 0 12px 0; font-size:12px; color:#555;">
            Vypište svůj námět, hrubé odrážky, noční postřeh z ulice nebo celý text. Můžete jej buď <strong>uložit do redakční schránky</strong> (kde jej Kof &amp; neuronka v Observatoři rozpracují do 2sloupcového traktátu s 1-bitovou ilustrací), nebo jej <strong>okamžitě publikovat rovnou do aktuálního čísla <?= htmlspecialchars($active_issue) ?></strong>.
        </p>

        <form method="post" action="admin.php">
            <div style="display: flex; gap: 12px; flex-wrap: wrap;">
                <div class="form-row" style="flex: 2; min-width: 250px;">
                    <label>Název příspěvku / Námět:</label>
                    <input type="text" name="title" placeholder="Např. O ranní mlze / Námět na rozbor / Inzerát z roku 2038..." required>
                </div>
                <div class="form-row" style="flex: 1; min-width: 180px;">
                    <label>Autor / Přezdívka &amp; Místo:</label>
                    <input type="text" name="author" placeholder="Např. Kof // Vinohrady" value="Čtenář // Terén">
                </div>
                <div class="form-row" style="flex: 1; min-width: 220px;">
                    <label>Cílová rubrika:</label>
                    <select name="rubric">
                        <option value="very_early_and_late_submissions">XVIII. Depeše z terénu &amp; podněty (výchozí)</option>
                        <option value="traktat_namet">I–XVI. Námět na hlavní redakční traktát (2 strany PDF)</option>
                        <option value="lidove_noviny">IV. Fejeton / Soudnička v duchu Karla Čapka</option>
                        <option value="inzerce_budoucnost">XVI. Selling Bullshit from Future (Inzerát z budoucnosti)</option>
                        <option value="ztraty_a_nalezy">XII.D Ztráty a nálezy z rozbitého času</option>
                        <option value="web10_manifestos">V. Chvála starého železa, svobodných nástrojů &amp; hacků</option>
                        <option value="varime_s_cibuli">XI. Vaříme s cibulí &amp; Kuchyňská alchymie</option>
                        <option value="drkota_plot">✒️ Vzkaz k vykreslení na V-plotteru Drkota (bazina)</option>
                    </select>
                </div>
            </div>

            <div class="form-row">
                <label>Text příspěvku / námět / odrážky / odkazy:</label>
                <textarea name="raw_text" class="raw-input" placeholder="Sem napište svůj námět, postřeh, surové odrážky nebo hotový text. Pojďme to trochu rozbít..." required></textarea>
            </div>

            <div style="display: flex; gap: 12px; flex-wrap: wrap; margin-top: 10px;">
                <button type="submit" name="action" value="draft_save" class="btn btn-yellow" style="font-size:12px; padding:8px 14px;">
                    📥 ULOŽIT NÁMĚT DO SCHRÁNKY REDAKCE (PRO PÁTEČNÍ VYDÁNÍ)
                </button>
                <button type="submit" name="action" value="draft_instant" class="btn btn-green" style="font-size:12px; padding:8px 14px;">
                    ⚡ ROVNOU DOKONČIT A ZAŘADIT DO ČÍSLA <?= htmlspecialchars($active_issue) ?>
                </button>
            </div>
        </form>
    </div>

    <!-- 2. PŘEHLED SCHRÁNKY (ČEKAJÍCÍ A HOTOVÉ DRAFTY) -->
    <div class="card">
        <h2>📋 2. PŘEHLED SCHRÁNKY // INBOX (<?= count($drafts) ?> KONCEPTŮ)</h2>
        <p style="margin: 4px 0 12px 0; font-size:11px; color:#666;">
            💡 <strong>Jak nechat koncept dopracovat asistentem:</strong> Stačí kdykoli v chatu napsat: <code>dodělej koncept [ID]</code> (např. <em>„dodělej ten příspěvek o mlze ve stylu Čapka“</em>). Asistent si jej načte ze schránky, literárně dopracuje a zkompiluje do celého vydání včetně PDF.
        </p>

        <?php if (empty($drafts)): ?>
            <div style="color: #777; font-style: italic; padding: 10px 0;">Schránka je prázdná. Žádné čekající ani dokončené koncepty.</div>
        <?php else: ?>
            <?php foreach ($drafts as $d): ?>
                <div class="draft-card" style="border-left: 4px solid <?= ($d['status'] === 'finished') ? '#4a7c59' : '#d4a373' ?>;">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px;">
                        <div>
                            <span class="badge <?= ($d['status'] === 'finished') ? 'badge-finished' : 'badge-pending' ?>">
                                <?= ($d['status'] === 'finished') ? '✓ HOTOVO // ZAŘAZENO' : '⏳ ČEKÁ NA DOPRACOVÁNÍ' ?>
                            </span>
                            <strong style="font-size: 13px; margin-left: 6px;"><?= htmlspecialchars($d['title']) ?></strong>
                            <span style="font-size: 11px; color: #777; margin-left: 6px;">(ID: <code><?= htmlspecialchars($d['id']) ?></code> | <?= htmlspecialchars($d['created_at']) ?>)</span>
                        </div>
                        <div style="display: flex; gap: 6px;">
                            <?php if ($d['status'] !== 'finished'): ?>
                                <form method="post" action="admin.php" style="display:inline;">
                                    <input type="hidden" name="action" value="draft_finish_existing">
                                    <input type="hidden" name="draft_id" value="<?= htmlspecialchars($d['id']) ?>">
                                    <button type="submit" class="btn btn-green" style="padding: 3px 8px; font-size: 10px;">⚡ Dokončit rovnou</button>
                                </form>
                            <?php endif; ?>
                            <form method="post" action="admin.php" style="display:inline;" onsubmit="return confirm('Opravdu smazat koncept <?= htmlspecialchars($d['id']) ?>?');">
                                <input type="hidden" name="action" value="draft_delete">
                                <input type="hidden" name="draft_id" value="<?= htmlspecialchars($d['id']) ?>">
                                <button type="submit" class="btn btn-red" style="padding: 3px 8px; font-size: 10px;">✕ Smazat</button>
                            </form>
                        </div>
                    </div>

                    <div style="font-size: 11px; color: #666; margin-top: 6px;">
                        <strong>Odesilatel:</strong> <?= htmlspecialchars($d['author']) ?> | <strong>Rubrika:</strong> <?= htmlspecialchars($d['rubric']) ?>
                    </div>

                    <div style="margin-top: 6px; background: #e3e3e3; padding: 8px; border: 1px dashed #555555; font-size: 11.5px;">
                        <span style="color: #8a6240; font-size: 10px; font-weight: bold;">[SUROVÝ TEXT // NÁPAD]:</span><br>
                        <?= nl2br(htmlspecialchars($d['raw_text'])) ?>
                    </div>

                    <?php if (!empty($d['finished_text'])): ?>
                        <div style="margin-top: 6px; background: #e3e3e3; padding: 8px; border: 1px solid #4a7c59; font-size: 11.5px; color: #2e5339;">
                            <span style="color: #386145; font-size: 10px; font-weight: bold;">[DOKONČENÉ ZNĚNÍ V ČÍSLE]:</span><br>
                            <strong><?= htmlspecialchars($d['finished_heading']) ?></strong><br>
                            <?= nl2br(htmlspecialchars($d['finished_text'])) ?>
                        </div>
                    <?php endif; ?>
                </div>
            <?php endforeach; ?>
        <?php endif; ?>
    </div>

    <!-- 3. PŘEDPLATITELÉ & DISTRIBUCE PDF (SUBSCRIBERS) -->
    <?php
    $sub_file = __DIR__ . '/subscribers.json';
    $subs = file_exists($sub_file) ? json_decode(file_get_contents($sub_file), true) : [];
    $active_subs = is_array($subs) ? array_filter($subs, function($s){ return !empty($s['active']); }) : [];
    
    // Check PDF status
    $pdf_candidates = [
        $dir . '/' . $active_issue . '/issue.pdf',
        $dir . '/issues/' . $active_issue . '/issue.pdf',
        $dir . '/latest.pdf',
        $dir . '/issue.pdf'
    ];
    $found_pdf = null;
    foreach ($pdf_candidates as $c) {
        if (file_exists($c)) { $found_pdf = $c; break; }
    }
    $pdf_info = $found_pdf ? ('Velikost: ' . round(filesize($found_pdf)/(1024*1024), 2) . ' MB | Upraveno: ' . date('Y-m-d H:i:s', filemtime($found_pdf))) : 'Nenalezeno (nejprve proveďte sestavení / rebuild)';
    ?>
    <div class="card" style="border-left: 6px solid #831843;">
        <h2>📬 3. PŘEDPLATITELÉ &amp; DISTRIBUCE PDF // SUBSCRIBERS (<?= count($active_subs) ?> AKTIVNÍCH)</h2>
        <p style="margin: 4px 0 10px 0; font-size:12px; color:#555;">
            Čtenáři přihlášení k odběru tiskového vydání Samizdatu v PDF (600 DPI monochrome XeLaTeX). Podle redakční doktríny je odeslání podmíněno <strong>výslovným ručním schválením Kofem</strong>.
        </p>

        <div style="background:#dedede; border:1px solid #555; padding:8px; margin-bottom:10px; font-size:11px;">
            <strong>Tiskový arch PDF (<?= htmlspecialchars($active_issue) ?>):</strong> <?= $found_pdf ? ('<code>' . htmlspecialchars(basename(dirname($found_pdf)) . '/' . basename($found_pdf)) . '</code> (' . $pdf_info . ')') : '<span style="color:#b91c1c; font-weight:bold;">PDF zatím neexistuje</span>' ?>
            <br>
            <strong>Aktivní předplatitelé (<?= count($active_subs) ?>):</strong>
            <?php if (empty($active_subs)): ?>
                <em>Zatím žádní přihlášení odběratelé.</em>
            <?php else: ?>
                <ul style="margin:4px 0 0 16px; padding:0;">
                <?php foreach ($active_subs as $as): ?>
                    <li><code><?= htmlspecialchars($as['email'] ?? '') ?></code> <span style="font-size:10px; color:#666;">(přihlášeno: <?= htmlspecialchars($as['subscribed_at'] ?? '') ?>)</span></li>
                <?php endforeach; ?>
                </ul>
            <?php endif; ?>
        </div>

        <form method="POST" style="margin-top:8px;">
            <input type="hidden" name="action" value="dispatch_subscribers">
            <label style="display:inline-flex; align-items:center; gap:6px; font-size:12px; font-weight:bold; cursor:pointer; margin-bottom:8px;">
                <input type="checkbox" name="confirm_dispatch" value="1" required>
                <span>Potvrzuji ruční schválení Kofem pro odeslání PDF vydání <?= htmlspecialchars($active_issue) ?> všem předplatitelům</span>
            </label>
            <div>
                <button type="submit" class="btn btn-primary" style="background:#831843; border-color:#831843; color:#fff;" <?= (!$found_pdf || empty($active_subs)) ? 'disabled' : '' ?>>
                    🚀 SCHVÁLIT A ODESLAT PDF PŘEDPLATITELŮM (<?= count($active_subs) ?>)
                </button>
            </div>
        </form>
    </div>

    <!-- 4. ŽIVÝ NÁHLED A RUČNÍ PROČIŠTĚNÍ -->
    <div class="card">
        <h2>👁 4. ŽIVÝ NÁHLED A RUČNÍ MAZÁNÍ (INLINE EDITOR)</h2>
        <p style="margin: 4px 0 8px 0; font-size:11px; color:#555;">
            V náhledu níže stiskněte <strong>Alt+E</strong> (nebo tlačítko <em>✏️ REŽIM ÚPRAV</em> v dolní liště), klikejte myší na libovolný text a mažte. Tlačítkem <em>[💾 ULOŽIT NA SERVER]</em> (Ctrl+S) změny propíšete na disk.
        </p>
        <div class="iframe-container">
            <iframe src="issue.html" id="preview-frame"></iframe>
        </div>
    </div>

    <!-- 4. PŘÍMÝ KÓD HTML (PRO VYŘEZÁNÍ BALASTU RUČNĚ) -->
    <div class="card">
        <h2>📝 4. PŘÍMÝ KÓD HTML (PRO RYCHLÉ VYMAZÁNÍ CELÝCH BLOKŮ)</h2>
        <form method="post" action="admin.php">
            <input type="hidden" name="action" value="save">
            <textarea name="html_content" style="height: 350px; font-size: 11px;"><?= htmlspecialchars($current_html) ?></textarea>
            <div style="margin-top: 8px; display: flex; gap: 10px;">
                <button type="submit" class="btn btn-green">💾 ULOŽIT ZMĚNY HTML NA SERVER</button>
                <button type="button" class="btn" onclick="location.reload()">↺ OBNOVIT</button>
            </div>
        </form>
    </div>

    <!-- 5. GENERÁTOR -->
    <div class="card">
        <h2>🔨 5. PŘESTAVBA GENERÁTOREM (<?= htmlspecialchars($active_issue) ?>)</h2>
        <form method="post" action="admin.php" onsubmit="return confirm('Přestavět celé číslo <?= htmlspecialchars($active_issue) ?>? Tím se znovuvygenerují texty ze zdrojových skriptů.');">
            <input type="hidden" name="action" value="rebuild">
            <button type="submit" class="btn btn-red">🔨 ZNOVU PŘESTAVĚT VYDÁNÍ <?= htmlspecialchars($active_issue) ?></button>
        </form>
    </div>

</body>
</html>
