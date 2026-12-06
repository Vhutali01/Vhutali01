"""Skyrim edition (shown to visitors using GitHub's light mode)."""

from __future__ import annotations

from common import *  # noqa: F401,F403
from common import math, Path

def nord_header(slug, title, subtitle):
    W, H = 1280, 112
    r = rng(sum(map(ord, slug)))
    css = """@keyframes rise{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(-90px);opacity:0}}
@keyframes glowp{0%,100%{opacity:.35}50%{opacity:.9}}"""
    cap, track = 30, 7
    tw = PAGELLA_B.width(title, cap, track)
    left, right = 640 - tw / 2 - 30, 640 + tw / 2 + 30
    runes_l, rw = rune_row("fodkr", 0, 0, 16, GOLD, .5)
    defs = f"""<linearGradient id="np" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17110A"/><stop offset="1" stop-color="#0B0805"/></linearGradient>
<linearGradient id="ng" gradientUnits="userSpaceOnUse" x1="0" y1="30" x2="0" y2="66"><stop offset="0" stop-color="#FFF6D8"/><stop offset=".55" stop-color="#E4C377"/><stop offset="1" stop-color="#A97B33"/></linearGradient>
<linearGradient id="nl" gradientUnits="userSpaceOnUse" x1="{n(80 + rw)}" y1="0" x2="{n(left)}" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".9"/></linearGradient>
<linearGradient id="nr" gradientUnits="userSpaceOnUse" x1="{n(right)}" y1="0" x2="{n(W - 80 - rw)}" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<radialGradient id="nglow"><stop offset="0" stop-color="#FFB45C" stop-opacity=".22"/><stop offset="1" stop-color="#FFB45C" stop-opacity="0"/></radialGradient>
<filter id="nb" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>"""
    embers = "".join(
        f'<circle cx="{n(r.uniform(30, W - 30))}" cy="{n(r.uniform(92, 108))}" r="{n(r.uniform(.8, 1.9))}" fill="#FFB04A" '
        f'style="animation:rise {r.uniform(4, 8):.1f}s ease-out {r.uniform(-8, 0):.1f}s infinite"/>' for _ in range(26))
    outline = f'stroke="{GOLD}" stroke-width="1.3"'
    knot = (f'{diamond(0, 0, 6, "none", outline)}{diamond(0, 0, 2.4, GOLD)}'
            f'{diamond(-11, 0, 2, GOLD)}{diamond(11, 0, 2, GOLD)}')
    body = f"""<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="10" fill="url(#np)"/>
<ellipse cx="640" cy="56" rx="420" ry="60" fill="url(#nglow)" style="animation:glowp 6s ease-in-out infinite"/>
<rect x="8" y="8" width="{W - 16}" height="{H - 16}" rx="6" fill="none" stroke="{GOLD}" stroke-opacity=".5"/>
<rect x="13" y="13" width="{W - 26}" height="{H - 26}" rx="4" fill="none" stroke="{GOLD}" stroke-opacity=".18"/>
{embers}
<g transform="translate(60 40)">{runes_l}</g><g transform="translate({n(W - 60 - rw)} 40)">{rune_row("takmo", 0, 0, 16, GOLD, .5)[0]}</g>
<path d="M{n(80 + rw)},48 H{n(left)}" stroke="url(#nl)" stroke-width="1.3"/><path d="M{n(right)},48 H{n(W - 80 - rw)}" stroke="url(#nr)" stroke-width="1.3"/>
<g transform="translate({n(left + 6)} 48)">{knot}</g><g transform="translate({n(right - 6)} 48)">{knot}</g>
<path d="{PAGELLA_B.path(title, 640, 62, cap, track, "middle")}" fill="#FFB45C" opacity=".35" filter="url(#nb)"/>
<path d="{PAGELLA_B.path(title, 640, 62, cap, track, "middle")}" fill="url(#ng)"/>
{text(PAGELLA_I, subtitle, 640, 88, 10.5, fill="#CDB98E", track=1.2, anchor="middle")}"""
    write("skyrim", f"hdr-{slug}.svg", document(W, H, body, title=title.title(), defs=defs, css=css, radius=10))


