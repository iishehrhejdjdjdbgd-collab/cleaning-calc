<?php
/**
 * Панель управления ценами и контактами калькулятора (без БД — пишет прямо в config.json).
 * Работает на любом стандартном PHP-хостинге (Timeweb, Beget, Reg.ru, SpaceWeb и др.).
 *
 * Пароль по умолчанию: clean2026 (при экспорте через tools/export_client.py генерируется уникальный).
 */
session_start();

// SHA-256 от пароля администратора
$ADMIN_PASSWORD_HASH = '__ADMIN_HASH_PLACEHOLDER__';
if (strpos($ADMIN_PASSWORD_HASH, 'PLACEHOLDER') !== false) {
    $ADMIN_PASSWORD_HASH = hash('sha256', 'clean2026');
}

$CONFIG_FILE = __DIR__ . '/config.json';
$BACKUP_FILE = __DIR__ . '/config.backup.json';

if (empty($_SESSION['csrf_token'])) {
    $_SESSION['csrf_token'] = bin2hex(random_bytes(24));
}

$error = '';
$notice = '';

if (isset($_GET['logout'])) {
    session_destroy();
    header('Location: admin.php');
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['login_password'])) {
    $input = (string)$_POST['login_password'];
    if (hash_equals($ADMIN_PASSWORD_HASH, hash('sha256', $input))) {
        $_SESSION['calc_admin_auth'] = true;
        header('Location: admin.php');
        exit;
    } else {
        $error = 'Неверный пароль.';
    }
}

$isAuth = !empty($_SESSION['calc_admin_auth']);

if (!file_exists($CONFIG_FILE)) {
    die('Файл config.json не найден рядом с admin.php');
}

$config = json_decode(file_get_contents($CONFIG_FILE), true);
if (!is_array($config)) {
    die('Ошибка чтения config.json');
}

