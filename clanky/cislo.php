<?php
header('Content-Type: text/html; charset=utf-8');

$dir = dirname(__DIR__);
$clanky_dir = __DIR__;
$app_file = $clanky_dir . '/approved.json';

function get_upcoming_issue_info() {
    $dt = new DateTime("now", new DateTimeZone("Europe/Prague"));
    // Jednotný POSIX %W kalendář (pondělí–neděle); uzávěrka každou neděli ve 20:00 CET.
    $z = (int)$dt->format('z');    // 0..365
    $wday = (int)$dt->format('N'); // 1 (Mon) - 7 (Sun)
    $week = intdiv($z + 7 - $wday, 7);
    $year = (int)$dt->format('y');
    return [
        'week' => $week,
        'year' => $year,
        'tag' => 'W' . $week,
        'log_code' => sprintf('Log_%02d_W%02d', $year, $week)
    ];
}

$upcoming = get_upcoming_issue_info();
$target_issue = isset($_GET['issue']) && trim($_GET['issue']) !== '' ? trim($_GET['issue']) : $upcoming['log_code'];
if (strpos($target_issue, 'Log_') !== 0 && preg_match('/^W\d+$/i', $target_issue)) {
    $target_issue = sprintf('Log_%02d_%s', $upcoming['year'], strtoupper($target_issue));
}

// Load approved map
$approved_map = [];
if (file_exists($app_file)) {
    $decoded = json_decode(file_get_contents($app_file), true);
    if (is_array($decoded)) {
        $approved_map = $decoded;
    }
}

// Scan articles
$articles = [];
$dirs = glob($clanky_dir . '/[0-9][0-9]_*');
natsort($dirs);

foreach ($dirs as $d) {
    if (!is_dir($d)) continue;
    $slug = basename($d);
    if (strpos($slug, '00_') === 0) continue;

    $val = isset($approved_map[$slug]) ? $approved_map[$slug] : false;
    $is_in_issue = false;

    if ($val === true && $target_issue === $upcoming['log_code']) {
        $is_in_issue = true;
    } elseif (is_string($val) && $val !== '') {
        $norm_val = (strpos($val, 'Log_') !== 0 && preg_match('/^W\d+$/i', $val))
            ? sprintf('Log_%02d_%s', $upcoming['year'], strtoupper($val))
            : $val;
        if ($norm_val === $target_issue) {
            $is_in_issue = true;
        }
    }

    if (!$is_in_issue) continue;

    // Read clanek.md metadata
    $title = $slug;
    $subtitle = '';
    $word_count = 0;
    $md_file = $d . '/clanek.md';
    if (file_exists($md_file)) {
        $lines = file($md_file, FILE_IGNORE_NEW_LINES);
        foreach ($lines as $line) {
            $tline = trim($line);
            if (strpos($tline, '# ') === 0 && $title === $slug) {
                $title = trim(substr($tline, 2));
            } elseif (strpos($tline, '> *') === 0 && empty($subtitle)) {
                $subtitle = trim(trim($tline, '> * '));
            }
        }
        $raw_md = file_get_contents($md_file);
        $word_count = str_word_count(strip_tags($raw_md));
    }

    $has_pdf = file_exists($d . '/clanek.pdf');
    $has_html = file_exists($d . '/clanek.html') || file_exists($d . '/index.html');
    $has_txt = file_exists($d . '/clanek.txt');

    $articles[] = [
        'slug' => $slug,
        'title' => $title,
        'subtitle' => $subtitle,
        'words' => $word_count,
        'has_pdf' => $has_pdf,
        'has_html' => $has_html,
        'has_txt' => $has_txt
    ];
}

