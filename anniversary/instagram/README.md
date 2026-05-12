# Carrusel de Instagram — Aniversario

Genera slides 1080×1350 (formato 4:5 de IG) listos para subir.

## Paso 1 · Guarda las fotos

Coloca tus fotos en `source/` con estos nombres exactos (o cambia las rutas en `generate.py`):

| Archivo                  | Contenido                                              |
| ------------------------ | ------------------------------------------------------ |
| `01_collage.jpg`         | Collage sepia colegial (cómo empezó todo)              |
| `02_olla_gato.jpg`       | Ella con el gato y la olla en la cama                  |
| `03_abrazo_casa.jpg`     | Selfie cariñoso en casa (gorra MK + lentes)            |
| `04_selfie_bar.jpg`      | Selfie en el bar (gorra negra, ella con bebida)        |
| `05_sushi.jpg`           | Cena de sushi                                          |
| `06_beso_palapa.jpg`     | Beso bajo la palapa, playa turquesa (Punta Cana)       |
| `07_anillo.jpg`          | Primer plano del anillo en su mano                     |
| `08_ella_anillo.jpg`     | Ella escondiendo la cara, mostrando el anillo          |
| `09_juntos.jpg`          | Ambos en el restaurante (sweater rojo) — cierre        |

> Si una foto falta, la slide se renderiza con un placeholder y un mensaje indicando qué archivo poner.

## Paso 2 · Edita los textos

Abre `generate.py` y ajusta:

- `YEARS` → número de años (ej. `"5"`)
- `HER_NAME` → su nombre o apodo
- La lista `SLIDES` → frases de cada slide (todas son editables)

## Paso 3 · Genera

```bash
cd anniversary/instagram
python generate.py
```

Los PNG aparecen en `output/slide_01.png`, `slide_02.png`, …

## Paso 4 · Sube a Instagram

Abre IG → nuevo post → selecciona varios → elige `slide_01.png`, `slide_02.png`, … en orden.

## Fuentes (opcional, recomendado)

El script funciona con fuentes del sistema (DejaVu/Liberation Serif), pero queda **mucho más bonito** con fuentes tipo *Cormorant Garamond* + *Dancing Script*. Para usarlas:

1. Descarga estos `.ttf` de [Google Fonts](https://fonts.google.com):
   - Cormorant Garamond Medium + Medium Italic
   - Dancing Script Bold
   - Inter Regular
2. Colócalos en `fonts/` con estos nombres:
   - `CormorantGaramond-Medium.ttf`
   - `CormorantGaramond-MediumItalic.ttf`
   - `DancingScript-Bold.ttf`
   - `Inter-Regular.ttf`
3. Vuelve a ejecutar `generate.py`.

## Estructura

```
anniversary/instagram/
├── generate.py         # script generador
├── README.md           # este archivo
├── source/             # tus fotos originales (no se modifican)
├── output/             # PNGs generados — esto es lo que subes a IG
└── fonts/              # fuentes opcionales bonitas
```