if ($isAuth && $_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['action']) && $_POST['action'] === 'save') {
    if (!isset($_POST['csrf_token']) || !hash_equals($_SESSION['csrf_token'], (string)$_POST['csrf_token'])) {
        $error = 'Ошибка безопасности сессии. Обновите страницу.';
    } else {
        // Основные поля
        $config['isDemo'] = false;
        $config['brandName'] = trim((string)($_POST['brandName'] ?? $config['brandName']));
        $config['city'] = trim((string)($_POST['city'] ?? $config['city']));
        $config['tagline'] = trim((string)($_POST['tagline'] ?? $config['tagline']));
        $config['promoText'] = trim((string)($_POST['promoText'] ?? ''));
        $config['accentColor'] = preg_match('/^#[0-9a-fA-F]{6}$/', (string)($_POST['accentColor'] ?? ''))
            ? (string)$_POST['accentColor']
            : ($config['accentColor'] ?? '#0d9488');
        $config['theme'] = (($_POST['theme'] ?? 'light') === 'dark') ? 'dark' : 'light';
        $rp = (string)($_POST['radiusPreset'] ?? 'medium');
        $config['radiusPreset'] = in_array($rp, ['sharp', 'medium', 'pill'], true) ? $rp : 'medium';
        $dm = (string)($_POST['defaultMode'] ?? 'cleaning');
        $config['defaultMode'] = in_array($dm, ['cleaning', 'dry', 'combo'], true) ? $dm : 'cleaning';
        $config['phone'] = trim((string)($_POST['phone'] ?? ''));
        $config['whatsapp'] = preg_replace('/\D+/', '', (string)($_POST['whatsapp'] ?? ''));
        $config['telegram'] = ltrim(trim((string)($_POST['telegram'] ?? '')), '@');
        $config['vk'] = trim((string)($_POST['vk'] ?? ''));
        $config['workHours'] = trim((string)($_POST['workHours'] ?? ''));
        $config['googleSheetCsvUrl'] = trim((string)($_POST['googleSheetCsvUrl'] ?? ''));

        $config['minOrder'] = max(0, (int)($_POST['minOrder'] ?? 0));
        $config['priceSpreadPercent'] = max(0, min(50, (int)($_POST['priceSpreadPercent'] ?? 8)));
        $config['comboDiscountPercent'] = max(0, min(50, (int)($_POST['comboDiscountPercent'] ?? 0)));
        $config['cleaning']['extraBathroomPrice'] = max(0, (int)($_POST['extraBathroomPrice'] ?? 0));
        $config['cleaning']['heavyDirtPercent'] = max(0, min(100, (int)($_POST['heavyDirtPercent'] ?? 0)));

        // Типы уборки
        foreach ($config['cleaning']['types'] as $i => $t) {
            $id = $t['id'];
            if (isset($_POST['ctype_sqm'][$id])) {
                $config['cleaning']['types'][$i]['pricePerSqm'] = max(0, (int)$_POST['ctype_sqm'][$id]);
            }
            if (isset($_POST['ctype_min'][$id])) {
                $config['cleaning']['types'][$i]['minBase'] = max(0, (int)$_POST['ctype_min'][$id]);
            }
            if (isset($_POST['ctype_badge'][$id])) {
                $config['cleaning']['types'][$i]['badge'] = trim((string)$_POST['ctype_badge'][$id]);
            }
        }

        // Счётчики уборки
        foreach ($config['cleaning']['counters'] as $i => $c) {
            $id = $c['id'];
            if (isset($_POST['ccounter'][$id])) {
                $config['cleaning']['counters'][$i]['price'] = max(0, (int)$_POST['ccounter'][$id]);
            }
        }

        // Допы уборки
        foreach ($config['cleaning']['addons'] as $i => $a) {
            $id = $a['id'];
            if (isset($_POST['caddon'][$id])) {
                $config['cleaning']['addons'][$i]['price'] = max(0, (int)$_POST['caddon'][$id]);
            }
        }

        // Химчистка
        foreach ($config['dryCleaning']['items'] as $i => $d) {
            $id = $d['id'];
            if (isset($_POST['dry_item'][$id])) {
                $config['dryCleaning']['items'][$i]['price'] = max(0, (int)$_POST['dry_item'][$id]);
            }
        }
        foreach ($config['dryCleaning']['addons'] as $i => $a) {
            $id = $a['id'];
            if (isset($_POST['dry_addon'][$id])) {
                $config['dryCleaning']['addons'][$i]['price'] = max(0, (int)$_POST['dry_addon'][$id]);
            }
        }

        // Зоны выезда
        foreach ($config['zones'] as $i => $z) {
            $id = $z['id'];
            if (isset($_POST['zone'][$id])) {
                $config['zones'][$i]['price'] = max(0, (int)$_POST['zone'][$id]);
            }
        }

        // Резервная копия + атомарная запись
        @copy($CONFIG_FILE, $BACKUP_FILE);
        $json = json_encode($config, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        $tmpFile = $CONFIG_FILE . '.tmp';
        if (file_put_contents($tmpFile, $json, LOCK_EX) !== false && rename($tmpFile, $CONFIG_FILE)) {
            $notice = 'Изменения сохранены! Все клиенты сразу видят новые цены.';
        } else {
            $error = 'Не удалось записать config.json — проверьте права на запись (chmod 664).';
        }
    }
}

function h($s) {
    return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
}

$scheme = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') ? 'https' : 'http';
$host = $_SERVER['HTTP_HOST'] ?? 'ваш-домен.ru';
$baseDir = rtrim(dirname($_SERVER['SCRIPT_NAME'] ?? '/'), '/\\');
$embedUrl = $scheme . '://' . $host . $baseDir . '/index.html?embed=1';
$embedCode = '<iframe id="cleaning-calc-frame" src="' . $embedUrl . '" style="width:100%;min-height:900px;border:0;border-radius:16px;" loading="lazy"></iframe>' . "\n"
    . '<script>window.addEventListener("message",function(e){if(e.data&&e.data.type==="cleaning-calc-height"){var f=document.getElementById("cleaning-calc-frame");if(f)f.style.height=(e.data.height+24)+"px";}});</script>';
?>
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Управление ценами — Калькулятор клининга</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f1f5f9; color: #0f172a; padding: 24px 16px 60px; }
    .wrap { max-width: 860px; margin: 0 auto; }
    .card { background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; padding: 22px; margin-bottom: 18px; box-shadow: 0 4px 16px rgba(15,23,42,.05); }
    h1 { margin: 0 0 6px; font-size: 22px; }
    h2 { margin: 0 0 14px; font-size: 16px; color: #0f172a; border-bottom: 1px solid #e2e8f0; padding-bottom: 8px; }
    .top-bar { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; margin-bottom: 18px; }
    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
    .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
    label { display: block; font-size: 12.5px; font-weight: 600; color: #334155; margin-bottom: 4px; }
    input[type=text], input[type=number], input[type=password], input[type=url], textarea {
      width: 100%; padding: 9px 11px; border: 1.5px solid #cbd5e1; border-radius: 9px; font-size: 14px; font-family: inherit;
    }
    input[type=color] { width: 100%; height: 40px; border: 1.5px solid #cbd5e1; border-radius: 9px; padding: 3px; background: #fff; cursor: pointer; }
    .btn { display: inline-block; padding: 11px 20px; border: 0; border-radius: 10px; font-size: 14px; font-weight: 700; cursor: pointer; text-decoration: none; }
    .btn-primary { background: #0d9488; color: #fff; }
    .btn-secondary { background: #e2e8f0; color: #0f172a; }
    .alert-ok { background: #dcfce7; color: #166534; padding: 12px 16px; border-radius: 10px; font-weight: 600; margin-bottom: 16px; }
    .alert-err { background: #fee2e2; color: #991b1b; padding: 12px 16px; border-radius: 10px; font-weight: 600; margin-bottom: 16px; }
    .row-table { display: flex; flex-direction: column; gap: 10px; }
    .price-row { display: grid; grid-template-columns: 1fr 130px; gap: 12px; align-items: center; }
    .price-row-3 { display: grid; grid-template-columns: 1fr 110px 110px 110px; gap: 10px; align-items: center; }
    .hint { font-size: 12px; color: #64748b; margin-top: 4px; }
    .login-box { max-width: 380px; margin: 80px auto; }
    @media (max-width: 640px) { .grid-2, .grid-3, .price-row-3 { grid-template-columns: 1fr; } }
  </style>
</head>
<body>
<div class="wrap">
  <?php if (!$isAuth): ?>
    <div class="card login-box">
      <h1>Вход в панель цен</h1>
      <p class="hint">Введите пароль администратора для редактирования калькулятора.</p>
      <?php if ($error): ?><div class="alert-err"><?= h($error) ?></div><?php endif; ?>
      <form method="post">
        <label>Пароль</label>
        <input type="password" name="login_password" required autofocus style="margin-bottom: 12px;" />
        <button type="submit" class="btn btn-primary" style="width:100%;">Войти</button>
      </form>
    </div>
  <?php else: ?>
    <div class="top-bar">
      <div>
        <h1>Настройки калькулятора</h1>
        <div class="hint">Все изменения сохраняются на сервере и сразу обновляются у клиентов.</div>
      </div>
      <div style="display:flex;gap:8px;">
        <a href="index.html" target="_blank" class="btn btn-secondary">Открыть калькулятор ↗</a>
        <a href="admin.php?logout=1" class="btn btn-secondary">Выйти</a>
      </div>
    </div>

    <?php if ($notice): ?><div class="alert-ok"><?= h($notice) ?></div><?php endif; ?>
    <?php if ($error): ?><div class="alert-err"><?= h($error) ?></div><?php endif; ?>

    <form method="post">
      <input type="hidden" name="action" value="save" />
      <input type="hidden" name="csrf_token" value="<?= h($_SESSION['csrf_token']) ?>" />

      <div class="card">
        <h2>Компания и контакты</h2>
        <div class="grid-2">
          <div><label>Название компании</label><input type="text" name="brandName" value="<?= h($config['brandName']) ?>" /></div>
          <div><label>Город</label><input type="text" name="city" value="<?= h($config['city']) ?>" /></div>
          <div><label>Подзаголовок</label><input type="text" name="tagline" value="<?= h($config['tagline']) ?>" /></div>
          <div><label>Режим работы</label><input type="text" name="workHours" value="<?= h($config['workHours']) ?>" /></div>
          <div><label>Телефон</label><input type="text" name="phone" value="<?= h($config['phone']) ?>" /></div>
          <div><label>WhatsApp (только цифры, напр. 79991234567)</label><input type="text" name="whatsapp" value="<?= h($config['whatsapp']) ?>" /></div>
          <div><label>Telegram (логин без @)</label><input type="text" name="telegram" value="<?= h($config['telegram']) ?>" /></div>
          <div><label>ВКонтакте (логин или ссылка)</label><input type="text" name="vk" value="<?= h($config['vk'] ?? '') ?>" /></div>
          <div><label>Акционная плашка сверху</label><input type="text" name="promoText" value="<?= h($config['promoText'] ?? '') ?>" /></div>
          <div><label>Фирменный цвет</label><input type="color" name="accentColor" value="<?= h($config['accentColor'] ?? '#0d9488') ?>" /></div>
          <div>
            <label>Тема оформления</label>
            <select name="theme" style="width:100%;padding:9px 11px;border:1.5px solid #cbd5e1;border-radius:9px;font-size:14px;">
              <option value="light" <?= (($config['theme'] ?? 'light') === 'light') ? 'selected' : '' ?>>Светлая</option>
              <option value="dark" <?= (($config['theme'] ?? 'light') === 'dark') ? 'selected' : '' ?>>Тёмная</option>
            </select>
          </div>
          <div>
            <label>Стиль углов (под ваш сайт)</label>
            <select name="radiusPreset" style="width:100%;padding:9px 11px;border:1.5px solid #cbd5e1;border-radius:9px;font-size:14px;">
              <option value="sharp" <?= (($config['radiusPreset'] ?? 'medium') === 'sharp') ? 'selected' : '' ?>>Строгие углы (6px)</option>
              <option value="medium" <?= (($config['radiusPreset'] ?? 'medium') === 'medium') ? 'selected' : '' ?>>Универсальные (12px)</option>
              <option value="pill" <?= (($config['radiusPreset'] ?? 'medium') === 'pill') ? 'selected' : '' ?>>Округлые кнопки (pill)</option>
            </select>
          </div>
          <div>
            <label>Стартовая вкладка</label>
            <select name="defaultMode" style="width:100%;padding:9px 11px;border:1.5px solid #cbd5e1;border-radius:9px;font-size:14px;">
              <option value="cleaning" <?= (($config['defaultMode'] ?? 'cleaning') === 'cleaning') ? 'selected' : '' ?>>Уборка</option>
              <option value="dry" <?= (($config['defaultMode'] ?? 'cleaning') === 'dry') ? 'selected' : '' ?>>Химчистка</option>
              <option value="combo" <?= (($config['defaultMode'] ?? 'cleaning') === 'combo') ? 'selected' : '' ?>>Уборка + Химчистка</option>
            </select>
          </div>
        </div>
      </div>

      <div class="card">
        <h2>Общие правила расчёта</h2>
        <div class="grid-3">
          <div><label>Минимальный выезд (₽)</label><input type="number" name="minOrder" value="<?= (int)$config['minOrder'] ?>" /></div>
          <div><label>Вилка цены (+%, 0 = точно)</label><input type="number" name="priceSpreadPercent" value="<?= (int)$config['priceSpreadPercent'] ?>" /></div>
          <div><label>Скидка за комбо (%)</label><input type="number" name="comboDiscountPercent" value="<?= (int)$config['comboDiscountPercent'] ?>" /></div>
          <div><label>Доп. санузел (₽)</label><input type="number" name="extraBathroomPrice" value="<?= (int)$config['cleaning']['extraBathroomPrice'] ?>" /></div>
          <div><label>Сильные загрязнения (+%)</label><input type="number" name="heavyDirtPercent" value="<?= (int)$config['cleaning']['heavyDirtPercent'] ?>" /></div>
        </div>
      </div>

      <div class="card">
        <h2>Тарифы уборки</h2>
        <div class="row-table">
          <?php foreach ($config['cleaning']['types'] as $t): ?>
            <div class="price-row-3">
              <strong><?= h($t['name']) ?></strong>
              <div><label>₽ / м²</label><input type="number" name="ctype_sqm[<?= h($t['id']) ?>]" value="<?= (int)$t['pricePerSqm'] ?>" /></div>
              <div><label>Мин. база (₽)</label><input type="number" name="ctype_min[<?= h($t['id']) ?>]" value="<?= (int)$t['minBase'] ?>" /></div>
              <div><label>Бейдж</label><input type="text" name="ctype_badge[<?= h($t['id']) ?>]" value="<?= h($t['badge'] ?? '') ?>" /></div>
            </div>
          <?php endforeach; ?>
        </div>
      </div>

      <div class="card">
        <h2>Доп. услуги уборки (₽)</h2>
        <div class="row-table">
          <?php foreach ($config['cleaning']['counters'] as $c): ?>
            <div class="price-row">
              <span><?= h($c['name']) ?> (за <?= h($c['unit']) ?>)</span>
              <input type="number" name="ccounter[<?= h($c['id']) ?>]" value="<?= (int)$c['price'] ?>" />
            </div>
          <?php endforeach; ?>
          <?php foreach ($config['cleaning']['addons'] as $a): ?>
            <div class="price-row">
              <span><?= h($a['name']) ?></span>
              <input type="number" name="caddon[<?= h($a['id']) ?>]" value="<?= (int)$a['price'] ?>" />
            </div>
          <?php endforeach; ?>
        </div>
      </div>

      <div class="card">
        <h2>Химчистка мебели и ковров (₽)</h2>
        <div class="row-table">
          <?php foreach ($config['dryCleaning']['items'] as $d): ?>
            <div class="price-row">
              <span><?= h($d['name']) ?> (за <?= h($d['unit']) ?>)</span>
              <input type="number" name="dry_item[<?= h($d['id']) ?>]" value="<?= (int)$d['price'] ?>" />
            </div>
          <?php endforeach; ?>
          <?php foreach ($config['dryCleaning']['addons'] as $a): ?>
            <div class="price-row">
              <span>Доп: <?= h($a['name']) ?></span>
              <input type="number" name="dry_addon[<?= h($a['id']) ?>]" value="<?= (int)$a['price'] ?>" />
            </div>
          <?php endforeach; ?>
        </div>
      </div>

      <div class="card">
        <h2>Зоны выезда (₽)</h2>
        <div class="row-table">
          <?php foreach ($config['zones'] as $z): ?>
            <div class="price-row">
              <span><?= h($z['name']) ?></span>
              <input type="number" name="zone[<?= h($z['id']) ?>]" value="<?= (int)$z['price'] ?>" />
            </div>
          <?php endforeach; ?>
        </div>
      </div>

      <div class="card">
        <h2>Опционально: синхронизация с Google Таблицей</h2>
        <label>CSV-ссылка опубликованной Google Таблицы (можно оставить пустой)</label>
        <input type="url" name="googleSheetCsvUrl" value="<?= h($config['googleSheetCsvUrl'] ?? '') ?>" placeholder="https://docs.google.com/spreadsheets/d/.../pub?output=csv" />
      </div>

      <button type="submit" class="btn btn-primary" style="width:100%;padding:15px;font-size:16px;">Сохранить все изменения</button>
    </form>

    <div class="card" style="margin-top:20px;">
      <h2>Код для встраивания на ваш сайт (Tilda / WordPress / HTML)</h2>
      <p class="hint">Скопируйте и вставьте в HTML-блок на сайте — высота подстроится автоматически:</p>
      <textarea rows="4" readonly onclick="this.select()"><?= h($embedCode) ?></textarea>
    </div>
  <?php endif; ?>
</div>
</body>
</html>
