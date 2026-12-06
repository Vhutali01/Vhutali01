"""Builds every SVG in ../assets for the Halo x Skyrim themed profile README.

Run:  python tools/build_assets.py
Edit the CONTENT section below to change any text, then run it again.

All artwork is original and only *inspired by* the two games: no official
logos, fonts, screenshots or other game assets are used.
"""

from __future__ import annotations

import base64
import io
import math
from pathlib import Path

from svgkit import (OutlineFont, StrokeFont, TWINKLE_CSS, document, escape, interp_y, n, pine, pts,
                    ridge, rng, snowcaps, stars)

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

PAGELLA_B = OutlineFont("texgyrepagella-bold.otf")
PAGELLA = OutlineFont("texgyrepagella-regular.otf")
PAGELLA_I = OutlineFont("texgyrepagella-italic.otf")
HEROS_B = OutlineFont("texgyreheroscn-bold.otf")
HEROS = OutlineFont("texgyreheroscn-regular.otf")
HUD = StrokeFont()

# ==========================================================================
# CONTENT: edit me
# ==========================================================================
NAME = "VHUTALI TSANWANI"
SUBTITLE = "MSc COMPUTER SCIENCE  ·  MACHINE LEARNING  ·  CAPE TOWN"
OBJECTIVE = "MSc research in machine learning"
PORTRAIT = ROOT / "WhatsApp Image 2026-04-14 at 18.10.35.2.jpeg"  # set to None for an emblem

TRANSMISSIONS = [
    "Building machine learning that helps clinicians triage children's oral health.",
    "MSc Computer Science @ University of the Western Cape.",
    "Graduate Lecturing Assistant: data structures & algorithms for 240+ students.",
    "Curiosity freed the cat.",
]

DOSSIER_FIELDS = [
    ("DESIGNATION", "VHUTALI TSANWANI"),
    ("CLASS", "MSc COMPUTER SCIENCE"),
    ("STATION", "UNIVERSITY OF THE WESTERN CAPE"),
    ("LOCATION", "CAPE TOWN, SOUTH AFRICA  ·  UTC+2"),
    ("SPECIALISATION", "MACHINE LEARNING  ·  STATISTICAL MODELLING"),
    ("ASSIGNMENT", "GRADUATE LECTURING ASSISTANT  ·  CSC211/212"),
    ("PREVIOUS POSTINGS", "NITheCS RESEARCH INTERN  ·  SHOPRITE ML"),
    ("STATUS", "ACTIVE  ·  OPEN TO RESEARCH COLLABORATION"),
]
DOSSIER_READOUTS = [
    ("83.75%", "HONOURS AVERAGE"),
    ("240+", "STUDENTS FACILITATED"),
    ("SATNAC 25", "CONFERENCE SPEAKER"),
    ("2022", "AT UWC SINCE"),
]

QUESTS = [
    dict(slug="oralsmart", kind="MAIN QUEST", status="done", title="The OralSmart Referral",
         text="An ML referral system for children aged 0 to 6 in South Africa. A scikit-learn MLP "
              "classifies risk with criteria checked by clinicians, served through a Django + MySQL platform.",
         reward="Presented at SATNAC 2025", stack="PYTHON · SCIKIT-LEARN · DJANGO · MYSQL"),
    dict(slug="masters", kind="MAIN QUEST", status="active", title="The Master's Path",
         text="MSc research at UWC on machine learning for oral health, including a systematic review "
              "of ML model classes for dental caries detection.",
         reward="A thesis, and new knowledge", stack="MACHINE LEARNING · SYSTEMATIC REVIEW"),
    dict(slug="dental-forge", kind="SIDE QUEST", status="active", title="Forging Synthetic Teeth",
         text="Generating realistic synthetic dental data four ways: rule-based generation, diffusion "
              "models, GANs and statistical copulas.",
         reward="Data where real data is scarce", stack="PYTHON · GANS · DIFFUSION · COPULAS"),
    dict(slug="greenguard", kind="SIDE QUEST", status="active", title="GreenGuard",
         text="An IoT greenhouse monitoring dashboard that sends SMS and WhatsApp alerts, with a "
              "plain-language guide written for non-technical farmers.",
         reward="MICT SETA Hackathon", stack="IOT · DASHBOARDS · MESSAGING"),
    dict(slug="pavelpayments", kind="SIDE QUEST", status="done", title="PavelPayments",
         text="Usage-based micropayments on Interledger Open Payments: pay-per-minute gym sessions and "
              "video paid by the second through Web Monetization.",
         reward="Hackathon build", stack="TYPESCRIPT · OPEN PAYMENTS · WEB MONETIZATION"),
    dict(slug="nithecs", kind="SIDE QUEST", status="done", title="The Thohoyandou Internship",
         text="Research internship at the National Institute for Theoretical and Computational "
              "Sciences: a supervised predictive-modelling project on public-health data.",
         reward="NITheCS, Jun to Jul 2025", stack="PREDICTIVE MODELLING · PUBLIC HEALTH"),
]

