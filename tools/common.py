"""Shared fonts, palette and drawing helpers for both editions."""

from __future__ import annotations

import base64
import io
import math
from pathlib import Path

from svgkit import (OutlineFont, StrokeFont, TWINKLE_CSS, document, escape, interp_y, n, pine, pts,
                    ridge, rng, snowcaps, stars)
from content import *  # noqa: F401,F403

ASSETS = ROOT / "assets"


def write(theme: str, name: str, svg: str):
    out = ASSETS / theme
    out.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(svg, encoding="utf-8")
    print(f"  {theme + '/' + name:34s} {len(svg) / 1024:6.1f} KB")


PAGELLA_B = OutlineFont("texgyrepagella-bold.otf")


PAGELLA = OutlineFont("texgyrepagella-regular.otf")


PAGELLA_I = OutlineFont("texgyrepagella-italic.otf")


HEROS_B = OutlineFont("texgyreheroscn-bold.otf")


HEROS = OutlineFont("texgyreheroscn-regular.otf")


HUD = StrokeFont()


CYAN, CYAN2, GOLD, GOLD2 = "#59D6FF", "#A9EEFF", "#E2C47A", "#F6E7B8"


INK, PANEL, TEXT, MUTED = "#02060D", "#07121F", "#D6E4EF", "#7F93A8"


HUES = {
    "gold": ("#FFE7A3", "#D9A441", "#6B4A12"),
    "cyan": ("#B8F2FF", "#33B8E8", "#0B3E5A"),
    "violet": ("#E2D4FF", "#8D6BF0", "#2E1D63"),
    "green": ("#C9FFE0", "#34C77B", "#0E4A2C"),
    "red": ("#FFD0C4", "#E5553D", "#5A1610"),
    "blue": ("#CFE0FF", "#4C7DF0", "#14275E"),
}


def hud_text(text, x, y, cap, *, color=CYAN, track=0.0, anchor="start", sw=None, extra=""):
    d = HUD.path(text, x, y, cap, track, anchor)
    w = sw if sw is not None else HUD.stroke_width(cap)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{n(w)}" '
            f'stroke-linejoin="miter" stroke-miterlimit="3" stroke-linecap="square" {extra}/>')


def text(font, s, x, y, cap, *, fill=TEXT, track=0.0, anchor="start", extra=""):
    return f'<path d="{font.path(s, x, y, cap, track, anchor)}" fill="{fill}" {extra}/>'


def diamond(x, y, r, fill=GOLD, extra=""):
    return f'<path d="M{n(x)},{n(y - r)} L{n(x + r)},{n(y)} L{n(x)},{n(y + r)} L{n(x - r)},{n(y)}Z" fill="{fill}" {extra}/>'


def chamfer(x, y, w, h, c):
    return pts([(x + c, y), (x + w - c, y), (x + w, y + c), (x + w, y + h - c), (x + w - c, y + h),
                (x + c, y + h), (x, y + h - c), (x, y + c)])


SCENE_CSS = TWINKLE_CSS + """
@keyframes sway{0%,100%{transform:translateX(-9px)}50%{transform:translateX(9px)}}
@keyframes drift{0%,100%{transform:translateX(-34px)}50%{transform:translateX(34px)}}
@keyframes breathe{0%,100%{opacity:.5}50%{opacity:1}}
.aurA{animation:drift 26s ease-in-out infinite}
.aurB{animation:drift 34s ease-in-out -11s infinite}
.aurC{animation:drift 40s ease-in-out -20s infinite}
.br1{animation:breathe 7s ease-in-out infinite}
.br2{animation:breathe 11s ease-in-out -4s infinite}
.br3{animation:breathe 9s ease-in-out -2s infinite}
.sway{animation:sway 8s ease-in-out infinite}
"""


def fall_css(H):
    return f"@keyframes fall{H}{{from{{transform:translateY(0)}}to{{transform:translateY({H}px)}}}}"


