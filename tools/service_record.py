"""Builds assets/service-record.svg: live GitHub stats in the Halo HUD style.

In GitHub Actions it reads the GraphQL API with the workflow's GITHUB_TOKEN.
Run locally without a token, it falls back to public endpoints (slower,
rate-limited, and commit counts come from search, so they can differ a little).

    python tools/service_record.py            # uses PROFILE_USER or Vhutali01
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

from build_assets import (CYAN, CYAN2, GOLD, GOLD2, HEROS, HEROS_B, HUD, chamfer, diamond, document, hud_text,
                          n, text)

USER = os.environ.get("PROFILE_USER", "Vhutali01")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = Path(__file__).resolve().parent.parent / "assets" / "service-record.svg"
UA = {"User-Agent": "profile-readme-service-record", "Accept": "application/vnd.github+json"}

RANKS = [(0, "RECRUIT"), (50, "PRIVATE"), (100, "CORPORAL"), (200, "SERGEANT"), (400, "STAFF SERGEANT"),
         (700, "WARRANT OFFICER"), (1000, "LIEUTENANT"), (1500, "CAPTAIN"), (2500, "MAJOR"),
         (4000, "LT. COLONEL"), (6000, "COLONEL"), (9000, "BRIGADIER"), (13000, "GENERAL")]


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------
def _get(url, headers=None, data=None):
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def from_graphql():
    q = """query($login:String!){ user(login:$login){
      createdAt followers{totalCount}
      repositories(ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC, first:100){
        totalCount nodes{ stargazerCount languages(first:10, orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name } } } } }
      contributionsCollection{ totalCommitContributions totalPullRequestContributions totalIssueContributions
        restrictedContributionsCount contributionCalendar{ totalContributions weeks{ contributionDays{ contributionCount date } } } }
    } }"""
    body = json.dumps({"query": q, "variables": {"login": USER}}).encode()
    u = json.loads(_get("https://api.github.com/graphql", {"Authorization": f"bearer {TOKEN}"}, body))["data"]["user"]
    cc = u["contributionsCollection"]
    langs: dict[str, list[int]] = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            langs.setdefault(e["node"]["name"], []).append(e["size"])
    days = [(d["date"], d["contributionCount"]) for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return dict(contributions=cc["contributionCalendar"]["totalContributions"],
                commits=cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
                prs=cc["totalPullRequestContributions"], issues=cc["totalIssueContributions"],
                stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
                repos=u["repositories"]["totalCount"], followers=u["followers"]["totalCount"],
                since=u["createdAt"][:4], langs=langs, days=days)


def from_public():
    user = json.loads(_get(f"https://api.github.com/users/{USER}"))
    repos = json.loads(_get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"))
    repos = [r for r in repos if not r["fork"]]
    langs: dict[str, list[int]] = {}
    for r in repos:
        for name, size in json.loads(_get(r["languages_url"])).items():
            langs.setdefault(name, []).append(size)
    html = _get(f"https://github.com/users/{USER}/contributions", {"Accept": "text/html"})
    tips = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html))
    days = []
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        date = re.search(r'data-date="([^"]+)"', tag).group(1)
        cid = re.search(r'id="([^"]+)"', tag)
        tip = tips.get(cid.group(1), "") if cid else ""
        m = re.match(r"\s*(\d+) contribution", tip)
        days.append((date, int(m.group(1)) if m else 0))
    days.sort()
    since = (dt.date.today() - dt.timedelta(days=365)).isoformat()

    def search(kind, q):
        res = json.loads(_get(f"https://api.github.com/search/{kind}?q=" + urllib.parse.quote(q) + "&per_page=1"))
        return res.get("total_count", 0)

    return dict(contributions=sum(c for _, c in days),
                commits=search("commits", f"author:{USER} author-date:>={since}"),
                prs=search("issues", f"author:{USER} type:pr created:>={since}"),
                issues=search("issues", f"author:{USER} type:issue created:>={since}"),
                stars=sum(r["stargazers_count"] for r in repos), repos=user["public_repos"],
                followers=user["followers"], since=user["created_at"][:4], langs=langs, days=days)


def streaks(days):
    counts = [c for _, c in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current, i = 0, len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today can still be empty without breaking the streak
        i -= 1
    while i >= 0 and counts[i]:
        current += 1
        i -= 1
    return current, longest


def language_shares(langs, top=6):
    # Blend size and spread (like size_weight=.5, count_weight=.5) so one huge
    # notebook does not drown out languages used across many repositories.
    score = {k: math.sqrt(sum(v)) * math.sqrt(len(v)) for k, v in langs.items()}
    total = sum(score.values()) or 1
    ranked = sorted(score.items(), key=lambda kv: -kv[1])
    out = [(k, v / total) for k, v in ranked[:top]]
    rest = sum(v for _, v in ranked[top:]) / total
    if rest > 0.005:
        out.append(("Other", rest))
    return out


# --------------------------------------------------------------------------
# Render
# --------------------------------------------------------------------------
def insignia(idx, x, y, color=GOLD):
    s = f'fill="none" stroke="{color}" stroke-width="5" stroke-linejoin="miter" stroke-linecap="square"'
    if idx == 0:
        return f'<path d="M{x - 22},{y} H{x + 22}" {s}/>'
    if idx <= 4:
        return "".join(f'<path d="M{x - 24},{y - 6 + i * 13} L{x},{y - 20 + i * 13} L{x + 24},{y - 6 + i * 13}" {s}/>'
                       for i in range(idx))
    if idx <= 8:
        k = idx - 4
        return "".join(f'<rect x="{x - 6 - (k - 1) * 9 + i * 18}" y="{y - 22}" width="12" height="40" fill="{color}"/>'
                       for i in range(k))
    k = idx - 8
    out = []
    for i in range(k):
        cx = x + (i - (k - 1) / 2) * 30
        star = [(cx + math.cos(math.radians(-90 + j * 36)) * (13 if j % 2 == 0 else 5.5),
                 y + math.sin(math.radians(-90 + j * 36)) * (13 if j % 2 == 0 else 5.5)) for j in range(10)]
        out.append(f'<polygon points="{" ".join(f"{n(a)},{n(b)}" for a, b in star)}" fill="{color}"/>')
    return "".join(out)


def render(d):
    W, H = 1280, 450
    cur, longest = streaks(d["days"])
    rank_i = max(i for i, (t, _) in enumerate(RANKS) if d["contributions"] >= t)
    rank = RANKS[rank_i][1]
    nxt = RANKS[rank_i + 1][0] if rank_i + 1 < len(RANKS) else None
    css = """@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}} .pulse{animation:pulse 1.8s ease-in-out infinite}
