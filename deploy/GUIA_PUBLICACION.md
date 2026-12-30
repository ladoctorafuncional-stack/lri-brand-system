# Publicar la web LRI en Hostinger con acceso privado

El sitio queda protegido por un código. Sin el código, nadie puede ver ni descargar el contenido: la protección ocurre en el servidor, no en el navegador.

## Qué contiene el paquete `LRI_hostinger.zip`

| Carpeta | Dónde va en Hostinger | Qué es |
|---|---|---|
| `public_html/` | Dentro de la carpeta `public_html` del dominio | La puerta de acceso (`index.php`), reglas de seguridad (`.htaccess`) y `robots.txt` |
| `lri_privado/` | **Al lado** de `public_html`, nunca dentro | El sitio completo (`sitio.html`) y el código cifrado (`config.php`) |

El código en texto plano está solo en `CODIGO_DE_ACCESO.txt`, en tu computador. **No lo subas a Hostinger.**

## Paso 1 · Conectar el dominio de GoDaddy con Hostinger

1. En **Hostinger (hPanel)** → *Sitios web* → *Agregar sitio web* → elige el dominio (ya comprado en GoDaddy).
2. hPanel te mostrará los **nameservers** de Hostinger (normalmente `ns1.dns-parking.com` y `ns2.dns-parking.com`; usa los que te muestre hPanel).
3. En **GoDaddy** → *Mis productos* → el dominio → *DNS* → *Servidores de nombres* → *Cambiar* → *Usaré mis propios servidores de nombres* → pega los dos de Hostinger → *Guardar*.
4. La propagación tarda de unos minutos a 24 horas.

## Paso 2 · Activar el certificado SSL (HTTPS)

En hPanel → *Seguridad* → *SSL* → instala el SSL gratuito para el dominio. **Es obligatorio:** la puerta de acceso solo funciona con HTTPS.

## Paso 3 · Subir los archivos

1. hPanel → *Archivos* → *Administrador de archivos*.
2. Entra a la carpeta del dominio (por ejemplo `domains/tudominio.com/`). Ahí verás `public_html`.
3. Sube `LRI_hostinger.zip` en esa carpeta (la que contiene `public_html`, no dentro) y elige *Extraer*.
4. Resultado esperado:
   ```
   domains/tudominio.com/
   ├── public_html/
   │   ├── .htaccess
   │   ├── index.php
   │   └── robots.txt
   └── lri_privado/
       ├── .htaccess
       ├── config.php
       └── sitio.html
   ```
5. Borra de `public_html` cualquier archivo de bienvenida que Hostinger haya puesto (por ejemplo `default.php` o `index.html`).
6. Borra el zip del servidor después de extraerlo.

## Paso 4 · Probar

1. Abre `https://tudominio.com` → debe aparecer la página de **Acceso privado**.
2. Escribe un código equivocado → debe decir *El código no es válido*.
3. Escribe el código correcto → se abre la web LRI.
4. `https://tudominio.com/lri_privado/sitio.html` → **no** debe abrir nada.
5. Para salir: `https://tudominio.com/?salir`.

## Seguridad incluida

- Código guardado como **hash bcrypt** (no en texto plano en el servidor).
- **Bloqueo por intentos:** 5 códigos equivocados bloquean esa conexión 15 minutos (luego 30, 60…).
- Sesión con cookie segura (`Secure`, `HttpOnly`, `SameSite=Strict`, prefijo `__Host-`), renovación del identificador al entrar y duración de 12 horas.
- Protección CSRF en el formulario.
- **HTTPS obligatorio** y HSTS.
- Cabeceras de seguridad: CSP, X-Frame-Options, nosniff, Referrer-Policy, Permissions-Policy.
- **Sin indexación:** `robots.txt`, `X-Robots-Tag` y `meta robots` impiden que aparezca en Google.
- El sitio no se puede abrir directamente: vive fuera de `public_html`.

## Cambiar el código más adelante

Pídelo y se regenera el paquete con un código nuevo (`python tools/make_deploy.py --nuevo-codigo`). Solo hay que volver a subir `lri_privado/config.php`. Al cambiarlo, los invitados que ya tenían sesión abierta conservan el acceso hasta que expire (12 horas).
