"""Turn the sourced public-domain scans into slide assets.

One palette, two devices:
  cutout  - ink floats on the paper; the paper of the scan becomes transparent
  plate   - a duotone rectangle or oval with a hairline border, like a printed exhibit

Every asset is recoloured to the deck's ink (#173033) on the deck's paper (#F4F1E8), so a
mezzotint, a line engraving and a portrait read as one family on the slide.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = Path(__file__).parent
ORIG = ROOT / "orig"
OUT = ROOT.parent / "assets"
OUT.mkdir(exist_ok=True)

INK = (23, 48, 51)
PAPER = (244, 241, 232)


def load(name, crop=None):
    im = Image.open(ORIG / f"{name}.jpg").convert("RGB")
    return im.crop(crop) if crop else im


def tones(im, gamma=1.0, cutoff=0.7):
    """Grey levels, normalised so the scan's paper sits at white and its ink at black."""
    g = ImageOps.autocontrast(im.convert("L"), cutoff=cutoff)
    if gamma != 1.0:
        g = g.point(lambda v: int(255 * (v / 255) ** gamma))
    return g


def duotone(im, gamma=1.0, cutoff=0.7, ink=INK, paper=PAPER, white=None):
    """Dark in the scan becomes ink, light becomes paper. No ambiguity about direction."""
    g = tones(im, gamma, cutoff)
    if white:
        # force the scan's paper to exactly the target paper colour, so a plate on a dark
        # wall shows its border and not a rectangle of slightly-wrong ink
        g = g.point(lambda v: 255 if v >= white else int(v * 255 / white))
    return ImageOps.colorize(g, black=ink, white=paper)


def cutout(name, crop, out_name, long_side=1400, paper_level=246, gain=1.9, gamma=1.0, colour=INK):
    im = load(name, crop)
    g = tones(im, gamma)

    def alpha_of(v):
        return 0 if v >= paper_level else max(0, min(255, int((paper_level - v) * gain)))

    a = g.point(alpha_of).filter(ImageFilter.MedianFilter(3))
    rgba = Image.new("RGBA", im.size, colour + (0,))
    rgba.putalpha(a)
    box = rgba.getbbox()
    if box:
        rgba = rgba.crop(box)
    w, h = rgba.size
    s = long_side / max(w, h)
    rgba = rgba.resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)
    save_png(rgba, OUT / out_name)
    return rgba.size


def plate(name, crop, out_name, width=1100, gamma=1.0, cutoff=0.7, border=3, oval=False,
          ink=INK, paper=PAPER, aspect=None, white=None):
    """A duotone exhibit with a hairline border; everything outside the border is transparent."""
    src = load(name, crop)
    if aspect:
        w, h = src.size
        if w / h > aspect:
            nw = int(h * aspect)
            src = src.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
        else:
            nh = int(w / aspect)
            src = src.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    dt = duotone(src, gamma, cutoff, ink, paper, white)
    w, h = dt.size
    dt = dt.resize((width, max(1, int(h * width / w))), Image.LANCZOS)

    mask = Image.new("L", dt.size, 0)
    d = ImageDraw.Draw(mask)
    box = [border, border, dt.size[0] - border, dt.size[1] - border]
    (d.ellipse if oval else d.rectangle)(box, fill=255)

    canvas = Image.new("RGBA", dt.size, paper + (0,))
    canvas.paste(dt, (0, 0), mask)

    edge = Image.new("RGBA", dt.size, (0, 0, 0, 0))
    ed = ImageDraw.Draw(edge)
    (ed.ellipse if oval else ed.rectangle)(box, outline=ink + (255,), width=border)
    canvas = Image.alpha_composite(canvas, edge)
    canvas.putalpha(Image.composite(canvas.getchannel("A"), Image.new("L", dt.size, 0), mask))
    save_png(canvas, OUT / out_name)
    return canvas.size


def save_png(im, path):
    """Palettise when it is safe. A transparent corner must stay transparent after quantising."""
    if im.mode == "RGBA":
        corner = im.getpixel((1, 1))[3], im.getpixel((im.width - 2, 1))[3]
        q = im.quantize(colors=32, method=Image.FASTOCTREE, dither=Image.NONE)
        qc = q.convert("RGBA")
        if corner == (0, 0) and qc.getpixel((1, 1))[3] == 0 and qc.getpixel((im.width - 2, 1))[3] == 0:
            q.save(path, optimize=True)
            return
    im.save(path, optimize=True)


def background(name, crop, out_name, size=(2000, 1125), veil=0.12, gamma=0.92):
    dt = duotone(load(name, crop), gamma)
    w, h = dt.size
    target = size[0] / size[1]
    if w / h > target:
        nw = int(h * target)
        dt = dt.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
    else:
        nh = int(w / target)
        dt = dt.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    dt = dt.resize(size, Image.LANCZOS)
    if veil:
        dt = Image.blend(dt, Image.new("RGB", size, INK), veil)
    dt.save(OUT / out_name, quality=88, optimize=True)
    return dt.size


if __name__ == "__main__":
    made = {}

    # the lighthouse: a mezzotint, so it is an exhibit, not a cutout
    made["lighthouse"] = plate("lighthouse", (620, 520, 3290, 2200), "lighthouse.png",
                               width=1200, gamma=1.18, cutoff=1.0, border=2)

    # Diderot's type case: the shop that made the flood
    made["imprimerie"] = plate("imprimerie", (70, 40, 3110, 4690), "imprimerie.png",
                               width=1000, gamma=1.02, cutoff=0.4, border=2)

    # Hooke's microscope: the instrument that promises to show you what is there
    made["micrographia"] = plate("micrographia", (70, 50, 2780, 4370), "micrographia.png",
                                 width=940, gamma=1.0, cutoff=0.4, border=2)

    # the anonymous silhouette: a person reduced to an outline with a label
    made["silhouette"] = plate("silhouette", (170, 60, 3140, 4990), "silhouette.png",
                               width=760, gamma=0.95, cutoff=1.2, border=3)
    # the same sitter mounted on the dark opening slide
    made["silhouette-inverse"] = plate("silhouette", (170, 60, 3140, 4990),
                                       "silhouette-inverse.png", width=700, gamma=0.95,
                                       cutoff=1.4, border=3, ink=PAPER, paper=INK, white=240)

    # three portraits, one crop logic
    made["johnson"] = plate("johnson", (170, 40, 1100, 1290), "johnson.png", width=500,
                            gamma=0.88, cutoff=1.2, border=3, oval=True, aspect=0.84)
    made["malone"] = plate("malone", (260, 140, 1130, 1190), "malone.png", width=500,
                           gamma=0.88, cutoff=1.2, border=3, oval=True, aspect=0.84)
    made["macpherson"] = plate("macpherson", (430, 270, 2090, 1990), "macpherson.png",
                               width=500, gamma=0.88, cutoff=1.2, border=3, oval=True, aspect=0.84)

    # Chatterton, full bleed behind a divider
    made["chatterton-bg"] = background("chatterton", (0, 0, 2256, 1506), "chatterton.jpg", veil=0.16)

    for k, v in made.items():
        print(f"{k:22} {v}")
