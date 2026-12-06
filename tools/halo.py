"""Halo edition (shown to visitors using GitHub's dark mode)."""

from __future__ import annotations

from common import *  # noqa: F401,F403
from common import math, Path

def transmission():
    W, H = 1280, 88
    cap, x_text, y_text = 17, 196, 52
    type_dt, erase_dt, hold, gap = 0.045, 0.014, 2.6, 0.35
    timeline, t = [], 0.0  # (time, line index, visible width)
    widths = []
    for i, line in enumerate(TRANSMISSIONS):
        pref = [HEROS.width(line[:k], cap, 0.4) if k else 0 for k in range(len(line) + 1)]
        widths.append(pref[-1])
        for k in range(1, len(line) + 1):
            timeline.append((t, i, pref[k]))
            t += type_dt
        t += hold
        for k in range(len(line) - 1, -1, -1):
            timeline.append((t, i, pref[k]))
            t += erase_dt
        t += gap
    total = t
    kt = ";".join(f"{e[0] / total:.5f}" for e in timeline)
    kt = "0;" + kt.split(";", 1)[1] if timeline[0][0] != 0 else kt
    lines_svg, defs = [], ""
    for i, line in enumerate(TRANSMISSIONS):
        vals = ";".join(n(w + 2 if idx == i else 0) for _, idx, w in timeline)
        defs += (f'<clipPath id="tc{i}"><rect x="{x_text}" y="20" height="44" width="0">'
                 f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" calcMode="discrete" '
                 f'dur="{total:.2f}s" repeatCount="indefinite"/></rect></clipPath>')
        lines_svg.append(f'<g clip-path="url(#tc{i})">{text(HEROS, line, x_text, y_text, cap, fill="#E6F1F8", track=.4)}</g>')
    cur = ";".join(n(x_text + w + 4) for _, _, w in timeline)
    css = """@keyframes cb{0%,49%{opacity:1}50%,100%{opacity:0}} .cursor{animation:cb 1s step-end infinite}
@keyframes sig{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes sweepx{from{transform:translateX(-300px)}to{transform:translateX(1500px)}} .scanx{animation:sweepx 6s linear infinite}"""
    defs += f"""<linearGradient id="tp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#081626"/><stop offset="1" stop-color="#050C16"/></linearGradient>
<linearGradient id="sx" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>
<stop offset=".5" stop-color="{CYAN}" stop-opacity=".9"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>"""
    bars = "".join(f'<rect x="{40 + i * 7}" y="{58 - 6 - i * 5}" width="4" height="{6 + i * 5}" fill="{CYAN}" '
                   f'style="animation:sig 1.6s ease-in-out {i * .2:.1f}s infinite"/>' for i in range(4))
    body = f"""<rect width="{W}" height="{H}" fill="url(#tp)"/>
<polygon points="{chamfer(6, 6, W - 12, H - 12, 12)}" fill="none" stroke="{CYAN}" stroke-opacity=".45" stroke-width="1.2"/>
<path d="M150,20 V68" stroke="{CYAN}" stroke-opacity=".3"/>
{bars}{text(HEROS_B, "COMMS", 76, 44, 10, fill=CYAN, track=3)}{text(HEROS, "CH 01  ·  LIVE", 76, 60, 7.5, fill=CYAN, track=2, extra='opacity=".6"')}
{text(HEROS_B, "›", x_text - 22, y_text, cap, fill=CYAN)}
{''.join(lines_svg)}
<rect class="cursor" x="{x_text}" y="{y_text - cap}" width="9" height="{cap + 3}" fill="{CYAN}">
<animate attributeName="x" values="{cur}" keyTimes="{kt}" calcMode="discrete" dur="{total:.2f}s" repeatCount="indefinite"/></rect>
<g class="scanx"><rect x="0" y="{H - 8}" width="260" height="1.6" fill="url(#sx)"/></g>"""
    write("halo", "transmission.svg", document(W, H, body, title="Incoming transmission: " + " / ".join(TRANSMISSIONS),
                                       defs=defs, css=css, radius=12))


def hud_header(slug, title, code):
    W, H = 1280, 92
    css = """@keyframes ch{0%,100%{opacity:.15}50%{opacity:1}}
@keyframes run{from{transform:translateX(0)}to{transform:translateX(1180px)}} .run{animation:run 5s linear infinite}"""
    defs = f"""<linearGradient id="hp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0A1B2E"/><stop offset="1" stop-color="#050C16"/></linearGradient>
<linearGradient id="ht" gradientUnits="userSpaceOnUse" x1="0" y1="30" x2="0" y2="62"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="rl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{CYAN2}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<filter id="hg" x="-5%" y="-50%" width="110%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>"""
    chev = "".join(f'<path d="M{34 + i * 13},30 l10,16 l-10,16" fill="none" stroke="{CYAN}" stroke-width="3.2" '
                   f'style="animation:ch 1.5s ease-in-out {i * .25:.2f}s infinite"/>' for i in range(3))
    cap = 26
    t = HUD.path(title, 96, 59, cap, 3)
    sw = n(HUD.stroke_width(cap))
    st = f'fill="none" stroke-width="{sw}" stroke-linejoin="miter" stroke-miterlimit="3" stroke-linecap="square"'
    tw = HUD.width(title, cap, 3)
    ticks = "".join(f'<rect x="{1248 - i * 9}" y="58" width="6" height="5" fill="{CYAN}" opacity="{n(.2 + .8 * (i < 6))}"/>' for i in range(14))
    body = f"""<polygon points="{chamfer(2, 2, W - 4, H - 4, 16)}" fill="url(#hp)" stroke="#1E4D6B" stroke-width="1.4"/>
{chev}
<path d="{t}" {st} stroke="{CYAN}" opacity=".45" filter="url(#hg)"/><path d="{t}" {st} stroke="url(#ht)"/>
<path d="M{n(96 + tw + 26)},46 H{n(1248 - HEROS_B.width(code, 9, 3) - 24)}" stroke="{CYAN}" stroke-opacity=".25" stroke-dasharray="2 5"/>
{text(HEROS_B, code, 1248, 47, 9, fill=CYAN, track=3, anchor="end")}{ticks}
<path d="M96,74 H1248" stroke="{CYAN}" stroke-opacity=".28"/>
<g class="run"><rect x="40" y="73" width="120" height="2" fill="url(#rl)"/></g>"""
    write("halo", f"hdr-{slug}.svg", document(W, H, body, title=title.title(), defs=defs, css=css, radius=0))


