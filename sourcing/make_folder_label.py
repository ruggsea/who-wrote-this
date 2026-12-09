"""Paper-cut pieces for the slides: a manila folder and a scalloped luggage label.

What makes these read as cut paper rather than clip art:
  * outlines are Catmull-Rom splines sampled ~60-90 points per edge,
  * the fill is a soft top-left lamp: two tints composited through a blurred
    diagonal gradient, never a flat colour,
  * faint fibre specks, sparse and blurred,
  * a cut rim 2-3 px at 1.15x the base colour (paper core catching light),
    blurred about 1 px, plus a thin inner shadow just inside it,
  * 3x supersample, LANCZOS down.

Transparent background; no drop shadow is baked in, the deck adds its own.
Palette matches the deck (see make_paper.py). Output: assets/paper/folder.png,
assets/paper/label.png.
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
LAMP_X, LAMP_Y = 0.52, 0.60  # how far the lamp falls off across the piece


# ---------------------------------------------------------------- geometry
def catmull(points, n=10, closed=True):
    """Catmull-Rom through points, n samples per segment."""
    pts = list(points)
    pts = [pts[-1]] + pts + pts[:2] if closed else [pts[0]] + pts + [pts[-1], pts[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append((
                0.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                0.5 * (2 * p1[1] + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3),
            ))
    return out


def resample(pts, step, closed=True):
    """Dense resample along the path at about step px, keeping the shape."""
    out = []
    n = len(pts)
    for i in (range(n) if closed else range(n - 1)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        k = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for j in range(k):
            t = j / k
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    if not closed:
        out.append(pts[-1])
    return out


def resample_torn(pts, rng, amp, step):
    """Retrace a closed path with many small jitters: a torn, fibrous edge."""
    out = []
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        k = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for j in range(k):
            t = j / k
            out.append((x0 + (x1 - x0) * t + rng.uniform(-amp, amp),
                        y0 + (y1 - y0) * t + rng.uniform(-amp, amp)))
    return out


def offset_poly(pts, d):
    """Offset a dense closed polygon inward by d along vertex normals."""
    n = len(pts)
    out = []
    for i in range(n):
        px, py = pts[(i - 1) % n]
        nx, ny = pts[(i + 1) % n]
        tx, ty = nx - px, ny - py
        L = math.hypot(tx, ty) or 1.0
        ox, oy = ty / L, -tx / L  # inward normal, screen-coord clockwise polygon
        out.append((pts[i][0] - ox * d, pts[i][1] - oy * d))
    return out


def rrect(x0, y0, x1, y1, r, per_corner=6):
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0),
                       (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(per_corner):
            a = math.radians(a0 + 90 * k / per_corner)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


# ---------------------------------------------------------------- rendering
def lamp(w, h, base):
    """Soft lamp from the top left: two tints through a blurred diagonal gradient."""
    gx = Image.linear_gradient("L").resize((w, 8), Image.BILINEAR)          # 0 left -> 255 right
    gy = Image.linear_gradient("L").rotate(90, expand=True).resize((8, h))  # 255 top -> 0 bottom
    gx = gx.resize((w, h), Image.NEAREST)
    gy = gy.resize((w, h), Image.NEAREST)
    # falloff = LAMP_X*(x/w) + LAMP_Y*(y/h); brighter where it is small
    wts = LAMP_X + LAMP_Y
    gxf = Image.eval(gx, lambda v: int(v * LAMP_X / wts))
    gyf = Image.eval(gy, lambda v: int((255 - v) * LAMP_Y / wts))
    grad = Image.eval(Image.blend(gxf, gyf, 0.5), lambda v: 255 - min(255, v * 2))
    grad = grad.filter(ImageFilter.GaussianBlur(min(w, h) * 0.06 + 8))
    bright = Image.new("RGB", (w, h), tuple(min(255, int(c * 1.075)) for c in base))
    dark = Image.new("RGB", (w, h), tuple(int(c * 0.855) for c in base))
    return Image.composite(bright, dark, grad)


def fibre(w, h, seed):
    """Sparse dark specks and short fibres, lightly blurred."""
    rng = random.Random(seed)
    lay = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(lay)
    for _ in range(int(w * h / 5200)):
        d.point((rng.randrange(w), rng.randrange(h)), fill=rng.randint(5, 15))
    for _ in range(int(w * h / 40000)):
        x, y = rng.randrange(w), rng.randrange(h)
        a = rng.uniform(0, math.pi)
        L = rng.randint(4, 12)
        d.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], fill=rng.randint(6, 12), width=1)
    return lay.filter(ImageFilter.GaussianBlur(1.0))


def render(pts, base, seed, edge="cut", rim_scale=1.15, inner=1.0, rim_w=2.0):
    """One cut piece: lamp fill, fibre, cut rim at rim_scale, thin inner shadow."""
    rng = random.Random(seed)
    pts = [(x * S, y * S) for x, y in pts]
    pad = 14 * S
    pts = [(x + pad, y + pad) for x, y in pts]
    w = int(max(x for x, _ in pts)) + pad
    h = int(max(y for _, y in pts)) + pad

    if edge == "torn":
        pts = resample_torn(pts, rng, amp=1.5 * S, step=2.0 * S)

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0.5 * S))  # a cut edge is never razor sharp

    body = lamp(w, h, base)
    lay = fibre(w, h, seed + 1)
    dark = Image.new("RGB", (w, h), tuple(max(0, int(c * 0.955)) for c in base))
    body = Image.composite(dark, body, lay.point(lambda v: min(255, v * 3)))

    # thin inner shadow just inside the silhouette
    inner_mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(inner_mask).polygon(offset_poly(pts, 2.2 * S), fill=255)
    band = Image.composite(Image.new("L", (w, h), 0), mask, inner_mask)
    band = band.filter(ImageFilter.GaussianBlur(1.2 * S))
    body = Image.composite(Image.new("RGB", (w, h), tuple(int(c * 0.90) for c in base)), body,
                           band.point(lambda v: int(v * inner)))

    # cut rim: the paper core, ~2.5 px at rim_scale (on the palette colour, not the shaded fill)
    rim = Image.new("L", (w, h), 0)
    ImageDraw.Draw(rim).line(pts + [pts[0]], fill=255, width=int(rim_w * S), joint="curve")
    rim = rim.filter(ImageFilter.GaussianBlur(0.55 * S))
    core = tuple(min(255, int(c * rim_scale)) for c in base)
    body = Image.composite(Image.new("RGB", (w, h), core), body, rim.point(lambda v: int(v * 0.92)))

    body.putalpha(mask)
    body = body.crop(body.getbbox())
    return body.resize((max(1, body.width // S), max(1, body.height // S)), Image.LANCZOS)


# ---------------------------------------------------------------- pieces
def folder():
    """Manila folder at a slight angle: tab upper left, cream sheet torn, fold at the tab."""
    W, H = 900, 620
    lean_k = 0.070  # the slight angle: verticals lean right as y grows

    def lean(pts):
        return [(x + lean_k * (y - 40), y * 1.16) for x, y in pts]

    # the cream sheet inside, its torn lip standing proud of the folder's top edge
    sheet = catmull(lean([
        (150, 120), (400, 112), (640, 118), (740, 128),
        (752, 340), (700, 360), (150, 356), (130, 330),
    ]), n=10)
    cream = render(sheet, CREAM, 23, edge="torn", rim_scale=1.05, inner=0.7)

    # the folder: tab upper left (x 56-330, top y 168), body top y 236, rounded, leaning
    back_pts = catmull(lean([
        (56, 168), (250, 166), (330, 172), (352, 212), (392, 232), (470, 234),
        (800, 242), (866, 286), (872, 500), (860, 552), (800, 572), (110, 572),
        (62, 550), (50, 496), (52, 216),
    ]), n=10)
    back = render(back_pts, KRAFT, 21)

    # front leaf: a slightly lighter cut card below the fold, rounded lower corners
    front_pts = catmull(lean([
        (60, 268), (300, 260), (560, 266), (866, 280), (872, 500), (860, 552),
        (800, 572), (110, 572), (62, 550), (50, 496), (52, 310),
    ]), n=10)
    front = render(front_pts, tuple(min(255, int(c * 1.05)) for c in KRAFT), 22)

    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(cream, (20, 8))
    canvas.alpha_composite(back, (14, 18))
    canvas.alpha_composite(front, (14, 18))

    # the fold: the tab's lower edge as a crease, darker line with a light lip above it
    fold = catmull(lean([(58, 266), (200, 262), (300, 262), (352, 268), (400, 280), (470, 282)]),
                   n=16, closed=False)
    co = [(x + 14, y + 18) for x, y in fold]
    d = ImageDraw.Draw(canvas)
    d.line([(x, y - 3) for x, y in co],
           fill=tuple(min(255, int(c * 1.13)) for c in KRAFT) + (180,), width=2, joint="curve")
    d.line(co, fill=tuple(int(c * 0.76) for c in KRAFT) + (255,), width=3, joint="curve")

    return canvas.crop(canvas.getbbox())


def label():
    """Scalloped luggage label: cream card, vermilion inner rule, punched hole at left."""
    W, H = 980, 520
    base = catmull(rrect(120, 80, 960, 460, 54, per_corner=6), n=12)
    base = resample(base, 2.0)  # hi-res spacing for the scallop walk

    per = sum(math.dist(base[i], base[(i + 1) % len(base)]) for i in range(len(base)))
    n_sc = max(20, int(round(per / 86)))
    step = per / n_sc
    sr = step * 0.38

    scalloped = []
    acc = 0.0
    for i in range(len(base)):
        ax, ay = base[i]
        bx, by = base[(i + 1) % len(base)]
        seg = math.dist((ax, ay), (bx, by)) or 1.0
        scalloped.append((ax, ay))
        acc += seg
        if acc >= step:
            acc -= step
            tx, ty = (bx - ax) / seg, (by - ay) / seg
            nx, ny = ty, -tx
            for k in range(1, 9):
                a = math.pi * k / 9
                scalloped.append((bx - tx * sr * math.cos(a) + nx * sr * math.sin(a),
                                  by - ty * sr * math.cos(a) + ny * sr * math.sin(a)))
    sm = []
    n = len(scalloped)
    for i in range(n):
        a_, b_, c_ = scalloped[(i - 1) % n], scalloped[i], scalloped[(i + 1) % n]
        sm.append(((a_[0] + 2 * b_[0] + c_[0]) / 4, (a_[1] + 2 * b_[1] + c_[1]) / 4))

    card = render(sm, CREAM, 31, rim_scale=1.13, inner=0.75, rim_w=2.2)
    d = ImageDraw.Draw(card)

    hx, hy, hr = 84, card.height / 2, 13
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(0, 0, 0, 0))
    d.ellipse([hx - hr - 1, hy - hr - 1, hx + hr + 1, hy + hr + 1],
              outline=tuple(min(255, int(c * 1.15)) for c in CREAM) + (200,), width=2)

    # vermilion inner rule: follow the running length of the card, not the scrunched offset
    inset = offset_poly(sm, 52)
    xmin = min(x for x, _ in inset)
    xmax = max(x for x, _ in inset)
    rule = [(x, y) for x, y in inset if not (x < xmin + 30)]  # open a gap at the punch
    blob = max(range(len(rule)), key=lambda i: rule[i][0])  # a point on the rounded end
    rule = rule[blob:] + rule[:blob]
    d.line(rule + [rule[0]], fill=VERM + (255,), width=4, joint="curve")

    return card.crop(card.getbbox())


if __name__ == "__main__":
    for fn, name, cap in [(folder, "folder.png", 1100), (label, "label.png", 1000)]:
        im = fn()
        if max(im.size) > cap:
            k = cap / max(im.size)
            im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
        im.save(OUT / name, optimize=True)
        print(f"{name:12} {im.size}  {(OUT / name).stat().st_size / 1024:.0f} KB")
