"""Small helpers for hand-built, GitHub-safe SVGs.

GitHub shows README images through a proxy that blocks scripts and external
files (web fonts included), so every piece of text here is turned into vector
paths. The SVGs then look the same on every machine.
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE / "fonts"


def n(v: float) -> str:
    """Compact number formatting for path data."""
    if abs(v - round(v)) < 0.05:
        return str(int(round(v)))
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pts(points) -> str:
    return " ".join(f"{n(x)},{n(y)}" for x, y in points)


# --------------------------------------------------------------------------
# Outline fonts (TeX Gyre, GUST Font License) rendered to paths
# --------------------------------------------------------------------------
class OutlineFont:
    def __init__(self, filename: str):
        self.tt = TTFont(FONT_DIR / filename)
        self.glyphs = self.tt.getGlyphSet()
        self.cmap = self.tt.getBestCmap()
        self.hmtx = self.tt["hmtx"]
        os2 = self.tt["OS/2"]
        upm = self.tt["head"].unitsPerEm
        self.cap = getattr(os2, "sCapHeight", 0) or upm * 0.7
        self.xh = getattr(os2, "sxHeight", 0) or upm * 0.5

    def _g(self, ch: str) -> str:
        return self.cmap.get(ord(ch)) or self.cmap.get(ord("?"))

    def width(self, text: str, cap: float, track: float = 0.0) -> float:
        s = cap / self.cap
        return sum(self.hmtx[self._g(c)][0] * s for c in text) + track * max(len(text) - 1, 0)

    def path(self, text: str, x: float, y: float, cap: float, track: float = 0.0,
             anchor: str = "start") -> str:
        """Path data for `text`; `y` is the baseline, `cap` the cap height in px."""
        s = cap / self.cap
        w = self.width(text, cap, track)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        pen = SVGPathPen(self.glyphs, ntos=n)
        cx = x
        for c in text:
            g = self._g(c)
            self.glyphs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
            cx += self.hmtx[g][0] * s + track
        return pen.getCommands()

    def wrap(self, text: str, cap: float, max_w: float, track: float = 0.0) -> list[str]:
        lines, cur = [], ""
        for word in text.split():
            trial = f"{cur} {word}".strip()
            if cur and self.width(trial, cap, track) > max_w:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        if cur:
            lines.append(cur)
        return lines


# --------------------------------------------------------------------------
# A chamfered "HUD" stroke font, drawn on a 4 x 6 grid (original design)
# --------------------------------------------------------------------------
_O = [(1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (1, 6), (0, 5), (0, 1), (1, 0)]
HUD_GLYPHS: dict[str, tuple[float, list[list[tuple[float, float]]]]] = {
    "A": (4, [[(0, 6), (0, 1.6), (1.6, 0), (2.4, 0), (4, 1.6), (4, 6)], [(0, 3.6), (4, 3.6)]]),
    "B": (4, [[(0, 3), (3, 3), (4, 4), (4, 5), (3, 6), (0, 6), (0, 0), (3, 0), (4, 1), (4, 2), (3, 3)]]),
    "C": (4, [[(4, 0), (1, 0), (0, 1), (0, 5), (1, 6), (4, 6)]]),
    "D": (4, [[(0, 0), (3, 0), (4, 1), (4, 5), (3, 6), (0, 6), (0, 0)]]),
    "E": (4, [[(4, 0), (0, 0), (0, 6), (4, 6)], [(0, 3), (3, 3)]]),
    "F": (4, [[(4, 0), (0, 0), (0, 6)], [(0, 3), (3, 3)]]),
    "G": (4, [[(4, 0), (1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 3.2), (2.2, 3.2)]]),
    "H": (4, [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]]),
    "I": (0, [[(0, 0), (0, 6)]]),
    "J": (4, [[(4, 0), (4, 5), (3, 6), (1, 6), (0, 5)]]),
    "K": (4, [[(0, 0), (0, 6)], [(0, 3), (1.4, 3), (4, 0)], [(1.4, 3), (4, 6)]]),
    "L": (4, [[(0, 0), (0, 6), (4, 6)]]),
    "M": (5, [[(0, 6), (0, 0), (1, 0), (2.5, 2.2), (4, 0), (5, 0), (5, 6)]]),
    "N": (4, [[(0, 6), (0, 0), (0.6, 0), (4, 6), (4, 0)]]),
    "O": (4, [_O]),
    "P": (4, [[(0, 6), (0, 0), (3, 0), (4, 1), (4, 2.2), (3, 3.2), (0, 3.2)]]),
    "Q": (4, [_O, [(2.4, 4.4), (4, 6)]]),
    "R": (4, [[(0, 6), (0, 0), (3, 0), (4, 1), (4, 2.2), (3, 3.2), (0, 3.2)], [(2.2, 3.2), (4, 5), (4, 6)]]),
    "S": (4, [[(4, 0), (1, 0), (0, 1), (0, 2), (1, 3), (3, 3), (4, 4), (4, 5), (3, 6), (0, 6)]]),
    "T": (4, [[(0, 0), (4, 0)], [(2, 0), (2, 6)]]),
    "U": (4, [[(0, 0), (0, 5), (1, 6), (3, 6), (4, 5), (4, 0)]]),
    "V": (4, [[(0, 0), (0, 3.4), (2, 6), (4, 3.4), (4, 0)]]),
    "W": (5, [[(0, 0), (0, 6), (1, 6), (2.5, 3.8), (4, 6), (5, 6), (5, 0)]]),
    "X": (4, [[(0, 0), (4, 6)], [(4, 0), (0, 6)]]),
    "Y": (4, [[(0, 0), (0, 2), (1, 3), (3, 3), (4, 2), (4, 0)], [(2, 3), (2, 6)]]),
    "Z": (4, [[(0, 0), (4, 0), (0, 6), (4, 6)]]),
    "0": (4, [_O, [(3, 1.6), (1, 4.4)]]),
    "1": (2.4, [[(0, 1.2), (1.2, 0), (1.2, 6)]]),
    "2": (4, [[(0, 0), (3, 0), (4, 1), (4, 2), (3, 3), (1, 3), (0, 4), (0, 6), (4, 6)]]),
    "3": (4, [[(0, 0), (3, 0), (4, 1), (4, 2), (3, 3), (1.2, 3)], [(3, 3), (4, 4), (4, 5), (3, 6), (0, 6)]]),
    "4": (4, [[(3, 6), (3, 0), (0, 4), (4, 4)]]),
    "5": (4, [[(4, 0), (0, 0), (0, 3), (3, 3), (4, 4), (4, 5), (3, 6), (0, 6)]]),
    "6": (4, [[(4, 0), (1, 0), (0, 1), (0, 5), (1, 6), (3, 6), (4, 5), (4, 4), (3, 3), (0, 3)]]),
    "7": (4, [[(0, 0), (4, 0), (4, 1), (1.6, 6)]]),
    "8": (4, [[(1, 3), (0, 2), (0, 1), (1, 0), (3, 0), (4, 1), (4, 2), (3, 3), (1, 3), (0, 4), (0, 5), (1, 6),
               (3, 6), (4, 5), (4, 4), (3, 3)]]),
    "9": (4, [[(4, 3), (1, 3), (0, 2), (0, 1), (1, 0), (3, 0), (4, 1), (4, 5), (3, 6), (0, 6)]]),
    "/": (2.6, [[(0, 6), (2.6, 0)]]),
    "-": (2.6, [[(0, 3), (2.6, 3)]]),
    ".": (0, [[(0, 5.6), (0, 6)]]),
    ":": (0, [[(0, 1.6), (0, 2)], [(0, 4.6), (0, 5)]]),
    "'": (0, [[(0, 0), (0, 1.6)]]),
    "&": (4, [[(4, 6), (0.6, 2.2), (0.6, 1), (1.6, 0), (2.6, 0), (3.4, 0.8), (3.4, 1.6), (0, 4.2), (0, 5), (1, 6),
               (2.4, 6), (4, 4)]]),
    "%": (4, [[(0, 6), (4, 0)], [(0.3, 0.3), (1.3, 0.3), (1.3, 1.5), (0.3, 1.5), (0.3, 0.3)],
               [(2.7, 4.5), (3.7, 4.5), (3.7, 5.7), (2.7, 5.7), (2.7, 4.5)]]),
    "+": (3.2, [[(0, 3), (3.2, 3)], [(1.6, 1.4), (1.6, 4.6)]]),
    " ": (1.6, []),
}


class StrokeFont:
    """Chamfered sci-fi lettering. Stroke it, don't fill it."""

    gap = 1.5  # grid units between letters

    def __init__(self, glyphs=HUD_GLYPHS):
        self.glyphs = glyphs

    def width(self, text: str, cap: float, track: float = 0.0) -> float:
        u = cap / 6
        adv = [self.glyphs.get(c, self.glyphs[" "])[0] for c in text.upper()]
        return sum(adv) * u + (self.gap * u + track) * max(len(adv) - 1, 0)

    def path(self, text: str, x: float, y: float, cap: float, track: float = 0.0,
             anchor: str = "start") -> str:
        u = cap / 6
        w = self.width(text, cap, track)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        out, cx = [], x
        for c in text.upper():
            adv, lines = self.glyphs.get(c, self.glyphs[" "])
            for line in lines:
                p = [(cx + gx * u, y - cap + gy * u) for gx, gy in line]
                d = "M" + " L".join(f"{n(px)},{n(py)}" for px, py in p)
                if line[0] == line[-1] and len(line) > 2:
                    d = "M" + " L".join(f"{n(px)},{n(py)}" for px, py in p[:-1]) + "Z"
                out.append(d)
            cx += adv * u + self.gap * u + track
        return "".join(out)

    @staticmethod
    def stroke_width(cap: float) -> float:
        return cap * 0.15


