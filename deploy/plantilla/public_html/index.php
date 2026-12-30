<?php
/**
 * Longevity Research Institute — acceso privado con código.
 *
 * El sitio completo vive fuera de public_html (carpeta lri_privado) y solo se entrega
 * a quien haya ingresado el código correcto. El código se guarda como hash bcrypt
 * en lri_privado/config.php; nunca en texto plano.
 */
declare(strict_types=1);

// --- Ubicación de la carpeta privada (preferible: hermana de public_html) ---
$PRIV = is_dir(dirname(__DIR__) . '/lri_privado') ? dirname(__DIR__) . '/lri_privado' : __DIR__ . '/lri_privado';
require $PRIV . '/config.php';   // define LRI_CODE_HASH, LRI_SESSION_HOURS, LRI_MAX_FAILS, LRI_LOCK_MINUTES

// --- Cabeceras de seguridad comunes ---
header('X-Content-Type-Options: nosniff');
header('X-Frame-Options: DENY');
header('Referrer-Policy: no-referrer');
header('X-Robots-Tag: noindex, nofollow, noarchive, nosnippet');
header('Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()');
header('Cross-Origin-Opener-Policy: same-origin');
header('Cache-Control: no-store, no-cache, must-revalidate, max-age=0');
header('Pragma: no-cache');

// --- Solo HTTPS ---
$https = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')
      || (($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https');
if (!$https) {
    $host = preg_replace('/[^A-Za-z0-9.\-:]/', '', $_SERVER['HTTP_HOST'] ?? '');
    header('Location: https://' . $host . '/', true, 301);
    exit;
}

// --- Sesión endurecida ---
ini_set('session.use_strict_mode', '1');
ini_set('session.use_only_cookies', '1');
ini_set('session.cookie_httponly', '1');
ini_set('session.cookie_secure', '1');
ini_set('session.save_path', $PRIV . '/sesiones');
session_name('__Host-lri');
session_set_cookie_params([
    'lifetime' => 0,
    'path'     => '/',
    'secure'   => true,
    'httponly' => true,
    'samesite' => 'Strict',
]);
if (!is_dir($PRIV . '/sesiones')) { @mkdir($PRIV . '/sesiones', 0700, true); }
session_start();

$now = time();

// --- Cerrar sesión ---
if (isset($_GET['salir'])) {
    $_SESSION = [];
    session_destroy();
    header('Location: /', true, 303);
    exit;
}

// --- ¿Sesión válida? ---
$autenticado = !empty($_SESSION['ok'])
    && ($now - (int)($_SESSION['t'] ?? 0)) < LRI_SESSION_HOURS * 3600
    && hash_equals((string)($_SESSION['ua'] ?? ''), hash('sha256', $_SERVER['HTTP_USER_AGENT'] ?? ''));

// --- Imágenes del sitio (/a/nombre.hash.ext): solo con sesión válida; caché privada larga (el nombre cambia si cambia el archivo) ---
$ruta = (string)parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH);
if (preg_match('#^/a/([a-z0-9_]+\.[a-f0-9]{8}\.(webp|svg))$#', $ruta, $m)) {
    session_write_close();   // no bloquea la sesión mientras el navegador pide varias imágenes a la vez
    $archivo = $PRIV . '/a/' . $m[1];
    if (!$autenticado || !is_file($archivo)) {
        http_response_code(404);
        exit;
    }
    header_remove('Pragma');
    header('Cache-Control: private, max-age=31536000, immutable');
    header('Content-Type: ' . ($m[2] === 'svg' ? 'image/svg+xml' : 'image/webp'));
    header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'");
    header('Content-Length: ' . filesize($archivo));
    readfile($archivo);
    exit;
}

if ($autenticado) {
    session_write_close();
    // CSP del sitio: solo los orígenes que el sitio realmente usa.
    header("Content-Security-Policy: default-src 'none'; "
        . "script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com https://cdn.jsdelivr.net; "
        . "style-src 'unsafe-inline' https://fonts.googleapis.com; "
        . "font-src data: https://fonts.gstatic.com; "
        . "img-src 'self' data: blob:; connect-src 'self'; "
        . "base-uri 'none'; form-action 'self'; frame-ancestors 'none'");
    header('Content-Type: text/html; charset=utf-8');
    if (!ob_start('ob_gzhandler')) { ob_start(); }   // comprime el HTML si el navegador lo acepta
    readfile($PRIV . '/sitio.html');
    exit;
}

// --- Control de intentos por IP (anti fuerza bruta) ---
$dirIntentos = $PRIV . '/intentos';
if (!is_dir($dirIntentos)) { @mkdir($dirIntentos, 0700, true); }
$ip   = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';
$fich = $dirIntentos . '/' . hash('sha256', $ip . LRI_CODE_HASH) . '.json';
$reg  = is_file($fich) ? (json_decode((string)file_get_contents($fich), true) ?: []) : [];
$fails = (int)($reg['f'] ?? 0);
$hasta = (int)($reg['h'] ?? 0);
$bloqueado = $hasta > $now;

$error = '';
if (empty($_SESSION['csrf'])) { $_SESSION['csrf'] = bin2hex(random_bytes(32)); }

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $tokenOk = hash_equals($_SESSION['csrf'], (string)($_POST['csrf'] ?? ''));
    $codigo  = strtoupper(trim((string)($_POST['codigo'] ?? '')));
    $codigo  = substr($codigo, 0, 64);

    if ($bloqueado) {
        $error = 'Demasiados intentos. Vuelve a intentarlo más tarde.';
    } elseif (!$tokenOk) {
        $error = 'La sesión expiró. Vuelve a intentarlo.';
    } elseif ($codigo !== '' && password_verify($codigo, LRI_CODE_HASH)) {
        @unlink($fich);
        session_regenerate_id(true);
        $_SESSION = ['ok' => true, 't' => $now, 'ua' => hash('sha256', $_SERVER['HTTP_USER_AGENT'] ?? '')];
        header('Location: /', true, 303);
        exit;
    } else {
        $fails++;
        $reg = ['f' => $fails, 'h' => 0];
        if ($fails >= LRI_MAX_FAILS) {
            // bloqueo progresivo: 15 min, 30 min, 60 min...
            $reg['h'] = $now + LRI_LOCK_MINUTES * 60 * (int)pow(2, intdiv($fails - LRI_MAX_FAILS, LRI_MAX_FAILS));
        }
        @file_put_contents($fich, json_encode($reg), LOCK_EX);
        usleep(random_int(400000, 900000));   // frena ataques automáticos
        $error = ($reg['h'] > $now) ? 'Demasiados intentos. Vuelve a intentarlo más tarde.' : 'El código no es válido.';
        $bloqueado = $reg['h'] > $now;
    }
}

