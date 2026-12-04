"""Self-hosted stats card (no third-party stats service): assets/stats-{dark,light}.svg

Pulls live numbers from the GitHub REST API and LeetCode's public GraphQL endpoint.
Runs daily via .github/workflows/update-stats.yml; set GITHUB_TOKEN for higher rate limits.
If a source fails, the previous numbers in assets/stats.json are kept (fallback).

Run locally: python scripts/update_stats.py assets
"""
import json
import os
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

from build_hero import MONO, SANS, THEMES
from build_cards import close, frame, reveal

GH_USER = "sumitDev11"
LC_USER = "_sumitrajput"
LANG_COLORS = {"TypeScript": "#3178C6", "JavaScript": "#F1E05A", "Python": "#3572A5", "C++": "#F34B7D",
               "Java": "#B07219", "CSS": "#663399", "HTML": "#E34C26", "Jupyter Notebook": "#DA5B0B"}
SKIP_LANGS = {"Jupyter Notebook", "Mako", "Shell", "PowerShell", "Dockerfile", "CMake", "Batchfile",
              "HTML", "CSS", "TeX", "SCSS"}  # markup/config: not programming languages


def get(url, data=None, headers=None):
    h = {"User-Agent": "profile-stats", "Accept": "application/json"}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def github():
    tok = os.environ.get("GITHUB_TOKEN")
    hdr = {"Authorization": f"Bearer {tok}"} if tok else {}
    user = get(f"https://api.github.com/users/{GH_USER}", headers=hdr)
    repos = get(f"https://api.github.com/users/{GH_USER}/repos?per_page=100&type=owner", headers=hdr)
    own = [r for r in repos if not r["fork"]]
    langs = {}
    for r in own:
        for k, v in get(r["languages_url"], headers=hdr).items():
            if k not in SKIP_LANGS:
                langs[k] = langs.get(k, 0) + v
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:6]
    return {
        "repos": user["public_repos"],
        "followers": user["followers"],
        "stars": sum(r["stargazers_count"] for r in own),
        "langs": [(k, round(v * 100 / total, 1)) for k, v in top],
    }


def leetcode():
    q = {"query": "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}"
                  "userCalendar{streak totalActiveDays}}}", "variables": {"u": LC_USER}}
    d = get("https://leetcode.com/graphql", data=json.dumps(q).encode(),
            headers={"Content-Type": "application/json", "Referer": "https://leetcode.com"})["data"]["matchedUser"]
    ac = {x["difficulty"]: x["count"] for x in d["submitStatsGlobal"]["acSubmissionNum"]}
    return {"solved": ac["All"], "easy": ac["Easy"], "medium": ac["Medium"], "hard": ac["Hard"],
            "streak": d["userCalendar"]["streak"], "active": d["userCalendar"]["totalActiveDays"]}