PUBLICATIONS = [
    dict(slug="jbi-protocol", tag="SYSTEMATIC REVIEW PROTOCOL", state="IN PREPARATION · 2026",
         title="Comparison of Diagnostic Accuracy and the Trends in Machine-Learning Model Classes "
               "for Dental Caries Detection: A Systematic Review Protocol",
         authors="V. Tsanwani, O. E. Isafiade, R. C. Kotze, N. Layloo",
         venue="University of the Western Cape"),
    # TODO: replace with the exact paper title, co-authors and DOI/link.
    dict(slug="satnac-2025", tag="CONFERENCE PAPER & TALK", state="PRESENTED · 2025",
         title="OralSmart: Machine-Learning Risk Classification and Referral for Children's Oral Health",
         authors="V. Tsanwani et al.",
         todo=True,
         venue="Southern Africa Telecommunication Networks and Applications Conference (SATNAC 2025)"),
]

CONSTELLATIONS = [
    dict(name="MACHINE LEARNING", rank="RESEARCH  ·  SATNAC 2025", shape="net",
         perks="scikit-learn · MLPs · neural networks · predictive modelling · GANs & diffusion"),
    dict(name="PYTHON", rank="3+ YEARS", shape="serpent",
         perks="Django · Jupyter · pandas · NumPy · scikit-learn"),
    dict(name="JAVA", rank="3+ YEARS  ·  TEACHES IT", shape="cup",
         perks="OOP · data structures · algorithms · CSC211/212"),
    dict(name="STATISTICS", rank="2+ YEARS", shape="bell",
         perks="R · SAS · mathematical statistics · statistical modelling"),
    dict(name="DATA & WEB", rank="1+ YEAR", shape="vault",
         perks="SQL · MySQL · Django · TypeScript · HTML/CSS"),
]

MEDALS = [
    dict(value="SATNAC 25", label="CONFERENCE SPEAKER", sub="OralSmart research", icon="mic", hue="gold"),
    dict(value="83.75%", label="HONOURS AVERAGE", sub="BSc (Hons) CS, 2025", icon="laurel", hue="cyan"),
    dict(value="240+", label="STUDENTS FACILITATED", sub="per session, DSA", icon="group", hue="violet"),
    dict(value="TUTOR LEAD", label="TEAM COORDINATOR", sub="CSC211 / CSC212", icon="chevrons", hue="green"),
    dict(value="2X", label="HACKATHON BUILDS", sub="PavelPayments, GreenGuard", icon="bolt", hue="red"),
    dict(value="NITheCS", label="RESEARCH INTERN", sub="Thohoyandou, 2025", icon="atom", hue="blue"),
]

# ==========================================================================
# Palette
# ==========================================================================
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


def write(name: str, svg: str):
    (ASSETS / name).write_text(svg, encoding="utf-8")
    print(f"  {name:28s} {len(svg) / 1024:6.1f} KB")


# ==========================================================================
# Shared scenery: sky, aurora, ring, mountains, snow
# ==========================================================================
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


# ==========================================================================
# 1. Hero banner
# ==========================================================================
def bracket(x, y, sx, sy, color=CYAN):
    p = [(0, 58), (0, 16), (16, 0), (78, 0)]
    q = [(x + sx * a, y + sy * b) for a, b in p]
    ticks = "".join(f'M{n(x + sx * (90 + 9 * i))},{n(y)} h{n(sx * 4)}' for i in range(3))
    return (f'<polyline points="{pts(q)}" fill="none" stroke="{color}" stroke-width="2.2" opacity=".85"/>'
            f'<path d="{ticks}" stroke="{color}" stroke-width="2.2" opacity=".55"/>'
            f'<path d="M{n(x)},{n(y + sy * 70)} v{n(sy * 10)}" stroke="{color}" stroke-width="2.2" opacity=".55"/>')