// --- Página de acceso ---
header("Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline' https://fonts.googleapis.com; "
    . "font-src https://fonts.gstatic.com; img-src data:; form-action 'self'; base-uri 'none'; frame-ancestors 'none'");
header('Content-Type: text/html; charset=utf-8');
$csrf = htmlspecialchars($_SESSION['csrf'], ENT_QUOTES, 'UTF-8');
$err  = htmlspecialchars($error, ENT_QUOTES, 'UTF-8');
$dis  = $bloqueado ? ' disabled' : '';
?><!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>Longevity Research Institute · Acceso</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500&family=IBM+Plex+Mono:wght@500&display=swap">
<style>
:root{--noche:#0B141D;--abisal:#13202D;--acero:#3E5F7A;--niebla:#8FA9BC;--hielo:#D8E4EC;--white:#fff}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{min-height:100%;display:grid;place-items:center;color:var(--hielo);font-family:Poppins,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-weight:300;
  background:radial-gradient(60% 50% at 40% 18%,rgba(206,219,228,.45) 0%,rgba(206,219,228,0) 70%),linear-gradient(160deg,#6F8798 0%,#4F6A7C 24%,#34505F 48%,#1F3446 72%,#111C27 100%);
  padding:24px max(16px,env(safe-area-inset-left)) 24px max(16px,env(safe-area-inset-right))}
.card{width:min(440px,100%);padding:40px 36px 34px;border-radius:30px;text-align:center;
  background:linear-gradient(160deg,rgba(216,228,236,.18),rgba(216,228,236,.05));border:1px solid rgba(216,228,236,.32);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 40px 80px rgba(0,0,0,.35);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px)}
.logo{width:200px;margin:0 auto 26px;color:#DCE0E3}
.logo svg{display:block;width:100%;height:auto}
.k{font:500 11px/1.3 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.2em;text-transform:uppercase;color:var(--niebla)}
h1{font-weight:300;font-size:26px;line-height:1.25;margin:12px 0 8px;color:var(--white)}
p{margin:0 0 24px;font-size:14px;line-height:1.6;color:rgba(216,228,236,.8)}
label{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
input{width:100%;height:54px;border-radius:999px;border:1px solid rgba(216,228,236,.4);background:rgba(11,20,29,.35);color:var(--white);
  font:500 16px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.18em;text-align:center;text-transform:uppercase;outline:none}
input:focus{border-color:var(--hielo);box-shadow:0 0 0 3px rgba(216,228,236,.18)}
button{margin-top:14px;width:100%;height:54px;border:0;border-radius:999px;cursor:pointer;color:var(--abisal);
  font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:.22em;text-transform:uppercase;
  background:linear-gradient(115deg,#8E979F 0%,#E9EDF0 20%,#B9C0C7 38%,#F8FAFB 56%,#A3ACB4 78%,#DDE2E6 100%);box-shadow:inset 0 1px 0 rgba(255,255,255,.8),0 12px 26px rgba(0,0,0,.25)}
button:disabled,input:disabled{opacity:.5;cursor:not-allowed}
button:focus-visible{outline:2px solid var(--hielo);outline-offset:3px}
.err{margin:16px 0 0;font-size:13px;color:#F3C6C6;min-height:1em}
.foot{margin-top:26px;font-size:11px;color:rgba(216,228,236,.55)}
</style>
</head>
<body>
<main class="card">
  <div class="logo" aria-hidden="true"><!--@LOGO_SVG@--></div>
  <span class="k">Acceso privado</span>
  <h1>Innovación en ciencia</h1>
  <p>Este sitio está disponible solo para invitados. Ingresa el código que recibiste.</p>
  <form method="post" action="/" autocomplete="off">
    <label for="codigo">Código de acceso</label>
    <input id="codigo" name="codigo" type="text" inputmode="text" autocapitalize="characters" spellcheck="false" maxlength="64" placeholder="LRI-XXXX-XXXX" required autofocus<?= $dis ?>>
    <input type="hidden" name="csrf" value="<?= $csrf ?>">
    <button type="submit"<?= $dis ?>>Entrar</button>
    <p class="err" role="alert"><?= $err ?></p>
  </form>
  <div class="foot">© <?= date('Y') ?> Longevity Research Institute</div>
</main>
</body>
</html>