def quest_card(q):
    W, H = 620, 236
    css = "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}} .bob{animation:bob 2s ease-in-out infinite}"
    defs = parchment_defs(W, H)
    b = [f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="12" fill="url(#pa)"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="12" fill="#000" filter="url(#paper)"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="12" fill="#000" filter="url(#fib)" opacity=".35"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="12" fill="url(#burn)"/>',
         f'<rect x="12" y="12" width="{W - 24}" height="{H - 24}" rx="6" fill="none" stroke="{INK2}" stroke-opacity=".55" stroke-width="1.2"/>',
         f'<rect x="17" y="17" width="{W - 34}" height="{H - 34}" rx="4" fill="none" stroke="{INK2}" stroke-opacity=".25"/>',
         corner_knots(12, 12, W - 12, H - 12)]
    b.append(text(PAGELLA_B, q["kind"], 36, 46, 9, fill=RED, track=3.4))
    b.append(text(PAGELLA_B, q["title"], 36, 80, 21, fill=INKC, track=.4))
    b.append(f'<path d="M36,94 H{W - 150}" stroke="{INK2}" stroke-opacity=".45"/>' + diamond(W - 144, 94, 3, INK2))
    for i, line in enumerate(PAGELLA.wrap(q["text"], 12, W - 76)[:3]):
        b.append(text(PAGELLA, line, 36, 122 + i * 21, 12, fill=INK2))
    b.append(text(PAGELLA_I, "Reward:", 36, 190, 10.5, fill=RED))
    b.append(text(PAGELLA_I, q["reward"], 36 + PAGELLA_I.width("Reward: ", 10.5), 190, 10.5, fill=INKC))
    b.append(text(HEROS_B, q["stack"], 36, 213, 7.5, fill="#6B4F2A", track=2.2))
    if q["status"] == "done":
        b.append(wax_seal(W - 72, 58))
        b.append(text(PAGELLA_B, "COMPLETED", W - 72, 100, 7.5, fill=RED, track=2.4, anchor="middle"))
    else:
        b.append(f'<g class="bob"><path d="M{W - 86},40 h28 l-14,22z" fill="#D9A93A" stroke="#6B4A12" stroke-width="1.5"/>'
                 f'<path d="M{W - 80},44 h16 l-8,12z" fill="#FFE7A3" opacity=".7"/></g>')
        b.append(text(PAGELLA_B, "IN PROGRESS", W - 72, 86, 7.5, fill=RED, track=2.4, anchor="middle"))
    write("skyrim", f"quest-{q['slug']}.svg", document(W, H, "".join(b), title=f"{q['kind'].title()}: {q['title']}. {q['text']}",
                                             defs=defs, css=css, radius=12))


def scroll_card(p):
    W, H = 1280, 196
    defs = parchment_defs(W, H) + """<linearGradient id="roll" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#7A5A30"/><stop offset=".35" stop-color="#E8D6AA"/><stop offset=".6" stop-color="#C9AE7A"/><stop offset="1" stop-color="#6B4D27"/></linearGradient>
<radialGradient id="knob" cx=".35" cy=".35" r=".8"><stop offset="0" stop-color="#B07A3E"/><stop offset="1" stop-color="#3A220C"/></radialGradient>"""
    x0, x1 = 54, W - 54
    b = [f'<rect x="{x0}" y="14" width="{x1 - x0}" height="{H - 28}" fill="url(#pa)"/>',
         f'<rect x="{x0}" y="14" width="{x1 - x0}" height="{H - 28}" fill="#000" filter="url(#paper)"/>',
         f'<rect x="{x0}" y="14" width="{x1 - x0}" height="{H - 28}" fill="#000" filter="url(#fib)" opacity=".35"/>',
         f'<rect x="{x0}" y="14" width="{x1 - x0}" height="{H - 28}" fill="url(#burn)"/>']
    for x in (x0 - 14, x1 - 14):
        b.append(f'<rect x="{x}" y="6" width="28" height="{H - 12}" rx="10" fill="url(#roll)"/>'
                 f'<rect x="{x + 6}" y="0" width="16" height="10" rx="4" fill="url(#knob)"/>'
                 f'<rect x="{x + 6}" y="{H - 10}" width="16" height="10" rx="4" fill="url(#knob)"/>')
    # quill & ink emblem
    b.append(f'<g transform="translate(118 98)"><circle r="40" fill="none" stroke="{INK2}" stroke-opacity=".5"/>'
             f'<circle r="34" fill="none" stroke="{INK2}" stroke-opacity=".25"/>'
             f'<path d="M14,-26 C-4,-18 -14,2 -16,22 L-12,22 C-8,6 4,-10 18,-22 Z" fill="{INKC}"/>'
             f'<path d="M-16,22 L-20,30" stroke="{INKC}" stroke-width="2"/>'
             f'<path d="M-2,-8 L8,-18 M-6,0 L4,-10 M-9,8 L0,-1" stroke="#E7D7B0" stroke-width="1.1"/></g>')
    tx = 186
    b.append(text(PAGELLA_B, p["tag"], tx, 46, 9, fill=RED, track=3.4))
    sw = HEROS_B.width(p["state"], 8, 2.4)
    b.append(f'<rect x="{n(x1 - 36 - sw - 20)}" y="31" width="{n(sw + 20)}" height="20" rx="10" fill="{RED}" fill-opacity=".12" stroke="{RED}" stroke-opacity=".5"/>')
    b.append(text(HEROS_B, p["state"], x1 - 36 - sw / 2 - 10, 45, 8, fill=RED, track=2.4, anchor="middle"))
    lines = PAGELLA_B.wrap(p["title"], 15, x1 - tx - 50)[:2]
    for i, line in enumerate(lines):
        b.append(text(PAGELLA_B, line, tx, 78 + i * 24, 15, fill=INKC))
    y = 78 + len(lines) * 24 + 6
    b.append(text(PAGELLA_I, p["authors"], tx, y, 11, fill=INK2))
    b.append(text(PAGELLA, p["venue"], tx, y + 20, 10.5, fill="#6B4F2A"))
    b.append(corner_knots(x0 + 14, 26, x1 - 14, H - 26))
    write("skyrim", f"pub-{p['slug']}.svg", document(W, H, "".join(b), title=f"{p['title']}. {p['authors']}. {p['venue']}. {p['state']}",
                                               defs=defs, radius=0))


