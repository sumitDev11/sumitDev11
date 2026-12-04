"""Original animated illustrations (pure SVG + SMIL) for the README:

  assets/about-{dark,light}.svg      - developer workstation scene for "About Me"
  assets/proj-<name>-{dark,light}.svg - one explanatory scene per featured project

Build: python scripts/build_illustrations.py assets
"""
import math
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_hero import MONO, SANS, THEMES, rperim

SCENE = {
    "dark": dict(wall="#0B1424", glass="#0F2036", frame="#1E2D44", desk="#16243A", desk_top="#22344F",
                 bezel="#C9D1D9", screen="#0A0F18", skin="#C68863", hair="#1B1410", shirt="#2F81F7",
                 paper="#E6EDF3", ink="#0D1117", rack="#141C28", note="#FFD866", star="#E6EDF3"),
    "light": dict(wall="#EAF2FB", glass="#D6E7F8", frame="#BFD0E3", desk="#C7D6E6", desk_top="#B3C6DB",
                  bezel="#57606A", screen="#0D1117", skin="#C68863", hair="#1B1410", shirt="#0969DA",
                  paper="#FFFFFF", ink="#1F2328", rack="#2B3440", note="#FFE08A", star="#8C959F"),
}


# ---------------------------------------------------------------- helpers
def head(w, h, title, t):
    acc = t["acc"]
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">',
        f'<title>{escape(title)}</title><defs>',
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>',
        f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w / 2:.0f}" y2="0" spreadMethod="reflect">'
        f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
        f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;{w / 2:.0f} 0;0 0" dur="9s" repeatCount="indefinite"/></linearGradient>',
        f'<radialGradient id="halo"><stop offset="0" stop-color="{acc[1]}" stop-opacity=".25"/><stop offset="1" stop-color="{acc[1]}" stop-opacity="0"/></radialGradient>',
        f'<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/>'
        f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
        f'<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{t["faint"]}" fill-opacity=".25"/></pattern>',
    ]


def tail(o, t, w, h):
    per = rperim(w - 1, h - 1, 18)
    o.append('</g>')
    o.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="{t["border_hi"]}"/>')
    o.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="url(#acc)" stroke-width="1.4" '
             f'stroke-dasharray="120 {per - 120:.0f}"><animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="8s" repeatCount="indefinite"/></rect>')
    o.append('</svg>')
    return "\n".join(o)


def chip(x, y, text, t, color=None, size=11.5, anchor="start"):
    w = len(text) * size * 0.62 + 18
    x0 = x if anchor == "start" else x - w
    return (f'<rect x="{x0:.1f}" y="{y}" width="{w:.1f}" height="{size + 11:.0f}" rx="{(size + 11) / 2:.1f}" fill="{t["pill"]}" stroke="{color or t["border_hi"]}"/>'
            f'<text x="{x0 + 9:.1f}" y="{y + size + 4:.1f}" font-family="{MONO}" font-size="{size}" fill="{color or t["text"]}">{escape(text)}</text>')


def bob(dy=4, dur=4, begin=0):
    return f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {-dy};0 0" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'