.bars{transform-origin:0 382px;animation:grow 1.4s cubic-bezier(.2,.8,.2,1) both}"""
    defs = f"""<linearGradient id="sp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A1A2C"/><stop offset="1" stop-color="#040A13"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN2}"/><stop offset="1" stop-color="#1E7FAF"/></linearGradient>
<linearGradient id="lb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1E7FAF"/><stop offset="1" stop-color="{CYAN2}"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24,0H0V24" fill="none" stroke="{CYAN}" stroke-opacity=".045"/></pattern>
<filter id="g" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    b = [f'<rect width="{W}" height="{H}" fill="url(#sp)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>',
         f'<polygon points="{chamfer(8, 8, W - 16, H - 16, 22)}" fill="none" stroke="{CYAN}" stroke-opacity=".45" stroke-width="1.3"/>',
         text(HEROS_B, f"SPARTAN  {USER.upper()}   ·   TELEMETRY, LAST 12 MONTHS", 40, 44, 9, fill=CYAN, track=2.6),
         f'<circle cx="{W - 46}" cy="40" r="4.5" fill="#3DDC97" class="pulse"/>',
         text(HEROS_B, "LIVE FEED  ·  UPDATED DAILY", W - 58, 44, 9, fill=CYAN, track=2.6, anchor="end"),
         f'<path d="M40,58 H{W - 40}" stroke="{CYAN}" stroke-opacity=".18"/>']

    # rank block ---------------------------------------------------------
    b.append(f'<polygon points="{chamfer(40, 76, 360, 196, 14)}" fill="#0B2236" fill-opacity=".55" stroke="{CYAN}" stroke-opacity=".3"/>')
    b.append(f'<g filter="url(#g)">{insignia(rank_i, 104, 150)}</g>')
    b.append(text(HEROS_B, "RANK", 164, 118, 8.5, fill=CYAN, track=2.6))
    b.append(f'<g filter="url(#g)">{hud_text(rank, 164, 150, 20 if len(rank) < 12 else 15, color=GOLD2, track=1.5)}</g>')
    b.append(hud_text(f"{d['contributions']:,}", 64, 226, 26, color="#F4F8FB", track=2))
    b.append(text(HEROS_B, "CONTRIBUTIONS  ·  12 MONTHS", 64 + HUD.width(f"{d['contributions']:,}", 26, 2) + 16, 224, 8.5, fill=CYAN, track=2.2))
    if nxt:
        frac = (d["contributions"] - RANKS[rank_i][0]) / (nxt - RANKS[rank_i][0])
        b.append(f'<rect x="64" y="242" width="312" height="6" rx="3" fill="#0F2A40"/>'
                 f'<rect x="64" y="242" width="{n(312 * frac)}" height="6" rx="3" fill="url(#lb)" style="transform-origin:64px 0;animation:fill 1.6s ease-out both"/>')
        b.append(text(HEROS, f"{nxt - d['contributions']:,} TO {RANKS[rank_i + 1][1]}", 376, 264, 8, fill="#9AABBD", track=1.6, anchor="end"))

    # stat tiles ---------------------------------------------------------
    active_days = sum(1 for _, c in d["days"] if c)
    tiles = [("COMMITS", d["commits"]), ("ACTIVE DAYS", active_days), ("STARS EARNED", d["stars"]),
             ("PUBLIC REPOS", d["repos"]), ("FOLLOWERS", d["followers"]), ("ACTIVE SINCE", d["since"])]
    for i, (lab, val) in enumerate(tiles):
        x, y = 424 + (i % 3) * 140, 76 + (i // 3) * 102
        b.append(f'<polygon points="{chamfer(x, y, 128, 94, 10)}" fill="#0B2236" fill-opacity=".55" stroke="{CYAN}" stroke-opacity=".3"/>')
        v = f"{val:,}" if isinstance(val, int) else str(val)
        b.append(hud_text(v, x + 64, y + 50, 22, color="#F4F8FB", track=1.5, anchor="middle"))
        b.append(text(HEROS_B, lab, x + 64, y + 76, 8, fill=CYAN, track=2.2, anchor="middle"))

    # languages ----------------------------------------------------------
    lx = 870
    b.append(text(HEROS_B, "WEAPON PROFICIENCY", lx, 90, 9, fill=GOLD, track=2.8))
    b.append(diamond(lx - 12, 86, 3.2, GOLD))
    for i, (name, share) in enumerate(language_shares(d["langs"])):
        y = 118 + i * 23
        b.append(text(HEROS_B, name, lx, y + 4, 9.5, fill="#EAF4FB", track=.6))
        b.append(f'<rect x="{lx + 128}" y="{y - 4}" width="190" height="7" rx="3.5" fill="#0F2A40"/>')
        b.append(f'<rect x="{lx + 128}" y="{y - 4}" width="{n(max(190 * share, 3))}" height="7" rx="3.5" fill="url(#lb)" '
                 f'style="transform-origin:{lx + 128}px 0;animation:fill 1.2s ease-out {i * .08:.2f}s both"/>')
        b.append(text(HEROS_B, f"{share * 100:.1f}%", W - 48, y + 4, 9.5, fill=GOLD2, track=.6, anchor="end"))

    # combat log ---------------------------------------------------------
    weeks: list[tuple[str, int]] = []
    for k in range(0, len(d["days"]), 7):
        chunk = d["days"][k:k + 7]
        weeks.append((chunk[0][0], sum(c for _, c in chunk)))
    weeks = weeks[-53:]
    x0, x1, base, top = 40, 1000, 382, 306
    b.append(text(HEROS_B, "COMBAT LOG  ·  CONTRIBUTIONS PER WEEK", x0, 292, 9, fill=GOLD, track=2.8))
    peak = max([c for _, c in weeks] + [1])
    bw = (x1 - x0) / max(len(weeks), 1)
    bars, months, last_m = [], [], None
    for i, (date, c) in enumerate(weeks):
        x = x0 + i * bw
        h = (base - top) * c / peak
        if c == 0:
            bars.append(f'<rect x="{n(x + 1)}" y="{base - 1}" width="{n(bw - 2)}" height="1" fill="{CYAN}" opacity=".25"/>')
        else:
            r = min(2, (bw - 2) / 2, h)
            y = base - h
            bars.append(f'<path d="M{n(x + 1)},{base} V{n(y + r)} Q{n(x + 1)},{n(y)} {n(x + 1 + r)},{n(y)} '
                        f'H{n(x + bw - 1 - r)} Q{n(x + bw - 1)},{n(y)} {n(x + bw - 1)},{n(y + r)} V{base}Z" '
                        f'fill="{GOLD if i == len(weeks) - 1 else "url(#bar)"}"/>')
        m = date[5:7]
        if m != last_m:
            if last_m is not None:
                months.append(text(HEROS, dt.date(2000, int(m), 1).strftime("%b").upper(), x, base + 18, 7.5, fill="#7F93A8", track=1.4))
            last_m = m
    b.append(f'<path d="M{x0},{base} H{x1}" stroke="{CYAN}" stroke-opacity=".35"/>')
    b.append(f'<g class="bars">{"".join(bars)}</g>{"".join(months)}')
    b.append(text(HEROS, f"PEAK {peak} / WEEK", x1, 292, 8, fill="#9AABBD", track=1.6, anchor="end"))
    # streaks
    for j, (lab, val) in enumerate((("CURRENT STREAK", cur), ("LONGEST STREAK", longest))):
        x = 1032 + j * 108
        b.append(f'<polygon points="{chamfer(x, 300, 98, 92, 10)}" fill="#0B2236" fill-opacity=".55" stroke="{CYAN}" stroke-opacity=".3"/>')
        b.append(hud_text(str(val), x + 49, 344, 24, color=GOLD2 if j == 0 else "#F4F8FB", track=1.5, anchor="middle"))
        b.append(text(HEROS_B, "DAYS", x + 49, 362, 8, fill=CYAN, track=2.2, anchor="middle"))
        b.append(text(HEROS_B, lab, x + 49, 380, 7.5, fill="#9AABBD", track=1.6, anchor="middle"))

    title = (f"Service record for {USER}: rank {rank.title()}, {d['contributions']} contributions in the last 12 months, "
             f"{d['commits']} commits, {d['stars']} stars, {d['followers']} followers, "
             f"{d['repos']} public repositories, current streak {cur} days, longest streak {longest} days.")
    OUT.write_text(document(W, H, "".join(b), title=title, defs=defs, css=css, radius=14), encoding="utf-8")
    print(f"  service-record.svg  rank={rank} contributions={d['contributions']} streak={cur}/{longest}")


if __name__ == "__main__":
    data = from_graphql() if TOKEN else from_public()
    render(data)
