"""Paper-cut pieces for the slides. Flat fills, faint fibre, a darker cut rim, torn and scissor edges.

No shadow is baked in; the deck adds its own. Palette matches the deck.
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).parent.parent / "assets" / "paper"
OUT.mkdir(parents=True, exist_ok=True)

PAPER = (247, 242, 228)
CREAM = (252, 248, 236)
KRAFT = (200, 169, 126)
INK = (28, 26, 22)
VERM = (180, 57, 44)
GOLD = (200, 154, 60)
SS = 2  # supersample


def fibre(size, seed):
    """Faint paper grain: short strokes and specks, deterministic."""
    rng = random.Random(seed)
    layer = Image.new("L", size, 0)
    d = ImageDraw.Draw(layer)
    w, h = size
    for _ in range(int(w * h / 900)):
        x, y = rng.randrange(w), rng.randrange(h)
        a = rng.randint(2, 7)
        d.point((x, y), fill=a)
    for _ in range(int(w * h / 9000)):
        x, y = rng.randrange(w), rng.randrange(h)
        d.line((x, y, x + rng.randint(3, 9), y + rng.randint(-2, 2)), fill=rng.randint(4, 9), width=1)
    return layer.filter(ImageFilter.GaussianBlur(0.4))


def wobble(pts, rng, amp=2.0):
    out = []
    for x, y in pts:
        out.append((x + rng.uniform(-amp, amp), y + rng.uniform(-amp, amp)))
    return out


def torn_edge(pts, rng, amp=7, step=14):
    """Insert a jagged run between consecutive points."""
    out = []
    for i, (x, y) in enumerate(pts):
        out.append((x, y))
        nx, ny = pts[(i + 1) % len(pts)]
        dist = math.hypot(nx - x, ny - y)
        n = max(1, int(dist / step))
        for k in range(1, n):
            t = k / n
            px = x + (nx - x) * t + rng.uniform(-amp, amp)
            py = y + (ny - y) * t + rng.uniform(-amp, amp)
            out.append((px, py))
    return out


def piece(pts, colour, seed, torn=False, s=SS):
    pts = [(x * s, y * s) for x, y in pts]
    w = int(max(x for x, _ in pts)) + 40 * s
    h = int(max(y for _, y in pts)) + 40 * s
    rng = random.Random(seed)
    pts = torn_edge(pts, rng, amp=4 * s) if torn else wobble(pts, rng, 1.2 * s)

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)

    body = Image.new("RGBA", (w, h), colour + (255,))
    grain = fibre((w, h), seed + 1).point(lambda v: int(v * 1.6))
    dark = Image.new("RGBA", (w, h), tuple(max(0, int(c * 0.82)) for c in colour) + (255,))
    body = Image.composite(dark, body, grain)

    rim = Image.new("L", (w, h), 0)
    ImageDraw.Draw(rim).line(pts + [pts[0]], fill=255, width=3 * s, joint="curve")
    rim = rim.filter(ImageFilter.GaussianBlur(0.6 * s))
    edge_col = tuple(int(c * 0.72) for c in colour) if not torn else tuple(min(255, int(c * 1.12)) for c in colour)
    edging = Image.new("RGBA", (w, h), edge_col + (255,))
    body = Image.composite(edging, body, rim.point(lambda v: int(v * 0.9)))

    body.putalpha(mask)
    body = body.crop(body.getbbox())
    return body.resize((max(1, body.width // s), max(1, body.height // s)), Image.LANCZOS)


def save(im, name, long_side=1100):
    w, h = im.size
    k = long_side / max(w, h)
    if k < 1:
        im = im.resize((int(w * k), int(h * k)), Image.LANCZOS)
    im.save(OUT / name, optimize=True)
    return im.size


def stamp():
    """Perforated square, cream, with a vermilion inner rule and the word FLAGGED."""
    size = 620
    pts = [(20, 20), (size, 20), (size, size), (20, size)]
    body = piece(pts, CREAM, 11)
    d = ImageDraw.Draw(body)
    d.rectangle([40, 40, body.width - 40, body.height - 40], outline=VERM, width=6)
    # perforation bites
    for i in range(1, 10):
        t = i / 10 * body.width
        for x, y in ((t, 0), (t, body.height)):
            r = 9
            d.ellipse([x - r, y - r, x + r, y + r], fill=(0, 0, 0, 0))
    return body


def folder():
    body = piece([(40, 90), (300, 90), (330, 130), (620, 130), (620, 470), (40, 470)], KRAFT, 21)
    sheet = piece([(80, 60), (560, 60), (560, 150), (80, 150)], PAPER, 22, torn=True)
    out = Image.new("RGBA", body.size, (0, 0, 0, 0))
    out.alpha_composite(sheet, (10, 0))
    out.alpha_composite(body, (0, 70))
    return out.crop(out.getbbox())


def label():
    body = piece([(30, 40), (520, 30), (540, 150), (40, 165)], CREAM, 31, torn=True)
    d = ImageDraw.Draw(body)
    d.rectangle([30, 30, body.width - 30, body.height - 30], outline=VERM, width=4)
    return body


def scissors():
    blade = piece([(20, 40), (300, 20), (320, 60), (40, 80)], INK, 41)
    blade2 = piece([(20, 140), (300, 160), (320, 120), (40, 100)], INK, 42)
    ring1 = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    ImageDraw.Draw(ring1).ellipse([6, 6, 114, 114], outline=VERM, width=16)
    ring2 = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    ImageDraw.Draw(ring2).ellipse([6, 6, 114, 114], outline=VERM, width=16)
    out = Image.new("RGBA", (760, 300), (0, 0, 0, 0))
    out.alpha_composite(blade, (140, 20))
    out.alpha_composite(blade2, (140, 120))
    out.alpha_composite(ring1, (10, 0))
    out.alpha_composite(ring2, (10, 130))
    return out.crop(out.getbbox())


def cancel_slip():
    """A cream sheet pasted over a cancelled passage, lifted at one corner."""
    under = piece([(20, 30), (600, 20), (610, 300), (30, 310)], PAPER, 51, torn=True)
    d = ImageDraw.Draw(under)
    for y in range(60, 260, 34):  # the cancelled text, as ruled strokes
        d.line([(60, y), (560, y + 3)], fill=(120, 112, 96), width=6)
    over = piece([(10, 10), (590, 4), (600, 240), (14, 250)], CREAM, 52, torn=True)
    lifted = Image.new("RGBA", over.size, (0, 0, 0, 0))
    lifted.alpha_composite(over, (0, -26))  # peeled up
    d2 = ImageDraw.Draw(lifted)
    d2.polygon([(0, over.height - 60), (70, over.height - 90), (0, over.height)], fill=VERM + (255,))
    out = Image.new("RGBA", (660, 340), (0, 0, 0, 0))
    out.alpha_composite(under, (20, 30))
    out.alpha_composite(lifted, (20, 20))
    return out.crop(out.getbbox())


def magnifier():
    ring = Image.new("RGBA", (520, 520), (0, 0, 0, 0))
    d = ImageDraw.Draw(ring)
    d.ellipse([20, 20, 460, 460], outline=KRAFT, width=52)
    handle = piece([(0, 0), (60, 0), (90, 26), (30, 34)], KRAFT, 61)
    ring.alpha_composite(handle.rotate(-45, expand=True), (330, 350))
    return ring.crop(ring.getbbox())


def lighthouse():
    tower = piece([(150, 40), (250, 40), (300, 380), (100, 380)], CREAM, 71)
    band1 = piece([(140, 120), (258, 120), (268, 200), (130, 200)], VERM, 72)
    band2 = piece([(124, 280), (276, 280), (286, 350), (114, 350)], VERM, 73)
    lamp = piece([(150, 10), (250, 10), (250, 40), (150, 40)], INK, 74)
    sea = piece([(20, 380), (380, 372), (390, 460), (10, 470)], KRAFT, 75, torn=True)
    out = Image.new("RGBA", (420, 500), (0, 0, 0, 0))
    out.alpha_composite(sea, (10, 10))
    out.alpha_composite(tower, (60, 20))
    out.alpha_composite(band1, (64, 20))
    out.alpha_composite(band2, (60, 20))
    out.alpha_composite(lamp, (85, 10))
    return out.crop(out.getbbox())


if __name__ == "__main__":
    made = {}
    for fn, name in [
        (stamp, "stamp.png"),
        (folder, "folder.png"),
        (label, "label.png"),
        (scissors, "scissors.png"),
        (cancel_slip, "cancel-slip.png"),
        (magnifier, "magnifier.png"),
        (lighthouse, "lighthouse.png"),
    ]:
        im = fn()
        made[name] = save(im, name)
        print(f"{name:18} {made[name]}  {(OUT / name).stat().st_size // 1024} KB")

    # contact sheet on the deck's paper
    files = sorted(OUT.glob("*.png"))
    cw, ch = 400, 330
    cols = 4
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw, rows * (ch + 18)), PAPER)
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGBA")
        im.thumbnail((cw - 24, ch - 12))
        x = (i % cols) * cw + 12
        y = (i // cols) * (ch + 18) + 8
        sheet.paste(im, (x, y), im)
        d.text((x, y + ch - 22), f.name, fill=INK)
    sheet.save(OUT / "_sheet.png")
    print("sheet", sheet.size)