def skills():
    W, H = 1280, 590
    r = rng(77)
    css = TWINKLE_CSS + """@keyframes shoot{0%,86%{transform:translate(0,0);opacity:0}88%{opacity:1}96%{transform:translate(520px,180px);opacity:0}100%{opacity:0}}
.shoot{animation:shoot 9s linear infinite}
@keyframes neb{0%,100%{opacity:.6}50%{opacity:1}}"""
    defs = f"""<linearGradient id="ns" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040812"/><stop offset="1" stop-color="#0A1428"/></linearGradient>
<filter id="nebf" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="starg" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="sh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#ns)"/>',
         f'<g filter="url(#nebf)" style="animation:neb 12s ease-in-out infinite">'
         f'<ellipse cx="260" cy="220" rx="240" ry="120" fill="#3A2A86" opacity=".45"/>'
         f'<ellipse cx="700" cy="180" rx="300" ry="110" fill="#0F5A7E" opacity=".38"/>'
         f'<ellipse cx="1060" cy="300" rx="260" ry="130" fill="#1B6B57" opacity=".32"/>'
         f'<ellipse cx="560" cy="380" rx="260" ry="90" fill="#6A2A6E" opacity=".22"/></g>',
         f'<g fill="#fff">{stars(r, 320, 0, 0, W, H, .3, 1.2)}</g>',
         f'<g transform="translate(120 70) rotate(19)"><g class="shoot"><rect x="0" y="0" width="120" height="1.6" fill="url(#sh)"/></g></g>']
    centers = [150, 395, 640, 885, 1130]
    for k, (c, cx) in enumerate(zip(CONSTELLATIONS, centers)):
        cy = 232
        nodes, polylines = shape_nodes(c["shape"])
        lines = []
        for poly in polylines:
            d = "M" + " L".join(f"{n(cx + x)},{n(cy + y)}" for x, y in poly)
            length = sum(math.dist(a, b2) for a, b2 in zip(poly, poly[1:]))
            lines.append(f'<path d="{d}" fill="none" stroke="#CFE2FF" stroke-opacity=".42" stroke-width="1.2" '
                         f'stroke-dasharray="{n(length)}" stroke-dashoffset="{n(length)}">'
                         f'<animate attributeName="stroke-dashoffset" from="{n(length)}" to="0" begin="{.3 + k * .35:.2f}s" dur="2.4s" fill="freeze"/></path>')
        b.append("".join(lines))
        dots = []
        for j, (x, y) in enumerate(nodes):
            big = j % 3 == 0
            col = GOLD2 if big else "#E8F2FF"
            dots.append(f'<circle cx="{n(cx + x)}" cy="{n(cy + y)}" r="{3.6 if big else 2.4}" fill="{col}" class="tw{1 + (j + k) % 4}"/>')
        b.append(f'<g filter="url(#starg)">{"".join(dots)}</g>')
        b.append(text(PAGELLA_B, c["name"], cx, 430, 12.5, fill="#F3E6C2", track=1.6, anchor="middle"))
        b.append(f'<path d="M{cx - 60},442 H{cx - 10} M{cx + 10},442 H{cx + 60}" stroke="{GOLD}" stroke-opacity=".55"/>{diamond(cx, 442, 3, GOLD)}')
        b.append(text(HEROS_B, c["rank"], cx, 464, 8.5, fill="#8FD3F5", track=2.6, anchor="middle"))
        for i, line in enumerate(PAGELLA_I.wrap(c["perks"], 10.5, 220)[:3]):
            b.append(text(PAGELLA_I, line, cx, 490 + i * 19, 10.5, fill="#B9C9D8", anchor="middle"))
    b.append(text(PAGELLA_I, "Undiscovered constellation: Quantum Computing ...", W - 28, H - 22, 9.5, fill="#7F93A8", anchor="end", extra='opacity=".7"'))
    write("skyrim", "skills.svg", document(W, H, "".join(b), title="Skill constellations: " + "; ".join(f"{c['name'].title()} ({c['rank']}): {c['perks']}" for c in CONSTELLATIONS),
                                 defs=defs, css=css, radius=14))


# --------------------------------------------------------------------------
# Skyrim building blocks
# --------------------------------------------------------------------------
SKY_CSS = """
@keyframes scroll{from{transform:translateX(0)}to{transform:translateX(-640px)}}
.compass{animation:scroll 60s linear infinite}
@keyframes fly{0%{transform:translateX(-320px)}70%,100%{transform:translateX(1640px)}}
@keyframes bob{0%,100%{transform:translateY(-5px)}50%{transform:translateY(5px)}}
@keyframes flap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.28)}}
"""

DRAGON_BODY = [(112, -19), (104, -25), (94, -27), (86, -25), (80, -36), (77, -24), (72, -33), (70, -22), (60, -17),
               (46, -10), (32, -8), (14, -8), (-10, -7), (-34, -6), (-52, -4), (-74, -1), (-100, 5), (-128, 13),
               (-156, 20), (-176, 24), (-186, 17), (-196, 26), (-184, 32), (-160, 28), (-130, 20), (-102, 13),
               (-76, 9), (-56, 9), (-46, 12), (-52, 22), (-44, 26), (-38, 16), (-20, 13), (0, 13), (8, 14),
               (4, 22), (12, 24), (16, 14), (24, 8), (36, 3), (50, -2), (64, -8), (78, -11), (90, -12),
               (102, -14), (110, -16)]
NEAR_WING = [(0, 0), (-2, -24), (-12, -54), (-28, -86), (-46, -114), (-52, -94), (-64, -86), (-66, -64), (-80, -58),
             (-82, -38), (-94, -30), (-88, -12), (-66, -2), (-44, 2)]
FAR_WING = [(4, -2), (14, -28), (30, -58), (48, -88), (42, -64), (52, -58), (38, -42), (44, -30), (28, -18), (18, -6)]


def dragon(x, y, scale, dur=32.0, delay=0.0, fill="#03060D", rim="#A9D8FF"):
    sh = "translate(14 -8)"
    flap = "animation:flap 1.15s ease-in-out infinite"
    edge = f'stroke="{rim}" stroke-opacity=".28" stroke-width="1.3"'
    return (f'<g transform="translate({x} {y})"><g style="animation:fly {dur}s linear {delay}s infinite">'
            f'<g style="animation:bob 3.2s ease-in-out infinite"><g transform="scale({scale})">'
            f'<g transform="{sh}"><g style="{flap};animation-delay:-.1s"><path d="M{pts(FAR_WING)}Z" fill="{fill}" opacity=".85"/></g></g>'
            f'<path d="M{pts(DRAGON_BODY)}Z" fill="{fill}" {edge}/>'
            f'<g transform="{sh}"><g style="{flap}"><path d="M{pts(NEAR_WING)}Z" fill="{fill}" {edge}/></g></g>'
            f'</g></g></g></g>')


def compass(cx0=410, cx1=870, cy=40):
    frame = pts([(cx0, cy), (cx0 + 12, cy - 11), (cx1 - 12, cy - 11), (cx1, cy), (cx1 - 12, cy + 11), (cx0 + 12, cy + 11)])
    defs = (f'<linearGradient id="cFade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset=".14" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="cMask" maskUnits="userSpaceOnUse" x="{cx0}" y="{cy - 12}" width="{cx1 - cx0}" height="24">'
            f'<rect x="{cx0}" y="{cy - 12}" width="{cx1 - cx0}" height="24" fill="url(#cFade)"/></mask>')
    strip = []
    for period in range(3):
        ox = cx0 + period * 640
        for i in range(32):
            x = ox + i * 20
            tall = i % 2 == 0
            strip.append(f'<path d="M{x},{cy + (5 if tall else 6)} v{4 if tall else 2}" stroke="#E9E0C8" stroke-opacity=".55"/>')
        for k, letter in enumerate("NESW"):
            strip.append(text(PAGELLA_B, letter, ox + 80 + k * 160, cy + 4.5, 11, fill="#F1E8D0", anchor="middle"))
        strip.append(f'<path d="M{ox + 300},{cy - 7} l6,10 l6,-10z" fill="{GOLD}"/>')
        strip.append(f'<path d="M{ox + 520},{cy + 3} l5,-8 l5,8z" fill="none" stroke="#E9E0C8" stroke-width="1.2"/>')
    svg = (f'<polygon points="{frame}" fill="#040A14" fill-opacity=".6" stroke="#CDB57C" stroke-opacity=".6"/>'
           f'<g mask="url(#cMask)"><g class="compass">{"".join(strip)}</g></g>'
           f'<path d="M{(cx0 + cx1) / 2 - 6},22 l6,7 l6,-7z" fill="{GOLD}"/>')
    return svg, defs


def vitals(y=384):
    defs = ('<linearGradient id="barBlue" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2F6BFF"/><stop offset="1" stop-color="#A7C6FF"/></linearGradient>'
            '<linearGradient id="barRed" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B91F2E"/><stop offset=".5" stop-color="#FF6E5E"/><stop offset="1" stop-color="#B91F2E"/></linearGradient>'
            '<linearGradient id="barGreen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9CF7C2"/><stop offset="1" stop-color="#22A862"/></linearGradient>')
    out = []
    for label, cx, grad, vals, kt, dur in [("COFFEE", 440, "barBlue", "1;.32;1", "0;.92;1", 15),
                                           ("CODE", 640, "barRed", "1;.84;1", "0;.5;1", 6),
                                           ("CURIOSITY", 840, "barGreen", "1;.97;1", "0;.5;1", 4)]:
        x0, x1 = cx - 72, cx + 72
        frame = pts([(x0 - 9, y), (x0, y - 5.5), (x1, y - 5.5), (x1 + 9, y), (x1, y + 5.5), (x0, y + 5.5)])
        out.append(f'<polygon points="{frame}" fill="#03080F" fill-opacity=".8" stroke="#CFD8E2" stroke-opacity=".7"/>')
        fw = x1 - x0
        ws = ";".join(n(fw * float(v)) for v in vals.split(";"))
        anim = f'<animate attributeName="width" values="{ws}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/>'
        if label == "CODE":  # drains toward the centre, both sides
            xs = ";".join(n(cx - fw * float(v) / 2) for v in vals.split(";"))
            anim += f'<animate attributeName="x" values="{xs}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/>'
        out.append(f'<rect x="{x0}" y="{y - 3}" width="{fw}" height="6" fill="url(#{grad})">{anim}</rect>')
        out.append(text(PAGELLA_B, label, cx, y + 21, 8, fill="#D8CFB8", track=3, anchor="middle", extra='opacity=".85"'))
    return "".join(out), defs


def nord_frame(W, H, inset=10, color=GOLD):
    out = [f'<rect x="{inset}" y="{inset}" width="{W - 2 * inset}" height="{H - 2 * inset}" rx="8" fill="none" stroke="{color}" stroke-opacity=".55" stroke-width="1.2"/>',
           f'<rect x="{inset + 5}" y="{inset + 5}" width="{W - 2 * inset - 10}" height="{H - 2 * inset - 10}" rx="6" fill="none" stroke="{color}" stroke-opacity=".2"/>']
    outline = f'stroke="{color}" stroke-width="1.2"'
    for x, y in ((inset, inset), (W - inset, inset), (inset, H - inset), (W - inset, H - inset)):
        out.append(diamond(x, y, 7, "#0A0D14", outline) + diamond(x, y, 2.6, color))
    return "".join(out)


def typing(lines, font, cap, track, x_text, y_text, type_dt=.045, erase_dt=.014, hold=2.6, gap=.35):
    timeline, t = [], 0.0
    for i, line in enumerate(lines):
        pref = [font.width(line[:k], cap, track) if k else 0 for k in range(len(line) + 1)]
        for k in range(1, len(line) + 1):
            timeline.append((t, i, pref[k]))
            t += type_dt
        t += hold
        for k in range(len(line) - 1, -1, -1):
            timeline.append((t, i, pref[k]))
            t += erase_dt
        t += gap
    kt = ";".join(f"{e[0] / t:.5f}" for e in timeline)
    defs, svg = "", []
    for i, line in enumerate(lines):
        vals = ";".join(n(w + 2 if idx == i else 0) for _, idx, w in timeline)
        defs += (f'<clipPath id="tc{i}"><rect x="{x_text}" y="{y_text - cap * 1.6}" height="{cap * 2.4}" width="0">'
                 f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" calcMode="discrete" '
                 f'dur="{t:.2f}s" repeatCount="indefinite"/></rect></clipPath>')
        svg.append(f'<g clip-path="url(#tc{i})">{{LINE{i}}}</g>')
    cursor = ";".join(n(x_text + w + 3) for _, _, w in timeline)
    return defs, svg, cursor, kt, t


# --------------------------------------------------------------------------
# Banner
# --------------------------------------------------------------------------
def banner():
    W, H = 1280, 420
    r = rng(11)
    css = SCENE_CSS + fall_css(H) + SKY_CSS
    cmp_svg, cmp_defs = compass()
    vit_svg, vit_defs = vitals()
    defs = scene_defs() + cmp_defs + vit_defs + f"""