def dossier():
    W, H = 1280, 452
    css = """@keyframes scan{from{transform:translateY(-40px)}to{transform:translateY(330px)}} .scan{animation:scan 3.4s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}} .spin{animation:spin 18s linear infinite} .spinr{animation:spin 26s linear infinite reverse}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}} .pulse{animation:pulse 1.6s ease-in-out infinite}
@keyframes flick{0%,100%{opacity:.95}93%{opacity:.95}95%{opacity:.55}97%{opacity:.95}} .flick{animation:flick 4s linear infinite}
@keyframes type{from{opacity:0}to{opacity:1}}"""
    defs = f"""<linearGradient id="dp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A1A2C"/><stop offset="1" stop-color="#040A13"/></linearGradient>
<linearGradient id="scanG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".85" stop-color="{CYAN}" stop-opacity=".35"/><stop offset="1" stop-color="{CYAN2}" stop-opacity=".9"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24,0H0V24" fill="none" stroke="{CYAN}" stroke-opacity=".05"/></pattern>
<filter id="dg" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    px, py, pw, ph = 44, 84, 260, 312
    clip = chamfer(px, py, pw, ph, 18)
    defs += f'<clipPath id="pc"><polygon points="{clip}"/></clipPath>'
    b = [f'<rect width="{W}" height="{H}" fill="url(#dp)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>',
         f'<polygon points="{chamfer(8, 8, W - 16, H - 16, 22)}" fill="none" stroke="{CYAN}" stroke-opacity=".5" stroke-width="1.4"/>',
         f'<path d="M8,62 H{W - 8}" stroke="{CYAN}" stroke-opacity=".25"/>',
         hud_text("PERSONNEL FILE", 44, 44, 15, color="#EAF6FF", track=2),
         text(HEROS_B, "ID  V-01   ·   CLEARANCE  OPEN SOURCE   ·   REV 2026.12", W - 44, 42, 9, fill=CYAN, track=2.6, anchor="end")]
    # portrait
    if PORTRAIT and Path(PORTRAIT).exists():
        img = f'<image href="{portrait_data_uri(pw, ph)}" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice"/>'
    else:
        img = f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#06182A"/>' + hud_text("V-01", px + pw / 2, py + ph / 2 + 20, 40, anchor="middle")
    b.append(f'<g clip-path="url(#pc)"><g class="flick">{img}</g>'
             f'<g class="scan"><rect x="{px}" y="{py}" width="{pw}" height="40" fill="url(#scanG)"/></g></g>')
    b.append(f'<polygon points="{clip}" fill="none" stroke="{CYAN}" stroke-width="1.6"/>')
    rcx, rcy = px + pw / 2, py + 120
    b.append(f'<g transform="translate({n(rcx)} {n(rcy)})" opacity=".55"><g class="spin"><circle r="92" fill="none" stroke="{CYAN}" stroke-width="1" stroke-dasharray="3 9"/></g>'
             f'<g class="spinr"><circle r="104" fill="none" stroke="{CYAN}" stroke-width="2" stroke-dasharray="40 30 6 30"/></g></g>')
    b.append(f'<rect x="{px}" y="{py + ph + 8}" width="{pw}" height="20" fill="{CYAN}" fill-opacity=".12"/>'
             + text(HEROS_B, "BIOMETRIC MATCH  ·  CONFIRMED", px + pw / 2, py + ph + 22, 8.5, fill=CYAN, track=2.4, anchor="middle"))
    # fields
    cols = [(352, 104), (812, 104)]
    for i, (label, value) in enumerate(DOSSIER_FIELDS):
        cx, cy = cols[i // 4]
        y = cy + (i % 4) * 54
        b.append(text(HEROS_B, label, cx, y, 8.5, fill=CYAN, track=2.6, extra='opacity=".8"'))
        if label == "STATUS":
            b.append(f'<circle cx="{cx + 5}" cy="{y + 17}" r="5" fill="#3DDC97" class="pulse"/>')
            b.append(text(HEROS_B, value, cx + 18, y + 23, 14, fill="#EAF6FF", track=.6))
        else:
            b.append(text(HEROS_B, value, cx, y + 23, 14, fill="#EAF6FF", track=.6))
        b.append(f'<path d="M{cx},{y + 33} h400" stroke="{CYAN}" stroke-opacity=".12"/>')
    # readouts
    rx0, ry0, rw, rh = 352, 330, 205, 76
    for i, (val, lab) in enumerate(DOSSIER_READOUTS):
        x = rx0 + i * (rw + 15)
        b.append(f'<polygon points="{chamfer(x, ry0, rw, rh, 10)}" fill="#0B2236" fill-opacity=".6" stroke="{CYAN}" stroke-opacity=".35"/>')
        b.append(f'<g filter="url(#dg)">{hud_text(val, x + rw / 2, ry0 + 42, 21, color=GOLD, track=1.5, anchor="middle")}</g>')
        b.append(text(HEROS_B, lab, x + rw / 2, ry0 + 63, 8, fill=CYAN, track=2.4, anchor="middle", extra='opacity=".85"'))
    write("halo", "profile.svg", document(W, H, "".join(b), title="Personnel file: " + "; ".join(f"{a.title()}: {v}" for a, v in DOSSIER_FIELDS),
                                  defs=defs, css=css, radius=14))


def commendations():
    W, H = 1280, 318
    css = """@keyframes spin{to{transform:rotate(360deg)}} .spin{animation:spin 30s linear infinite}
