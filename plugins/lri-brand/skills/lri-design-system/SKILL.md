---
name: lri-design-system
description: "Sistema de diseño de Longevity Research Institute (LRI), el instituto de investigación de la Dra. Carolina Rodríguez. Trae la paleta oficial Platino Glacial, el logotipo en sus seis tintas, fuentes (Poppins, Instrument Serif, IBM Plex Mono), el manual v2 y piezas aprobadas. Úsala SIEMPRE que se diseñe, adapte o revise algo de LRI o «Research»: post, historia, carrusel, banner, web, documento, presentación, protocolo, mockup de vial o etiqueta. NO es para LCI, LAI, The Longevity Journal ni la marca personal."
---

# Longevity Research Institute · Sistema de diseño

Lema: «Innovación en ciencia». Carácter: laboratorio frío, vidrio y acero. Nada cálido ni recargado.

## Flujo
1. Leer `references/manual-v2-texto.md` y `references/reglas-comunes.md`. Las láminas están en `references/LRI_Manual_de_Marca_v2.pdf`.
2. Si hay red, revisar si el repositorio cambió: `git clone --depth 1 https://github.com/ladoctorafuncional-stack/lri-brand-system`. Pesa ~90 MB y trae web y etiquetas completas.
3. Mirar `assets/piezas/` y `assets/elementos/` antes de componer.

**Paleta retirada:** «Perla Petróleo» (petróleo y verde agua). En el repositorio siguen `design-system/`, el manual v1 y los logos de la raíz de `LRI_Logos/`: son histórico, no usarlos.

## Color
| Token | HEX | Uso |
|---|---|---|
| Abisal | `#13202D` | Texto y fondos oscuros |
| Acero | `#3E5F7A` | Estructura, botones, palabra clave sobre claro |
| Niebla | `#8FA9BC` | Líneas y rótulos sobre oscuro; nunca texto sobre blanco |
| Hielo | `#D8E4EC` | Fondo claro, texto sobre oscuro |
| Platino | `#B9C0C7` | Metal: logo sobre oscuro y botón principal |

Apoyo: Noche `#0B141D` · Texto suave `#4A6378` · Hielo 2 `#EAF0F5` · Papel `#F6F8FA` · Fondo foto `#C7D5E1`
Metal: `linear-gradient(115deg,#8E979F,#E9EDF0,#B9C0C7,#F8FAFB,#A3ACB4,#DDE2E6)`; nunca de fondo ni en texto corrido.
Proporción: 60 abisal o hielo · 25 contraste · 10 acero · 5 metal o un único acento.

## Tipografía (`assets/fonts/`)
| Rol | Estilo |
|---|---|
| Titular | Poppins Light 300, tracking −2 %, interlínea 1,12, máximo 3 líneas |
| Palabra clave | Instrument Serif itálica, 1,1× el titular, una por frase |
| Cuerpo | Poppins Light, interlínea 1,6 |
| Rótulo, dato, botón | IBM Plex Mono 500, versales, 0,16 em (botón 0,2) |
| Cifra | Poppins ExtraLight 200 + unidad en serif itálica |

El espacio entre líneas de un titular es igual y simétrico aunque se mezclen las dos fuentes. Cortar por sentido, no por ancho.

## Logotipo (`assets/logos/`, SVG · PNG · PDF)
| Fondo | Tinta |
|---|---|
| Blanco, papel, hielo | abisal |
| Abisal, noche | platino |
| Acero, degradado o foto con velo | hielo |
| Foto con velo | blanco |
| Plata | acero |
| Una sola tinta | negro |

No se redibuja, recompone ni se le crean versiones. Reserva mínima ½ X, recomendada 1 X (X = 12,7 % del ancho). Mínimo 35 mm impreso o 148 px en pantalla. Nunca sobre foto sin velo.

## Recursos
Anillo, horizonte, eclipse, fondo fluido, órbitas y esfera de vidrio: **uno protagonista por pieza**, luz siempre fría. Tarjetas y botones de vidrio según el capítulo 13.
Producto: fondo hielo `#B0C1D1` → `#D6E2EB`, ocupa cerca de la mitad del encuadre; al cambiar el fondo no se tiñen etiqueta, tapa ni vidrio.

## Formatos
Post: rige `reglas-carrusel-redes` (1080×1440 orgánico, 1080×1350 pauta; el manual trae 1080×1350). Historia 1080×1920. Banner 1920×720.
La historia de referencia lleva un botón «Conocer más» y una cifra de muestra: no copiar la cifra como dato real.

## Etiquetas
Referencia en `assets/etiquetas/`; las 14 completas, con arte y foil, están en el repositorio. Esta skill fija la jerarquía visual, no el texto regulatorio.

## Voz
LRI investiga, no vende: «moléculas en investigación clínica», nunca «productos», «catálogo» o «venta». Sin superlativos ni resultados garantizados. Tabla completa en el capítulo 03 del manual.