<radialGradient id="titleShade" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#01040A" stop-opacity=".78"/>
<stop offset=".6" stop-color="#01040A" stop-opacity=".45"/><stop offset="1" stop-color="#01040A" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".78"><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>
<linearGradient id="nameG" gradientUnits="userSpaceOnUse" x1="0" y1="150" x2="0" y2="198">
<stop offset="0" stop-color="#FFF8E2"/><stop offset=".5" stop-color="#E9CB82"/><stop offset="1" stop-color="#A97B33"/></linearGradient>
<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
<stop offset=".5" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="goldLineL" gradientUnits="userSpaceOnUse" x1="408" y1="0" x2="612" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="goldLineR" gradientUnits="userSpaceOnUse" x1="668" y1="0" x2="872" y2="0"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<filter id="nameGlow" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="8"/></filter>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
         f'<ellipse cx="640" cy="350" rx="760" ry="130" fill="#2B6A9A" opacity=".22" filter="url(#blur8)"/>',
         f'<g fill="#fff">{stars(r, 240, 0, 0, W, 320)}</g>',
         moon(1062, 98, 44, "moonA", 1), moon(1170, 168, 15, "moonB", 2),
         aurora(rng(3), "aurB", 150, [(26, .006, 1.2), (12, .017, .4)], 95, "aurB", opacity=.8),
         aurora(rng(4), "aurG", 190, [(34, .0045, 2.1), (14, .013, 1.0), (6, .04, .3)], 135, "aurA"),
         aurora(rng(5), "aurG", 236, [(22, .007, 4.0), (10, .02, 2.2)], 150, "aurC", opacity=.4),
         dragon(0, 100, .5, dur=30, delay=-9),
         mountains(rng(21), W, H,
                   far_ctrl=[(-20, 300), (140, 246), (330, 286), (520, 266), (700, 294), (890, 250), (1070, 276), (1300, 252)],
                   mid_ctrl=[(-20, 292), (110, 258), (300, 318), (470, 304), (640, 336), (830, 312), (1010, 266), (1170, 306), (1300, 284)],
                   near_ctrl=[(-20, 376), (200, 356), (420, 382), (640, 366), (860, 386), (1080, 352), (1300, 372)],
                   snow_far=272, snow_mid=300),
         snowfall(31, W, H, 70, .5, 1.2, 26, .55), snowfall(32, W, H, 40, 1.1, 2.1, 13, .85),
         f'<ellipse cx="640" cy="192" rx="540" ry="128" fill="url(#titleShade)"/>']
    # kicker
    kick = "HAIL, TRAVELLER"
    kw = PAGELLA_B.width(kick, 11, 9)
    b.append(text(PAGELLA_B, kick, 640, 124, 11, fill=GOLD, track=9, anchor="middle"))
    b.append(f'<path d="M{n(640 - kw / 2 - 120)},119 h88 M{n(640 + kw / 2 + 32)},119 h88" stroke="{GOLD}" stroke-opacity=".5"/>'
             f'{diamond(640 - kw / 2 - 20, 119, 3.5, GOLD)}{diamond(640 + kw / 2 + 20, 119, 3.5, GOLD)}')
    # name
    cap, track = 50, 9
    while PAGELLA_B.width(NAME, cap, track) > 860:
        cap -= 1
    name_d = PAGELLA_B.path(NAME, 640, 196, cap, track, "middle")
    b.append(f'<path d="{name_d}" fill="#FFB45C" opacity=".35" filter="url(#nameGlow)"/>')
    b.append(f'<path d="{name_d}" fill="#000" opacity=".6" transform="translate(2 3)"/>')
    b.append(f'<path d="{name_d}" fill="url(#nameG)"/>')
    defs += (f'<mask id="nameMask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
             f'<path d="{name_d}" fill="#fff"/></mask>')
    b.append('<g mask="url(#nameMask)"><g><animateTransform attributeName="transform" type="translate" '
             'values="-260 0;1500 0;1500 0" keyTimes="0;.4;1" dur="8s" repeatCount="indefinite"/>'
             '<rect x="0" y="130" width="110" height="90" fill="url(#glint)" transform="skewX(-22)"/></g></g>')
    outline = f'stroke="{GOLD}" stroke-width="1.4"'
    b.append(f'<path d="M408,224 H612" stroke="url(#goldLineL)" stroke-width="1.4"/><path d="M668,224 H872" stroke="url(#goldLineR)" stroke-width="1.4"/>'
             f'{diamond(640, 224, 7, "none", outline)}{diamond(640, 224, 3, GOLD)}{diamond(622, 224, 2.2, GOLD)}{diamond(658, 224, 2.2, GOLD)}')
    b.append(text(PAGELLA, SUBTITLE, 640, 257, 13.5, fill="#E3ECF4", track=3.2, anchor="middle"))
    # interface
    b.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    b.append(cmp_svg + vit_svg + nord_frame(W, H))
    b.append(text(PAGELLA_B, "LOCATION", 52, 369, 8.5, fill=GOLD, track=3))
    b.append(text(PAGELLA_I, "Cape Town, South Africa", 52, 390, 11, fill="#E3ECF4"))
    b.append(text(PAGELLA_B, "CURRENT QUEST", W - 52, 369, 8.5, fill=GOLD, track=3, anchor="end"))
    b.append(text(PAGELLA_I, OBJECTIVE, W - 52, 390, 11, fill="#E3ECF4", anchor="end"))
    write("skyrim", "banner.svg", document(W, H, "".join(b), title=f"{NAME.title()}: {SUBTITLE}", defs=defs, css=css, radius=18))


