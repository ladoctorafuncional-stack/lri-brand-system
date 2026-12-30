> **REGLA 29-dic-2026 (Dra.): las piezas YA NO llevan la cápsula de contacto** (web + WhatsApp + usuario): crea ruido visual. Esta regla reemplaza cualquier mención de «cápsula de contacto» más abajo, en historias, portadas y feed. Solo se usa si ella la pide expresamente.

Longevity Research Institute (LRI) es la línea de investigación y suplementos de la Dra. Carolina Rodríguez Morales, marca hermana de Longevity Clinical Institute. **Usa el sistema de diseño de LCI sin cambios** (tipografías, interlineado, tracking, diagramación, jerarquía, fondos, manejo de contraste, motivos y comunicación de marca, medidos sobre las piezas maestras de Diana Paola Londoño) **con su propia paleta: Perla Petróleo**, enriquecida con los recursos científicos de Platino Glacial (moléculas de vidrio, biomarcadores, iconografía lineal). El estándar es el mismo de LCI: "como si Paola lo hiciera"; si una pieza difiere de la regla medida, gana la regla.

## Personalidad de marca

Premium y cálida, pero científica, moderna y de investigación. El petróleo aporta elegancia y confianza; el agua marina y la plata, luz y tecnología. Igual que en LCI: editorial, clínica, nunca decorativa por decorar. Cada elemento (barra, caja, conector, cápsula) es funcional y se repite igual en toda pieza.

## Paleta

Cada color de LCI cede su rol a su equivalente LRI; los roles no son intercambiables.

| Rol (igual que en LCI) | Token LRI | HEX | Equivale en LCI a |
|---|---|---|---|
| Principal: logo, titulares, texto sobre claro, banda | `petroleo` | `#014655` | navy |
| Fondo oscuro, base de degradados y velos | `navy-profundo` | `#1A2730` | navy-deep |
| Brillo de degradado, tarjeta oscura | `petroleo-soft` | `#28505C` | navy-soft |
| Estructural: resaltado, conector, filetes, bordes, iconos | `teal-gris` | `#6A9099` | azul medio |
| Texto pequeño en teal sobre claro | `teal-texto` | `#4E6E76` | (variante tonal) |
| Texto y acentos sobre oscuro; fondo claro alterno | `perla` | `#DCE0E3` | light-blue |
| Acento de lujo metálico (máx. 1–2) | `plata` | `#D3DADF` | gold |
| Acento de luz y ciencia (máx. 1–2) | `agua-marina` | `#4CC3C9` | (nuevo) |
| Acento itálico sobre claro | `agua-profunda` | `#0A6E78` | gold-deep |
| Fondo claro institucional | `glaciar` | `#F7F8FC` | cream / paper |

**Acentos mínimos (regla del oro de LCI):** `plata` y `agua-marina` juntos suman como máximo 1–2 elementos por pieza, siempre acompañados de `teal-gris`. El rol estructural (subrayados, filetes, conectores, marcos) va en `teal-gris`; títulos y texto en `petroleo` sobre claro y en blanco o `perla` sobre oscuro.

**Contrastes verificados (WCAG):** `petroleo` sobre blanco 10,5:1 y sobre `glaciar` 9,9:1 · `perla` sobre `navy-profundo` 11,5:1 · `plata` sobre `navy-profundo` 10,8:1 · `agua-marina` sobre `navy-profundo` 7,2:1 y sobre `petroleo` 5,0:1 · `agua-profunda` sobre `glaciar` 5,6:1 · `teal-texto` sobre blanco 5,5:1. **Prohibidos como texto:** `teal-gris` en tamaño pequeño sobre claro (3,5:1: solo trazos o texto de 24 px+), `agua-marina` sobre claro (2,1:1) y `plata` sobre claro (1,4:1).

**Regla de contraste de colocación (igual que LCI):** el logo y todo elemento claro van donde el fondo esté limpio u oscuro, nunca sobre la zona cargada de luz o moléculas de una foto. Se decide mirando el fondo real, pieza por pieza.

### Fondos

Equivalencias de los fondos de LCI (`marca.py`):