def scene_defs():
    return f"""
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#01030A"/><stop offset=".55" stop-color="#061327"/><stop offset="1" stop-color="#0E2440"/>
</linearGradient>
<linearGradient id="aurG" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#7B5CFF" stop-opacity="0"/><stop offset=".38" stop-color="#6C7CFF" stop-opacity=".16"/>
  <stop offset=".74" stop-color="#22E8A8" stop-opacity=".5"/><stop offset=".94" stop-color="#C8FFEA" stop-opacity=".9"/>
  <stop offset="1" stop-color="#C8FFEA" stop-opacity="0"/>
</linearGradient>
<linearGradient id="aurB" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FF6FD8" stop-opacity="0"/><stop offset=".45" stop-color="#B26CFF" stop-opacity=".14"/>
  <stop offset=".8" stop-color="#3FD8FF" stop-opacity=".4"/><stop offset=".96" stop-color="#D2F6FF" stop-opacity=".7"/>
  <stop offset="1" stop-color="#D2F6FF" stop-opacity="0"/>
</linearGradient>
<filter id="soft" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="2.4"/></filter>
<filter id="blur8" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur3" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<linearGradient id="ringLight" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".55" stop-color="#fff" stop-opacity=".9"/>
  <stop offset="1" stop-color="#fff" stop-opacity="1"/>
</linearGradient>
<linearGradient id="farM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D3456"/><stop offset="1" stop-color="#0D1A2E"/></linearGradient>
<linearGradient id="midM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#12223A"/><stop offset="1" stop-color="#08111F"/></linearGradient>
<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6FAFF"/><stop offset="1" stop-color="#9DB6D4"/></linearGradient>
<linearGradient id="snowFar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9DAEE"/><stop offset="1" stop-color="#6F8BB0"/></linearGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#9CC6EE" stop-opacity="0"/><stop offset=".5" stop-color="#9CC6EE" stop-opacity=".13"/>
  <stop offset="1" stop-color="#9CC6EE" stop-opacity="0"/>
</linearGradient>
<radialGradient id="moonA" cx=".36" cy=".34" r=".78"><stop offset="0" stop-color="#FFF6E6"/><stop offset=".55" stop-color="#E2CDAF"/><stop offset="1" stop-color="#8E7764"/></radialGradient>
<radialGradient id="moonB" cx=".36" cy=".34" r=".78"><stop offset="0" stop-color="#F2F8FF"/><stop offset=".6" stop-color="#B9CBE2"/><stop offset="1" stop-color="#5E7391"/></radialGradient>
<radialGradient id="moonGlow"><stop offset="0" stop-color="#FFE9C7" stop-opacity=".28"/><stop offset="1" stop-color="#FFE9C7" stop-opacity="0"/></radialGradient>
"""


def aurora(r, grad, base, waves, hbase, cls, x0=-90, x1=1370, step=5, w=7, opacity=1.0):
    out = []
    for x in range(x0, x1, step):
        y = base + sum(a * math.sin(x * f + p) for a, f, p in waves)
        h = hbase * (0.55 + 0.45 * math.sin(x * 0.011 + waves[0][2] * 1.7) ** 2) * r.uniform(0.78, 1.12)
        out.append(f'<rect x="{x}" y="{n(y - h)}" width="{w}" height="{n(h)}"/>')
    return (f'<g class="{cls}" opacity="{opacity}"><g filter="url(#soft)" fill="url(#{grad})">'
            + "".join(out) + "</g></g>")


def ring(cx, cy, rx, ry, rot, W, H, scale=1.0):
    e = f'cx="{cx}" cy="{cy}"'
    s = scale
    land = " ".join(str(int(v * s)) for v in (70, 26, 22, 54, 120, 40, 16, 66, 44, 30, 90, 20))
    cloud = " ".join(str(int(v * s)) for v in (5, 60, 12, 90, 7, 44, 18, 70))
    return f"""
<mask id="ringMask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
  <rect width="{W}" height="{H}" fill="url(#ringLight)"/></mask>
<g mask="url(#ringMask)"><g transform="rotate({rot} {cx} {cy})" fill="none">
  <ellipse {e} rx="{rx}" ry="{ry}" stroke="#7FD3FF" stroke-width="{n(30 * s)}" opacity=".13" filter="url(#blur8)"/>
  <ellipse {e} rx="{rx}" ry="{ry}" stroke="#152740" stroke-width="{n(16 * s)}"/>
  <ellipse {e} rx="{rx}" ry="{ry}" stroke="#2D6F92" stroke-width="{n(9 * s)}"/>
  <ellipse {e} rx="{rx}" ry="{ry}" stroke="#5F9050" stroke-width="{n(9 * s)}" stroke-dasharray="{land}"/>
  <ellipse {e} rx="{rx}" ry="{ry}" stroke="#E6F1F7" stroke-width="{n(3.4 * s)}" stroke-dasharray="{cloud}" opacity=".6"/>
  <ellipse {e} rx="{n(rx + 8 * s)}" ry="{n(ry + 8 * s)}" stroke="#C4EBFF" stroke-width="{n(1.4 * s)}" opacity=".9"/>
  <ellipse {e} rx="{n(rx - 8 * s)}" ry="{n(ry - 8 * s)}" stroke="#07101C" stroke-width="{n(2 * s)}"/>
</g></g>"""