# --------------------------------------------------------------------------
# Tales from the road (typing strip), hint ribbon
# --------------------------------------------------------------------------
def transmission():
    W, H = 1280, 92
    cap, x_text, y_text = 15.5, 222, 54
    defs, clips, cursor, kt, total = typing(TRANSMISSIONS, PAGELLA_I, cap, .3, x_text, y_text)
    lines = "".join(c.replace(f"{{LINE{i}}}", text(PAGELLA_I, TRANSMISSIONS[i], x_text, y_text, cap, fill=INKC, track=.3))
                    for i, c in enumerate(clips))
    defs += parchment_defs(W, H) + """<linearGradient id="roll" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A5A30"/>
<stop offset=".35" stop-color="#E8D6AA"/><stop offset=".6" stop-color="#C9AE7A"/><stop offset="1" stop-color="#6B4D27"/></linearGradient>"""
    x0, x1 = 34, W - 34
    b = [f'<rect x="{x0}" y="10" width="{x1 - x0}" height="{H - 20}" fill="url(#pa)"/>',
         f'<rect x="{x0}" y="10" width="{x1 - x0}" height="{H - 20}" fill="#000" filter="url(#paper)"/>',
         f'<rect x="{x0}" y="10" width="{x1 - x0}" height="{H - 20}" fill="url(#burn)"/>']
    for x in (x0 - 12, x1 - 12):
        b.append(f'<rect x="{x}" y="4" width="24" height="{H - 8}" rx="9" fill="url(#roll)"/>')
    b.append(f'<g transform="translate(66 46)"><path d="M14,-22 C-3,-15 -12,2 -14,19 L-10,19 C-6,5 4,-9 16,-19 Z" fill="{INKC}"/>'
             f'<path d="M-14,19 L-17,25" stroke="{INKC}" stroke-width="2"/></g>')
    b.append(text(PAGELLA_B, "TALES FROM", 92, 44, 9, fill=RED, track=3))
    b.append(text(PAGELLA_B, "THE ROAD", 92, 60, 9, fill=RED, track=3))
    b.append(f'<path d="M196,24 V68" stroke="{INK2}" stroke-opacity=".4"/>')
    b.append(lines)
    b.append(f'<rect x="{x_text}" y="{y_text - cap - 2}" width="2" height="{cap + 6}" fill="{INKC}" style="animation:cb 1s step-end infinite">'
             f'<animate attributeName="x" values="{cursor}" keyTimes="{kt}" calcMode="discrete" dur="{total:.2f}s" repeatCount="indefinite"/></rect>')
    css = "@keyframes cb{0%,49%{opacity:1}50%,100%{opacity:0}}"
    write("skyrim", "transmission.svg", document(W, H, "".join(b), title="Tales from the road: " + " / ".join(TRANSMISSIONS),
                                                 defs=defs, css=css, radius=0))


