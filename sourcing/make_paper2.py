"""Two paper pieces, drawn properly: smooth cut edges, soft inner shading, torn rim.

Flat polygon fills looked like clip art. This version samples curves at high
resolution, shades the piece with a soft top-left lamp, and gives the cut a
light paper rim plus a thin shadow, the way a cut piece catches light.
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).parent.parent / "assets" / "paper"
OUT.mkdir(parents=True, exist_ok=True)

PAPER = (247, 242, 228)
CREAM = (250, 245, 233)
KRAFT = (196, 164, 121)
INK = (32, 30, 26)
VERM = (176, 56, 43)
S = 3  # supersample


def curve(points, n=90):
    """Catmull-Rom through the points, sampled finely: organic, not faceted."""
    pts = points + points[:2]
    out = []
    for i in range(len(points)):
        p0, p1, p2, p3 = pts[i], pts[i + 1], pts[i + 2], pts[i + 3]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t +
                       (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 +
                       (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t +
                       (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 +
                       (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    return out


def torn(points, rng, amp=6, step=0.02):
    """A torn edge: many small jitters along the path."""
    out = []
    for i in range(len(points) - 1):
        (x0, y0), (x1, y1) = points[i], points[i + 1]
        d = math.hypot(x1 - x0, y1 - y0)
        n = max(2, int(d * step))
        for k in range(n):
            t = k / n
            out.append((x0 + (x1 - x0) * t + rng.uniform(-amp, amp),
                        y0 + (y1 - y0) * t + rng.uniform(-amp, amp)))
    out.append(points[-1])
    return out


def shade(size, base, light=(1.0, 1.0), blur=26):
    """Soft lamp from the top left, so the paper is not a flat fill."""
    w, h = size
    grad = Image.new("L", (w, h), 0)
    px = grad.load()
    for y in range(h):
        for x in range(0, w, 2):
            v = int(255 * max(0.0, 1 - ((x / w) * 0.55 + (y / h) * 0.9) ** 1.1))
            px[x, y] = v
            if x + 1 < w:
                px[x + 1, y] = v
    grad = grad.filter(ImageFilter.GaussianBlur(blur))
    bright = Image.new("RGB", (w, h), tuple(min(255, int(c * 1.06)) for c in base))
    dark = Image.new("RGB", (w, h), tuple(max(0, int(c * 0.90)) for c in base))
    return Image.composite(bright, dark, grad)


def paper_piece(pts, base, seed, edge="cut"):
    rng = random.Random(seed)
    pts = [(x * S, y * S) for x, y in pts]
    pad = 26 * S
    pts = [(x + pad, y + pad) for x, y in pts]
    w = int(max(x for x, _ in pts)) + pad
    h = int(max(y for _, y in pts)) + pad
    if edge == "torn":
        pts = torn(pts, rng, amp=5 * S)

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0.8 * S))  # a cut edge is never razor sharp

    body = shade((w, h), base)

    # the fibre: faint darker specks
    grain = Image.new("L", (w, h), 0)
    gd = ImageDraw.Draw(grain)
    for _ in range(int(w * h / 2600)):
        x, y = rng.randrange(w), rng.randrange(h)
        gd.point((x, y), fill=rng.randint(6, 16))
    grain = grain.filter(ImageFilter.GaussianBlur(0.5))
    body = Image.composite(Image.new("RGB", (w, h), tuple(max(0, c - 12) for c in base)), body, grain)

    # cut rim: lighter paper core, then a whisper of shadow inside
    rim_rng = random.Random(seed + 7)
    rim = Image.new("L", (w, h), 0)
    rp = [(x + rim_rng.uniform(-1, 1) * S, y + rim_rng.uniform(-1, 1) * S) for x, y in pts]
    ImageDraw.Draw(rim).line(rp + [rp[0]], fill=255, width=2 * S)
    rim = rim.filter(ImageFilter.GaussianBlur(1.1 * S))
    body = Image.composite(
        Image.new("RGB", (w, h), tuple(min(255, int(c * 1.16)) for c in base)), body, rim.point(lambda v: int(v * 0.85)))

    body.putalpha(mask)
    body = body.crop(body.getbbox())
    return body.resize((max(1, body.width // S), max(1, body.height // S)), Image.LANCZOS)


def lighthouse():
    """Tower, three bands, lantern, and a torn sea. Drawn as separate cut pieces."""
    canvas = Image.new("RGBA", (520, 620), (0, 0, 0, 0))
    sea = paper_piece(curve([(10, 470), (170, 462), (350, 470), (500, 464),
                             (500, 560), (300, 566), (10, 558)], 50), KRAFT, 3, edge="torn")
    canvas.alpha_composite(sea, (6, 40))
    tower = paper_piece([(196, 96), (296, 96), (352, 470), (140, 470)], CREAM, 5)
    canvas.alpha_composite(tower, (84, 24))
    band = paper_piece([(178, 190), (314, 186), (322, 262), (170, 266)], VERM, 6)
    canvas.alpha_composite(band, (84, 24))
    band2 = paper_piece([(158, 360), (334, 356), (340, 420), (152, 424)], VERM, 7)
    canvas.alpha_composite(band2, (84, 24))
    lamp = paper_piece([(196, 60), (296, 56), (300, 100), (192, 104)], INK, 8)
    canvas.alpha_composite(lamp, (84, 24))
    roof = paper_piece([(196, 20), (296, 16), (246, 62)], VERM, 9)
    canvas.alpha_composite(roof, (84, 24))
    return canvas.crop(canvas.getbbox())


def sheared_page():
    """A page cut into four strips that have shifted, with a word running across the cut."""
    canvas = Image.new("RGBA", (620, 460), (0, 0, 0, 0))
    rng = random.Random(11)
    offsets = [-6, 4, -3, 7]
    for i in range(4):
        y0 = 20 + i * 105
        strip = paper_piece(curve([(20, y0), (600, y0 + 4), (600, y0 + 92), (20, y0 + 96)], 24),
                            CREAM, 20 + i, edge="cut")
        d = ImageDraw.Draw(strip)
        for line in range(4):  # ruled text, dashed where the cut falls
            yy = 24 + line * 20
            d.line([(18, yy), (strip.width - 18, yy)], fill=(120, 112, 96, 255), width=4)
        canvas.alpha_composite(strip, (10 + offsets[i], 10 + i * 4))
    return canvas.crop(canvas.getbbox())


if __name__ == "__main__":
    for fn, name in [(lighthouse, "lighthouse.png"), (sheared_page, "sheared-page.png")]:
        im = fn()
        if max(im.size) > 1100:
            k = 1100 / max(im.size)
            im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        im.save(OUT / name, optimize=True)
        print(f"{name:16} {im.size} {(OUT / name).stat().st_size // 1024} KB")

    files = ["stamp.png", "lighthouse.png", "sheared-page.png"]
    cw, ch = 420, 420
    sheet = Image.new("RGB", (cw * len(files), ch + 24), PAPER)
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        im = Image.open(OUT / f).convert("RGBA")
        im.thumbnail((cw - 30, ch - 20))
        sheet.paste(im, (i * cw + 15, 10), im)
        d.text((i * cw + 15, ch + 4), f, fill=INK)
    sheet.save(OUT / "_sheet.png")
    print("sheet", sheet.size)
