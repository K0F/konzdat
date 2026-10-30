<?php
header('Content-Type: text/html; charset=utf-8');

$dir = __DIR__;
$issue_file = $dir . '/issue.html';
$msg = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (isset($_POST['action'])) {
        if ($_POST['action'] === 'save' && isset($_POST['html_content'])) {
            $content = $_POST['html_content'];
            if (file_exists($issue_file)) {
                copy($issue_file, $issue_file . '.bak');
            }
            file_put_contents($issue_file, $content);
            file_put_contents($dir . '/index.html', $content);
            if (is_dir($dir . '/W44')) {
                @file_put_contents($dir . '/W44/issue.html', $content);
            }
            $msg = '✅ Vydání bylo úspěšně uloženo na disk (' . strlen($content) . ' bytů).';
        } elseif ($_POST['action'] === 'rebuild') {
            $cmd = 'python3 /home/kof/src/konzdat/bin/samizdat build W44 2>&1';
            $output = shell_exec($cmd);
            $msg = '🔨 Rebuild dokončen:<br><pre style="background:#222;color:#0f0;padding:8px;font-size:11px;">' . htmlspecialchars($output) . '</pre>';
        }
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
            background: #111;
            color: #eee;
            margin: 0;
            padding: 20px;
            font-size: 13px;
            line-height: 1.5;
        }
        .header {
            border: 3px solid #eee;
            padding: 16px;
            margin-bottom: 20px;
            background: #000;
            box-shadow: 4px 4px 0px #444;
        }
        h1 {
            font-size: 20px;
            margin: 0 0 6px 0;
            letter-spacing: 1px;
            text-transform: uppercase;
        }
        .nav {
            margin-top: 10px;
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }
        .nav a, .btn {
            color: #fff;
            background: #222;
            border: 1px solid #777;
            padding: 6px 12px;
            text-decoration: none;
            font-weight: bold;
            cursor: pointer;
            font-family: inherit;
        }
        .nav a:hover, .btn:hover {
            background: #eee;
            color: #000;
        }
        .btn-green {
            background: #2e7d32;
            border-color: #4caf50;
        }
        .btn-red {
            background: #c62828;
            border-color: #ef5350;
        }
        .alert {
            padding: 10px 14px;
            background: #1b5e20;
            border: 1px solid #4caf50;
            margin-bottom: 20px;
        }
        .card {
            border: 2px solid #555;
            padding: 16px;
            margin-bottom: 20px;
            background: #1a1a1a;
        }
        textarea {
            width: 100%;
            height: 500px;
            background: #0a0a0a;
            color: #dcdcdc;
            border: 1px solid #444;
            padding: 12px;
            font-family: 'IBM Plex Mono', monospace;
            font-size: 12px;
            line-height: 1.4;
            box-sizing: border-box;
            resize: vertical;
        }
        .iframe-container {
            width: 100%;
            height: 650px;
            border: 2px solid #555;
            background: #fff;
            margin-top: 10px;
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
        <h1>KONZDAT — REDAKČNÍ PULT // RUČNÍ EDITACE A PROČIŠTĚNÍ</h1>
        <div>Systém přímé správy tiskového a webového archu. Můžete mazat balast přímo na stránce nebo v editoru níže.</div>
        <div class="nav">
            <a href="issue.html" target="_blank">🌐 Otevřít webové vydání (issue.html)</a>
            <a href="issue.pdf" target="_blank">📄 Stáhnout tiskové PDF</a>
            <a href="issue.txt" target="_blank">📜 Čistý text (ASCII)</a>
            <a href="issue.md" target="_blank">📝 Markdown</a>
            <a href="klaster.pdf" target="_blank">📚 Faksimile Klášter (1989)</a>
        </div>
    </div>

    <?php if ($msg): ?>
        <div class="alert"><?= $msg ?></div>
    <?php endif; ?>

    <div class="card">
        <h2>1. ŽIVÝ EDITOR VYDÁNÍ (PŘÍMÝ NÁHLED A MAZÁNÍ MYŠÍ)</h2>
        <p>V náhledu níže klikněte na <strong>[✏️ REŽIM ÚPRAV]</strong>, klikejte přímo na odstavce a mažte klávesou <em>Backspace / Delete</em>. Tlačítkem <em>[💾 ULOŽIT]</em> se změny okamžitě propíší na server.</p>
        <div class="iframe-container">
            <iframe src="issue.html" id="preview-frame"></iframe>
        </div>
    </div>

    <div class="card">
        <h2>2. HRUBÝ KÓD HTML (PRO RYCHLÉ VYMAZÁNÍ CELÝCH BLOKŮ)</h2>
        <form method="post" action="admin.php">
            <input type="hidden" name="action" value="save">
            <textarea name="html_content" id="html-textarea"><?= htmlspecialchars($current_html) ?></textarea>
            <div style="margin-top: 12px; display: flex; gap: 12px;">
                <button type="submit" class="btn btn-green">💾 ULOŽIT ZMĚNY NA SERVER</button>
                <button type="button" class="btn" onclick="location.reload()">↺ OBNOVIT ZE SERVERU</button>
            </div>
        </form>
    </div>

    <div class="card">
        <h2>3. GENERÁTOR A AUTOMATICKÁ PŘESTAVBA</h2>
        <p>Pokud chcete znovu vygenerovat všechny formáty (PDF, HTML, TXT, MD) podle skriptu v <code>lib/generator.py</code>:</p>
        <form method="post" action="admin.php" onsubmit="return confirm('Opravdu chcete znovu přegenerovat číslo? Tím se přepíší ruční úpravy v HTML.');">
            <input type="hidden" name="action" value="rebuild">
            <button type="submit" class="btn btn-red">🔨 ZNOVU PŘESTAVĚT CELÉ VYDÁNÍ W44</button>
        </form>
    </div>

</body>
</html>