def hint():
    W, H = 1280, 52
    tw = PAGELLA_I.width(HINT_SKYRIM, 12.5)
    x0, x1 = 640 - tw / 2 - 70, 640 + tw / 2 + 70
    rib = pts([(x0 - 26, 10), (x0, 10), (x0, 42), (x0 - 26, 42), (x0 - 14, 26)])
    rib2 = pts([(x1 + 26, 10), (x1, 10), (x1, 42), (x1 + 26, 42), (x1 + 14, 26)])
    defs = parchment_defs(W, H)
    b = [f'<polygon points="{rib}" fill="#B89A63"/><polygon points="{rib2}" fill="#B89A63"/>',
         f'<rect x="{n(x0)}" y="6" width="{n(x1 - x0)}" height="40" fill="url(#pa)"/>',
         f'<rect x="{n(x0)}" y="6" width="{n(x1 - x0)}" height="40" fill="#000" filter="url(#paper)"/>',
         f'<rect x="{n(x0 + 5)}" y="11" width="{n(x1 - x0 - 10)}" height="30" fill="none" stroke="{INK2}" stroke-opacity=".35"/>',
         diamond(x0 + 34, 26, 4, RED), diamond(x1 - 34, 26, 4, RED),
         text(PAGELLA_I, HINT_SKYRIM, 640, 31, 12.5, fill=INKC, anchor="middle")]
    write("skyrim", "hint.svg", document(W, H, "".join(b), title=HINT_SKYRIM, defs=defs, radius=0))