@keyframes shine{0%,70%{transform:translateX(-120px)}100%{transform:translateX(120px)}}
@keyframes hover{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}"""
    defs = f"""<linearGradient id="cp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1A2C"/><stop offset="1" stop-color="#040A13"/></linearGradient>
<linearGradient id="shineG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="mg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#cp)"/>',
         f'<polygon points="{chamfer(8, 8, W - 16, H - 16, 20)}" fill="none" stroke="{CYAN}" stroke-opacity=".45" stroke-width="1.3"/>']
    step = (W - 40) / len(MEDALS)
    hexp = pts([(math.cos(math.radians(-90 + i * 60)) * 46, math.sin(math.radians(-90 + i * 60)) * 46) for i in range(6)])
    hexi = pts([(math.cos(math.radians(-90 + i * 60)) * 38, math.sin(math.radians(-90 + i * 60)) * 38) for i in range(6)])
    for i, m in enumerate(MEDALS):
        cx, cy = 20 + step * (i + .5), 112
        light, mid, dark = HUES[m["hue"]]
        gid = f"m{i}"
        defs += (f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{light}"/>'
                 f'<stop offset=".5" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/></linearGradient>'
                 f'<clipPath id="hc{i}"><polygon points="{hexp}"/></clipPath>')
        ticks = "".join(f'<path d="M0,-62 V-56" transform="rotate({k * 10})" stroke="{mid}" stroke-width="2" opacity="{.9 if k % 3 == 0 else .35}"/>' for k in range(36))
        b.append(f"""<g transform="translate({n(cx)} {cy})">
<circle r="50" fill="{mid}" opacity=".35" filter="url(#mg)"/>
<g class="spin" style="animation-duration:{26 + i * 3}s">{ticks}</g>
<g style="animation:hover 3s ease-in-out {-i * .5:.1f}s infinite">
<polygon points="{hexp}" fill="url(#{gid})" stroke="{light}" stroke-width="1.6"/>
<polygon points="{hexi}" fill="#050B14" fill-opacity=".55" stroke="{light}" stroke-opacity=".5"/>
{icon(m["icon"], light)}
<g clip-path="url(#hc{i})"><g style="animation:shine 4.5s ease-in-out {i * .6:.1f}s infinite"><rect x="-30" y="-50" width="40" height="100" fill="url(#shineG)" transform="skewX(-20)"/></g></g>
</g></g>""")
        b.append(f'<g>{hud_text(m["value"], cx, 210, 15, color="#F4F8FB", track=1.2, anchor="middle")}</g>')
        b.append(text(HEROS_B, m["label"], cx, 238, 9.5, fill=light, track=2.2, anchor="middle"))
        b.append(text(HEROS, m["sub"], cx, 260, 9.5, fill="#9AABBD", track=.6, anchor="middle"))
    b.append(text(HEROS_B, "COMMENDATIONS AWARDED  ·  6 / 6", W - 36, H - 24, 8, fill=CYAN, track=2.6, anchor="end", extra='opacity=".6"'))
    write("halo", "honours.svg", document(W, H, "".join(b), title="Commendations: " + "; ".join(f"{m['value']} {m['label'].lower()}" for m in MEDALS),
                                        defs=defs, css=css, radius=14))


# --------------------------------------------------------------------------
# Halo building blocks
# --------------------------------------------------------------------------
HALO_CSS = TWINKLE_CSS + """
@keyframes spin{to{transform:rotate(360deg)}} .sweep{animation:spin 3.6s linear infinite}
@keyframes blip{0%{opacity:1}65%,100%{opacity:.07}} .blip{animation:blip 3.6s ease-out infinite}
@keyframes flick{0%,100%{opacity:1}92%{opacity:1}94%{opacity:.4}96%{opacity:1}} .flick{animation:flick 5s linear infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}} .pulse{animation:pulse 1.6s ease-in-out infinite}
@keyframes ch{0%,100%{opacity:.15}50%{opacity:1}}
"""

