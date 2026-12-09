"""Two paper-cut pieces: an 18th-century paste-over slip, and a kraft magnifier.

Idiom as make_paper2.py (Catmull-Rom edges, soft lamp, cut rim, fibre), pushed further:
  - edges: Catmull-Rom at ~55 points per segment, then a band-limited wandering offset,
    so a torn edge reads as fibre and a cut edge stays true
  - lamp: two tints composited through a blurred diagonal gradient (soft falloff, no clip)
  - cut rim: a line at 1.15x base right at the edge, blurred 1px, with a thin shadow band
    just inside it. Drawn on both sides of a hole (the magnifier's annulus).
  - supersampled 3x, downscaled LANCZOS, transparent background, no baked drop shadow

Output: assets/paper/cancel-slip.png, assets/paper/magnifier.png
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

S = 3


def blur(v):
    """v final pixels, in supersampled units."""
    return v * S


# ---------------------------------------------------------------- geometry


def catmull(points, n=55, closed=True):
    if closed:
        pts = [points[-1]] + list(points) + [points[0], points[1]]
    else:
        pts = [points[0], points[0]] + list(points) + [points[-1], points[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t
                       + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                       + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t
                       + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                       + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    return out


def resample(poly, step):
    """Even arc-length spacing along a closed polyline."""
    segs, total = [], 0.0
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        segs.append((a, b, d))
        total += d
    n = max(16, int(total / step))
    out, target, acc = [], 0.0, 0.0
    for a, b, d in segs:
        if d <= 0:
            continue
        while target <= acc + d:
            t = (target - acc) / d
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            target += step
        acc += d
    return out or list(poly)


def tear(poly, rng, amp_mm_ss, amp_fine_ss):
    """Torn edge, supersampled units: two slow lobes, a mid wave, a fine fibre ripple."""
    n = len(poly)
    s = [0.0]
    for i in range(1, n):
        s.append(s[-1] + math.hypot(poly[i][0] - poly[i - 1][0], poly[i][1] - poly[i - 1][1]))
    total = (s[-1] + math.hypot(poly[0][0] - poly[-1][0], poly[0][1] - poly[-1][1])) or 1.0
    ph = [rng.uniform(0, 6.28) for _ in range(4)]
    out = []
    for i, (x, y) in enumerate(poly):
        a, b = poly[(i - 1) % n], poly[(i + 1) % n]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        u = s[i] / total
        off = (amp_mm_ss * (0.62 * math.sin(u * 2 * math.pi * 3.1 + ph[0])
                            + 0.38 * math.sin(u * 2 * math.pi * 7.7 + ph[1]))
               + amp_fine_ss * (0.68 * math.sin(u * 2 * math.pi * 39 + ph[2])
                                + 0.32 * math.sin(u * 2 * math.pi * 91 + ph[3]))
               + 0.10 * amp_fine_ss * rng.gauss(0, 1))
        out.append((x + nx * off, y + ny * off))
    return out


# ---------------------------------------------------------------- paper


def lamp(size, base, strength=0.125):
    """Soft lamp: a blurred diagonal gradient bends two tints of base together."""
    w, h = size
    g = Image.new("L", (w, h), 0)
    px = g.load()
    sw, sh = max(1, w // 160), max(1, h // 160)
    for yy in range(0, h, sh):
        for xx in range(0, w, sw):
            t = (xx / w) * 0.60 + (yy / h) * 0.40
            v = int(255 * max(0.0, min(1.0, 1.0 - t)) ** 1.05)
            for j in range(sh):
                row = yy + j
                if row >= h:
                    break
                for i in range(sw):
                    if xx + i < w:
                        px[xx + i, row] = v
    g = g.filter(ImageFilter.GaussianBlur(blur(34)))
    lo, hi = g.getextrema()
    g = g.point(lambda v: int(255 * (v - lo) / max(1, hi - lo)))  # unclipped
    bright = Image.new("RGB", (w, h), tuple(min(255, int(c * (1 + strength))) for c in base))
    dark = Image.new("RGB", (w, h), tuple(max(0, int(c * (1 - strength))) for c in base))
    return Image.composite(bright, dark, g)


def fibre(size, rng, density=1 / 1100):
    w, h = size
    dark = Image.new("L", (w, h), 0)
    light = Image.new("L", (w, h), 0)
    dd, dl = ImageDraw.Draw(dark), ImageDraw.Draw(light)
    for _ in range(int(w * h * density)):
        x, y = rng.randrange(w), rng.randrange(h)
        r = rng.uniform(0.7, 1.9) * S
        dd.ellipse([x, y, x + r, y + r], fill=rng.randint(14, 36))
    for _ in range(int(w * h * density / 3.0)):
        x, y = rng.randrange(w), rng.randrange(h)
        l = rng.uniform(2.6, 12.0) * S
        a = rng.uniform(-0.6, 0.6)
        dl.line((x, y, x + l * math.cos(a), y + l * math.sin(a)), fill=rng.randint(10, 22),
                width=max(1, int(round(0.7 * S))))
    return (dark.filter(ImageFilter.GaussianBlur(blur(0.8))),
            light.filter(ImageFilter.GaussianBlur(blur(1.0))))


def surface(size, base, rng, density=1 / 1100, lamp_strength=0.125):
    body = lamp(size, base, lamp_strength)
    dark, light = fibre(size, rng, density)
    body = Image.composite(Image.new("RGB", size, tuple(max(0, c - 11) for c in base)), body,
                           dark.point(lambda v: int(v * 0.80)))
    body = Image.composite(Image.new("RGB", size, tuple(min(255, c + 8) for c in base)), body,
                           light.point(lambda v: int(v * 0.65)))
    return body


def cut_rim(mask, base, rim_gain=1.15, rim_px=2.4, shadow=0.16, outer=True):
    """A line at rim_gain x base right at the edge, and a thin shadow just inside it."""
    w, h = mask.size
    r_ss = max(1, int(round(rim_px * S)))
    er = mask.filter(ImageFilter.MinFilter(2 * r_ss + 1))
    ring = Image.new("L", (w, h), 0)
    ring.paste(mask)
    ring = Image.composite(ring, Image.new("L", (w, h), 0), er)
    ring = ring.filter(ImageFilter.GaussianBlur(blur(1.0)))

    er2 = mask.filter(ImageFilter.MinFilter(2 * int(r_ss * 2.4) + 1))
    sh = Image.new("L", (w, h), 0)
    sh.paste(mask)
    sh = Image.composite(sh, Image.new("L", (w, h), 0), er2)
    sh = Image.composite(Image.new("L", (w, h), 0), sh, er)
    sh = sh.filter(ImageFilter.GaussianBlur(blur(1.1)))
    return ring, sh, shadow


def make_piece(poly_ss, base, seed, amp_mm=1.8, amp_fine=3.0, rim_gain=1.15, rim_px=2.4,
               shadow=0.16, density=1 / 1100, lamp_strength=0.125, pad=10):
    """A cut paper piece. poly_ss is a closed polyline in supersampled units, final px * S."""
    rng = random.Random(seed)
    dense = resample(poly_ss, blur(0.7))
    edge = tear(dense, rng, amp_mm * S, amp_fine * S)
    minx = min(p[0] for p in edge) - pad * S
    miny = min(p[1] for p in edge) - pad * S
    w = int(max(p[0] for p in edge) - minx + pad * S) + 1
    h = int(max(p[1] for p in edge) - miny + pad * S) + 1
    e = [(x - minx, y - miny) for x, y in edge]

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon(e, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(blur(0.55)))

    body = surface((w, h), base, rng, density, lamp_strength)
    ring, sh, amount = cut_rim(mask, base, rim_gain, rim_px, shadow)
    body = Image.composite(
        Image.new("RGB", (w, h), tuple(max(0, c - int(255 * amount)) for c in base)),
        body, sh.point(lambda v: int(v * 0.8)))
    core = tuple(min(255, int(c * rim_gain)) for c in base)
    body = Image.composite(Image.new("RGB", (w, h), core), body, ring.point(lambda v: int(v * 0.92)))
    body.putalpha(mask)
    return body.convert("RGBA"), (minx, miny)


def finish(canvas_ss, w_max):
    box = canvas_ss.getbbox()
    im = canvas_ss.crop(box).convert("RGBA").resize(
        (max(1, (box[2] - box[0]) // S), max(1, (box[3] - box[1]) // S)), Image.LANCZOS)
    if im.width > w_max:
        k = w_max / im.width
        im = im.resize((w_max, int(round(im.height * k))), Image.LANCZOS)
    return im


def over(base, layer, gain=1.0):
    """Multiply-composite an RGB layer onto an RGBA piece by its own alpha."""
    a = layer.split()[3].point(lambda v: int(v * gain))
    out = base.copy()
    rgb = Image.composite(layer.convert("RGB"), base.convert("RGB"), a)
    out.paste(rgb, (0, 0))
    out.putalpha(base.split()[3])
    return out


# ---------------------------------------------------------------- piece 1


def ruled_text(draw, box_ss, rng, ink, width_px=1.0):
    """Hand-set text: words of uneven length on a baseline, ascenders, descenders."""
    x0, y0, x1, y1 = box_ss
    lead = int(15 * S)
    y = y0
    while y < y1 - lead:
        start = x0 + rng.randint(0, int(4 * S))
        end = x1 - rng.randint(0, int(10 * S))
        x = start
        while x < end - 9 * S:
            wl = rng.uniform(9, 38) * S
            if x + wl > end:
                break
            th = max(1, int(round(width_px * 1.05 * S)))
            draw.line((x, y + rng.uniform(-0.3, 0.3) * S, x + wl, y + rng.uniform(-0.3, 0.3) * S),
                      fill=ink, width=th)
            if rng.random() < 0.10:
                dy = -rng.uniform(3.5, 5.5) * S if rng.random() < 0.6 else rng.uniform(3, 5) * S
                draw.line((x + wl * 0.45, y, x + wl * 0.45 + rng.uniform(-1, 1) * S, y + dy),
                          fill=ink, width=max(1, int(th * 0.85)))
            x += wl + rng.uniform(5, 10) * S
        y += lead


def struck_block(draw, box_ss, rng):
    """Lines with a stroke through them, the way an author cancels a passage."""
    x0, y0, x1, y1 = box_ss
    ruled_text(draw, (x0, y0, x1, y1), rng, (146, 132, 112, 255), width_px=0.95)
    n = max(2, int((y1 - y0) / (15 * S * 2.6)))
    for k in range(n):
        yy = y0 + int((y1 - y0) * (k + 0.5) / n)
        draw.line((x0 - 2 * S, yy, x1 + 4 * S, yy + rng.uniform(-1, 1.6) * S),
                  fill=(110, 94, 78, 225), width=max(1, int(1.6 * S)))


def cancel_slip(W=1100):
    rng = random.Random(4)
    CW, CH = 1120, 690
    canvas = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0))

    # ---- the page underneath: torn, a little out of true
    page_pts = [(8, 12), (CW * 0.24, 6), (CW * 0.47, 11), (CW * 0.71, 5), (CW * 0.9, 9),
                (CW - 9, 15), (CW - 6, CH * 0.3), (CW - 11, CH * 0.58), (CW - 7, CH * 0.83),
                (CW - 12, CH - 10),
                (CW * 0.78, CH - 6), (CW * 0.52, CH - 12), (CW * 0.3, CH - 7), (CW * 0.12, CH - 11),
                (7, CH - 8), (11, CH * 0.72), (6, CH * 0.44), (12, CH * 0.18)]
    page, (px, py) = make_piece(catmull([(x * S, y * S) for x, y in page_pts], 45),
                                PAPER, seed=11, amp_mm=2.4, amp_fine=3.2,
                                rim_gain=1.10, rim_px=2.0, shadow=0.12,
                                density=1 / 1500, lamp_strength=0.155)

    # printed text, and the cancelled passage in the lower middle
    txt = Image.new("RGBA", page.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(txt)
    m = 30 * S
    ruled_text(td, (m, m + 6 * S, page.width - m, page.height - m), rng, (126, 113, 96, 235))
    can = Image.new("RGBA", page.size, (0, 0, 0, 0))
    struck_block(ImageDraw.Draw(can),
                 (m + int(22 * S), int(page.height * 0.52), page.width - m - int(26 * S),
                  int(page.height * 0.93)), random.Random(9))
    txt.alpha_composite(can.filter(ImageFilter.GaussianBlur(blur(0.35))))
    txt = txt.filter(ImageFilter.GaussianBlur(blur(0.3)))
    page = over(page, txt, 0.88)
    canvas.alpha_composite(page, (int(px), int(py)))

    # ---- the slip: pasted over the cancelled block, its bottom-left corner lifted
    sx, sy, sw, sh = 168, 132, 780, 468
    slip_pts = [(sx + 4, sy + 12), (sx + sw * 0.2, sy + 4), (sx + sw * 0.45, sy + 10),
                (sx + sw * 0.7, sy + 3), (sx + sw * 0.88, sy + 8), (sx + sw - 3, sy + 16),
                (sx + sw - 6, sy + sh * 0.32), (sx + sw - 2, sy + sh * 0.58),
                (sx + sw - 8, sy + sh * 0.8), (sx + sw - 4, sy + sh - 12),
                (sx + sw * 0.8, sy + sh - 5), (sx + sw * 0.62, sy + sh - 10),
                (sx + sw * 0.5, sy + sh - 4),
                (sx + 6, sy + sh - 6),
                (sx + 10, sy + sh * 0.76), (sx + 4, sy + sh * 0.5), (sx + 12, sy + sh * 0.26)]
    slip_dense = catmull([(x * S, y * S) for x, y in slip_pts], 50)

    # the fold line, from the left edge to the bottom edge, near the bottom-left corner
    ax, ay = sx + 8, sy + sh - 168
    bx, by = sx + 236, sy + sh - 6

    def side(x, y):
        return (x - ax) * (by - ay) - (y - ay) * (bx - ax)   # >0 toward the bottom-left corner

    runs, cur = [], []
    for x, y in slip_dense:
        if side(x, y) > 0:
            cur.append((x, y))
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    main = max(runs, key=len)
    body_pts = resample(main + [(bx, by), (ax, ay)], 1.5)
    body, (bx0, by0) = make_piece(body_pts, CREAM, seed=21, amp_mm=0.9, amp_fine=1.6,
                                 rim_gain=1.15, rim_px=1.9, shadow=0.10,
                                 density=1 / 1100, lamp_strength=0.105, pad=8)
    canvas.alpha_composite(body, (int(bx0), int(by0)))

    # ---- the curl: the slip's paper turned up over the corner, so we see its back
    nrm = (math.sin(math.atan2(by - ay, bx - ax)) * -1, math.cos(math.atan2(by - ay, bx - ax)))
    nrm = (-nrm[0], -nrm[1])
    nl = math.hypot(*nrm)
    nrm = (nrm[0] / nl, nrm[1] / nl)
    if side(ax + nrm[0] * 20, ay + nrm[1] * 20) < 0:
        nrm = (-nrm[0], -nrm[1])

    span = math.hypot(bx - ax, by - ay)
    arc = []
    for k in range(11):
        t = k / 10
        cx_ = ax + (bx - ax) * t
        cy_ = ay + (by - ay) * t
        bow = math.sin(math.pi * t) * span * 0.26
        arc.append((cx_ + nrm[0] * bow, cy_ + nrm[1] * bow))
    curl_poly = [(ax, ay)] + arc[1:-1] + [(bx, by)]
    curl_poly += [(bx - nrm[0] * 4, by - nrm[1] * 4),
                  ((ax + bx) / 2 - nrm[0] * 8, (ay + by) / 2 - nrm[1] * 8),
                  (ax - nrm[0] * 4, ay - nrm[1] * 4)]
    curl_dense = catmull([(x * S, y * S) for x, y in curl_poly], 45)
    curl_back = tuple(max(0, int(c * 0.955)) for c in CREAM)
    curl, (cx0, cy0) = make_piece(curl_dense, curl_back, seed=33, amp_mm=0.7, amp_fine=1.5,
                                  rim_gain=1.15, rim_px=2.1, shadow=0.17,
                                  density=1 / 800, lamp_strength=0.20, pad=6)

    # the crease where the paper bends, only on the curl
    crease = Image.new("L", curl.size, 0)
    ImageDraw.Draw(crease).line((ax * S - cx0, ay * S - cy0, bx * S - cx0, by * S - cy0),
                                fill=110, width=int(1.5 * S))
    crease = crease.filter(ImageFilter.GaussianBlur(blur(1.2)))
    curl = over(curl, Image.merge("RGBA", (
        Image.new("L", curl.size, 150), Image.new("L", curl.size, 136),
        Image.new("L", curl.size, 116), crease.point(lambda v: int(v * 0.75)))))
    canvas.alpha_composite(curl, (int(cx0), int(cy0)))

    # ---- the vermilion mark, at the lifted corner
    mx = (ax + bx) / 2 + nrm[0] * 34 - 26
    my = (ay + by) / 2 + nrm[1] * 34 + 4
    r = 15.0
    blob = [((mx + math.cos(t * 2 * math.pi / 12) * r * (1 + 0.17 * math.sin(3 * t + 0.6))) * S,
             (my + math.sin(t * 2 * math.pi / 12) * r * (1 + 0.13 * math.cos(2 * t))) * S)
            for t in range(12)]
    mark, (mx0, my0) = make_piece(catmull(blob, 40), VERM, seed=44, amp_mm=0.5, amp_fine=1.0,
                                  rim_gain=1.15, rim_px=1.8, shadow=0.20,
                                  density=1 / 500, lamp_strength=0.19, pad=6)
    canvas.alpha_composite(mark, (int(mx0), int(my0)))

    return finish(canvas, W)


# ---------------------------------------------------------------- piece 2


def magnifier(W=1000):
    """Kraft magnifier: proper annulus, tapered grip, fully transparent lens."""
    rng = random.Random(7)
    CW, CH = 660, 700
    R_out, R_in = 214.0, 163.0
    cx, cy = 250.0, 250.0

    canvas = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0))

    def circle(r, n=180):
        return [((cx + math.cos(2 * math.pi * i / n) * r) * S,
                 (cy + math.sin(2 * math.pi * i / n) * r) * S) for i in range(n)]

    # ---- the annulus: outer circle minus inner, cut rim on BOTH edges
    pad = 8
    ox = int((cx - R_out - pad) * S)
    oy = int((cy - R_out - pad) * S)
    w = int((2 * R_out + 2 * pad) * S) + 1
    mask = Image.new("L", (w, w), 0)
    dm = ImageDraw.Draw(mask)
    jitter = random.Random(3)
    outer = [((x - ox) + jitter.uniform(-0.35, 0.35) * S,
              (y - oy) + jitter.uniform(-0.35, 0.35) * S) for x, y in circle(R_out)]
    inner = [((x - ox), (y - oy)) for x, y in circle(R_in)]
    dm.polygon(outer, fill=255)
    dm.polygon(inner, fill=0)
    mask = mask.filter(ImageFilter.GaussianBlur(blur(0.55)))

    body = surface((w, w), KRAFT, rng, density=1 / 1000, lamp_strength=0.15)
    ring, sh, amount = cut_rim(mask, KRAFT, rim_gain=1.15, rim_px=2.5, shadow=0.19)
    body = Image.composite(
        Image.new("RGB", (w, w), tuple(max(0, c - int(255 * amount)) for c in KRAFT)),
        body, sh.point(lambda v: int(v * 0.85)))
    core = tuple(min(255, int(c * 1.15)) for c in KRAFT)
    body = Image.composite(Image.new("RGB", (w, w), core), body, ring.point(lambda v: int(v * 0.95)))
    body.putalpha(mask)
    canvas.alpha_composite(body, (ox, oy))

    # ---- the grip: tapered, with a collar pair and a rounded knob
    a0 = math.radians(44)
    ux, uy = math.cos(a0), math.sin(a0)
    px_, py_ = -uy, ux

    def prof(dist, hw):
        cx_ = cx + ux * (R_out - 14 + dist)
        cy_ = cy + uy * (R_out - 14 + dist)
        return ((cx_ + px_ * hw) * S, (cy_ + py_ * hw) * S), \
               ((cx_ - px_ * hw) * S, (cy_ - py_ * hw) * S)

    stations = [(0, 46), (12, 40), (34, 30), (66, 23.5), (104, 19.0), (146, 15.8),
                (186, 13.8), (216, 13.0), (236, 15.6), (250, 14.6), (259, 10.4),
                (266, 6.2), (272, 2.2)]
    right, left = [], []
    for d, hw in stations:
        r_, l_ = prof(d, hw)
        right.append(r_)
        left.append(l_)
    handle_poly = right + left[::-1]
    handle_dense = resample(catmull(handle_poly, 24), 1.4)
    handle, (hx, hy) = make_piece(handle_dense, KRAFT, seed=51, amp_mm=0.8, amp_fine=1.8,
                                  rim_gain=1.15, rim_px=2.3, shadow=0.17,
                                  density=1 / 950, lamp_strength=0.15, pad=8)
    canvas.alpha_composite(handle, (int(hx), int(hy)))

    return finish(canvas, W)


if __name__ == "__main__":
    for fn, name, wmax in [(cancel_slip, "cancel-slip.png", 1100),
                           (magnifier, "magnifier.png", 1000)]:
        im = fn(wmax)
        p = OUT / name
        im.save(p, optimize=True)
        print(f"{name:16} {im.size} {p.stat().st_size // 1024} KB")
        im2 = Image.new("RGB", im.size, (58, 56, 52))
        im2.paste(im, (0, 0), im)
        im2.save(f"/tmp/prev-{name}")