# --------------------------------------------------------------------------
# Character sheet
# --------------------------------------------------------------------------
def character_sheet():
    W, H = 1280, 468
    defs = parchment_defs(W, H)
    b = [f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#pa)"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="#000" filter="url(#paper)"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="#000" filter="url(#fib)" opacity=".3"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#burn)"/>',
         f'<rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="8" fill="none" stroke="{INK2}" stroke-opacity=".55" stroke-width="1.3"/>',
         f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" rx="6" fill="none" stroke="{INK2}" stroke-opacity=".22"/>',
         corner_knots(14, 14, W - 14, H - 14)]
    # portrait in an arched frame
    px, py, pw, ph = 58, 58, 252, 330
    arch = f"M{px},{py + ph} V{py + pw / 2} A{pw / 2},{pw / 2} 0 0,1 {px + pw},{py + pw / 2} V{py + ph} Z"
    defs += f'<clipPath id="arch"><path d="{arch}"/></clipPath>'
    if PORTRAIT and Path(PORTRAIT).exists():
        img = f'<image href="{portrait_data_uri(pw, ph, "sepia")}" x="{px}" y="{py}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid slice"/>'
    else:
        img = f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#C9AE7A"/>'
    b.append(f'<g clip-path="url(#arch)">{img}</g>')
    b.append(f'<path d="{arch}" fill="none" stroke="#3A2810" stroke-width="5"/>')
    b.append(f'<path d="{arch}" fill="none" stroke="#C9A55C" stroke-width="1.4" transform="translate(0 0)"/>')
    b.append(f'<rect x="{px + 20}" y="{py + ph + 12}" width="{pw - 40}" height="26" rx="3" fill="#3A2810"/>'
             + text(PAGELLA_B, "THE SCHOLAR", px + pw / 2, py + ph + 30, 9.5, fill="#E9D7A8", track=4, anchor="middle"))
    # name and epithet
    nx = 360
    b.append(text(PAGELLA_B, NAME.title(), nx, 98, 30, fill=INKC, track=1))
    b.append(text(PAGELLA_I, "of Cape Town, seeker of patterns hidden in data", nx, 126, 13, fill="#6B4F2A"))
    b.append(f'<path d="M{nx},144 H{W - 60}" stroke="{INK2}" stroke-opacity=".45"/>' + diamond(W - 56, 144, 3.4, RED))
    cols = [(nx, 178), (nx + 450, 178)]
    for i, (label, value) in enumerate(SHEET_FIELDS):
        cx, cy = cols[0] if i < 4 else cols[1]
        y = cy + (i % 4 if i < 4 else i - 4) * 50
        b.append(text(PAGELLA_B, label, cx, y, 8.5, fill=RED, track=3))
        b.append(text(PAGELLA, value, cx, y + 22, 13.5, fill=INKC))
    # readout plaques
    pw2, gap = 196, 18
    for i, (val, lab) in enumerate(DOSSIER_READOUTS):
        x = nx + i * (pw2 + gap)
        y = 372
        b.append(f'<rect x="{x}" y="{y}" width="{pw2}" height="62" rx="6" fill="#E9DCB8" fill-opacity=".6" stroke="{INK2}" stroke-opacity=".5"/>'
                 f'<rect x="{x + 4}" y="{y + 4}" width="{pw2 - 8}" height="54" rx="4" fill="none" stroke="{INK2}" stroke-opacity=".2"/>')
        b.append(text(PAGELLA_B, val, x + pw2 / 2, y + 32, 17, fill=INKC, track=1, anchor="middle"))
        b.append(text(PAGELLA_B, lab, x + pw2 / 2, y + 50, 7.5, fill=RED, track=2.4, anchor="middle"))
    write("skyrim", "profile.svg", document(W, H, "".join(b), title=f"Character sheet: {NAME.title()}. " + "; ".join(f"{a.title()}: {v}" for a, v in SHEET_FIELDS),
                                            defs=defs, radius=14))


# --------------------------------------------------------------------------
# Deeds & honours (medals on ribbons)
# --------------------------------------------------------------------------
RIBBONS = {"gold": ("#8E2F1A", "#E2C47A"), "cyan": ("#1F4E8A", "#E2C47A"), "violet": ("#4B2A73", "#E2C47A"),
           "green": ("#255C36", "#E2C47A"), "red": ("#7A1E14", "#E2C47A"), "blue": ("#1E3B6E", "#C9D2DC")}