SPACE_DEFS = f"""
<linearGradient id="space" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#01030A"/><stop offset=".6" stop-color="#040C1C"/><stop offset="1" stop-color="#081830"/></linearGradient>
<linearGradient id="planet" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#9FC4E6"/><stop offset=".08" stop-color="#5E86B8"/><stop offset=".16" stop-color="#7FA6D2"/>
  <stop offset=".24" stop-color="#3D5C93"/><stop offset=".33" stop-color="#6E79B8"/><stop offset=".42" stop-color="#2E4479"/>
  <stop offset=".52" stop-color="#5A86B6"/><stop offset=".62" stop-color="#34508A"/><stop offset=".75" stop-color="#6C8FC2"/>
  <stop offset="1" stop-color="#22345F"/></linearGradient>
<linearGradient id="planetShade" x1="1" y1="0" x2="0" y2=".3"><stop offset=".25" stop-color="#01030A" stop-opacity="0"/>
  <stop offset=".75" stop-color="#01030A" stop-opacity=".88"/><stop offset="1" stop-color="#01030A" stop-opacity=".97"/></linearGradient>
<filter id="glow6" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="glow40" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="hudGlow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<radialGradient id="vig" cx=".5" cy=".45" r=".78"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></radialGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#A9EEFF" opacity=".045"/></pattern>
<pattern id="seg" width="9" height="12" patternUnits="userSpaceOnUse"><rect width="7" height="12" fill="{CYAN}"/></pattern>
<linearGradient id="sweepG" gradientUnits="userSpaceOnUse" x1="52" y1="0" x2="20" y2="-48"><stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
"""


def gas_giant(cx, cy, r, uid="g"):
    storms = "".join(f'<ellipse cx="{cx + dx}" cy="{cy + dy}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{o}"/>'
                     for dx, dy, rx, ry, c, o in [(-60, -150, 160, 10, "#CFE6FF", .25), (40, -96, 210, 7, "#1D2E58", .5),
                                                  (-20, -40, 240, 12, "#9EB8E6", .22), (70, 20, 120, 18, "#C2D5F2", .3)])
    return (f'<circle cx="{cx}" cy="{cy}" r="{r + 26}" fill="#5FB7FF" opacity=".16" filter="url(#glow40)"/>'
            f'<clipPath id="pc{uid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<g clip-path="url(#pc{uid})"><rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="url(#planet)"/>'
            f'<g filter="url(#blur3)">{storms}</g><rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="url(#planetShade)"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#BDE6FF" stroke-opacity=".55" stroke-width="2"/>')


def halo_ring(cx, cy, rx, ry, rot, scale=1.0):
    s = scale
    far = f"M{-rx},0 A{rx},{ry} 0 0,1 {rx},0"
    near = f"M{rx},0 A{rx},{ry} 0 0,1 {-rx},0"
    land = " ".join(str(int(v * s)) for v in (60, 22, 18, 46, 100, 34, 14, 56, 38, 26, 80, 18))
    cloud = " ".join(str(int(v * s)) for v in (5, 50, 10, 76, 6, 38, 16, 60))
    total = sum(int(v * s) for v in (60, 22, 18, 46, 100, 34, 14, 56, 38, 26, 80, 18))
    spinl = f'<animate attributeName="stroke-dashoffset" from="0" to="-{total}" dur="40s" repeatCount="indefinite"/>'
    spinc = f'<animate attributeName="stroke-dashoffset" from="0" to="-{total}" dur="28s" repeatCount="indefinite"/>'
    o = 6.5 * s
    return f"""<g transform="translate({cx} {cy}) rotate({rot})" fill="none">
<path d="{far}" stroke="#7FD3FF" stroke-width="{n(26 * s)}" opacity=".14" filter="url(#glow6)"/>
<path d="{far}" stroke="#13233A" stroke-width="{n(13 * s)}"/>
<path d="{far}" stroke="#2D6F92" stroke-width="{n(8 * s)}"/>
<path d="{far}" stroke="#5F9050" stroke-width="{n(8 * s)}" stroke-dasharray="{land}">{spinl}</path>
<path d="{far}" stroke="#EAF4FA" stroke-width="{n(3 * s)}" stroke-dasharray="{cloud}" opacity=".6">{spinc}</path>
<path d="M{-rx - o},0 A{rx + o},{ry + o} 0 0,1 {rx + o},0" stroke="#C4EBFF" stroke-width="{n(1.2 * s)}" opacity=".85"/>
<path d="{near}" stroke="#7FD3FF" stroke-width="{n(30 * s)}" opacity=".12" filter="url(#glow6)"/>
<path d="{near}" stroke="#0A1424" stroke-width="{n(17 * s)}"/>
<path d="{near}" stroke="#2A4A6A" stroke-width="{n(15 * s)}" stroke-dasharray="1.5 22" opacity=".8"/>
<path d="M{rx - 8 * s},0 A{rx - 8 * s},{ry - 8 * s} 0 0,1 {-rx + 8 * s},0" stroke="#D6F3FF" stroke-width="{n(1.8 * s)}"/>
<path d="M{rx + 8 * s},0 A{rx + 8 * s},{ry + 8 * s} 0 0,1 {-rx - 8 * s},0" stroke="#5E8CB3" stroke-width="{n(1 * s)}" opacity=".7"/>
</g>"""