# ---------------------------------------------------------------- about scene
def about(name):
    t, s = THEMES[name], SCENE[name]
    acc = t["acc"]
    rnd = random.Random(5)
    W, H = 1000, 420
    o = head(W, H, "Developer workstation: full-stack, AI and DSA", t)
    # screen clips
    o.append('<clipPath id="m1"><rect x="236" y="96" width="156" height="92" rx="3"/></clipPath>')
    o.append('<clipPath id="m4"><rect x="300" y="214" width="170" height="96" rx="3"/></clipPath>')
    o.append('</defs><g clip-path="url(#card)">')
    o.append(f'<rect width="{W}" height="{H}" fill="{s["wall"]}"/>')
    # window with skyline + stars
    o.append(f'<rect x="150" y="30" width="700" height="250" rx="6" fill="{s["glass"]}" stroke="{s["frame"]}" stroke-width="8"/>')
    for i in range(30):
        x, y = rnd.uniform(160, 840), rnd.uniform(40, 150)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(.6, 1.4):.1f}" fill="{s["star"]}">'
                 f'<animate attributeName="opacity" values=".2;1;.2" dur="{rnd.uniform(2, 5):.1f}s" begin="{rnd.uniform(0, 3):.1f}s" repeatCount="indefinite"/></circle>')
    bx = 154
    while bx < 846:
        bw, bh = rnd.uniform(26, 60), rnd.uniform(40, 120)
        o.append(f'<rect x="{bx:.0f}" y="{276 - bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" fill="{s["frame"]}" opacity=".55"/>')
        for _ in range(int(bh / 22)):
            wx, wy = bx + rnd.uniform(4, bw - 8), 276 - rnd.uniform(8, bh - 6)
            o.append(f'<rect x="{wx:.0f}" y="{wy:.0f}" width="3" height="4" fill="{acc[2]}" opacity="{rnd.uniform(.2, .7):.2f}"/>')
        bx += bw + 3
    for x in (383, 616):
        o.append(f'<rect x="{x}" y="30" width="6" height="250" fill="{s["frame"]}"/>')
    o.append(f'<rect x="150" y="150" width="700" height="6" fill="{s["frame"]}"/>')

    # server rack (left)
    o.append(f'<rect x="48" y="150" width="92" height="232" rx="6" fill="{s["rack"]}" stroke="{t["border_hi"]}"/>')
    for r_ in range(9):
        y = 164 + r_ * 24
        o.append(f'<rect x="58" y="{y}" width="72" height="16" rx="2" fill="{s["screen"]}" stroke="{t["border"]}"/>')
        for k in range(4):
            col = rnd.choice([acc[2], acc[2], acc[1], "#F85149"])
            o.append(f'<circle cx="{66 + k * 9}" cy="{y + 8}" r="2.2" fill="{col}"><animate attributeName="opacity" values="1;.15;1" '
                     f'dur="{rnd.uniform(.6, 2.2):.2f}s" begin="{rnd.uniform(0, 2):.1f}s" repeatCount="indefinite"/></circle>')
        o.append(f'<rect x="104" y="{y + 6}" width="20" height="3" rx="1.5" fill="{t["faint"]}"/>')

    # sticky board (right)
    o.append(f'<g>{bob(2, 6)}<rect x="866" y="70" width="104" height="120" rx="6" fill="{acc[1]}" fill-opacity=".85"/>')
    for (nx, ny, rot, txt) in ((878, 84, -4, "DSA"), (920, 88, 5, "GenAI"), (880, 134, 3, "ship"), (922, 136, -5, "C++")):
        o.append(f'<g transform="rotate({rot} {nx + 18} {ny + 18})"><rect x="{nx}" y="{ny}" width="38" height="36" fill="{s["note"]}"/>'
                 f'<text x="{nx + 19}" y="{ny + 23}" font-family="{MONO}" font-size="10" fill="{s["ink"]}" text-anchor="middle">{txt}</text></g>')
    o.append('</g>')

    # desk
    o.append(f'<rect x="150" y="330" width="700" height="16" rx="4" fill="{s["desk_top"]}"/>')
    o.append(f'<rect x="170" y="346" width="660" height="80" fill="{s["desk"]}"/>')

    def monitor(x, y, w, h, stand=True):
        out = [f'<rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{h + 12}" rx="6" fill="{s["bezel"]}"/>',
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{s["screen"]}"/>']
        if stand:
            out.append(f'<rect x="{x + w / 2 - 5}" y="{y + h + 6}" width="10" height="{328 - (y + h + 6)}" fill="{s["bezel"]}"/>')
        return "".join(out)

    # top row monitors
    o.append(monitor(236, 96, 156, 92, stand=False))
    o.append(monitor(422, 90, 156, 98, stand=False))
    o.append(monitor(608, 96, 156, 92, stand=False))
    o.append(f'<rect x="300" y="194" width="400" height="6" rx="3" fill="{s["bezel"]}"/>')
    # m1: scrolling code
    o.append('<g clip-path="url(#m1)"><g>')
    o.append('<animateTransform attributeName="transform" type="translate" values="0 0;0 -120" dur="7s" repeatCount="indefinite"/>')
    for i in range(22):
        ind = rnd.choice([0, 0, 10, 20])
        o.append(f'<rect x="{246 + ind}" y="{104 + i * 11}" width="{rnd.uniform(30, 110 - ind):.0f}" height="4" rx="2" '
                 f'fill="{rnd.choice([acc[2], acc[1], acc[0], t["faint"]])}" opacity=".85"/>')
    o.append('</g></g>')
    # m2: network graph
    nodes = [(500, 139), (455, 112), (545, 112), (452, 168), (548, 168), (500, 104), (500, 176)]
    for a_, b_ in ((0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (2, 5), (3, 6), (4, 6)):
        (x1, y1), (x2, y2) = nodes[a_], nodes[b_]
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{acc[1]}" stroke-opacity=".5"/>')
        o.append(f'<circle r="2" fill="{acc[2]}"><animateMotion path="M{x1} {y1}L{x2} {y2}" dur="{rnd.uniform(1.2, 2.4):.1f}s" repeatCount="indefinite"/></circle>')
    for i, (x, y) in enumerate(nodes):
        r_ = 9 if i == 0 else 5
        o.append(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{s["screen"]}" stroke="{acc[2] if i == 0 else acc[1]}" stroke-width="2">'
                 f'<animate attributeName="r" values="{r_};{r_ + 1.5};{r_}" dur="2s" begin="{i * .3:.1f}s" repeatCount="indefinite"/></circle>')
    o.append(f'<text x="500" y="143" font-family="{MONO}" font-size="7" fill="{acc[2]}" text-anchor="middle">AI</text>')
    # m3: FFT bars
    for i in range(14):
        x = 618 + i * 10.5
        hs = [min(76.0, rnd.uniform(8, 50) * (1.6 if i in (4, 9) else 1)) for _ in range(5)]
        hs.append(hs[0])
        dur = rnd.uniform(1.6, 2.6)
        o.append(f'<rect x="{x:.1f}" y="{182 - hs[0]:.0f}" width="7" height="{hs[0]:.0f}" fill="url(#acc)">'
                 f'<animate attributeName="height" values="{";".join(f"{h:.0f}" for h in hs)}" dur="{dur:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{";".join(f"{182 - h:.0f}" for h in hs)}" dur="{dur:.1f}s" repeatCount="indefinite"/></rect>')
    # router + wifi
    o.append(f'<rect x="478" y="70" width="44" height="12" rx="3" fill="{s["bezel"]}"/>'
             f'<line x1="484" y1="70" x2="480" y2="52" stroke="{s["bezel"]}" stroke-width="2.5"/><line x1="516" y1="70" x2="520" y2="52" stroke="{s["bezel"]}" stroke-width="2.5"/>')
    for i, r_ in enumerate((10, 18, 26)):
        o.append(f'<path d="M{500 - r_} {62 - r_ * .2} Q500 {50 - r_} {500 + r_} {62 - r_ * .2}" fill="none" stroke="{acc[2]}" stroke-width="2" opacity="0">'
                 f'<animate attributeName="opacity" values="0;1;0" dur="1.8s" begin="{i * .3:.1f}s" repeatCount="indefinite"/></path>')

    # bottom row monitors
    o.append(monitor(300, 214, 170, 96))
    o.append(monitor(530, 214, 170, 96))
    # m4: code editor typing
    code = [("const", acc[0], 0, 64), ("api", acc[2], 12, 90), ("await", acc[1], 12, 110), ("return", acc[0], 12, 80),
            ("}", t["muted"], 0, 20), ("@GetMapping", acc[2], 0, 120), ("class", acc[0], 0, 96)]
    for i, (_, col, ind, w) in enumerate(code):
        y = 224 + i * 12
        o.append(f'<rect x="{310 + ind}" y="{y}" width="0" height="5" rx="2.5" fill="{col}" clip-path="url(#m4)">'
                 f'<animate attributeName="width" values="0;{w};{w};0" keyTimes="0;.3;.9;1" dur="6s" begin="{i * .5:.1f}s" repeatCount="indefinite"/></rect>')
    # m5: terminal + progress bars
    o.append(f'<text x="540" y="230" font-family="{MONO}" font-size="8.5" fill="{acc[2]}">$ docker compose up</text>')
    for i, lab in enumerate(("auth", "job", "ai-svc")):
        y = 242 + i * 20
        o.append(f'<text x="540" y="{y + 6}" font-family="{MONO}" font-size="7.5" fill="{t["muted"]}">{lab}</text>'
                 f'<rect x="575" y="{y}" width="110" height="7" rx="3.5" fill="{t["border_hi"]}"/>'
                 f'<rect x="575" y="{y}" width="0" height="7" rx="3.5" fill="{acc[2]}"><animate attributeName="width" values="0;110;110" keyTimes="0;.6;1" '
                 f'dur="{3 + i * .6:.1f}s" begin="{i * .4:.1f}s" repeatCount="indefinite"/></rect>')
    o.append(f'<text x="540" y="304" font-family="{MONO}" font-size="8" fill="{acc[2]}">✓ all services healthy</text>')

    # desk props: mug with steam, phone, controller
    o.append(f'<rect x="740" y="306" width="26" height="24" rx="4" fill="{acc[1]}"/><path d="M766 312 q10 0 10 7 q0 7 -10 7" fill="none" stroke="{acc[1]}" stroke-width="3"/>')
    for i, dx in enumerate((746, 756)):
        o.append(f'<path d="M{dx} 300 q-5 -8 0 -16 q5 -8 0 -16" fill="none" stroke="{t["muted"]}" stroke-width="1.8" stroke-linecap="round" opacity="0">'
                 f'<animate attributeName="opacity" values="0;.8;0" dur="2.6s" begin="{i * .9:.1f}s" repeatCount="indefinite"/>'
                 f'<animateTransform attributeName="transform" type="translate" values="0 4;0 -6" dur="2.6s" begin="{i * .9:.1f}s" repeatCount="indefinite"/></path>')
    o.append(f'<rect x="232" y="318" width="34" height="12" rx="3" fill="{s["bezel"]}" transform="rotate(-8 249 324)"/>')
    o.append(f'<rect x="790" y="316" width="40" height="14" rx="7" fill="{s["bezel"]}"/><circle cx="799" cy="323" r="2.5" fill="{s["screen"]}"/><circle cx="821" cy="323" r="2.5" fill="{acc[2]}"/>')

    # developer (from behind) + chair
    o.append(f'<rect x="440" y="330" width="120" height="100" rx="20" fill="{s["rack"]}"/>')
    o.append('<g>' + bob(1.5, 3.2))
    o.append(f'<path d="M430 430 C430 372 455 352 500 352 C545 352 570 372 570 430 Z" fill="{s["shirt"]}"/>')
    o.append(f'<rect x="490" y="334" width="20" height="22" fill="{s["skin"]}"/>')
    o.append(f'<circle cx="500" cy="314" r="30" fill="{s["hair"]}"/>')
    o.append(f'<path d="M468 312 C468 280 532 280 532 312" fill="none" stroke="{acc[2]}" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<rect x="460" y="304" width="12" height="22" rx="5" fill="{acc[2]}"/><rect x="528" y="304" width="12" height="22" rx="5" fill="{acc[2]}"/>')
    o.append('</g>')

    # floating skill chips
    for (x, y, txt, b) in ((168, 54, "Spring Boot", 0), (168, 92, "Next.js", 1.2), (700, 50, "Agentic AI", .6),
                           (872, 214, "GenAI", 1.8), (172, 230, "C++ · DSA", 2.4)):
        o.append(f'<g>{bob(5, 4.5, b)}{chip(x, y, txt, t, acc[2] if "AI" in txt else None)}</g>')
    return tail(o, t, W, H)


# ---------------------------------------------------------------- project scenes
def banner(name, title, tag, draw):
    t, s = THEMES[name], SCENE[name]
    W, H = 600, 260
    o = head(W, H, title, t)
    extra_defs, body = draw(t, s)
    o.append(extra_defs)
    o.append('</defs><g clip-path="url(#card)">')
    o.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/><rect width="{W}" height="{H}" fill="url(#dots)"/>')
    o.append(f'<circle cx="300" cy="150" r="220" fill="url(#halo)"/>')
    o.append(chip(16, 14, tag, t, t["acc"][2], 11))
    o.append(body)
    return tail(o, t, W, H)


def hireheaven(t, s):
    acc = t["acc"]
    d = '<clipPath id="doc"><rect x="50" y="62" width="120" height="160" rx="8"/></clipPath>'
    b = []
    # resume
    b.append(f'<rect x="50" y="62" width="120" height="160" rx="8" fill="{s["paper"]}"/>')
    b.append(f'<circle cx="76" cy="90" r="13" fill="{acc[0]}" opacity=".8"/><rect x="96" y="82" width="60" height="6" rx="3" fill="{s["ink"]}" opacity=".7"/>'
             f'<rect x="96" y="94" width="40" height="5" rx="2.5" fill="{s["ink"]}" opacity=".35"/>')
    for i in range(7):
        b.append(f'<rect x="64" y="{118 + i * 13}" width="{[92, 80, 88, 60, 92, 70, 84][i]}" height="5" rx="2.5" fill="{s["ink"]}" opacity=".3"/>')
    b.append(f'<g clip-path="url(#doc)"><rect x="50" y="40" width="120" height="22" fill="{acc[2]}" opacity=".35">'
             f'<animate attributeName="y" values="40;222;40" dur="3s" repeatCount="indefinite"/></rect></g>')
    # flow to AI
    b.append(f'<path d="M180 142 H248" stroke="{acc[1]}" stroke-width="2" stroke-dasharray="5 5"><animate attributeName="stroke-dashoffset" from="20" to="0" dur="1s" repeatCount="indefinite"/></path>')
    b.append(f'<g transform="translate(290 142)"><circle r="40" fill="none" stroke="{acc[1]}" stroke-dasharray="8 6" stroke-width="2">'
             f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="10s" repeatCount="indefinite"/></circle>'
             f'<rect x="-26" y="-26" width="52" height="52" rx="14" fill="{t["pill"]}" stroke="url(#acc)" stroke-width="2"/>'
             f'<text y="7" font-family="{SANS}" font-size="20" font-weight="700" fill="url(#acc)" text-anchor="middle">AI</text>'
             f'<text y="62" font-family="{MONO}" font-size="10.5" fill="{t["muted"]}" text-anchor="middle">Gemini analysis</text></g>')
    b.append(f'<path d="M334 142 H392" stroke="{acc[1]}" stroke-width="2" stroke-dasharray="5 5"><animate attributeName="stroke-dashoffset" from="20" to="0" dur="1s" repeatCount="indefinite"/></path>')
    # ATS gauge
    cx, cy, r = 470, 160, 62
    arc = math.pi * r
    b.append(f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}" fill="none" stroke="{t["border_hi"]}" stroke-width="12" stroke-linecap="round"/>')
    b.append(f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}" fill="none" stroke="url(#acc)" stroke-width="12" stroke-linecap="round" '
             f'stroke-dasharray="0 {arc:.0f}"><animate attributeName="stroke-dasharray" values="0 {arc:.0f};{arc * .86:.0f} {arc:.0f};{arc * .86:.0f} {arc:.0f};0 {arc:.0f}" '
             f'keyTimes="0;.35;.85;1" dur="5s" repeatCount="indefinite"/></path>')
    b.append(f'<text x="{cx}" y="{cy - 8}" font-family="{SANS}" font-size="13" fill="{t["muted"]}" text-anchor="middle">ATS score</text>'
             f'<text x="{cx}" y="{cy + 22}" font-family="{MONO}" font-size="12" fill="{acc[2]}" text-anchor="middle">✓ shortlisted</text>')
    b.append(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.35;.45;.85;1" dur="5s" repeatCount="indefinite"/>'
             f'{chip(420, 196, "→ assessment", t, None, 10.5)}</g>')
    return d, "".join(b)


def farelens(t, s):
    acc = t["acc"]
    rnd = random.Random(3)
    pts, x, y = [], 50, 150
    while x <= 330:
        pts.append((x, y))
        x += 14
        y = max(90, min(200, y + rnd.uniform(-22, 22)))
    fut = [(330, pts[-1][1])]
    x, y = 330, pts[-1][1]
    while x < 540:
        x += 14
        y = max(110, min(210, y + rnd.uniform(-8, 14)))
        fut.append((x, y))
    hist = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    pred = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in fut)
    b = [f'<g stroke="{t["border"]}">' + "".join(f'<line x1="50" y1="{y}" x2="550" y2="{y}"/>' for y in (90, 130, 170, 210)) + '</g>',
         f'<line x1="330" y1="70" x2="330" y2="220" stroke="{t["faint"]}" stroke-dasharray="3 4"/>',
         f'<text x="320" y="232" font-family="{MONO}" font-size="10" fill="{t["muted"]}" text-anchor="end">history</text>',
         f'<text x="340" y="232" font-family="{MONO}" font-size="10" fill="{acc[2]}">XGBoost forecast</text>',
         f'<path d="{hist}" fill="none" stroke="{acc[0]}" stroke-width="2.5" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100">'
         f'<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.45;1" dur="6s" repeatCount="indefinite"/></path>',
         f'<path d="{pred}" fill="none" stroke="{acc[2]}" stroke-width="2.5" stroke-dasharray="6 5" stroke-linejoin="round" opacity="0">'
         f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.45;.55;1" dur="6s" repeatCount="indefinite"/></path>',
         ]
    lo = min(fut[1:], key=lambda p: p[1] * -1)  # lowest price = largest y
    b.append(f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.6;.7;1" dur="6s" repeatCount="indefinite"/>'
             f'<circle cx="{lo[0]}" cy="{lo[1]}" r="5" fill="{acc[2]}" filter="url(#glow)"/>{chip(lo[0] - 40, lo[1] + 10, "best time to buy", t, acc[2], 10)}</g>')
    # plane following history curve
    b.append(f'<g><animateMotion path="{hist}" dur="6s" rotate="auto" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.45;1" calcMode="linear"/>'
             f'<path d="M-10 0 L8 0 M2 -7 L-3 0 L2 7 M-9 -3 L-7 0 L-9 3" stroke="{t["text"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>')
    # SHAP mini
    b.append(f'<text x="452" y="40" font-family="{MONO}" font-size="10" fill="{t["muted"]}">SHAP</text>')
    for i, (lab, w, col) in enumerate((("days left", 70, acc[2]), ("airline", 44, acc[1]), ("route", 30, acc[0]))):
        y = 48 + i * 14
        b.append(f'<text x="448" y="{y + 7}" font-family="{MONO}" font-size="8.5" fill="{t["faint"]}" text-anchor="end">{lab}</text>'
                 f'<rect x="452" y="{y}" width="0" height="8" rx="2" fill="{col}"><animate attributeName="width" values="0;{w};{w};0" keyTimes="0;.3;.9;1" dur="6s" repeatCount="indefinite"/></rect>')
    return "", "".join(b)


def npms(t, s):
    acc = t["acc"]
    b = []
    # dashboard window
    b.append(f'<rect x="30" y="50" width="290" height="186" rx="10" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
    b.append(f'<rect x="30" y="50" width="290" height="22" rx="10" fill="{t["panel"]}"/>' + "".join(
        f'<circle cx="{44 + i * 12}" cy="61" r="3.5" fill="{c}"/>' for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840"))))
    for i, lab in enumerate(("Projects", "Invoices", "Budget")):
        x = 42 + i * 92
        b.append(f'<rect x="{x}" y="82" width="82" height="44" rx="6" fill="{t["panel"]}"/>'
                 f'<text x="{x + 8}" y="97" font-family="{MONO}" font-size="9" fill="{t["muted"]}">{lab}</text>'
                 f'<rect x="{x + 8}" y="106" width="0" height="8" rx="4" fill="{[acc[0], acc[1], acc[2]][i]}">'
                 f'<animate attributeName="width" values="0;{[60, 44, 52][i]};{[60, 44, 52][i]};0" keyTimes="0;.3;.85;1" dur="6s" begin="{i * .3}s" repeatCount="indefinite"/></rect>')
    for i in range(9):
        h = [40, 62, 34, 72, 50, 80, 58, 66, 88][i]
        x = 48 + i * 29
        b.append(f'<rect x="{x}" y="224" width="18" height="0" rx="3" fill="url(#acc)">'
                 f'<animate attributeName="height" values="0;{h};{h};0" keyTimes="0;.35;.85;1" dur="6s" begin="{i * .08:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="224;{224 - h};{224 - h};224" keyTimes="0;.35;.85;1" dur="6s" begin="{i * .08:.2f}s" repeatCount="indefinite"/></rect>')
    # architecture: gateway -> services -> db
    gx, gy = 460, 64
    b.append(f'<rect x="{gx - 62}" y="{gy - 16}" width="124" height="32" rx="8" fill="{t["pill"]}" stroke="url(#acc)" stroke-width="1.6"/>'
             f'<text x="{gx}" y="{gy + 4}" font-family="{MONO}" font-size="11" fill="{t["text"]}" text-anchor="middle">API Gateway</text>')
    svcs = [(380, "auth"), (460, "npms"), (540, "notify")]
    for i, (sx, lab) in enumerate(svcs):
        p1 = f"M{gx} {gy + 16} L{sx} 128"
        p2 = f"M{sx} 152 L{gx} 196"
        b.append(f'<path d="{p1}" stroke="{t["border_hi"]}"/><path d="{p2}" stroke="{t["border_hi"]}"/>')
        b.append(f'<circle r="3" fill="{acc[2]}"><animateMotion path="{p1} {p2[0:1].replace("M", "L")}{p2[1:]}" dur="2.4s" begin="{i * .5}s" repeatCount="indefinite"/></circle>')
        b.append(f'<rect x="{sx - 34}" y="128" width="68" height="24" rx="6" fill="{t["pill"]}" stroke="{acc[2]}"/>'
                 f'<text x="{sx}" y="144" font-family="{MONO}" font-size="10" fill="{t["text"]}" text-anchor="middle">{lab}</text>')
    b.append(f'<ellipse cx="{gx}" cy="200" rx="34" ry="8" fill="{t["pill"]}" stroke="{acc[1]}"/>'
             f'<path d="M{gx - 34} 200 V226 A34 8 0 0 0 {gx + 34} 226 V200" fill="{t["pill"]}" stroke="{acc[1]}"/>'
             f'<text x="{gx}" y="220" font-family="{MONO}" font-size="9.5" fill="{t["muted"]}" text-anchor="middle">Postgres</text>')
    b.append(chip(526, 194, "Redis", t, None, 9.5) + chip(526, 220, "RabbitMQ", t, None, 9.5))
    return "", "".join(b)


def magnetic(t, s):
    acc = t["acc"]
    rnd = random.Random(8)
    d = '<clipPath id="osc"><rect x="196" y="70" width="190" height="130" rx="8"/></clipPath>'
    b = []
    # sensor coil + field lines
    for i, r_ in enumerate((26, 44, 62)):
        b.append(f'<ellipse cx="100" cy="140" rx="{r_ + 12}" ry="{r_}" fill="none" stroke="{acc[1]}" stroke-opacity=".5">'
                 f'<animate attributeName="stroke-opacity" values=".1;.7;.1" dur="2.4s" begin="{i * .4}s" repeatCount="indefinite"/></ellipse>')
    b.append(f'<rect x="84" y="112" width="32" height="56" rx="8" fill="{t["pill"]}" stroke="url(#acc)" stroke-width="2"/>')
    for i in range(6):
        b.append(f'<line x1="86" y1="{120 + i * 8}" x2="114" y2="{124 + i * 8}" stroke="{acc[2]}" stroke-width="1.5"/>')
    b.append(f'<text x="100" y="226" font-family="{MONO}" font-size="10" fill="{t["muted"]}" text-anchor="middle">B-field sensor</text>')
    # time domain
    b.append(f'<rect x="196" y="70" width="190" height="130" rx="8" fill="{s["screen"]}" stroke="{t["border_hi"]}"/>')
    pts = []
    for i in range(121):
        x = 196 + i * 3.2
        u = i / 120 * 4 * math.pi
        y = 135 - (math.sin(u * 2) * 22 + math.sin(u * 5) * 10 + rnd.uniform(-6, 6))
        pts.append(f"{x:.1f} {y:.1f}")
    b.append(f'<g clip-path="url(#osc)"><path d="M{" L".join(pts)}" fill="none" stroke="{acc[1]}" stroke-width="1.8">'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;-192 0" dur="3s" repeatCount="indefinite"/></path></g>')
    b.append(f'<text x="291" y="226" font-family="{MONO}" font-size="10" fill="{t["muted"]}" text-anchor="middle">time domain</text>')
    b.append(f'<text x="420" y="140" font-family="{MONO}" font-size="12" fill="{acc[2]}" text-anchor="middle">FFT</text>'
             f'<path d="M398 148 H442" stroke="{acc[2]}" stroke-width="2" marker-end=""/><path d="M436 143 L442 148 L436 153" stroke="{acc[2]}" stroke-width="2" fill="none"/>')
    # frequency domain bars
    for i in range(10):
        hmax = 100 if i == 3 else (60 if i == 7 else rnd.uniform(10, 30))
        x = 456 + i * 12
        b.append(f'<rect x="{x}" y="200" width="8" height="0" rx="2" fill="{acc[2] if i in (3, 7) else acc[0]}">'
                 f'<animate attributeName="height" values="0;{hmax:.0f};{hmax * .85:.0f};{hmax:.0f}" dur="2.4s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="200;{200 - hmax:.0f};{200 - hmax * .85:.0f};{200 - hmax:.0f}" dur="2.4s" repeatCount="indefinite"/></rect>')
    b.append(f'<text x="516" y="226" font-family="{MONO}" font-size="10" fill="{t["muted"]}" text-anchor="middle">spectrum · SNR</text>')
    return d, "".join(b)


def mockmate(t, s):
    acc = t["acc"]
    b = []

    def appear(begin):
        return (f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{begin / 9:.3f};{(begin + .4) / 9:.3f};.94;1" dur="9s" repeatCount="indefinite"/>')

    # interviewer bubble
    b.append(f'<g opacity="0">{appear(0.2)}<circle cx="56" cy="78" r="18" fill="{t["pill"]}" stroke="url(#acc)" stroke-width="2"/>'
             f'<text x="56" y="83" font-family="{SANS}" font-size="12" font-weight="700" fill="url(#acc)" text-anchor="middle">AI</text>'
             f'<rect x="84" y="58" width="300" height="44" rx="14" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>'
             f'<text x="100" y="78" font-family="{SANS}" font-size="12.5" fill="{t["text"]}">How would you design a rate limiter</text>'
             f'<text x="100" y="94" font-family="{SANS}" font-size="12.5" fill="{t["text"]}">for a public API?</text></g>')
    # candidate bubble with voice waveform
    b.append(f'<g opacity="0">{appear(2.2)}<rect x="230" y="118" width="300" height="40" rx="14" fill="{acc[0]}" fill-opacity=".18" stroke="{acc[0]}"/>'
             f'<circle cx="552" cy="138" r="18" fill="{t["pill"]}" stroke="{acc[0]}" stroke-width="2"/>'
             f'<path d="M552 128 v12 M546 136 a6 6 0 0 0 12 0 M552 144 v4" stroke="{t["text"]}" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    for i in range(26):
        h = 6 + (i * 37 % 17)
        b.append(f'<rect x="{248 + i * 10}" y="{138 - h / 2}" width="4" height="{h}" rx="2" fill="{acc[0]}">'
                 f'<animate attributeName="height" values="{h};{h * .3:.1f};{h}" dur="{.6 + (i % 5) * .15:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{138 - h / 2};{138 - h * .15:.1f};{138 - h / 2}" dur="{.6 + (i % 5) * .15:.2f}s" repeatCount="indefinite"/></rect>')
    b.append('</g>')
    # feedback card
    b.append(f'<g opacity="0">{appear(4.6)}<rect x="84" y="174" width="300" height="62" rx="14" fill="{t["pill"]}" stroke="{acc[2]}"/>'
             f'<text x="100" y="196" font-family="{MONO}" font-size="11" fill="{acc[2]}">✦ AI feedback</text>')
    for i, (lab, w) in enumerate((("structure", 150), ("clarity", 120), ("depth", 170))):
        y = 206 + i * 10
        b.append(f'<text x="100" y="{y + 6}" font-family="{MONO}" font-size="8.5" fill="{t["muted"]}">{lab}</text>'
                 f'<rect x="160" y="{y}" width="{w}" height="6" rx="3" fill="url(#acc)"/>')
    b.append('</g>')
    # typing dots
    for i in range(3):
        b.append(f'<circle cx="{404 + i * 10}" cy="80" r="3" fill="{t["muted"]}"><animate attributeName="opacity" values=".2;1;.2" dur="1s" begin="{i * .2}s" repeatCount="indefinite"/></circle>')
    return "", "".join(b)


def heart(t, s):
    acc = t["acc"]
    ecg = "M30 150 H120 L132 150 L140 120 L150 182 L160 96 L172 168 L180 150 H260 L272 150 L280 120 L290 182 L300 96 L312 168 L320 150 H350"
    b = [f'<path d="{ecg}" fill="none" stroke="{t["border_hi"]}" stroke-width="2"/>',
         f'<path d="{ecg}" fill="none" stroke="#F85149" stroke-width="2.6" stroke-linejoin="round" pathLength="100" stroke-dasharray="22 100" filter="url(#glow)">'
         f'<animate attributeName="stroke-dashoffset" from="22" to="-100" dur="2.4s" repeatCount="indefinite"/></path>',
         f'<g transform="translate(222 50)"><path d="M0 12 C-18 -8 -36 10 0 34 C36 10 18 -8 0 12 Z" fill="#F85149">'
         f'<animateTransform attributeName="transform" type="scale" values="1;1.15;1;1.08;1" dur="1.2s" repeatCount="indefinite"/></path></g>',
         f'<text x="190" y="226" font-family="{MONO}" font-size="10" fill="{t["muted"]}" text-anchor="middle">health parameters</text>']
    # decision tree
    nodes = {"root": (470, 70, "chol > 240?"), "l": (410, 130, "age > 55?"), "r": (530, 130, "thalach"),
             "ll": (370, 196, "low"), "lr": (450, 196, "high"), "rl": (510, 196, "low"), "rr": (565, 196, "high")}
    edges = [("root", "l"), ("root", "r"), ("l", "ll"), ("l", "lr"), ("r", "rl"), ("r", "rr")]
    hot = {("root", "l"), ("l", "lr")}
    for a_, b_ in edges:
        (x1, y1, _), (x2, y2, _) = nodes[a_], nodes[b_]
        col = acc[2] if (a_, b_) in hot else t["border_hi"]
        b.append(f'<line x1="{x1}" y1="{y1 + 12}" x2="{x2}" y2="{y2 - 12}" stroke="{col}" stroke-width="{2 if (a_, b_) in hot else 1}">'
                 + (f'<animate attributeName="stroke-opacity" values=".3;1;.3" dur="2s" repeatCount="indefinite"/>' if (a_, b_) in hot else "") + '</line>')
    for k, (x, y, lab) in nodes.items():
        leaf = k in ("ll", "lr", "rl", "rr")
        col = ("#F85149" if lab == "high" else acc[2]) if leaf else acc[1]
        w = len(lab) * 6.6 + 16
        b.append(f'<rect x="{x - w / 2:.0f}" y="{y - 12}" width="{w:.0f}" height="24" rx="12" fill="{t["pill"]}" stroke="{col}"/>'
                 f'<text x="{x}" y="{y + 4}" font-family="{MONO}" font-size="10" fill="{t["text"]}" text-anchor="middle">{escape(lab)}</text>')
    b.append(f'<text x="470" y="236" font-family="{MONO}" font-size="10" fill="{t["muted"]}" text-anchor="middle">Decision Tree · F1 0.97</text>')
    return "", "".join(b)


PROJECTS = {
    "hireheaven": ("HireHeaven: AI resume analysis and ATS scoring", "AI RECRUITMENT · MICROSERVICES", hireheaven),
    "farelens": ("FareLens: XGBoost airfare forecasting with SHAP", "PREDICTIVE AI · AVIATION", farelens),
    "npms": ("NPMS: project monitoring dashboard and gateway architecture", "ENTERPRISE · GOVT. SYSTEMS", npms),
    "magnetic": ("Magnetic Analyzer: sensor signal to FFT spectrum", "SCIENTIFIC COMPUTING · FFT", magnetic),
    "mockmate": ("MockMate AI: GenAI mock interviews with feedback", "GENERATIVE AI · EDTECH", mockmate),
    "heart": ("Heart Disease Predictor: ECG and decision tree", "MACHINE LEARNING · HEALTH", heart),
}

if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    for n in THEMES:
        (out / f"about-{n}.svg").write_text(about(n), encoding="utf-8")
        for key, (title, tag, fn) in PROJECTS.items():
            (out / f"proj-{key}-{n}.svg").write_text(banner(n, title, tag, fn), encoding="utf-8")
    print("illustrations built")
