"""Arma el paquete de publicación privada de la web LRI para Hostinger.

Uso:
  python tools/make_deploy.py                 # usa el código guardado o genera uno nuevo
  python tools/make_deploy.py --nuevo-codigo  # genera y guarda un código nuevo
  python tools/make_deploy.py --codigo LRI-ABCD-1234

Salida (deploy/salida):
  public_html/   -> va dentro de public_html del dominio en Hostinger
  lri_privado/   -> va al lado de public_html (misma carpeta del dominio), nunca dentro
  LRI_hostinger.zip con ambas carpetas
El código en texto plano queda solo en deploy/CODIGO_DE_ACCESO.txt (excluido de git y del zip).
"""
import argparse, os, re, secrets, shutil, zipfile
import bcrypt

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DEP = os.path.join(REPO, "deploy")
PLANT = os.path.join(DEP, "plantilla")
OUT = os.path.join(DEP, "salida")
CODE_TXT = os.path.join(DEP, "CODIGO_DE_ACCESO.txt")
ALPHA = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"   # sin 0/O ni 1/I/L para evitar confusiones


def lp(p):
    p = os.path.abspath(p)
    return "\\\\?\\" + p if os.name == "nt" and not p.startswith("\\\\?\\") else p


def nuevo_codigo():
    g = lambda: "".join(secrets.choice(ALPHA) for _ in range(4))
    return "LRI-%s-%s" % (g(), g())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--codigo")
    ap.add_argument("--nuevo-codigo", action="store_true")
    a = ap.parse_args()

    if a.codigo:
        code = a.codigo.strip().upper()
    elif a.nuevo_codigo or not os.path.exists(CODE_TXT):
        code = nuevo_codigo()
    else:
        code = re.search(r"C[oó]digo:\s*(\S+)", open(CODE_TXT, encoding="utf-8").read()).group(1)
    open(CODE_TXT, "w", encoding="utf-8").write(
        "Código de acceso a la web LRI (uno para todos los invitados, sin vencimiento)\n"
        "Código: %s\n\nNo subas este archivo a Hostinger ni lo compartas en grupos públicos.\n" % code)

    h = bcrypt.hashpw(code.encode(), bcrypt.gensalt(rounds=12)).decode()
    h = "$2y$" + h[4:]   # prefijo que PHP reconoce para bcrypt

    if os.path.isdir(lp(OUT)):
        shutil.rmtree(lp(OUT))
    shutil.copytree(lp(PLANT), lp(OUT))

    # logo LRI (perla) para la página de acceso
    svg = open(lp(os.path.join(REPO, "LRI_Logos", "SVG", "LRI_logo_perla.svg")), encoding="utf-8").read()
    svg = re.sub(r"<title>.*?</title>", "", svg)
    idx = os.path.join(OUT, "public_html", "index.php")
    s = open(lp(idx), encoding="utf-8").read().replace("<!--@LOGO_SVG@-->", svg)
    open(lp(idx), "w", encoding="utf-8", newline="\n").write(s)

    cfg = ("<?php\n// Configuración del acceso privado LRI. No editar a mano el hash.\n"
           "define('LRI_CODE_HASH', '%s');\n"
           "define('LRI_SESSION_HOURS', 12);   // horas que dura la sesión del invitado\n"
           "define('LRI_MAX_FAILS', 5);        // intentos fallidos antes de bloquear\n"
           "define('LRI_LOCK_MINUTES', 15);    // primer bloqueo (luego se duplica)\n" % h)
    open(lp(os.path.join(OUT, "lri_privado", "config.php")), "w", encoding="utf-8", newline="\n").write(cfg)
    # versión liviana: HTML + imágenes WebP en lri_privado/a (las entrega index.php solo con sesión)
    dist = os.path.join(REPO, "web", "dist")
    shutil.copy(lp(os.path.join(dist, "sitio.html")), lp(os.path.join(OUT, "lri_privado", "sitio.html")))
    shutil.copytree(lp(os.path.join(dist, "a")), lp(os.path.join(OUT, "lri_privado", "a")))

    z = os.path.join(DEP, "LRI_hostinger.zip")
    with zipfile.ZipFile(lp(z), "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, files in os.walk(lp(OUT)):
            for f in files:
                full = os.path.join(root, f)
                zf.write(full, os.path.relpath(full, lp(OUT)))
    print("ok", z, os.path.getsize(lp(z)) // 1024, "KB")
    print("código guardado en", CODE_TXT)


if __name__ == "__main__":
    main()