def motion_tracker(x, y):
    T = 3.6
    bl = []
    for ang, dist, col in [(-0.5, 30, GOLD), (2.2, 22, "#FF5A4E"), (3.6, 40, "#FF5A4E"), (5.2, 14, GOLD)]:
        deg = math.degrees(ang) % 360
        bl.append(f'<circle cx="{n(math.cos(ang) * dist)}" cy="{n(math.sin(ang) * dist)}" r="3.2" fill="{col}" '
                  f'class="blip" style="animation-delay:{-(T - deg / 360 * T):.2f}s"/>')
    return f"""<g transform="translate({x} {y})">
<circle r="52" fill="#03101C" fill-opacity=".72" stroke="{CYAN}" stroke-opacity=".75" stroke-width="1.4"/>
<circle r="35" fill="none" stroke="{CYAN}" stroke-opacity=".22"/><circle r="18" fill="none" stroke="{CYAN}" stroke-opacity=".22"/>
<path d="M-52,0H52M0,-52V52" stroke="{CYAN}" stroke-opacity=".16"/>
<g class="sweep"><path d="M0,0 L52,0 A52,52 0 0,0 33.4,-39.8Z" fill="url(#sweepG)"/><path d="M0,0H52" stroke="{CYAN2}" stroke-width="1.4"/></g>
{''.join(bl)}<path d="M0,-5 L4,4 L-4,4Z" fill="{CYAN2}"/></g>""" + text(HEROS_B, "25 M", x, y + 70, 7.5, fill=CYAN, track=2.5, anchor="middle", extra='opacity=".75"')


def shield_bar(sx, sy, defs_out):
    poly = pts([(sx, sy), (sx + 250, sy), (sx + 243, sy + 12), (sx - 7, sy + 12)])
    defs_out.append(f'<clipPath id="shieldClip"><polygon points="{poly}"/></clipPath>')
    return (text(HEROS_B, "SHIELD", sx - 4, sy - 7, 8.5, fill=CYAN, track=3)
            + text(HEROS_B, "100%", sx + 246, sy - 7, 8.5, fill=CYAN, track=2, anchor="end")
            + f'<g filter="url(#hudGlow)"><g clip-path="url(#shieldClip)"><rect x="{sx - 8}" y="{sy}" width="0" height="12" fill="url(#seg)">'
              f'<animate attributeName="width" values="0;260;260;258;260" keyTimes="0;.28;.9;.95;1" dur="8s" repeatCount="indefinite"/></rect>'
              f'</g><polygon points="{poly}" fill="none" stroke="{CYAN}" stroke-width="1.2" opacity=".9"/></g>'
            + text(HEROS, "SYS NOMINAL  ·  UPLINK SECURE", sx - 4, sy + 30, 7, fill=CYAN, track=2.4, extra='opacity=".6"'))


def ammo(x, y, label, total, vals, dur):
    segs = 15
    w = segs * 10
    rounds = ";".join(n(w * float(v)) for v in vals.split(";"))
    count = text(HEROS_B, f"{total}", x + w, y - 6, 8, fill=CYAN2, track=1.5, anchor="end")
    return (text(HEROS_B, label, x, y - 6, 8, fill=CYAN, track=2.6) + count
            + f'<clipPath id="am{label}"><rect x="{x}" y="{y}" width="{w}" height="9">'
              f'<animate attributeName="width" values="{rounds}" dur="{dur}s" repeatCount="indefinite"/></rect></clipPath>'
            + "".join(f'<rect x="{x + i * 10}" y="{y}" width="7" height="9" fill="{CYAN}" opacity=".18"/>' for i in range(segs))
            + f'<g clip-path="url(#am{label})" filter="url(#hudGlow)">'
            + "".join(f'<rect x="{x + i * 10}" y="{y}" width="7" height="9" fill="{CYAN2}"/>' for i in range(segs)) + "</g>")


def hud_panel(W, H, r=22):
    return (f'<rect width="{W}" height="{H}" fill="url(#hpanel)"/><rect width="{W}" height="{H}" fill="url(#hgrid)"/>'
            f'<polygon points="{chamfer(8, 8, W - 16, H - 16, r)}" fill="none" stroke="{CYAN}" stroke-opacity=".45" stroke-width="1.3"/>')


