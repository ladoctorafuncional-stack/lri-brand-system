---
name: lri-design-system
description: "Sistema de diseño de marca del Longevity Research Institute (LRI), instituto de investigación clínica de la Dra. Carolina Rodríguez Morales. Define la paleta oficial Platino Glacial, el logotipo único (vectorización fiel, no se redibuja), la tipografía (Poppins, Instrument Serif itálica, IBM Plex Mono) y las reglas de etiqueta de producto y piezas de redes. Úsalo SIEMPRE que se construya cualquier pieza visual, documento o etiqueta de LRI, para que el resultado sea idéntico al estándar de marca aprobado."
---

> **Sin cápsula de contacto (29-dic-2026, Dra.):** ninguna pieza de LRI (feed, historias, portadas) lleva la cápsula de web/WhatsApp/usuario; reemplaza lo que diga el README del design-system. Solo si ella la pide.

# LRI — Sistema de Diseño (motor de marca)

Fuente única de verdad del estilo visual de **Longevity Research Institute**. No se inventa
paleta, tipografía ni logo en cada sesión: se toman de este repositorio.

## Regla de oro
**Nunca recrear a mano** los colores, la tipografía ni el logo. Siempre partir de los archivos
de este plugin:

- `../../../README.md` y `../../../manual/LRI_Manual_de_Marca_v2.html` (o el PDF) — el manual
  completo: paleta, tipografía, logo, Liquid Glass Kit, fotografía, aplicaciones.
- `../../../LRI_Logos/Platino_Glacial/` — logotipo vigente (SVG/PDF/PNG), tintas abisal, acero,
  hielo, blanco, negro, platino. **No existen más tintas ni variantes del logo.**
- `../../../etiquetas/` — artes de etiqueta de producto ya aprobadas (referencia de diagramación).
- `../../../web/src/index.src.html` — sitio web fuente, referencia de composición y motivos.

## Paleta oficial — Platino Glacial

| Token | HEX | Rol |
|---|---|---|
| abisal | `#13202D` | Principal: texto, logo sobre claro, fondos oscuros |
| acero | `#3E5F7A` | Estructura, acentos, botones |
| niebla | `#8FA9BC` | Apoyo: líneas, etiquetas sobre oscuro (no texto sobre blanco) |
| hielo | `#D8E4EC` | Fondos claros; texto sobre oscuro |
| plata platino | `#B9C0C7` | Metal: logo sobre oscuro, botón principal (degradado platino) |

No se usan colores fuera de esta tabla. El histórico "Perla Petróleo" (`design-system/` si existe
en el repo) queda solo como referencia pasada; **la paleta vigente es Platino Glacial**.

## Tipografía

Poppins (titulares 300 y texto) · Instrument Serif itálica (palabra clave, escala 1,1×) · IBM
Plex Mono 500 (etiquetas, datos y botones). Archivos embebidos en `../../../tools/fonts/`.

## Logo

Una sola composición, vectorización fiel del original — **no se redibuja ni se recompone**.
LONGEVITY en Poppins SemiBold · RESEARCH en Poppins ExtraLight a 1,13× · INSTITUTE en Poppins
Regular a 0,35× con tracking 0,62 em entre filetes. Zona de protección mínima ½ X (X = 12,7 %
del ancho del logo). Tamaño mínimo: 35 mm impreso, 148–240 px en pantalla.

## Antes de entregar cualquier pieza

1. Confirmar que el color usado está en la tabla Platino Glacial (sin excepciones).
2. Confirmar que el logo es uno de los archivos de `LRI_Logos/Platino_Glacial/`, sin recolorear,
   rotar ni recomponer.
3. Si la pieza es una etiqueta de producto, revisar `../../../etiquetas/` para igualar jerarquía
   y diagramación aprobadas.
4. Si hay dudas de redacción o reclamos regulatorios, señalarlo: este skill fija solo la
   jerarquía visual, no el contenido regulatorio del producto.