def deeds():
    W, H = 1280, 282
    css = "@keyframes shine{0%,70%{transform:translateX(-100px)}100%{transform:translateX(100px)}}"
    defs = parchment_defs(W, H) + """<radialGradient id="coin" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#FFF1C1"/>
<stop offset=".5" stop-color="#D9A441"/><stop offset="1" stop-color="#6B4A12"/></radialGradient>
<radialGradient id="coinIn" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#F3D27A"/><stop offset="1" stop-color="#9C6E22"/></radialGradient>
<linearGradient id="shineG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>
<stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>"""
    b = [f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#pa)"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="#000" filter="url(#paper)"/>',
         f'<rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="14" fill="url(#burn)"/>',
         f'<rect x="14" y="14" width="{W - 28}" height="{H - 28}" rx="8" fill="none" stroke="{INK2}" stroke-opacity=".5" stroke-width="1.2"/>',
         corner_knots(14, 14, W - 14, H - 14)]
    step = (W - 40) / len(MEDALS)
    for i, m in enumerate(MEDALS):
        cx = 20 + step * (i + .5)
        base, stripe = RIBBONS[m["hue"]]
        rib = pts([(cx - 22, 26), (cx + 22, 26), (cx + 14, 86), (cx - 14, 86)])
        b.append(f'<polygon points="{rib}" fill="{base}"/>'
                 f'<path d="M{n(cx - 9)},26 L{n(cx - 6)},86 M{n(cx + 9)},26 L{n(cx + 6)},86" stroke="{stripe}" stroke-width="2.4"/>')
        notches = "".join(f'<path d="M0,-41 V-36" transform="rotate({k * 12})" stroke="#6B4A12" stroke-width="1.6"/>' for k in range(30))
        defs += f'<clipPath id="cc{i}"><circle r="42"/></clipPath>'
        b.append(f'<g transform="translate({n(cx)} 122)"><circle r="44" fill="#4A3210" opacity=".25" transform="translate(2 3)"/>'
                 f'<circle r="42" fill="url(#coin)"/>{notches}<circle r="32" fill="url(#coinIn)" stroke="#7A5418" stroke-width="1.4"/>'
                 f'{icon(m["icon"], "#4A3008")}'
                 f'<g clip-path="url(#cc{i})"><g style="animation:shine 5s ease-in-out {i * .7:.1f}s infinite">'
                 f'<rect x="-26" y="-46" width="34" height="92" fill="url(#shineG)" transform="skewX(-20)"/></g></g></g>')
        b.append(text(PAGELLA_B, m["value"].replace("2X", "Twice"), cx, 196, 16, fill=INKC, track=.8, anchor="middle"))
        b.append(text(PAGELLA_B, m["label"], cx, 218, 8, fill=RED, track=2.2, anchor="middle"))
        b.append(text(PAGELLA_I, m["sub"], cx, 238, 10.5, fill="#6B4F2A", anchor="middle"))
    write("skyrim", "honours.svg", document(W, H, "".join(b), title="Deeds and honours: " + "; ".join(f"{m['value']} {m['label'].lower()}" for m in MEDALS),
                                            defs=defs, css=css, radius=14))


# --------------------------------------------------------------------------
# Footer
# --------------------------------------------------------------------------
def footer():
    W, H = 1280, 240
    css = SCENE_CSS + fall_css(H) + SKY_CSS
    defs = scene_defs() + """<radialGradient id="fs" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#01040A" stop-opacity=".7"/><stop offset="1" stop-color="#01040A" stop-opacity="0"/></radialGradient>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', f'<g fill="#fff">{stars(rng(8), 140, 0, 0, W, 170)}</g>',
         moon(1090, 56, 26, "moonA", 3),
         aurora(rng(9), "aurG", 120, [(20, .006, .4), (9, .02, 1.3)], 90, "aurA", opacity=.85),
         dragon(0, 64, .32, dur=26, delay=-15),
         mountains(rng(41), W, H,
                   far_ctrl=[(-20, 170), (180, 140), (400, 168), (640, 150), (880, 172), (1100, 138), (1300, 160)],
                   mid_ctrl=[(-20, 190), (160, 160), (360, 196), (560, 178), (760, 200), (980, 168), (1300, 190)],
                   near_ctrl=[(-20, 222), (300, 212), (640, 226), (980, 210), (1300, 222)],
                   snow_far=158, snow_mid=180),
         snowfall(51, W, H, 50, .6, 1.8, 14, .8),
         f'<ellipse cx="640" cy="88" rx="380" ry="62" fill="url(#fs)"/>',
         text(PAGELLA_B, "FAREWELL", 640, 74, 12, fill=GOLD, track=9, anchor="middle"),
         text(PAGELLA_I, "Until our roads cross again, traveller.", 640, 108, 16, fill=GOLD2, anchor="middle"),
         nord_frame(W, H)]
    write("skyrim", "footer.svg", document(W, H, "".join(b), title="Farewell. Until our roads cross again, traveller.",
                                           defs=defs, css=css, radius=18))


def build():
    banner()
    transmission()
    hint()
    for key, _, _, title, sub in SECTIONS:
        nord_header(key, title, sub)
    character_sheet()
    for q in QUESTS:
        quest_card(q)
    deeds()
    for p in PUBLICATIONS:
        scroll_card(p)
    skills()
    footer()