# --------------------------------------------------------------------------
# Scenery helpers
# --------------------------------------------------------------------------
def ridge(rnd: random.Random, ctrl, disp: float, rough: float = 0.52, levels: int = 5):
    """Midpoint-displacement mountain ridge through control points."""
    out = [ctrl[0]]
    for (ax, ay), (bx, by) in zip(ctrl, ctrl[1:]):
        seg = [(ax, ay), (bx, by)]
        d = disp
        for _ in range(levels):
            nxt = [seg[0]]
            for (px, py), (qx, qy) in zip(seg, seg[1:]):
                nxt += [((px + qx) / 2, (py + qy) / 2 + rnd.uniform(-d, d)), (qx, qy)]
            seg = nxt
            d *= rough
        out += seg[1:]
    return out


def interp_y(points, x: float) -> float:
    for (ax, ay), (bx, by) in zip(points, points[1:]):
        if ax <= x <= bx:
            t = (x - ax) / (bx - ax) if bx != ax else 0
            return ay + (by - ay) * t
    return points[-1][1]


def snowcaps(rnd: random.Random, points, snowline: float, depth: float = 0.55) -> list[str]:
    runs, run = [], []
    for x, y in points:
        if y < snowline:
            run.append((x, y))
        else:
            if len(run) >= 3:
                runs.append(run)
            run = []
    if len(run) >= 3:
        runs.append(run)
    paths = []
    for run in runs:
        bottom = []
        for x, y in reversed(run):
            d = (snowline - y) * depth * rnd.uniform(0.45, 1.25)
            bottom.append((x + rnd.uniform(-1.5, 1.5), y + d))
        paths.append("M" + pts(run + bottom) + "Z")
    return paths