def banner():
    W, H = 1280, 420
    r = rng(11)
    css = SCENE_CSS + fall_css(H) + """
@keyframes spin{to{transform:rotate(360deg)}}
.sweep{animation:spin 3.6s linear infinite}
@keyframes blip{0%{opacity:1}65%,100%{opacity:.07}}
.blip{animation:blip 3.6s ease-out infinite}
@keyframes scroll{from{transform:translateX(0)}to{transform:translateX(-640px)}}
.compass{animation:scroll 60s linear infinite}
@keyframes flick{0%,100%{opacity:1}92%{opacity:1}94%{opacity:.4}96%{opacity:1}}
.flick{animation:flick 5s linear infinite}
@keyframes chev{0%,100%{opacity:.2}50%{opacity:1}}
"""
    defs = scene_defs() + f"""
<radialGradient id="titleShade" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#01040A" stop-opacity=".78"/><stop offset=".6" stop-color="#01040A" stop-opacity=".45"/>
  <stop offset="1" stop-color="#01040A" stop-opacity="0"/>
</radialGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".78">
  <stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/>
</radialGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#A9EEFF" opacity=".045"/></pattern>
<pattern id="seg" width="9" height="12" patternUnits="userSpaceOnUse"><rect width="7" height="12" fill="{CYAN}"/></pattern>
<linearGradient id="nameG" gradientUnits="userSpaceOnUse" x1="0" y1="138" x2="0" y2="200">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="{GOLD2}"/><stop offset="1" stop-color="#C79A45"/>
</linearGradient>
<linearGradient id="glint" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".85"/>
  <stop offset="1" stop-color="#fff" stop-opacity="0"/>
</linearGradient>
<linearGradient id="goldLineL" gradientUnits="userSpaceOnUse" x1="408" y1="0" x2="612" y2="0"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="goldLineR" gradientUnits="userSpaceOnUse" x1="668" y1="0" x2="872" y2="0"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>
<linearGradient id="cFade" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".14" stop-color="#fff"/>
  <stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
</linearGradient>
<linearGradient id="sweepG" gradientUnits="userSpaceOnUse" x1="52" y1="0" x2="20" y2="-48">
  <stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
</linearGradient>
<linearGradient id="barBlue" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2F6BFF"/><stop offset="1" stop-color="#A7C6FF"/></linearGradient>
<linearGradient id="barRed" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#B91F2E"/><stop offset=".5" stop-color="#FF6E5E"/><stop offset="1" stop-color="#B91F2E"/></linearGradient>
<linearGradient id="barGreen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9CF7C2"/><stop offset="1" stop-color="#22A862"/></linearGradient>
<filter id="nameGlow" x="-10%" y="-60%" width="120%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="hudGlow" x="-20%" y="-50%" width="140%" height="200%">
  <feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
"""
    b = []
    # --- sky -------------------------------------------------------------
    b.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    b.append(f'<ellipse cx="640" cy="350" rx="760" ry="130" fill="#2B6A9A" opacity=".22" filter="url(#blur8)"/>')
    b.append(f'<g fill="#fff">{stars(r, 230, 0, 0, W, 320)}</g>')
    b.append(moon(1004, 58, 30, "moonA", 1))
    b.append(moon(1176, 206, 13, "moonB", 2))
    b.append(ring(700, 508, 863, 420, 0, W, H, 1.5))
    b.append(aurora(rng(3), "aurB", 150, [(26, .006, 1.2), (12, .017, .4)], 95, "aurB", opacity=.75))
    b.append(aurora(rng(4), "aurG", 190, [(34, .0045, 2.1), (14, .013, 1.0), (6, .04, .3)], 130, "aurA"))
    b.append(aurora(rng(5), "aurG", 236, [(22, .007, 4.0), (10, .02, 2.2)], 150, "aurC", opacity=.35))
    # --- land ------------------------------------------------------------
    b.append(mountains(
        rng(21), W, H,
        far_ctrl=[(-20, 300), (140, 246), (330, 286), (520, 266), (700, 294), (890, 250), (1070, 276), (1300, 252)],
        mid_ctrl=[(-20, 292), (110, 258), (300, 318), (470, 304), (640, 336), (830, 312), (1010, 266), (1170, 306), (1300, 284)],
        near_ctrl=[(-20, 376), (200, 356), (420, 382), (640, 366), (860, 386), (1080, 352), (1300, 372)],
        snow_far=272, snow_mid=300))
    b.append(snowfall(31, W, H, 70, .5, 1.2, 26, .55))
    b.append(snowfall(32, W, H, 40, 1.1, 2.1, 13, .85))
    # --- title -----------------------------------------------------------
    b.append(f'<ellipse cx="640" cy="192" rx="540" ry="128" fill="url(#titleShade)"/>')
    kick = "INCOMING TRANSMISSION"
    kw = HEROS_B.width(kick, 10, 7)
    b.append(f'<g class="flick">{text(HEROS_B, kick, 640, 122, 10, fill=CYAN, track=7, anchor="middle")}'
             f'{diamond(640 - kw / 2 - 22, 117, 4, CYAN)}{diamond(640 + kw / 2 + 22, 117, 4, CYAN)}'
             f'<path d="M{n(640 - kw / 2 - 120)},117 h86 M{n(640 + kw / 2 + 34)},117 h86" stroke="{CYAN}" stroke-opacity=".45"/></g>')
    cap, track = 54, 5
    name_d = HUD.path(NAME, 640, 198, cap, track, "middle")
    sw = HUD.stroke_width(cap)
    stroke = f'fill="none" stroke-width="{n(sw)}" stroke-linejoin="miter" stroke-miterlimit="3" stroke-linecap="square"'
    b.append(f'<path d="{name_d}" {stroke} stroke="{CYAN}" opacity=".55" filter="url(#nameGlow)"/>')
    b.append(f'<path d="{name_d}" {stroke} stroke="#000" opacity=".55" transform="translate(3 4)"/>')
    b.append(f'<path d="{name_d}" {stroke} stroke="url(#nameG)"/>')
    defs += (f'<mask id="nameMask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
             f'<path d="{name_d}" {stroke} stroke="#fff"/></mask>')
    b.append('<g mask="url(#nameMask)"><g><animateTransform attributeName="transform" type="translate" '
             'values="-260 0;1500 0;1500 0" keyTimes="0;.4;1" dur="7s" repeatCount="indefinite"/>'
             '<rect x="0" y="120" width="120" height="100" fill="url(#glint)" transform="skewX(-22)"/></g></g>')
    # divider
    outline = f'stroke="{GOLD}" stroke-width="1.4"'
    b.append(f'<path d="M408,224 H612" stroke="url(#goldLineL)" stroke-width="1.4"/>'
             f'<path d="M668,224 H872" stroke="url(#goldLineR)" stroke-width="1.4"/>'
             f'{diamond(640, 224, 7, "none", outline)}{diamond(640, 224, 3, GOLD)}'
             f'{diamond(622, 224, 2.2, GOLD)}{diamond(658, 224, 2.2, GOLD)}')
    b.append(text(PAGELLA, SUBTITLE, 640, 257, 13.5, fill="#D9E7F2", track=3.2, anchor="middle"))
    # --- HUD -------------------------------------------------------------
    hud = []
    hud.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/>')
    hud.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    hud.append(bracket(22, 22, 1, 1) + bracket(W - 22, 22, -1, 1) + bracket(22, H - 22, 1, -1) + bracket(W - 22, H - 22, -1, -1))
    # shield bar
    sx, sy = 52, 54
    poly = pts([(sx, sy), (sx + 250, sy), (sx + 243, sy + 12), (sx - 7, sy + 12)])
    defs += f'<clipPath id="shieldClip"><polygon points="{poly}"/></clipPath>'
    hud.append(text(HEROS_B, "SHIELD", sx - 4, sy - 7, 8.5, fill=CYAN, track=3))
    hud.append(text(HEROS_B, "100%", sx + 246, sy - 7, 8.5, fill=CYAN, track=2, anchor="end"))
    hud.append(f'<g filter="url(#hudGlow)"><g clip-path="url(#shieldClip)">'
               f'<rect x="{sx - 8}" y="{sy}" width="0" height="12" fill="url(#seg)">'
               f'<animate attributeName="width" values="0;260;260;258;260" keyTimes="0;.28;.9;.95;1" dur="8s" repeatCount="indefinite"/></rect>'
               f'</g><polygon points="{poly}" fill="none" stroke="{CYAN}" stroke-width="1.2" opacity=".9"/></g>')
    hud.append(text(HEROS, "SYS NOMINAL  ·  UPLINK SECURE", sx - 4, sy + 30, 7, fill=CYAN, track=2.4, extra='opacity=".6"'))
    # coordinates
    hud.append(text(HEROS_B, "33.92° S   18.42° E", W - 52, 50, 8.5, fill=CYAN, track=2.4, anchor="end"))
    hud.append(text(HEROS, "CAPE TOWN  ·  ZA", W - 52, 66, 7, fill=CYAN, track=2.4, anchor="end", extra='opacity=".6"'))
    # compass
    cx0, cx1, cy = 410, 870, 40
    frame = pts([(cx0, cy), (cx0 + 12, cy - 11), (cx1 - 12, cy - 11), (cx1, cy), (cx1 - 12, cy + 11), (cx0 + 12, cy + 11)])
    hud.append(f'<polygon points="{frame}" fill="#040A14" fill-opacity=".6" stroke="#CDB57C" stroke-opacity=".6"/>')
    defs += (f'<mask id="cMask" maskUnits="userSpaceOnUse" x="{cx0}" y="{cy - 12}" width="{cx1 - cx0}" height="24">'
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
    hud.append(f'<g mask="url(#cMask)"><g class="compass">{"".join(strip)}</g></g>')
    hud.append(f'<path d="M634,22 l6,7 l6,-7z" fill="{CYAN}"/>')
    # motion tracker
    T = 3.6
    blips = [(-0.5, 30, GOLD), (2.2, 22, "#FF5A4E"), (3.6, 40, "#FF5A4E"), (5.2, 14, GOLD)]
    bl = []
    for ang, dist, col in blips:
        deg = math.degrees(ang) % 360
        delay = -(T - deg / 360 * T)
        bl.append(f'<circle cx="{n(math.cos(ang) * dist)}" cy="{n(math.sin(ang) * dist)}" r="3.2" fill="{col}" '
                  f'class="blip" style="animation-delay:{delay:.2f}s"/>')
    hud.append(f"""<g transform="translate(98 334)">
<circle r="52" fill="#03101C" fill-opacity=".72" stroke="{CYAN}" stroke-opacity=".75" stroke-width="1.4"/>
<circle r="35" fill="none" stroke="{CYAN}" stroke-opacity=".22"/><circle r="18" fill="none" stroke="{CYAN}" stroke-opacity=".22"/>
<path d="M-52,0H52M0,-52V52" stroke="{CYAN}" stroke-opacity=".16"/>
<g class="sweep"><path d="M0,0 L52,0 A52,52 0 0,0 33.4,-39.8Z" fill="url(#sweepG)"/><path d="M0,0H52" stroke="{CYAN2}" stroke-width="1.4"/></g>
{''.join(bl)}<path d="M0,-5 L4,4 L-4,4Z" fill="{CYAN2}"/></g>""")
    hud.append(text(HEROS_B, "25 M", 98, 404, 7.5, fill=CYAN, track=2.5, anchor="middle", extra='opacity=".75"'))
    # three vitals bars
    vit = [("COFFEE", 440, "barBlue", "1;.32;1", "0;.92;1", 15), ("CODE", 640, "barRed", "1;.84;1", "0;.5;1", 6),
           ("CURIOSITY", 840, "barGreen", "1;.97;1", "0;.5;1", 4)]
    for label, cx, grad, vals, kt, dur in vit:
        x0, x1, y = cx - 72, cx + 72, 384
        frame = pts([(x0 - 9, y), (x0, y - 5.5), (x1, y - 5.5), (x1 + 9, y), (x1, y + 5.5), (x0, y + 5.5)])
        hud.append(f'<polygon points="{frame}" fill="#03080F" fill-opacity=".8" stroke="#CFD8E2" stroke-opacity=".7"/>')
        fw = x1 - x0
        if label == "CODE":  # drains toward the centre, both sides
            xs = ";".join(n(cx - fw * float(v) / 2) for v in vals.split(";"))
            ws = ";".join(n(fw * float(v)) for v in vals.split(";"))
            hud.append(f'<rect x="{x0}" y="{y - 3}" width="{fw}" height="6" fill="url(#{grad})">'
                       f'<animate attributeName="x" values="{xs}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/>'
                       f'<animate attributeName="width" values="{ws}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/></rect>')
        else:
            ws = ";".join(n(fw * float(v)) for v in vals.split(";"))
            hud.append(f'<rect x="{x0}" y="{y - 3}" width="{fw}" height="6" fill="url(#{grad})">'
                       f'<animate attributeName="width" values="{ws}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/></rect>')
        hud.append(text(HEROS_B, label, cx, y + 21, 7.5, fill="#C3D0DC", track=3, anchor="middle", extra='opacity=".8"'))
    # objective
    hud.append(diamond(W - 52 - HEROS_B.width("CURRENT QUEST", 8.5, 3) - 12, 365, 3.5, GOLD))
    hud.append(text(HEROS_B, "CURRENT QUEST", W - 52, 369, 8.5, fill=GOLD, track=3, anchor="end"))
    hud.append(text(PAGELLA_I, OBJECTIVE, W - 52, 390, 11, fill="#E3ECF4", anchor="end"))
    b.append("".join(hud))
    write("banner.svg", document(W, H, "".join(b), title=f"{NAME.title()}: {SUBTITLE}", defs=defs, css=css, radius=18))


# ==========================================================================
# 2. Transmission (typing) panel
# ==========================================================================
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
    write("transmission.svg", document(W, H, body, title="Incoming transmission: " + " / ".join(TRANSMISSIONS),
                                       defs=defs, css=css, radius=12))


# ==========================================================================
# 3. Section headers
# ==========================================================================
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
    write(f"hdr-{slug}.svg", document(W, H, body, title=title.title(), defs=defs, css=css, radius=0))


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
    write(f"hdr-{slug}.svg", document(W, H, body, title=title.title(), defs=defs, css=css, radius=10))


# ==========================================================================
# 4. Spartan dossier
# ==========================================================================
def portrait_data_uri(w, h):
    from PIL import Image, ImageEnhance, ImageOps
    im = Image.open(PORTRAIT).convert("L")
    W0, H0 = im.size
    target = w / h
    cw = min(W0, int(H0 * target))
    ch = int(cw / target)
    left = (W0 - cw) // 2
    im = im.crop((left, 0, left + cw, ch)).resize((w * 2, h * 2), Image.LANCZOS)
    im = ImageEnhance.Contrast(ImageOps.autocontrast(im, cutoff=1)).enhance(1.15)
    duo = ImageOps.colorize(im, black="#020A14", mid="#1D7FA8", white="#C8F4FF")
    px = duo.load()
    for y in range(0, duo.size[1], 4):  # baked-in scanlines
        for x in range(duo.size[0]):
            r_, g_, b_ = px[x, y]
            px[x, y] = (int(r_ * .55), int(g_ * .55), int(b_ * .55))
    buf = io.BytesIO()
    duo.resize((w, h), Image.LANCZOS).save(buf, "JPEG", quality=84, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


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
    write("dossier.svg", document(W, H, "".join(b), title="Personnel file: " + "; ".join(f"{a.title()}: {v}" for a, v in DOSSIER_FIELDS),
                                  defs=defs, css=css, radius=14))


# ==========================================================================
# 5. Quest cards and publication scrolls (parchment)
# ==========================================================================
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
    b.append(f'<path d="M36,94 H{W - 110}" stroke="{INK2}" stroke-opacity=".45"/>' + diamond(W - 104, 94, 3, INK2))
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
    write(f"quest-{q['slug']}.svg", document(W, H, "".join(b), title=f"{q['kind'].title()}: {q['title']}. {q['text']}",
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
    write(f"scroll-{p['slug']}.svg", document(W, H, "".join(b), title=f"{p['title']}. {p['authors']}. {p['venue']}. {p['state']}",
                                               defs=defs, radius=0))


# ==========================================================================
# 6. Skill constellations
# ==========================================================================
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
    centers = [128, 384, 640, 896, 1152]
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
        b.append(text(PAGELLA_B, c["name"], cx, 430, 13.5, fill="#F3E6C2", track=2.2, anchor="middle"))
        b.append(f'<path d="M{cx - 60},442 H{cx - 10} M{cx + 10},442 H{cx + 60}" stroke="{GOLD}" stroke-opacity=".55"/>{diamond(cx, 442, 3, GOLD)}')
        b.append(text(HEROS_B, c["rank"], cx, 464, 8.5, fill="#8FD3F5", track=2.6, anchor="middle"))
        for i, line in enumerate(PAGELLA_I.wrap(c["perks"], 10.5, 220)[:3]):
            b.append(text(PAGELLA_I, line, cx, 490 + i * 19, 10.5, fill="#B9C9D8", anchor="middle"))
    b.append(text(PAGELLA_I, "Undiscovered constellation: Quantum Computing ...", W - 28, H - 22, 9.5, fill="#7F93A8", anchor="end", extra='opacity=".7"'))
    write("skills.svg", document(W, H, "".join(b), title="Skill constellations: " + "; ".join(f"{c['name'].title()} ({c['rank']}): {c['perks']}" for c in CONSTELLATIONS),
                                 defs=defs, css=css, radius=14))


# ==========================================================================
# 7. Commendations (medals)
# ==========================================================================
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
    write("commendations.svg", document(W, H, "".join(b), title="Commendations: " + "; ".join(f"{m['value']} {m['label'].lower()}" for m in MEDALS),
                                        defs=defs, css=css, radius=14))


# ==========================================================================
# 8. Footer
# ==========================================================================
def footer():
    W, H = 1280, 240
    css = SCENE_CSS + fall_css(H) + "@keyframes fl{0%,100%{opacity:1}50%{opacity:.55}} .fl{animation:fl 3s ease-in-out infinite}"
    defs = scene_defs() + f"""<radialGradient id="fs" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#01040A" stop-opacity=".7"/><stop offset="1" stop-color="#01040A" stop-opacity="0"/></radialGradient>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', f'<g fill="#fff">{stars(rng(8), 140, 0, 0, W, 170)}</g>',
         ring(640, 520, 900, 420, 6, W, H, .8),
         aurora(rng(9), "aurG", 120, [(20, .006, .4), (9, .02, 1.3)], 90, "aurA", opacity=.8),
         mountains(rng(41), W, H,
                   far_ctrl=[(-20, 170), (180, 140), (400, 168), (640, 150), (880, 172), (1100, 138), (1300, 160)],
                   mid_ctrl=[(-20, 190), (160, 160), (360, 196), (560, 178), (760, 200), (980, 168), (1300, 190)],
                   near_ctrl=[(-20, 222), (300, 212), (640, 226), (980, 210), (1300, 222)],
                   snow_far=158, snow_mid=180),
         snowfall(51, W, H, 50, .6, 1.8, 14, .8),
         f'<ellipse cx="640" cy="86" rx="380" ry="62" fill="url(#fs)"/>',
         f'<g class="fl">{hud_text("END OF TRANSMISSION", 640, 72, 16, color=CYAN, track=4, anchor="middle")}</g>',
         text(PAGELLA_I, "Until our roads cross again, traveller.", 640, 108, 15, fill=GOLD2, anchor="middle")]
    write("footer.svg", document(W, H, "".join(b), title="End of transmission. Until our roads cross again, traveller.",
                                 defs=defs, css=css, radius=18))


# ==========================================================================
def main():
    print("Building assets ->", ASSETS)
    banner()
    transmission()
    hud_header("dossier", "SPARTAN DOSSIER", "SEC 01  //  PERSONNEL FILE")
    nord_header("quests", "QUEST LOG", "Deeds in progress, and deeds done")
    hud_header("commendations", "COMMENDATIONS", "SEC 03  //  FIELD HONOURS")
    nord_header("scrolls", "SCROLLS OF KNOWLEDGE", "Publications, papers and talks")
    hud_header("armory", "ARMORY", "SEC 05  //  LOADOUT")
    nord_header("skills", "SKILL CONSTELLATIONS", "Read the stars to know the warrior")
    hud_header("service", "SERVICE RECORD", "SEC 07  //  COMBAT TELEMETRY")
    nord_header("dragon", "THE DRAGON'S HOARD", "It feeds on every commit")
    hud_header("comms", "OPEN CHANNEL", "SEC 09  //  COMMS ARRAY")
    dossier()
    for q in QUESTS:
        quest_card(q)
    for p in PUBLICATIONS:
        scroll_card(p)
        if p.get("todo"):
            print(f"  !! publication '{p['slug']}' has placeholder details: edit PUBLICATIONS")
    skills()
    commendations()
    footer()


if __name__ == "__main__":
    main()