- `GRAD_NAVY` → **GRAD_LRI**: `radial-gradient(120% 85% at 80% 8%, #28505C 0%, #014655 44%, #1A2730 100%)` (institucional oscuro).
- `GRAD_CREAM` / `GRAD_BLUE` → **GRAD_GLACIAR**: `linear-gradient(160deg, #F7F8FC 0%, #DCE0E3 120%)` (temas claros, texto en `petroleo`).
- Velo bajo texto sobre foto: el mismo de LCI con `navy-profundo` (`rgba(26,39,48,.94)` → `.55` → `.12`). Nunca texto sobre foto sin velo.
- Nunca fondos planos vacíos: la marca es fotográfica o de textura a sangre completa (lección de LCI).

## Tipografía

Idéntica a LCI: **Mencken Std** (titulares rectos en bold 700 u 800, textos largos, botones), **Mencken Std Head itálica** (el acento firma) y **Poppins** (eyebrows, kickers, subheads, cuerpo 300, labels 400–500, énfasis puntual 700). Poppins SemiBold y ExtraLight se usan además porque son las tipografías del logo.

### La regla del master itálico (de LCI, medida en 11+ piezas de Paola)

Mencken Std Head itálica trae solo dos masters, **400** y **800**; nunca pedir 700 (el navegador salta al 800, que es otro dibujo). El master se elige por rol:

| Rol | Master | Cuándo | Color en LRI |
|---|---|---|---|
| `hero_oscuro` | 800 puro | Palabra protagonista clara sobre fondo oscuro | `perla`, o `agua-marina` si es la estrella de la pieza |
| `hero_claro` | 400 + trazo 2,2 % | Palabra protagonista sobre fondo claro | `petroleo` o `agua-profunda` |
| `acento` | 400 + trazo 2,5 % | Acento dentro de una caja con borde | `perla` sobre oscuro · `petroleo` sobre claro |
| `elegante` | 400 + trazo 1 % | Sub-barra o línea secundaria, voz de apoyo | `perla` sobre oscuro · `petroleo` sobre claro |

El trazo es `-webkit-text-stroke` sobre el master 400, en porcentaje del tamaño de fuente. Jerarquía de titular: línea recta en Mencken bold + acento en cursiva, misma tipografía y mismo tamaño; la jerarquía la da recto/cursiva, nunca peso ni tamaño distintos.

## Convenciones de marca 2026 (heredadas de LCI)

1. **Tipografía mixta en documentos:** en un mismo renglón, regular en Mencken Std 400 sin negrita y la cursiva en Mencken Std Head 800. En piezas gráficas manda la regla del master por rol.
2. **Versales:** tracking discreto de ~.10em, nunca .40em.
3. **Acentos mínimos:** `plata` / `agua-marina` máximo 1–2 elementos por página o pieza.
4. **Fotografía según tipo:** ciencia, laboratorio y retratos, fría con color real; nunca cálida ni duotono fuerte salvo el duotono petróleo de microscopía.
5. **Respiración:** interlínea apretada dentro de un bloque, aire amplio entre bloques; sin palabras huérfanas.
6. **Series consistentes:** mismo tamaño de texto, interlínea, logos, márgenes y recuadros en toda una serie.
7. **Variación en redes:** solo se repite la marca; receta de composición, tratamiento de foto, escala del titular y variante y posición del logo cambian pieza a pieza (sistema de variación R1–R7 de LCI).

## Logo

LRI tiene **un solo logotipo**, vectorización fiel del original (LONGEVITY Poppins SemiBold · RESEARCH Poppins ExtraLight a 1,13 X · INSTITUTE Poppins Regular a 0,35 X con tracking 0,62 em entre filetes). No se redibuja, no se recompone y no se le crean versiones nuevas sin aprobación de la Dra. Archivos en el grupo **Logos** (SVG, PDF, PNG).

| Archivo | Tinta | Fondo |
|---|---|---|
| `LRI_logo_petroleo` | `petroleo` | Blanco, `glaciar`, `perla`. **Versión principal.** |
| `LRI_logo_navy-profundo` | `navy-profundo` | Fondos claros cuando se quiere máximo contraste |
| `LRI_logo_perla` | `perla` | `navy-profundo`, `petroleo`, foto con velo |
| `LRI_logo_plata` | `plata` | Foil plateado sobre `petroleo` o `navy-profundo` |
| `LRI_logo_blanco` | blanco | Foto con velo, `teal-gris` |
| `LRI_logo_negro` | negro | Una tinta, grabado |

