"""Open Graph kapak görselleri (1200 × 630 PNG), PIL ile.

Kobalt zemin, sağda soluk Smith abağı, üstte turuncu etiket, ortada başlık, altta marka.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H = 1200, 630
COB, HOT, WHITE = (18, 64, 224), (255, 74, 28), (255, 255, 255)
FD = "/usr/share/fonts/opentype/inter/"
F_TITLE = FD + "InterDisplay-Bold.otf"
F_SANS = FD + "Inter-SemiBold.otf"
F_MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"


def _font(p, s):
    try:
        return ImageFont.truetype(p, s)
    except OSError:
        return ImageFont.load_default()


def _wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) <= width:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _smith(d, cx, cy, r):
    col = (255, 255, 255, 46)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    for rr in (0.25, 0.5, 1, 2):                      # sabit direnç daireleri
        rad = r / (1 + rr)
        c = cx + r - rad
        d.ellipse([c - rad, cy - rad, c + rad, cy + rad], outline=col, width=2)
    for xx in (0.5, 1, 2):                            # sabit reaktans yayları (kırpılmış)
        rad = r / xx
        for s in (-1, 1):
            c = cy + s * rad
            d.arc([cx + r - rad, c - rad, cx + r + rad, c + rad], 0, 360, fill=col, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=col, width=2)


def make(out_rel, title, kicker):
    out = ROOT / out_rel
    out.parent.mkdir(parents=True, exist_ok=True)
    base = Image.new("RGB", (W, H), COB)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    _smith(ImageDraw.Draw(layer), 1010, 300, 330)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([1010 - 330, 300 - 330, 1010 + 330, 300 + 330], fill=255)
    clipped = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    clipped.paste(layer, (0, 0), mask)
    base.paste(clipped, (0, 0), clipped)
    d = ImageDraw.Draw(base)
    d.text((72, 70), kicker.upper(), font=_font(F_MONO, 26), fill=HOT)
    size = 76
    while True:
        ft = _font(F_TITLE, size)
        lines = _wrap(d, title, ft, 860)
        if len(lines) <= 4 or size <= 48:
            break
        size -= 6
    y = 140
    for ln in lines[:5]:
        d.text((72, y), ln, font=ft, fill=WHITE)
        y += int(size * 1.12)
    fb = _font(F_TITLE, 40)
    x = 72
    for part, col in (("doruk", WHITE), (".", HOT), ("yıldön", WHITE)):
        d.text((x, 535), part, font=fb, fill=col)
        x += d.textlength(part, font=fb)
    d.text((W - 72, 548), "dorukyldn.github.io", font=_font(F_SANS, 26), fill=(205, 216, 255), anchor="ra")
    base.save(out, "PNG")
    return out_rel