def moon(cx, cy, r, grad, seed):
    rr = rng(seed)
    craters = "".join(
        f'<circle cx="{n(cx + rr.uniform(-.55, .55) * r)}" cy="{n(cy + rr.uniform(-.55, .55) * r)}" '
        f'r="{n(rr.uniform(.06, .17) * r)}" fill="#6E5A4A" opacity=".2"/>' for _ in range(7))
    return (f'<circle cx="{cx}" cy="{cy}" r="{n(r * 2.4)}" fill="url(#moonGlow)" class="br2"/>'
            f'<clipPath id="mc{seed}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{grad})"/>'
            f'<g clip-path="url(#mc{seed})">{craters}'
            f'<circle cx="{n(cx + r * .55)}" cy="{n(cy + r * .3)}" r="{n(r * 1.05)}" fill="#020611" opacity=".42"/></g>')


def mountains(r, W, H, far_ctrl, mid_ctrl, near_ctrl, snow_far, snow_mid, tree_seed=5, trees=True):
    far = ridge(r, far_ctrl, 26)
    mid = ridge(r, mid_ctrl, 22)
    near = ridge(r, near_ctrl, 10, levels=5)
    body = [f'<path d="M-20,{H} L{pts(far)} L1300,{H}Z" fill="url(#farM)"/>']
    body += [f'<path d="{d}" fill="url(#snowFar)" opacity=".55"/>' for d in snowcaps(r, far, snow_far, .5)]
    body.append(f'<rect x="0" y="{n(snow_mid - 30)}" width="{W}" height="120" fill="url(#mist)" class="br1"/>')
    body.append(f'<path d="M-20,{H} L{pts(mid)} L1300,{H}Z" fill="url(#midM)"/>')
    body += [f'<path d="{d}" fill="url(#snow)" opacity=".92"/>' for d in snowcaps(r, mid, snow_mid, .6)]
    body.append(f'<polyline points="{pts(mid)}" fill="none" stroke="#9FD3FF" stroke-opacity=".22" stroke-width="1"/>')
    body.append(f'<path d="M-20,{H} L{pts(near)} L1300,{H}Z" fill="#050A14"/>')
    if trees:
        tr = rng(tree_seed)
        x, forest = near[0][0] + 4, []
        while x < near[-1][0]:
            if tr.random() < 0.82:
                forest.append(pine(x, interp_y(near, x) + 2, tr.uniform(11, 30)))
            x += tr.uniform(4, 13)
        body.append(f'<path d="{"".join(forest)}" fill="#050A14"/>')
    return "".join(body)


def snowfall(seed, W, H, count, rmin, rmax, dur, opacity, cls_extra=""):
    r = rng(seed)
    flakes = []
    for _ in range(count):
        x, y, rad = r.uniform(0, W), r.uniform(0, H), r.uniform(rmin, rmax)
        for dy in (0, -H):
            flakes.append(f'<circle cx="{n(x)}" cy="{n(y + dy)}" r="{n(rad)}"/>')
    return (f'<g class="sway {cls_extra}" opacity="{opacity}"><g style="animation:fall{H} {dur}s linear infinite" '
            f'fill="#F2F7FF">{"".join(flakes)}</g></g>')


def bracket(x, y, sx, sy, color=CYAN):
    p = [(0, 58), (0, 16), (16, 0), (78, 0)]
    q = [(x + sx * a, y + sy * b) for a, b in p]
    ticks = "".join(f'M{n(x + sx * (90 + 9 * i))},{n(y)} h{n(sx * 4)}' for i in range(3))
    return (f'<polyline points="{pts(q)}" fill="none" stroke="{color}" stroke-width="2.2" opacity=".85"/>'
            f'<path d="{ticks}" stroke="{color}" stroke-width="2.2" opacity=".55"/>'
            f'<path d="M{n(x)},{n(y + sy * 70)} v{n(sy * 10)}" stroke="{color}" stroke-width="2.2" opacity=".55"/>')


RUNES = {  # Elder Futhark (public domain), on a 3 x 6 grid
    "f": [[(0, 0), (0, 6)], [(0, 2.2), (2.4, 0.6)], [(0, 3.6), (2.4, 2)]],
    "r": [[(0, 0), (0, 6)], [(0, 0), (2.4, 1.4), (0, 2.8), (2.4, 6)]],
    "o": [[(0, 6), (2.4, 3.2), (0, 1.6), (1.2, 0), (2.4, 1.6), (0, 3.2), (2.4, 6)]],
    "d": [[(0, 0), (0, 6)], [(3, 0), (3, 6)], [(0, 0), (3, 6)], [(3, 0), (0, 6)]],
    "t": [[(1.2, 0), (1.2, 6)], [(0, 1.4), (1.2, 0), (2.4, 1.4)]],
    "a": [[(0, 0), (0, 6)], [(0, 0.6), (2.2, 2)], [(0, 2.2), (2.2, 3.6)]],
    "k": [[(2.2, 0), (0, 3), (2.2, 6)]],
    "m": [[(0, 0), (0, 6)], [(3, 0), (3, 6)], [(0, 0), (3, 2.6)], [(3, 0), (0, 2.6)]],
}