PANEL_DEFS = f"""<linearGradient id="hpanel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A1A2C"/><stop offset="1" stop-color="#040A13"/></linearGradient>
<pattern id="hgrid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24,0H0V24" fill="none" stroke="{CYAN}" stroke-opacity=".045"/></pattern>
<linearGradient id="htitle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<filter id="hudGlow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""


def chip(x, y, label, color=CYAN, cap=7.5):
    w = HEROS_B.width(label, cap, 2) + 16
    return (f'<polygon points="{chamfer(x, y, w, 18, 4)}" fill="{color}" fill-opacity=".1" stroke="{color}" stroke-opacity=".5"/>'
            + text(HEROS_B, label, x + 8, y + 12.5, cap, fill=color, track=2)), w


# --------------------------------------------------------------------------
# Banner
# --------------------------------------------------------------------------
def banner():
    W, H = 1280, 420
    css = HALO_CSS
    extra = []
    b = [f'<rect width="{W}" height="{H}" fill="url(#space)"/>',
         f'<g filter="url(#glow40)" opacity=".9"><ellipse cx="260" cy="120" rx="260" ry="110" fill="#2C2470" opacity=".45"/>'
         f'<ellipse cx="560" cy="330" rx="300" ry="90" fill="#0E4C6E" opacity=".35"/></g>',
         f'<g fill="#fff">{stars(rng(12), 300, 0, 0, W, H)}</g>',
         moon(742, 112, 13, "moonB", 7),
         gas_giant(1040, 400, 232, "a"),
         halo_ring(905, 238, 330, 64, -16)]
    # waypoint on the near arc of the ring
    a, rot = math.radians(118), math.radians(-16)
    lx, ly = 330 * math.cos(a), 64 * math.sin(a)
    wx, wy = 905 + lx * math.cos(rot) - ly * math.sin(rot), 238 + lx * math.sin(rot) + ly * math.cos(rot)
    b.append(f'<g class="pulse">{diamond(wx, wy - 26, 7, "none", f'stroke="{CYAN2}" stroke-width="2"')}'
             f'<path d="M{n(wx)},{n(wy - 18)} V{n(wy - 6)}" stroke="{CYAN2}" stroke-width="1.5"/></g>'
             + text(HEROS_B, "INSTALLATION  ·  2.4 KM", wx, wy - 42, 8, fill=CYAN2, track=2.4, anchor="middle"))
    # title block
    b.append(f'<g class="flick"><circle cx="70" cy="106" r="4" fill="{CYAN}" class="pulse"/>'
             + text(HEROS_B, "SPARTAN V-01   //   INCOMING TRANSMISSION", 84, 110, 10, fill=CYAN, track=4.5) + "</g>")
    cap = 62
    sw = n(HUD.stroke_width(cap))
    st = f'fill="none" stroke-width="{sw}" stroke-linejoin="miter" stroke-miterlimit="3" stroke-linecap="square"'
    first, last = NAME.split()[0], " ".join(NAME.split()[1:])
    d = HUD.path(first, 66, 186, cap, 6) + HUD.path(last, 66, 266, cap, 6)
    b.append(f'<path d="{d}" {st} stroke="{CYAN}" opacity=".55" filter="url(#glow6)"/>')
    b.append(f'<path d="{d}" {st} stroke="#000" opacity=".5" transform="translate(3 4)"/>')
    b.append(f'<path d="{d}" {st} stroke="url(#nameH)"/>')
    extra.append(f'<linearGradient id="nameH" gradientUnits="userSpaceOnUse" x1="0" y1="120" x2="0" y2="270">'
                 f'<stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#D8F6FF"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>'
                 f'<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                 f'<stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                 f'<mask id="nameMask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><path d="{d}" {st} stroke="#fff"/></mask>')
    b.append('<g mask="url(#nameMask)"><g><animateTransform attributeName="transform" type="translate" '
             'values="-200 0;800 0;800 0" keyTimes="0;.35;1" dur="7s" repeatCount="indefinite"/>'
             '<rect x="0" y="110" width="90" height="170" fill="url(#glint)" transform="skewX(-22)"/></g></g>')
    b.append(f'<path d="M66,292 H560" stroke="{CYAN}" stroke-opacity=".35"/>'
             + "".join(f'<rect x="{66 + i * 9}" y="289" width="6" height="6" fill="{CYAN}" opacity="{.9 if i < 8 else .25}"/>' for i in range(12)))
    b.append(text(HEROS_B, SUBTITLE, 66, 322, 12, fill="#DCEAF4", track=3))
    b.append(ammo(66, 362, "COFFEE", "32", "1;.25;1", 16) + ammo(250, 362, "CODE", "99+", "1;.9;1", 5)
             + ammo(434, 362, "CURIOSITY", "MAX", "1;1;1", 4))
    # HUD overlay
    b.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/><rect width="{W}" height="{H}" fill="url(#vig)"/>')
    b.append(bracket(22, 22, 1, 1) + bracket(W - 22, 22, -1, 1) + bracket(22, H - 22, 1, -1) + bracket(W - 22, H - 22, -1, -1))
    b.append(shield_bar(52, 54, extra))
    b.append(text(HEROS_B, "33.92° S   18.42° E", W - 52, 50, 8.5, fill=CYAN, track=2.4, anchor="end"))
    b.append(text(HEROS, "CAPE TOWN  ·  ZA", W - 52, 66, 7, fill=CYAN, track=2.4, anchor="end", extra='opacity=".6"'))
    b.append(motion_tracker(1180, 322))
    b.append(text(HEROS_B, "CURRENT OBJECTIVE", 1100, 360, 8.5, fill=GOLD, track=3, anchor="end"))
    b.append(text(HEROS, OBJECTIVE.upper(), 1100, 378, 8.5, fill="#E3ECF4", track=2, anchor="end"))
    write("halo", "banner.svg", document(W, H, "".join(b), title=f"{NAME.title()}: {SUBTITLE}",
                                         defs=SPACE_DEFS + scene_defs() + "".join(extra), css=css, radius=18))


# --------------------------------------------------------------------------
# Hint, mission cards, intel datapads, loadout, footer
# --------------------------------------------------------------------------
def hint():
    W, H = 1280, 48
    tw = HEROS_B.width(HINT_HALO, 9.5, 3)
    x0 = 640 - tw / 2
    chev = "".join(f'<path d="M{n(x0 - 54 + i * 11)},16 l7,8 l-7,8" fill="none" stroke="{CYAN}" stroke-width="2.2" '
                   f'style="animation:ch 1.4s ease-in-out {i * .2:.1f}s infinite"/>' for i in range(3))
    b = [f'<polygon points="{chamfer(x0 - 76, 6, tw + 152, 36, 10)}" fill="#07121F" stroke="{CYAN}" stroke-opacity=".4"/>',
         chev, text(HEROS_B, HINT_HALO, 640, 29, 9.5, fill=CYAN, track=3, anchor="middle"),
         f'<circle cx="{n(x0 + tw + 40)}" cy="24" r="4" fill="{GOLD}" class="pulse"/>']
    write("halo", "hint.svg", document(W, H, "".join(b), title=HINT_HALO.capitalize(), css=HALO_CSS, radius=0))


def mission_card(q, idx):
    W, H = 620, 236
    css = HALO_CSS + "@keyframes bar{from{transform:translateX(-40px)}to{transform:translateX(0)}}"
    defs = PANEL_DEFS
    done = q["status"] == "done"
    b = [hud_panel(W, H, 16),
         text(HEROS_B, "PRIMARY MISSION" if q["kind"] == "MAIN QUEST" else "SECONDARY MISSION", 32, 40, 8.5, fill=CYAN, track=3),
         text(HEROS_B, f"M-{idx:02d}", 32 + HEROS_B.width("SECONDARY MISSION", 8.5, 3) + 18, 40, 8.5, fill="#7F93A8", track=2)]
    if done:
        c, w = chip(0, 0, "COMPLETE", "#3DDC97")
        b.append(f'<g transform="translate({n(W - 32 - w)} 27)">{c}</g>')
    else:
        c, w = chip(0, 0, "IN PROGRESS", GOLD)
        b.append(f'<g transform="translate({n(W - 32 - w)} 27)">{c}</g>'
                 f'<circle cx="{n(W - 44 - w)}" cy="36" r="4" fill="{GOLD}" class="pulse"/>')
    cap = 17
    t = HUD.path(q["op"], 32, 80, cap, 2)
    b.append(f'<path d="{t}" fill="none" stroke="url(#htitle)" stroke-width="{n(HUD.stroke_width(cap))}" '
             f'stroke-linejoin="miter" stroke-miterlimit="3" stroke-linecap="square"/>')
    b.append(f'<path d="M32,96 H{W - 32}" stroke="{CYAN}" stroke-opacity=".2"/>')
    for i, line in enumerate(HEROS.wrap(q["text"], 11.5, W - 64, .3)[:3]):
        b.append(text(HEROS, line, 32, 122 + i * 19, 11.5, fill="#C9D7E3", track=.3))
    b.append(text(HEROS_B, "REWARD", 32, 190, 8.5, fill=GOLD, track=2.6))
    b.append(text(HEROS, q["reward"], 32 + HEROS_B.width("REWARD", 8.5, 2.6) + 12, 190, 10.5, fill="#EAF4FB", track=.3))
    x = 32
    for tag in q["stack"].split(" · "):
        c, w = chip(0, 0, tag, CYAN, 7)
        if x + w > W - 32:
            break
        b.append(f'<g transform="translate({n(x)} 202)">{c}</g>')
        x += w + 6
    write("halo", f"quest-{q['slug']}.svg", document(W, H, "".join(b), title=f"{q['op']}: {q['text']}", defs=defs, css=css, radius=12))


def intel_card(p):
    W, H = 1280, 178
    css = HALO_CSS + "@keyframes sx{from{transform:translateX(-200px)}to{transform:translateX(1400px)}} .sx{animation:sx 5s linear infinite}"
    defs = PANEL_DEFS + f'<linearGradient id="sxg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset=".5" stop-color="{CYAN}" stop-opacity=".9"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>'
    hexp = pts([(96 + math.cos(math.radians(-90 + i * 60)) * 44, 89 + math.sin(math.radians(-90 + i * 60)) * 44) for i in range(6)])
    b = [hud_panel(W, H, 18),
         f'<polygon points="{hexp}" fill="#0B2236" stroke="{CYAN}" stroke-width="1.5"/>',
         f'<g transform="translate(96 89)" fill="none" stroke="{CYAN2}" stroke-width="2"><path d="M-13,-18 H7 L14,-11 V18 H-13 Z"/>'
         f'<path d="M-7,-6 H8 M-7,1 H8 M-7,8 H3"/></g>',
         text(HEROS_B, p["tag"], 168, 46, 9, fill=CYAN, track=3)]
    st = p["state"]
    col = GOLD if "PREP" in st else "#3DDC97"
    c, w = chip(0, 0, st, col)
    b.append(f'<g transform="translate({n(W - 36 - w)} 32)">{c}</g>')
    lines = HEROS_B.wrap(p["title"], 14.5, W - 168 - 60, .4)[:2]
    for i, line in enumerate(lines):
        b.append(text(HEROS_B, line, 168, 78 + i * 22, 14.5, fill="#F1F7FB", track=.4))
    y = 78 + len(lines) * 22 + 4
    b.append(text(HEROS, p["authors"], 168, y, 11, fill="#9AABBD", track=.4))
    b.append(text(HEROS, p["venue"], 168, y + 19, 10, fill=CYAN, track=.6, extra='opacity=".75"'))
    b.append(f'<g class="sx"><rect x="0" y="{H - 12}" width="200" height="1.6" fill="url(#sxg)"/></g>')
    write("halo", f"pub-{p['slug']}.svg", document(W, H, "".join(b), title=f"{p['title']}. {p['authors']}. {p['venue']}. {p['state']}",
                                                   defs=defs, css=css, radius=12))


def loadout():
    W, H = 1280, 486
    css = HALO_CSS + "@keyframes spin2{to{transform:rotate(-360deg)}}"
    defs = PANEL_DEFS + '<filter id="holo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    b = [hud_panel(W, H, 20)]
    slots = ["PRIMARY", "PRIMARY", "SECONDARY", "SECONDARY", "SUPPORT"]
    cw, gap, x0 = 230, 16, 31
    for i, c in enumerate(CONSTELLATIONS):
        x = x0 + i * (cw + gap)
        cx = x + cw / 2
        b.append(f'<polygon points="{chamfer(x, 28, cw, 428, 12)}" fill="#0B2236" fill-opacity=".45" stroke="{CYAN}" stroke-opacity=".3"/>')
        b.append(text(HEROS_B, f"SLOT {i + 1:02d}", x + 16, 52, 8, fill="#7F93A8", track=2.4))
        b.append(text(HEROS_B, slots[i], x + cw - 16, 52, 8, fill=CYAN, track=2.4, anchor="end"))
        # hologram of the constellation shape
        nodes, polys = shape_nodes(c["shape"])
        s = .62
        lines = "".join(f'<path d="M{" L".join(f"{n(cx + px * s)},{n(150 + py * s)}" for px, py in poly)}"/>' for poly in polys)
        dots = "".join(f'<circle cx="{n(cx + px * s)}" cy="{n(150 + py * s)}" r="2.6"/>' for px, py in nodes)
        b.append(f'<g transform="translate({n(cx)} 150)" opacity=".5"><g style="animation:spin 24s linear infinite">'
                 f'<circle r="86" fill="none" stroke="{CYAN}" stroke-dasharray="3 9"/></g>'
                 f'<g style="animation:spin2 30s linear infinite"><circle r="96" fill="none" stroke="{CYAN}" stroke-width="2" stroke-dasharray="30 24 4 24"/></g></g>')
        b.append(f'<g filter="url(#holo)"><g fill="none" stroke="{CYAN2}" stroke-width="1.4" opacity=".85">{lines}</g>'
                 f'<g fill="#FFFFFF">{dots}</g></g>')
        b.append(text(HEROS_B, c["name"], cx, 284, 15, fill="#F4F8FB", track=2, anchor="middle"))
        b.append(text(HEROS_B, c["rank"], cx, 304, 8, fill=GOLD, track=2.2, anchor="middle"))
        b.append(f'<path d="M{x + 24},318 H{x + cw - 24}" stroke="{CYAN}" stroke-opacity=".2"/>')
        for j, perk in enumerate(c["perks"].split(" · ")[:5]):
            y = 342 + j * 21
            b.append(f'<path d="M{x + 26},{y - 8} l5,4 l-5,4" fill="none" stroke="{CYAN}" stroke-width="1.6"/>')
            b.append(text(HEROS, perk, x + 40, y, 11, fill="#C9D7E3", track=.3))
    write("halo", "skills.svg", document(W, H, "".join(b), title="Tactical loadout: " + "; ".join(f"{c['name'].title()} ({c['rank']}): {c['perks']}" for c in CONSTELLATIONS),
                                         defs=defs, css=css, radius=14))


def footer():
    # The ring-world landscape from the first (mixed) design, seen through the visor HUD
    W, H = 1280, 240
    css = SCENE_CSS + fall_css(H) + HALO_CSS
    defs = scene_defs() + SPACE_DEFS + """<radialGradient id="fs" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#01040A" stop-opacity=".75"/><stop offset="1" stop-color="#01040A" stop-opacity="0"/></radialGradient>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', f'<g fill="#fff">{stars(rng(8), 140, 0, 0, W, 170)}</g>',
         ring(640, 520, 900, 420, 6, W, H, .8),
         aurora(rng(9), "aurG", 120, [(20, .006, .4), (9, .02, 1.3)], 90, "aurA", opacity=.55),
         mountains(rng(41), W, H,
                   far_ctrl=[(-20, 170), (180, 140), (400, 168), (640, 150), (880, 172), (1100, 138), (1300, 160)],
                   mid_ctrl=[(-20, 190), (160, 160), (360, 196), (560, 178), (760, 200), (980, 168), (1300, 190)],
                   near_ctrl=[(-20, 222), (300, 212), (640, 226), (980, 210), (1300, 222)],
                   snow_far=158, snow_mid=180),
         snowfall(51, W, H, 50, .6, 1.8, 14, .8),
         f'<ellipse cx="640" cy="92" rx="400" ry="66" fill="url(#fs)"/>',
         f'<g class="flick">{hud_text("END OF TRANSMISSION", 640, 80, 18, color=CYAN, track=4, anchor="middle")}</g>',
         f'<path d="M470,96 H590 M690,96 H810" stroke="{CYAN}" stroke-opacity=".45"/>{diamond(640, 96, 3, CYAN)}',
         text(HEROS_B, "SPARTAN V-01  ·  SIGNING OFF", 640, 118, 10, fill="#9FD8F2", track=4, anchor="middle"),
         text(HEROS_B, "INSTALLATION  ·  SURFACE", 48, H - 40, 8, fill=CYAN, track=2.6, extra='opacity=".85"'),
         f'<circle cx="{W - 52}" cy="{H - 44}" r="3.5" fill="#3DDC97" class="pulse"/>',
         text(HEROS_B, "CHANNEL CLOSED", W - 62, H - 40, 8, fill=CYAN, track=2.6, anchor="end", extra='opacity=".85"'),
         f'<rect width="{W}" height="{H}" fill="url(#scan)"/>',
         bracket(22, 22, 1, 1) + bracket(W - 22, 22, -1, 1) + bracket(22, H - 22, 1, -1) + bracket(W - 22, H - 22, -1, -1)]
    write("halo", "footer.svg", document(W, H, "".join(b), title="End of transmission. Spartan V-01 signing off, over a ring-world landscape.",
                                         defs=defs, css=css, radius=18))


def build():
    banner()
    transmission()
    hint()
    for key, title, code, _, _ in SECTIONS:
        hud_header(key, title, code)
    dossier()
    for i, q in enumerate(QUESTS, 1):
        mission_card(q, i)
    commendations()
    for p in PUBLICATIONS:
        intel_card(p)
    loadout()
    footer()