$total_articles = count($articles);
?>
<!DOCTYPE html>
<html lang="cs">
<head>
    <meta charset="utf-8">
    <title>ČLÁNKY ZAŘAZENÉ DO ČÍSLA <?php echo htmlspecialchars($target_issue); ?> // THE OBSERVATOŘ KONZDAT</title>
    <style>
        body {
            background: #e3e3e3;
            color: #222;
            font-family: "IBM Plex Mono", monospace;
            max-width: 940px;
            margin: 0 auto;
            padding: 28px 20px;
        }
        header {
            border-top: 3px solid #222;
            border-bottom: 2px solid #222;
            padding: 14px 0;
            text-align: center;
            margin-bottom: 20px;
        }
        h1 { font-size: 18pt; margin: 0 0 6px 0; }
        .lead { font-size: 9pt; margin: 0; color: #333; }
        .top-nav {
            background: #d4d4d4;
            border: 1px solid #444;
            padding: 8px 12px;
            margin-bottom: 18px;
            font-size: 8.5pt;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }
        .top-nav a { color: #111; font-weight: bold; text-decoration: none; }
        .top-nav a:hover { text-decoration: underline; }
        .badge-issue {
            background: #004d40;
            color: #fff;
            padding: 2px 8px;
            font-weight: bold;
        }
        .issue-selector {
            display: flex;
            gap: 6px;
            margin-bottom: 18px;
            align-items: center;
            font-size: 8.5pt;
        }
        .issue-tab {
            padding: 4px 10px;
            background: #d8d8d8;
            border: 1px solid #666;
            text-decoration: none;
            color: #222;
            font-weight: bold;
        }
        .issue-tab.active {
            background: #004d40;
            color: #fff;
            border-color: #002b24;
        }
        ul.art-list { list-style: none; padding: 0; margin: 0; }
        li.art-card {
            background: #d8d8d8;
            border: 1.5px solid #444;
            padding: 16px;
            margin-bottom: 14px;
            box-shadow: 2px 2px 0px #999;
            transition: opacity 0.3s ease;
        }
        .art-header {
            display: flex;
            align-items: baseline;
            gap: 12px;
            margin-bottom: 6px;
        }
        .seq-num {
            background: #222;
            color: #fff;
            font-size: 8.5pt;
            font-weight: bold;
            padding: 2px 7px;
        }
        a.art-link {
            color: #111;
            font-weight: bold;
            font-size: 11pt;
            text-decoration: none;
        }
        a.art-link:hover { text-decoration: underline; }
        p.art-desc {
            font-family: "Linux Libertine O", Georgia, serif;
            font-style: italic;
            font-size: 10.5pt;
            margin: 6px 0 12px 0;
            color: #2a2a2a;
            line-height: 1.35;
        }
        .card-footer {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
            border-top: 1px dashed #888;
            padding-top: 10px;
            margin-top: 8px;
        }
        .formats { display: flex; gap: 6px; flex-wrap: wrap; }
        .fmt-btn {
            font-family: "IBM Plex Mono", monospace;
            font-size: 8pt;
            padding: 3px 8px;
            text-decoration: none;
            border: 1px solid #444;
            color: #222;
            background: #eee;
            cursor: pointer;
        }
        .fmt-btn.pdf { background: #222; color: #fff; border-color: #000; }
        .fmt-btn:hover { background: #000; color: #fff; }
        .action-btns { display: flex; gap: 6px; }
        .btn-unapprove {
            background: #fff;
            color: #a00;
            border: 1.5px solid #a00;
            font-weight: bold;
            font-size: 8pt;
            padding: 3px 8px;
            cursor: pointer;
        }
        .btn-unapprove:hover { background: #a00; color: #fff; }
        .btn-delete {
            background: #800;
            color: #fff;
            border: 1.5px solid #500;
            font-weight: bold;
            font-size: 8pt;
            padding: 3px 8px;
            cursor: pointer;
        }
        .btn-delete:hover { background: #b00; }
        .empty-box {
            background: #e0d8d8;
            border: 2px dashed #888;
            padding: 30px;
            text-align: center;
            margin: 20px 0;
        }
        footer {
            margin-top: 28px;
            border-top: 2px solid #444;
            padding-top: 10px;
            text-align: center;
            font-size: 8.5pt;
        }
    </style>
</head>
<body>
    <div class="top-nav">
        <a href="/konzdat/clanky/">[← Zpět na celý katalog všech traktátů]</a>
        <span>POČET ČLÁNKŮ V ČÍSLE: <b class="badge-issue" id="art-count"><?php echo $total_articles; ?></b></span>
        <a href="/konzdat/issues/<?php echo htmlspecialchars($target_issue); ?>/">[Otevřít broadsheet <?php echo htmlspecialchars($target_issue); ?> →]</a>
    </div>

    <div class="issue-selector">
        <span>VYBRAT VYDÁNÍ:</span>
        <?php
        $avail_issues = [$upcoming['log_code']];
        foreach (glob($dir . '/issues/Log_[0-9][0-9]_W[0-9][0-9]') ?: [] as $id_path) {
            if (is_dir($id_path)) {
                $b = basename($id_path);
                if (!in_array($b, $avail_issues, true) && $b <= $upcoming['log_code']) {
                    $avail_issues[] = $b;
                }
            }
        }
        rsort($avail_issues);
        foreach ($avail_issues as $ic):
            $lbl = ($ic === $upcoming['log_code']) ? "$ic (Současné)" : "$ic (Archiv)";
        ?>
            <a href="?issue=<?php echo urlencode($ic); ?>" class="issue-tab <?php echo $target_issue === $ic ? 'active' : ''; ?>"><?php echo htmlspecialchars($lbl); ?></a>
        <?php endforeach; ?>
    </div>

    <header>
        <h1>THE OBSERVATOŘ KONZDAT // ČLÁNKY PRO VYDÁNÍ <?php echo htmlspecialchars($target_issue); ?></h1>
        <p class="lead">TATO STRÁNKA ZOBRAZUJE POUZE TRAKTÁTY SCHVÁLENÉ PRO TOHLE KONKRÉTNÍ ČÍSLO. ČLÁNKY SE MEZI ČÍSLY NEOPAKUJÍ.</p>
    </header>

    <?php if ($total_articles === 0): ?>
        <div class="empty-box">
            <h3>V tomto čísle (<?php echo htmlspecialchars($target_issue); ?>) zatím nejsou žádné traktáty.</h3>
            <p>Otevřete katalog článků a klikněte na tlačítko <b>[☐ APPROVE DO ČÍSLA]</b> u článků, které chcete do tohoto vydání zařadit.</p>
            <p><a href="/konzdat/clanky/" style="display:inline-block; margin-top:10px; background:#004d40; color:#fff; padding:6px 14px; text-decoration:none; font-weight:bold;">→ Přejít do katalogu traktátů</a></p>
        </div>
    <?php else: ?>
        <ul class="art-list" id="articles-container">
            <?php foreach ($articles as $idx => $art): ?>
                <?php
                $seq_label = sprintf('%02d / %02d', $idx + 1, $total_articles);
                $slug = $art['slug'];
                ?>
                <li class="art-card" id="card-<?php echo htmlspecialchars($slug); ?>">
                    <div class="art-header">
                        <span class="seq-num"><?php echo $seq_label; ?></span>
                        <a href="<?php echo htmlspecialchars($slug); ?>/" class="art-link"><?php echo htmlspecialchars($art['title']); ?></a>
                    </div>
                    <?php if (!empty($art['subtitle'])): ?>
                        <p class="art-desc"><?php echo htmlspecialchars($art['subtitle']); ?></p>
                    <?php endif; ?>
                    <div class="card-footer">
                        <div class="formats">
                            <?php if ($art['has_html']): ?>
                                <a href="<?php echo htmlspecialchars($slug); ?>/clanek.html" class="fmt-btn html">Číst HTML</a>
                            <?php endif; ?>
                            <?php if ($art['has_pdf']): ?>
                                <a href="<?php echo htmlspecialchars($slug); ?>/clanek.pdf" class="fmt-btn pdf">PDF (600 DPI)</a>
                            <?php endif; ?>
                            <a href="<?php echo htmlspecialchars($slug); ?>/clanek.md" class="fmt-btn md">Markdown</a>
                            <?php if ($art['has_txt']): ?>
                                <a href="<?php echo htmlspecialchars($slug); ?>/clanek.txt" class="fmt-btn txt">ASCII</a>
                            <?php endif; ?>
                        </div>
                        <div class="action-btns">
                            <button type="button" class="btn-unapprove" onclick="unapproveArticle('<?php echo htmlspecialchars($slug); ?>')">✕ Vyřadit z čísla</button>
                            <button type="button" class="btn-delete" onclick="deleteArticle('<?php echo htmlspecialchars($slug); ?>')">🗑 Smazat článek</button>
                        </div>
                    </div>
                </li>
            <?php endforeach; ?>
        </ul>
    <?php endif; ?>

    <footer>
        THE OBSERVATOŘ KONZDAT // COPYLEFT CC0 1.0 UNIVERSAL // ANTI-COPYRIGHT // --τέχνη &amp; kof
    </footer>

    <script>
    function unapproveArticle(slug) {
        if (!confirm('Opravdu chcete článek "' + slug + '" vyřadit z vydání <?php echo htmlspecialchars($target_issue); ?>?')) return;
        fetch('/konzdat/approve.php', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({slug: slug, approved: false})
        })
        .then(function(r) { return r.json(); })
        .then(function(data) {
            if (data && data.status === 'ok') {
                var card = document.getElementById('card-' + slug);
                if (card) {
                    card.style.opacity = '0';
                    setTimeout(function() { card.remove(); updateCount(); }, 300);
                }
            } else {
                alert('Chyba: ' + (data && data.message ? data.message : 'neznámá'));
            }
        })
        .catch(function(err) { alert('Chyba spojení: ' + err); });
    }

    function deleteArticle(slug) {
        if (!confirm('VAROVÁNÍ: Opravdu chcete článek "' + slug + '" kompletně smazat a přesunout do koše (.trash)?')) return;
        fetch('/konzdat/delete_clanek.php', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({slug: slug})
        })
        .then(function(r) { return r.json(); })
        .then(function(data) {
            if (data && data.status === 'ok') {
                var card = document.getElementById('card-' + slug);
                if (card) {
                    card.style.opacity = '0';
                    setTimeout(function() { card.remove(); updateCount(); }, 300);
                }
                alert(data.message);
            } else {
                alert('Chyba: ' + (data && data.message ? data.message : 'neznámá'));
            }
        })
        .catch(function(err) { alert('Chyba spojení: ' + err); });
    }

    function updateCount() {
        var cards = document.querySelectorAll('li.art-card');
        var cntEl = document.getElementById('art-count');
        if (cntEl) cntEl.textContent = cards.length;
        if (cards.length === 0) {
            location.reload();
        }
    }
    </script>
</body>
</html>
