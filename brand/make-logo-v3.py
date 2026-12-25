"""Readyline logo, v3 (2026-12-25): three graphite timing marks + "ready" in deep green ink + "line" in mark green.
Text is outlined from Archivo at width 70, weight 800 (the site's headline face), so the SVGs need no font.
Writes brand/ and web/public/brand/, plus web/app/icon.svg. Run from the repo root."""
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
import shutil

INK = "#12402C"; GREEN = "#1E7A4C"; GRAPHITE = "#262B28"; PAPER = "#F5F8F3"; WHITE = "#FFFFFF"; MINTY = "#7FD3A5"
SRC = "node_modules/@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2"
font = instantiateVariableFont(TTFont(SRC), {"wdth": 70, "wght": 800})
gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm; hm = font["hmtx"]
CAP = font["OS/2"].sCapHeight / upm; ASC = font["hhea"].ascent / upm
DESC = -min(gs[cmap[ord(c)]].__class__ and font["glyf"][cmap[ord(c)]].yMin if hasattr(font["glyf"][cmap[ord(c)]], "yMin") else 0 for c in "readyline") / upm

def word(text, fill, x0, base, size, track=-0.01):
    s = size / upm; x = x0; parts = []
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs); gs[g].draw(pen)
        parts.append(f'<path fill="{fill}" transform="translate({x:.2f},{base:.2f}) scale({s:.5f},{-s:.5f})" d="{pen.getCommands()}"/>')
        x += hm[g][0] * s + track * size
    return "".join(parts), x - track * size

def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">{body}</svg>'

def marks(x, y, h, fill, w=None, gap=None):
    w = w or h / 3; gap = gap or h / 6
    return "".join(f'<rect x="{x + i*(w+gap):.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"/>' for i in range(3)), x + 3*w + 2*gap

def logo(ready, line, mark):
    size = 100; base = 92; h = size * CAP
    m, mx = marks(0, base - h, h, mark, w=h/3.2, gap=h/6.4)
    a, x1 = word("ready", ready, mx + 18, base, size)
    b, x2 = word("line", line, x1 + 1, base, size)
    return svg(x2 + 2, base + DESC * size + 6, m + a + b)

def mark_svg(fg, bg=None, size=64, r=14):
    h = size * 0.44; w = h / 3.2; gap = h / 6.4; tot = 3*w + 2*gap
    m, _ = marks((size - tot)/2, (size - h)/2, h, fg, w, gap)
    back = f'<rect width="{size}" height="{size}" rx="{r}" fill="{bg}"/>' if bg else ""
    return svg(size, size, back + m)

files = {
    "readyline-logo.svg": logo(INK, GREEN, GRAPHITE),
    "readyline-logo-dark.svg": logo(PAPER, MINTY, PAPER),
    "readyline-mark.svg": mark_svg(GRAPHITE),
    "readyline-mark-dark.svg": mark_svg(PAPER),
    "readyline-app-icon.svg": mark_svg(PAPER, INK, 512, 112),
}
for n, s in files.items():
    for d in ("brand", "web/public/brand"):
        open(f"{d}/{n}", "w").write(s)
open("web/app/icon.svg", "w").write(mark_svg(PAPER, INK, 64, 14))
print("ok", list(files))
