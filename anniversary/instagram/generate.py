"""
Generador de carrusel de aniversario para Instagram.

Coloca tus fotos en source/ con los nombres indicados en SLIDES y
ejecuta:

    python generate.py

Los PNGs listos para subir aparecerán en output/.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from PIL import Image, ImageDraw, ImageFilter, ImageFont

# =============================================================
#  CONFIGURACIÓN — edita estos valores
# =============================================================

# Formato vertical de Instagram (4:5). Es el que más espacio ocupa
# en el feed y favorece fotos retrato como las tuyas.
CANVAS_W, CANVAS_H = 1080, 1350

# 10º aniversario. Cambia HER_NAME por su nombre si prefieres ("Sofía", etc.)
YEARS = "10"
HER_NAME = "mi amor"

# Paleta romántica-elegante
COLOR_BG_TOP = (255, 241, 243)
COLOR_BG_BOTTOM = (253, 226, 228)
COLOR_INK = (58, 39, 48)
COLOR_INK_SOFT = (107, 78, 88)
COLOR_ACCENT = (194, 24, 91)
COLOR_ACCENT_SOFT = (233, 30, 99)
COLOR_GOLD = (180, 134, 92)


@dataclass
class Slide:
    kind: str                     # "title", "photo" o "closing"
    image: Optional[str] = None   # nombre dentro de source/
    eyebrow: str = ""             # texto pequeño arriba (fecha/etiqueta)
    title: str = ""               # texto principal
    subtitle: str = ""            # texto inferior


# Orden narrativo del carrusel. Las fotos esperadas en source/ son:
#   01_collage.jpg       -> collage colegial sepia (cómo empezó)
#   02_olla_gato.jpg     -> ella con la olla y el gato
#   03_abrazo_casa.jpg   -> selfie cariñoso en casa (gorra MK)
#   04_selfie_bar.jpg    -> selfie en el bar (gorra negra, bebidas)
#   05_sushi.jpg         -> cena de sushi
#   06_beso_palapa.jpg   -> beso bajo la palapa, playa turquesa
#   07_anillo.jpg        -> primer plano del anillo en su mano
#   08_ella_anillo.jpg   -> ella escondiendo la cara mostrando el anillo
#   09_juntos.jpg        -> ambos en el restaurante (sweater rojo)
SLIDES: list[Slide] = [
    Slide(
        kind="title",
        eyebrow="Para ti",
        title=f"{YEARS} años\ncontigo",
        subtitle=f"Feliz aniversario, {HER_NAME}",
    ),
    Slide(
        kind="photo",
        image="01_collage.jpg",
        eyebrow="Así empezó todo",
        title="Éramos casi unos niños",
        subtitle="y ya sabíamos\nque aquí había algo distinto.",
    ),
    Slide(
        kind="photo",
        image="02_olla_gato.jpg",
        eyebrow="Los días normales",
        title="Magia escondida",
        subtitle="en lo simple, en lo cotidiano,\nen un plato compartido en la cama.",
    ),
    Slide(
        kind="photo",
        image="03_abrazo_casa.jpg",
        eyebrow="Nuestro lugar",
        title="Contigo, en casa",
        subtitle="es donde mejor me siento\nen el mundo.",
    ),
    Slide(
        kind="photo",
        image="04_selfie_bar.jpg",
        eyebrow="Las salidas",
        title="Las risas tontas",
        subtitle="los planes a media voz,\nlas miradas que se entienden solas.",
    ),
    Slide(
        kind="photo",
        image="05_sushi.jpg",
        eyebrow="Pequeños rituales",
        title="Cenas, risas, planes",
        subtitle="cada mesa que compartimos\nse siente como en casa.",
    ),
    Slide(
        kind="photo",
        image="06_beso_palapa.jpg",
        eyebrow="Lo que soñamos",
        title="Viajes que se sienten\ncomo un sueño",
        subtitle="y tú, en medio del mar y del cielo,\ndándole sentido a todo.",
    ),
    Slide(
        kind="photo",
        image="07_anillo.jpg",
        eyebrow="Una promesa más",
        title="Por todo lo vivido,\ny lo que viene",
        subtitle="diez años no son el final,\nson apenas el comienzo.",
    ),
    Slide(
        kind="photo",
        image="08_ella_anillo.jpg",
        eyebrow="Todavía no me lo creo",
        title="Mi suerte\neres tú",
        subtitle="gracias por decir que sí,\notra vez, todos los días.",
    ),
    Slide(
        kind="photo",
        image="09_juntos.jpg",
        eyebrow="Hoy",
        title="Y aquí seguimos",
        subtitle=f"gracias por {YEARS} años, {HER_NAME}.\nTe amo. ❤",
    ),
]


# =============================================================
#  Utilidades
# =============================================================

BASE = Path(__file__).parent
SOURCE = BASE / "source"
OUTPUT = BASE / "output"
FONTS = BASE / "fonts"

SYSTEM_FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SYSTEM_FONT_SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SYSTEM_FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SYSTEM_FONT_SCRIPT = SYSTEM_FONT_SERIF_ITALIC  # se reemplaza si hay script en fonts/


def pick_font(preferred_filenames: list[str], fallback: str, size: int) -> ImageFont.FreeTypeFont:
    for name in preferred_filenames:
        path = FONTS / name
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.truetype(fallback, size=size)


def font_title(size: int) -> ImageFont.FreeTypeFont:
    return pick_font(
        ["CormorantGaramond-Medium.ttf", "PlayfairDisplay-Regular.ttf"],
        SYSTEM_FONT_SERIF,
        size,
    )


def font_title_italic(size: int) -> ImageFont.FreeTypeFont:
    return pick_font(
        ["CormorantGaramond-MediumItalic.ttf", "PlayfairDisplay-Italic.ttf"],
        SYSTEM_FONT_SERIF_ITALIC,
        size,
    )


def font_script(size: int) -> ImageFont.FreeTypeFont:
    return pick_font(
        ["DancingScript-Bold.ttf", "GreatVibes-Regular.ttf"],
        SYSTEM_FONT_SERIF_ITALIC,
        size,
    )


def font_body(size: int) -> ImageFont.FreeTypeFont:
    return pick_font(
        ["Inter-Regular.ttf", "Inter-Light.ttf"],
        SYSTEM_FONT_SANS,
        size,
    )


def make_gradient(size: tuple[int, int], top: tuple, bottom: tuple) -> Image.Image:
    w, h = size
    base = Image.new("RGB", (1, h), top)
    for y in range(h):
        t = y / max(1, h - 1)
        r = int(top[0] * (1 - t) + bottom[0] * t)
        g = int(top[1] * (1 - t) + bottom[1] * t)
        b = int(top[2] * (1 - t) + bottom[2] * t)
        base.putpixel((0, y), (r, g, b))
    return base.resize((w, h))


def cover_resize(img: Image.Image, target: tuple[int, int]) -> Image.Image:
    tw, th = target
    iw, ih = img.size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale), int(ih * scale)
    resized = img.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return resized.crop((left, top, left + tw, top + th))


def draw_text_centered(draw: ImageDraw.ImageDraw, text: str, y: int,
                       font: ImageFont.FreeTypeFont, fill, line_spacing: int = 8,
                       max_width: Optional[int] = None) -> int:
    """Dibuja texto centrado horizontalmente; devuelve el nuevo Y inferior."""
    lines = text.split("\n")
    if max_width:
        wrapped: list[str] = []
        for line in lines:
            words = line.split(" ")
            current = ""
            for w in words:
                test = (current + " " + w).strip()
                if draw.textlength(test, font=font) <= max_width:
                    current = test
                else:
                    if current:
                        wrapped.append(current)
                    current = w
            if current:
                wrapped.append(current)
        lines = wrapped

    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        x = (CANVAS_W - w) // 2
        draw.text((x, y), line, font=font, fill=fill)
        y += h + line_spacing
    return y


def vignette_bottom(img: Image.Image, height_frac: float = 0.55,
                    opacity_bottom: int = 200) -> Image.Image:
    """Aplica un degradado oscuro en la parte inferior para que el texto se lea."""
    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    band_h = int(h * height_frac)
    band = Image.new("L", (1, band_h), 0)
    for y in range(band_h):
        t = y / max(1, band_h - 1)
        # Curva suave (ease-in): empieza transparente, termina en opacity_bottom
        alpha = int((t ** 1.6) * opacity_bottom)
        band.putpixel((0, y), alpha)
    band = band.resize((w, band_h))
    full_alpha = Image.new("L", (w, h), 0)
    full_alpha.paste(band, (0, h - band_h))
    black = Image.new("RGB", (w, h), (20, 8, 16))
    overlay = Image.merge("RGBA", (*black.split(), full_alpha))
    out = img.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


def draw_ornament(draw: ImageDraw.ImageDraw, cx: int, y: int,
                  color=COLOR_GOLD, width: int = 220) -> None:
    """Línea horizontal con un pequeño rombo/corazón al centro."""
    half = width // 2
    draw.line([(cx - half, y), (cx - 24, y)], fill=color, width=2)
    draw.line([(cx + 24, y), (cx + half, y)], fill=color, width=2)
    # Corazoncito
    f = font_title(34)
    bbox = draw.textbbox((0, 0), "♥", font=f)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text((cx - w // 2, y - h // 2 - 4), "♥", font=f, fill=color)


# =============================================================
#  Renderers
# =============================================================

def render_title(slide: Slide) -> Image.Image:
    img = make_gradient((CANVAS_W, CANVAS_H), COLOR_BG_TOP, COLOR_BG_BOTTOM).convert("RGB")
    draw = ImageDraw.Draw(img)

    cx = CANVAS_W // 2

    # Hearts decorativos sutiles en las esquinas
    for (px, py, sz, alpha) in [
        (110, 140, 60, 80), (CANVAS_W - 170, 200, 80, 70),
        (140, CANVAS_H - 220, 70, 70), (CANVAS_W - 200, CANVAS_H - 160, 90, 60),
    ]:
        heart_layer = Image.new("RGBA", (sz * 2, sz * 2), (0, 0, 0, 0))
        hd = ImageDraw.Draw(heart_layer)
        hd.text((0, 0), "♥", font=font_title(sz), fill=(*COLOR_ACCENT_SOFT, alpha))
        img.paste(heart_layer, (px, py), heart_layer)

    # Eyebrow (script)
    y = 320
    y = draw_text_centered(draw, slide.eyebrow, y, font_script(72), COLOR_ACCENT)

    # Ornamento
    draw_ornament(draw, cx, y + 40)

    # Title
    y += 100
    y = draw_text_centered(draw, slide.title, y, font_title(160), COLOR_INK, line_spacing=4)

    # Ornamento
    draw_ornament(draw, cx, y + 40)

    # Subtitle
    y += 110
    draw_text_centered(draw, slide.subtitle, y, font_title_italic(54), COLOR_INK_SOFT,
                       line_spacing=10, max_width=CANVAS_W - 180)

    return img


def render_photo(slide: Slide) -> Image.Image:
    src = SOURCE / (slide.image or "")
    if not src.exists():
        # Placeholder gentil si la foto aún no existe
        img = make_gradient((CANVAS_W, CANVAS_H), (255, 217, 224), (248, 187, 208)).convert("RGB")
        draw = ImageDraw.Draw(img)
        draw_text_centered(draw, "♡", 480, font_title(220), COLOR_ACCENT, line_spacing=0)
        draw_text_centered(draw, f"Falta la foto:\n{slide.image}", 740,
                           font_title_italic(48), COLOR_INK_SOFT,
                           max_width=CANVAS_W - 160)
        return img

    photo = Image.open(src).convert("RGB")
    img = cover_resize(photo, (CANVAS_W, CANVAS_H))
    img = vignette_bottom(img, height_frac=0.55, opacity_bottom=210)

    draw = ImageDraw.Draw(img)
    cx = CANVAS_W // 2

    # Eyebrow (script, color cálido)
    y = CANVAS_H - 460
    y = draw_text_centered(draw, slide.eyebrow, y, font_script(58), (255, 209, 220))

    # Title
    y += 10
    y = draw_text_centered(draw, slide.title, y, font_title(96),
                           (255, 255, 255), line_spacing=4,
                           max_width=CANVAS_W - 140)

    # Subtitle
    y += 20
    draw_text_centered(draw, slide.subtitle, y, font_title_italic(44),
                       (245, 230, 235), line_spacing=10,
                       max_width=CANVAS_W - 160)

    return img


def render_closing(slide: Slide) -> Image.Image:
    img = make_gradient((CANVAS_W, CANVAS_H), (253, 226, 228), (243, 209, 220)).convert("RGB")
    draw = ImageDraw.Draw(img)
    cx = CANVAS_W // 2

    # Big heart background
    big = Image.new("RGBA", (900, 900), (0, 0, 0, 0))
    bd = ImageDraw.Draw(big)
    bd.text((0, 0), "♥", font=font_title(900), fill=(*COLOR_ACCENT_SOFT, 35))
    img.paste(big, ((CANVAS_W - 900) // 2, (CANVAS_H - 900) // 2 + 40), big)

    y = 380
    y = draw_text_centered(draw, slide.eyebrow, y, font_script(64), COLOR_ACCENT)
    y += 30
    y = draw_text_centered(draw, slide.title, y, font_script(170),
                           COLOR_ACCENT, line_spacing=10,
                           max_width=CANVAS_W - 140)
    y += 40
    draw_ornament(draw, cx, y)
    y += 60
    draw_text_centered(draw, slide.subtitle, y, font_title_italic(50),
                       COLOR_INK_SOFT, line_spacing=10,
                       max_width=CANVAS_W - 160)
    return img


# =============================================================
#  Entry point
# =============================================================

def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    print(f"Generando {len(SLIDES)} slides en {OUTPUT}/")
    for i, slide in enumerate(SLIDES, start=1):
        if slide.kind == "title":
            img = render_title(slide)
        elif slide.kind == "closing":
            img = render_closing(slide)
        else:
            img = render_photo(slide)

        out_path = OUTPUT / f"slide_{i:02d}.png"
        img.save(out_path, format="PNG", optimize=True)
        print(f"  ✔ {out_path.name}")
    print("\nListo. Sube los PNG en orden a Instagram (carrusel).")


if __name__ == "__main__":
    main()