def pine(x: float, y: float, h: float) -> str:
    w = h * 0.46
    shape = [
        (x, y - h),
        (x + w * 0.24, y - h * 0.64), (x + w * 0.1, y - h * 0.64),
        (x + w * 0.38, y - h * 0.32), (x + w * 0.16, y - h * 0.32),
        (x + w * 0.5, y + 1), (x - w * 0.5, y + 1),
        (x - w * 0.16, y - h * 0.32), (x - w * 0.38, y - h * 0.32),
        (x - w * 0.1, y - h * 0.64), (x - w * 0.24, y - h * 0.64),
    ]
    return "M" + pts(shape) + "Z"


def stars(rnd: random.Random, count: int, x0, y0, x1, y1, rmin=0.35, rmax=1.3, classes=4) -> str:
    groups: dict[int, list[str]] = {i: [] for i in range(classes + 1)}
    for _ in range(count):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rmin + (rmax - rmin) * rnd.random() ** 2.4
        op = rnd.uniform(0.35, 1)
        c = f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" opacity="{n(op)}"/>'
        groups[rnd.randint(0, classes) if r > 0.6 else 0].append(c)
    out = []
    for k, items in groups.items():
        cls = f' class="tw{k}"' if k else ""
        out.append(f'<g{cls}>{"".join(items)}</g>')
    return "".join(out)


TWINKLE_CSS = """
@keyframes tw{0%,100%{opacity:1}50%{opacity:.2}}
.tw1{animation:tw 3.1s ease-in-out infinite}
.tw2{animation:tw 4.3s ease-in-out .8s infinite}
.tw3{animation:tw 5.7s ease-in-out 1.9s infinite}
.tw4{animation:tw 2.4s ease-in-out 1.1s infinite}
"""


def document(w: int, h: int, body: str, *, title: str, defs: str = "", css: str = "",
             radius: float = 16) -> str:
    clip = ""
    open_g = close_g = ""
    if radius:
        clip = f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="{radius}"/></clipPath>'
        open_g, close_g = '<g clip-path="url(#frame)">', "</g>"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>"
        f"<style>{css}</style>"
        f"<defs>{clip}{defs}</defs>"
        f"{open_g}{body}{close_g}</svg>"
    )


def rng(seed: int) -> random.Random:
    return random.Random(seed)


__all__ = [
    "OutlineFont", "StrokeFont", "n", "pts", "ridge", "interp_y", "snowcaps", "pine", "stars",
    "TWINKLE_CSS", "document", "rng", "math", "escape",
]