**Protección:** X = altura de la L de LONGEVITY (12,7 % del ancho); mínimo ½ X libre por lado, recomendado 1 X. **Tamaño mínimo:** 35 mm impreso, 240 px en pantalla (por los filetes de INSTITUTE). **Usos incorrectos:** estirar, rotar, recomponer, cambiar tipografías, recolorear fuera de estas seis tintas, efectos, o colocarlo sobre fondo cargado sin velo.

## Recursos de Platino Glacial

- **Moléculas y esferas de vidrio:** render 3D glossy, frío y luminoso, sobre `glaciar`/`perla` o `navy-profundo` (categoría "Vidrio / 3D render glossy" de LCI). Es la imagen firma de LRI.
- **Biomarcadores:** el motivo conector de LCI (línea fina `teal-gris` con nodos) se lee como red de biomarcadores; un solo nodo activo puede ir en `agua-marina`.
- **Iconografía lineal:** trazo fino uniforme, esquinas redondeadas, monocromo `teal-gris` sobre claro o `perla` sobre oscuro, con rótulo en versales Poppins. Temas: ciencia, longevidad, biomarcadores, tecnología, bienestar. El set definitivo de íconos está pendiente; los de la propuesta son de referencia.

## Fotografía

Las categorías y reglas de LCI aplican igual (velo bajo el texto, expresiones neutras en piezas de concepto, recortes de detalle, nunca texto sin velo). Para LRI se privilegian: vidrio y moléculas 3D glaciales; microscopía y ADN en duotono petróleo; perfiles humanos neutros en monocromo frío teal; laboratorio high-key en `glaciar`. Evitar: comida cálida, ámbar dominante, stock de "doctor con estetoscopio", ADN 3D azul de catálogo.

## Ritmo, espaciado y motivos firma (iguales a LCI)

Interlínea apretada dentro de un bloque; aire amplio entre bloques. Nunca se adivina un tamaño: se mide y se codifica como ratio del lienzo. Motivos, ahora en la paleta LRI:

- **Barra de resaltado** (`hl`): banda translúcida `teal-gris` (o `perla` sobre oscuro) detrás de 2–6 palabras.
- **Caja de acento:** borde fino `perla` sobre oscuro / `teal-gris` sobre claro, radio 3 px; la caja de oferta usa `plata` (radio 16 px).
- **Conector con nodos:** línea `teal-gris` con nodos circulares para 2–4 ítems en cascada (biomarcadores).
- **Viñetas ✦:** en `plata`.
- **Cápsula de contacto:** cierre obligatorio de toda pieza; rectángulo radio 16 px en stories, píldora radio 60 px en afiches. Los datos de contacto de LRI (WhatsApp, usuario, web) están por definir.

## Redes y formatos

El estándar de feed de LCI aplica a LRI: formato 4:5 (1080×1350) nativo, medidas de Paola (logo 25 % W a 13 % del borde, texto desde ~43 % H, cápsula 7,5–92,5 % W), lo prohibido (eyebrows "WHO WE ARE", glassmorphism, botones dentro de la pieza, más de 2 líneas de cuerpo) y el sistema de variación R1–R7. Formatos de lienzo idénticos a LCI (story 1080×1920, post 1080×1080, post_v/carrusel 1080×1350, poster_v 1080×1620, banner 1200×630, flyer A4). El idioma de las piezas de LRI está por confirmar (la propuesta aprobada está en español).

## Empaque

Lenguaje de etiqueta clínico: fondo blanco del sustrato, **banda `petroleo`** de lado a lado con el logo `perla` (o `plata` en foil), nombre del producto en Poppins SemiBold `petroleo`, descriptor en itálica Mencken Std Head, recuadro de presentación con borde `petroleo` y etiquetas de dato con borde `teal-gris` (un solo dato, el de calidad, puede ir en `plata` sobre fondo oscuro). La información regulatoria la definen la Dra. y su asesor; este sistema fija solo su jerarquía visual.