def card(name, s):
    t = THEMES[name]
    acc = t["acc"]
    W, H = 1000, 300
    o = frame(t, W, H, "git log --stats && leetcode --summary", f"auto-updated · {s['updated']}")
    # --- GitHub block
    gx, gy = 32, 66
    o.append(f'<rect x="{gx}" y="{gy}" width="460" height="206" rx="14" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
    o.append(f'<text x="{gx + 20}" y="{gy + 30}" font-family="{MONO}" font-size="12" letter-spacing="1.2" fill="{acc[1]}">GITHUB · {GH_USER}</text>')
    g = dict(s["github"])
    kept = [(k, p) for k, p in g["langs"] if k not in SKIP_LANGS]
    tot0 = sum(p for _, p in kept) or 1
    g["langs"] = [(k, p * 100 / tot0) for k, p in kept]
    for i, (v, lab) in enumerate([(g["repos"], "public repos"), (g["stars"], "stars"), (g["followers"], "followers")]):
        x = gx + 20 + i * 145
        o.append(f'<g opacity="0">{reveal(0.3 + i * .15, 6)}<text x="{x}" y="{gy + 72}" font-family="{SANS}" font-size="30" font-weight="700" fill="{t["text"]}">{v}</text>'
                 f'<text x="{x}" y="{gy + 92}" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">{lab}</text></g>')
    # language bar
    bx, by, bw = gx + 20, gy + 128, 420
    o.append(f'<text x="{bx}" y="{by - 8}" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}">languages across own repos</text>')
    x = bx
    tot = sum(p for _, p in g["langs"]) or 1
    for k, p in g["langs"]:
        w = bw * p / tot
        o.append(f'<rect x="{x:.1f}" y="{by}" width="0" height="8" fill="{LANG_COLORS.get(k, acc[1])}">'
                 f'<animate attributeName="width" from="0" to="{max(w - 2, 1):.1f}" begin=".6s" dur=".9s" fill="freeze"/></rect>')
        x += w
    for i, (k, p) in enumerate(g["langs"]):
        lx, ly = bx + (i % 3) * 140, by + 30 + (i // 3) * 20
        o.append(f'<circle cx="{lx + 4}" cy="{ly - 4}" r="4" fill="{LANG_COLORS.get(k, acc[1])}"/>'
                 f'<text x="{lx + 14}" y="{ly}" font-family="{SANS}" font-size="13" fill="{t["text"]}">{escape(k)} '
                 f'<tspan fill="{t["muted"]}">{p:.0f}%</tspan></text>')
    # --- LeetCode block
    lx0, ly0 = 508, 66
    lc = s["leetcode"]
    o.append(f'<rect x="{lx0}" y="{ly0}" width="460" height="206" rx="14" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
    o.append(f'<text x="{lx0 + 20}" y="{ly0 + 30}" font-family="{MONO}" font-size="12" letter-spacing="1.2" fill="{acc[1]}">LEETCODE · {LC_USER}</text>')
    # ring
    import math
    cx, cy, r = lx0 + 92, ly0 + 122, 58
    circ = 2 * math.pi * r
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["border_hi"]}" stroke-width="9"/>')
    off = 0
    for key, col in (("easy", "#00B8A3"), ("medium", "#FFC01E"), ("hard", "#EF4743")):
        seg = circ * lc[key] / max(lc["solved"], 1)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="9" '
                 f'stroke-dasharray="0 {circ:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})">'
                 f'<animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{max(seg - 3, 0):.1f} {circ - seg + 3:.1f}" begin=".5s" dur="1.2s" fill="freeze"/></circle>')
        off += seg
    o.append(f'<text x="{cx}" y="{cy + 6}" font-family="{SANS}" font-size="28" font-weight="700" fill="{t["text"]}" text-anchor="middle">{lc["solved"]}</text>'
             f'<text x="{cx}" y="{cy + 24}" font-family="{MONO}" font-size="11" fill="{t["muted"]}" text-anchor="middle">solved</text>')
    rows = [("Easy", lc["easy"], "#00B8A3"), ("Medium", lc["medium"], "#FFC01E"), ("Hard", lc["hard"], "#EF4743")]
    for i, (lab, v, col) in enumerate(rows):
        y = ly0 + 74 + i * 30
        o.append(f'<text x="{lx0 + 184}" y="{y}" font-family="{SANS}" font-size="13" fill="{t["muted"]}">{lab}</text>'
                 f'<text x="{lx0 + 440}" y="{y}" font-family="{SANS}" font-size="13" font-weight="600" fill="{t["text"]}" text-anchor="end">{v}</text>'
                 f'<rect x="{lx0 + 184}" y="{y + 7}" width="256" height="4" rx="2" fill="{t["border_hi"]}"/>'
                 f'<rect x="{lx0 + 184}" y="{y + 7}" width="0" height="4" rx="2" fill="{col}">'
                 f'<animate attributeName="width" from="0" to="{256 * v / max(lc["solved"], 1):.1f}" begin=".6s" dur="1s" fill="freeze"/></rect>')
    o.append(f'<text x="{lx0 + 184}" y="{ly0 + 186}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">'
             f'<tspan fill="{acc[2]}">{lc["streak"]}</tspan>-day max streak · <tspan fill="{acc[2]}">{lc["active"]}</tspan> active days</text>')
    return close(o, t, W, H)


if __name__ == "__main__":
    import datetime
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    cache = out / "stats.json"
    s = json.loads(cache.read_text()) if cache.exists() else {}
    for key, fn in (("github", github), ("leetcode", leetcode)):
        try:
            s[key] = fn()
        except Exception as e:  # keep last good numbers
            print(f"warn: {key} fetch failed ({e}); using cached values")
            if key not in s:
                raise
    s["updated"] = datetime.date.today().strftime("%d %b %Y")
    cache.write_text(json.dumps(s, indent=2))
    for n in THEMES:
        (out / f"stats-{n}.svg").write_text(card(n, s), encoding="utf-8")
    print(json.dumps(s))
