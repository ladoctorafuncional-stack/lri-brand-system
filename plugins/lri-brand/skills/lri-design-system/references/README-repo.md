# Longevity Research Institute (LRI) — Marca

Identidad de marca de **Longevity Research Institute**, el instituto de investigación clínica del ecosistema de longevidad de la
Dra. Carolina Rodríguez Morales (junto a LCI y LAI). Sistema definitivo: **Platino Glacial** · lema «Innovación en ciencia».

**Manual de marca definitivo: `manual/LRI_Manual_de_Marca_v2.pdf`** (v2.0, noviembre 2026), generado con
`python tools/manual_recortes.py` y `python tools/make_manual_v2.py`. El manual v1.0 y `design-system/` (paleta Perla Petróleo) quedan como histórico.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `manual/` | Manual de marca v2.0 Platino Glacial (PDF + HTML) y `assets/` (recortes de las piezas aprobadas y capturas de la web). |
| `web/` | Sitio web (fuente en `web/src`, generado con `tools/make_web.py`). |
| `deploy/` | Paquete de publicación privada para Hostinger (puerta con código). |
| `LRI_Logos/` | Logotipo vectorizado fiel al original. **Tintas definitivas en `Platino_Glacial/`** (abisal, platino, acero, hielo, blanco, negro; `python tools/export_platino.py`). En la raíz quedan las tintas anteriores (petróleo, navy profundo, perla, plata, blanco, negro): `SVG/` (vector maestro), `PDF/` (imprenta) y `PNG/` (transparente, ~3100 px). Ver `LRI_Logos/LEEME.txt`. |
| `reference/` | Logo original recibido y la prueba de superposición vector-vs-original a 4×. |
| `tools/` | Scripts reproducibles de vectorización y exportación. |

## El logotipo

Una sola composición, **no se redibuja ni se recompone**. Medido sobre el original:

- LONGEVITY — Poppins SemiBold, altura de mayúscula = X
- RESEARCH — Poppins ExtraLight, 1,13 X
- INSTITUTE — Poppins Regular, 0,35 X, tracking 0,62 em, entre filetes de 0,225 % del ancho

Zona de protección mínima ½ X (X = 12,7 % del ancho del logo). Tamaño mínimo: 35 mm impreso, 148 px en pantalla.

## Paleta definitiva: Platino Glacial

| Token | HEX | Rol |
|---|---|---|
| abisal | `#13202D` | Principal: texto, logo sobre claro, fondos oscuros |
| acero | `#3E5F7A` | Estructura, acentos, botones, palabra clave sobre claro |
| niebla | `#8FA9BC` | Apoyo: líneas, etiquetas sobre oscuro (no texto sobre blanco) |
| hielo | `#D8E4EC` | Fondos claros; texto sobre oscuro |
| plata platino | `#B9C0C7` | Metal: logo sobre oscuro, botón principal (degradado platino) |

Tipografía: Poppins (titulares 300 y texto), Instrument Serif itálica (palabra clave, 1,1 ×) e IBM Plex Mono 500 (etiquetas, datos y botones).
Detalle completo, contrastes, elementos gráficos, Liquid Glass Kit, fotografía y aplicaciones en el manual v2.0.

## Regenerar los logos (`tools/`)

Requisitos: Python 3, `pip install fonttools pillow`, Google Chrome.

```bash
cd tools
python fit.py            # mide el original y ajusta pesos/tamaños de Poppins → fit.json
python build_exact.py    # construye los SVG (texto a trazos) en ../LRI_Logos/SVG
python verify.py         # superpone el vector sobre el original y reporta la diferencia
python export_exact.py   # exporta PNG transparentes y PDF vectoriales
```

## Fuentes y licencias

- **Poppins** (Indian Type Foundry, SIL Open Font License 1.1) — incluida en `tools/fonts/`.
- **Instrument Serif** e **IBM Plex Mono** (SIL Open Font License 1.1) — incluidas en `tools/fonts/` para el manual.
- **Mencken Std** (solo manual v1.0, histórico) es una fuente comercial: **no se incluye** en este repositorio.
  Los tokens la referencian; los archivos viven en el Design System de LCI.