def rune_row(word, x, y, size, color, op, spacing=8):
    u = size / 6
    out, cx = [], x
    for ch in word:
        lines = RUNES[ch]
        wmax = max(px for line in lines for px, _ in line)
        for line in lines:
            out.append("M" + " L".join(f"{n(cx + px * u)},{n(y + py * u)}" for px, py in line))
        cx += wmax * u + spacing
    return (f'<path d="{"".join(out)}" fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/>', cx - spacing - x)


def portrait_data_uri(w, h, style="holo"):
    from PIL import Image, ImageEnhance, ImageOps
    im = Image.open(PORTRAIT).convert("L")
    W0, H0 = im.size
    target = w / h
    cw = min(W0, int(H0 * target))
    ch = int(cw / target)
    left = (W0 - cw) // 2
    im = im.crop((left, 0, left + cw, ch)).resize((w * 2, h * 2), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageOps.autocontrast(im, cutoff=1)).enhance(1.15)
    if style == "sepia":
        duo = ImageOps.colorize(im, black="#2A1A0C", mid="#8F6A3A", white="#F4E6C4")
        buf = io.BytesIO()
        duo.resize((w, h), Image.LANCZOS).save(buf, "JPEG", quality=84, optimize=True)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    duo = ImageOps.colorize(im, black="#020A14", mid="#1D7FA8", white="#C8F4FF")
    px = duo.load()
    for y in range(0, duo.size[1], 4):  # baked-in scanlines
        for x in range(duo.size[0]):
            r_, g_, b_ = px[x, y]
            px[x, y] = (int(r_ * .55), int(g_ * .55), int(b_ * .55))
    buf = io.BytesIO()
    duo.resize((w, h), Image.LANCZOS).save(buf, "JPEG", quality=84, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def parchment_defs(w, h):
    return f"""<radialGradient id="pa" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#F1E6C9"/><stop offset=".7" stop-color="#E0CDA2"/><stop offset="1" stop-color="#C4A672"/></radialGradient>
<radialGradient id="burn" cx=".5" cy=".5" r=".72"><stop offset=".72" stop-color="#5A3A17" stop-opacity="0"/><stop offset="1" stop-color="#5A3A17" stop-opacity=".55"/></radialGradient>
<filter id="paper" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="4" result="t"/>
  <feColorMatrix in="t" type="matrix" values="0 0 0 0 .35  0 0 0 0 .24  0 0 0 0 .1  0 0 0 -1.4 .9" result="c"/>
  <feComposite in="c" in2="SourceGraphic" operator="in"/>
</filter>
<filter id="fib" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".012 .2" numOctaves="2" seed="9" result="t"/>
  <feColorMatrix in="t" type="matrix" values="0 0 0 0 .4  0 0 0 0 .28  0 0 0 0 .12  0 0 0 -2.2 1.25" result="c"/>
  <feComposite in="c" in2="SourceGraphic" operator="in"/>
</filter>"""


INKC, INK2, RED = "#2C1E0E", "#4A3720", "#8E2F1A"


def corner_knots(x0, y0, x1, y1, color=INK2):
    out = []
    for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        out.append(diamond(x, y, 5, "none", f'stroke="{color}" stroke-opacity=".7" stroke-width="1.2"'))
        out.append(diamond(x, y, 1.8, color))
    return "".join(out)


def wax_seal(cx, cy, r=24):
    rr = rng(int(cx))
    blob = []
    for k in range(18):
        a = k / 18 * 2 * math.pi
        rad = r * rr.uniform(.92, 1.08)
        blob.append((cx + math.cos(a) * rad, cy + math.sin(a) * rad))
    return (f'<polygon points="{pts(blob)}" fill="#9E1F1A"/><circle cx="{cx}" cy="{cy}" r="{n(r * .7)}" fill="none" stroke="#5E0D0A" stroke-width="1.5"/>'
            f'<circle cx="{cx - r * .3}" cy="{cy - r * .35}" r="{n(r * .22)}" fill="#fff" opacity=".18"/>'
            f'<path d="M{n(cx - r * .32)},{cy} l{n(r * .22)},{n(r * .24)} l{n(r * .42)},{n(-r * .5)}" fill="none" stroke="#F3C9A8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')


def shape_nodes(shape):
    if shape == "net":
        L = [[(-78, y) for y in (-62, 0, 62)], [(0, y) for y in (-96, -32, 32, 96)], [(78, y) for y in (-34, 34)]]
        nodes = [p for layer in L for p in layer]
        edges = [(a, b) for la, lb in zip(L, L[1:]) for a in la for b in lb]
        return nodes, [[a, b] for a, b in edges]
    if shape == "serpent":
        s = [(-58, -112), (-14, -124), (30, -100), (22, -56), (-28, -30), (-46, 14), (-10, 50), (44, 62), (66, 102), (34, 132)]
        return s + [(-84, -104)], [s, [(-58, -112), (-84, -104)]]
    if shape == "cup":
        cup = [(-58, -12), (58, -12), (46, 84), (-46, 84), (-58, -12)]
        handle = [(56, 8), (86, 18), (86, 48), (50, 62)]
        st1 = [(-22, -40), (-10, -72), (-26, -106)]
        st2 = [(16, -42), (28, -78), (12, -114)]
        saucer = [(-78, 100), (78, 100)]
        return cup[:-1] + handle + st1 + st2 + saucer, [cup, handle, st1, st2, saucer]
    if shape == "bell":
        xs = (-108, -80, -58, -40, -24, -10, 0, 10, 24, 40, 58, 80, 108)
        curve = [(x, 84 - 190 * math.exp(-x * x / (2 * 36 * 36))) for x in xs]
        axis = [(-114, 92), (114, 92)]
        return curve + axis, [curve, axis]
    if shape == "vault":
        top = [(-62, -84), (-32, -100), (32, -100), (62, -84), (32, -68), (-32, -68), (-62, -84)]
        mid = [(-62, -4), (-32, 12), (32, 12), (62, -4)]
        bot = [(-62, 76), (-32, 92), (32, 92), (62, 76)]
        return top[:-1] + mid + bot, [top, mid, bot, [(-62, -84), (-62, 76)], [(62, -84), (62, 76)]]
    raise ValueError(shape)


def icon(kind, color):
    s = f'fill="none" stroke="{color}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
    f = f'fill="{color}"'
    if kind == "mic":
        return (f'<rect x="-8" y="-24" width="16" height="28" rx="8" {f}/><path d="M-15,-4 a15,15 0 0,0 30,0 M0,11 V22 M-10,22 H10" {s}/>')
    if kind == "laurel":
        leaves = []
        for side in (-1, 1):
            for i in range(5):
                deg = 100 + i * 30 if side < 0 else 80 - i * 30
                a = math.radians(deg)
                x, y = 21 * math.cos(a), 21 * math.sin(a) - 2
                leaves.append(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="3.2" ry="7.5" transform="rotate({deg} {n(x)} {n(y)})" {f}/>')
        star = pts([(math.cos(math.radians(-90 + i * 36)) * (9 if i % 2 == 0 else 4),
                     math.sin(math.radians(-90 + i * 36)) * (9 if i % 2 == 0 else 4) - 2) for i in range(10)])
        return "".join(leaves) + f'<polygon points="{star}" {f}/>'
    if kind == "group":
        out = []
        for dx, sc in ((-15, .8), (15, .8), (0, 1)):
            out.append(f'<circle cx="{dx}" cy="{n(-10 * sc - 4)}" r="{n(7 * sc)}" {f}/>'
                       f'<path d="M{n(dx - 12 * sc)},{n(18)} a{n(12 * sc)},{n(13 * sc)} 0 0,1 {n(24 * sc)},0 Z" {f}/>')
        return "".join(out)
    if kind == "chevrons":
        thick = f'fill="none" stroke="{color}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"'
        return "".join(f'<path d="M-18,{-14 + i * 11} L0,{-24 + i * 11} L18,{-14 + i * 11}" {thick}/>' for i in range(3)) + \
            f'<path d="M-12,20 H12" {s}/>'
    if kind == "bolt":
        return f'<path d="M5,-26 L-13,4 H-1 L-6,26 L14,-6 H2 Z" {f}/>'
    if kind == "atom":
        thin = f'fill="none" stroke="{color}" stroke-width="2.4"'
        return (f'<ellipse rx="22" ry="8.5" {thin}/><ellipse rx="22" ry="8.5" transform="rotate(60)" {thin}/>'
                f'<ellipse rx="22" ry="8.5" transform="rotate(-60)" {thin}/><circle r="4.2" {f}/>')
    return ""
