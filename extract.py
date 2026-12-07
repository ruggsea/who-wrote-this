"""Write deck-as-projected.md: the text on every slide, in order, without speaker notes.

Used for blind review. A reader who sees the notes is no longer blind.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
src = (ROOT / "index.html").read_text()

body = src[src.index('<div class="reveal">'):src.index("</div></div>\n<script")]
body = re.sub(r'<aside class="notes">.*?</aside>', "", body, flags=re.S)

out = []
for i, sec in enumerate(re.findall(r"<section\b[^>]*>(.*?)</section>", body, re.S), start=1):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", sec, flags=re.S)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</(p|div|h1|h2|h3|li|blockquote)>", "\n", t)
    t = re.sub(r"</t[dh]>", " | ", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    lines = []
    for line in (" ".join(l.split()) for l in t.split("\n")):
        if line and (not lines or line != lines[-1]):
            lines.append(line)
    out.append(f"===== SLIDE {i} =====\n" + re.sub(r"\n{2,}", "\n", "\n".join(lines)).strip())

(ROOT / "deck-as-projected.md").write_text("\n\n".join(out) + "\n")
print(f"{len(out)} slides -> deck-as-projected.md")
