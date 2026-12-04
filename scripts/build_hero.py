"""Build the animated GitHub profile hero banner: assets/hero-dark.svg + assets/hero-light.svg

Pure SVG + SMIL (no JavaScript) so it animates inside GitHub's README <img> sandbox.

Story of the left panel ("identity scan"):
  0.3s  your ASCII portrait types itself in, line by line
  3.6s  a scan beam sweeps down and "decodes" the ASCII into your real photo
  4.8s  face lock brackets + "verified" chip appear
  loop  every 8s the photo glitches back to ASCII for a split second

Inputs come from:  python scripts/prepare_portrait.py <photo.png> assets
Build:             python scripts/build_hero.py assets
Edit NAME / ROLES / INFO / SKILLS below and re-run to update both SVGs.
"""
import base64
import math
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

W, H, R = 1000, 620, 24
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono','DejaVu Sans Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"

NAME = "Sumit Kumar"
ROLES = [
    "Full-Stack Developer",
    "AI · GenAI · Agentic AI Engineer",
    "Spring Boot · Node · Next.js",
    "DSA in C++ · 640+ solved",
    "Ex-Intern @ DRDO · AAI · NICSI",
]
INFO = [
    ("location", "Delhi, India"),
    ("education", "B.Tech CSE · GGSIPU · 2027"),
    ("focus", "Full-Stack + AI Engineering"),
    ("interned", "DRDO · AAI · MeitY-NICSI"),
    ("status", "Open to SWE / AI roles · 2027"),
]
SKILLS = ["Java", "Spring Boot", "Node.js", "React", "Next.js", "Python",
          "FastAPI", "GenAI", "Agentic AI", "PostgreSQL", "Docker", "C++"]

# Design system: GitHub dark #0D1117 · emerald #00FF9C · blue #2F81F7
THEMES = {
    "dark": dict(
        bg="#0D1117", panel="#161B22", panel_op=0.72, pill="#1C2330",
        border="rgba(240,246,252,0.08)", border_hi="rgba(240,246,252,0.14)",
        text="#E6EDF3", muted="#8B949E", faint="#6E7681",
        acc=["#2F81F7", "#22D3EE", "#00FF9C"],
        ascii=["#00FF9C", "#2F81F7", "#22D3EE", "#00FF9C"],
        blobs=["#2F81F7", "#00FF9C", "#1F6FEB"], blob_op=0.13,
        glow=1.4, glow_op=0.9, shadow="#000000", shadow_op=0.55,
        noise_op=0.06, reflect_op=0.07, glare_op=0.06, scan_op=0.06, particle_op=0.8,
        lines_op=0.22, vignette_op=0.55,
    ),
    "light": dict(
        bg="#FFFFFF", panel="#F6F8FA", panel_op=0.85, pill="#FFFFFF",
        border="rgba(31,35,40,0.08)", border_hi="rgba(31,35,40,0.15)",
        text="#1F2328", muted="#59636E", faint="#8C959F",
        acc=["#0969DA", "#0598BC", "#1A7F37"],
        ascii=["#0969DA", "#0598BC", "#1A7F37", "#0969DA"],
        blobs=["#0969DA", "#2DA44E", "#54AEFF"], blob_op=0.09,
        glow=0.7, glow_op=0.4, shadow="#0F172A", shadow_op=0.10,
        noise_op=0.035, reflect_op=0.55, glare_op=0.5, scan_op=0.05, particle_op=0.5,
        lines_op=0.10, vignette_op=0.35,
    ),
}

# left panel / photo geometry
LX, LY, LW, LH = 20, 20, 380, 580
PX, PY, PW, PH = 36, 70, 348, 440
# right panel
TX, TY, TW, TH = 416, 20, 564, 580
X0 = TX + 28

T_ASCII = 0.3       # ascii typing starts
T_WIPE = 3.6        # scan beam starts decoding into the photo
D_WIPE = 1.3
T_LOCK = T_WIPE + D_WIPE
GLITCH_EVERY = 8


def rperim(w, h, r):
    return 2 * (w + h) - (8 - 2 * math.pi) * r


def build(theme_name, ascii_lines, photo_b64):
    t = THEMES[theme_name]
    acc = t["acc"]
    rnd = random.Random(7)
    o = []
    a = o.append

    a(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" '
      f'width="{W}" height="{H}" role="img" aria-label="{NAME}: Full-Stack and AI Engineer">')
    a(f'<title>{NAME}: Full-Stack &amp; AI Engineer</title>')

    # ------------------------------------------------------------------ defs
    a('<defs>')
    a(f'<clipPath id="card"><rect width="{W}" height="{H}" rx="{R}"/></clipPath>')
    a(f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="520" y2="0" spreadMethod="reflect">'
      f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;520 0;0 0" dur="10s" repeatCount="indefinite"/>'
      f'</linearGradient>')
    asc = t["ascii"]
    a(f'<linearGradient id="asc" gradientUnits="userSpaceOnUse" x1="{PX}" y1="{PY}" x2="{PX + PW}" y2="{PY + PH}" spreadMethod="reflect">'
      + "".join(f'<stop offset="{i / (len(asc) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(asc))
      + f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;{PW} {PH};0 0" dur="9s" repeatCount="indefinite"/>'
      '</linearGradient>')
    a('<linearGradient id="reflect" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="{t["reflect_op"]}"/>'
      '<stop offset=".35" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>')
    a('<linearGradient id="glare" x1="0" y1="0" x2="1" y2="0">'
      '<stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>'
      f'<stop offset=".5" stop-color="#FFFFFF" stop-opacity="{t["glare_op"]}"/>'
      '<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>')
    a('<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="{acc[1]}" stop-opacity="0"/>'
      f'<stop offset=".9" stop-color="{acc[1]}" stop-opacity="{t["scan_op"]}"/>'
      f'<stop offset="1" stop-color="{acc[1]}" stop-opacity="{t["scan_op"] * 2.5}"/></linearGradient>')
    a('<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="{acc[1]}" stop-opacity="0"/>'
      f'<stop offset=".8" stop-color="{acc[1]}" stop-opacity=".35"/>'
      f'<stop offset="1" stop-color="#FFFFFF" stop-opacity=".95"/></linearGradient>')
    a(f'<radialGradient id="vig" cx="50%" cy="42%" r="75%"><stop offset=".55" stop-color="{t["bg"]}" stop-opacity="0"/>'
      f'<stop offset="1" stop-color="{t["bg"]}" stop-opacity="{t["vignette_op"]}"/></radialGradient>')
    for i, c in enumerate(t["blobs"]):
        a(f'<radialGradient id="blob{i}"><stop offset="0" stop-color="{c}" stop-opacity="{t["blob_op"]}"/>'
          f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    a(f'<pattern id="lines" width="4" height="3" patternUnits="userSpaceOnUse">'
      f'<rect width="4" height="1" fill="#000" fill-opacity="{t["lines_op"]}"/></pattern>')
    a('<filter id="noise" x="0" y="0" width="100%" height="100%">'
      '<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
      '<feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.2 -.35"/></filter>')
    a(f'<filter id="glow" x="-10%" y="-10%" width="120%" height="120%">'
      f'<feGaussianBlur stdDeviation="{t["glow"]}" result="b"/>'
      f'<feComponentTransfer in="b" result="b2"><feFuncA type="linear" slope="{t["glow_op"]}"/></feComponentTransfer>'
      '<feMerge><feMergeNode in="b2"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    a('<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>')
    a(f'<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%">'
      f'<feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="{t["shadow"]}" flood-opacity="{t["shadow_op"]}"/></filter>')

    # ASCII geometry (same crop as the photo, so glyphs sit on the face)
    cols = max(len(l) for l in ascii_lines)
    rows = len(ascii_lines)
    cw, lh = PW / cols, PH / rows
    fs = cw / 0.6
    step = 0.06
    for i in range(rows):
        a(f'<clipPath id="r{i}"><rect x="{PX}" y="{PY + i * lh:.2f}" width="0" height="{lh + 0.6:.2f}">'
          f'<animate attributeName="width" from="0" to="{PW}" begin="{T_ASCII + i * step:.3f}s" dur="0.32s" fill="freeze"/>'
          f'</rect></clipPath>')
    a(f'<g id="ascii" font-family="{MONO}" font-size="{fs:.2f}" fill="url(#asc)">')
    for i, line in enumerate(ascii_lines):
        line = line.ljust(cols)
        if line.strip():
            a(f'<text x="{PX}" y="{PY + (i + 0.82) * lh:.2f}" textLength="{PW}" lengthAdjust="spacingAndGlyphs" '
              f'xml:space="preserve" clip-path="url(#r{i})">{escape(line)}</text>')
    a('</g>')
    # photo area clip, decode wipe (photo shows above the beam, ascii below it)
    a(f'<clipPath id="ph"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="12"/></clipPath>')
    a(f'<clipPath id="wipe"><rect x="{PX}" y="{PY}" width="{PW}" height="0">'
      f'<animate attributeName="height" from="0" to="{PH}" begin="{T_WIPE}s" dur="{D_WIPE}s" fill="freeze"/></rect></clipPath>')
    a(f'<clipPath id="unwipe"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}">'
      f'<animate attributeName="y" from="{PY}" to="{PY + PH}" begin="{T_WIPE}s" dur="{D_WIPE}s" fill="freeze"/></rect></clipPath>')

    # typing roles timing
    rfs = 19
    rcw = rfs * 0.6
    seg, tcur = [], 0.0
    for r in ROLES:
        ty, hold, er, gap = len(r) * 0.055, 1.7, len(r) * 0.025, 0.35
        seg.append((tcur, ty, hold, er, len(r) * rcw))
        tcur += ty + hold + er + gap
    TR = tcur
    RX, RY = X0 + 26, 230
    for i, (s, ty, hold, er, w) in enumerate(seg):
        kt = ";".join(f"{k:.4f}" for k in [0, s / TR, (s + ty) / TR, (s + ty + hold) / TR, (s + ty + hold + er) / TR, 1])
        a(f'<clipPath id="role{i}"><rect x="{RX}" y="{RY - 21}" height="30" width="0">'
          f'<animate attributeName="width" values="0;0;{w:.1f};{w:.1f};0;0" keyTimes="{kt}" dur="{TR:.2f}s" begin="2.2s" repeatCount="indefinite"/>'
          f'</rect></clipPath>')
    a(f'<clipPath id="who"><rect x="{X0}" y="80" height="26" width="0">'
      '<animate attributeName="width" from="0" to="150" begin="0.4s" dur="0.6s" fill="freeze"/></rect></clipPath>')
    a(f'<clipPath id="lpanel"><rect x="{LX}" y="{LY}" width="{LW}" height="{LH}" rx="18"/></clipPath>')
    a(f'<clipPath id="rpanel"><rect x="{TX}" y="{TY}" width="{TW}" height="{TH}" rx="18"/></clipPath>')
    a('</defs>')

    # ------------------------------------------------------------- background
    a('<g clip-path="url(#card)">')
    a(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    for i, (cx, cy, vals, dur) in enumerate([(200, 110, "0 0;90 60;-40 120;0 0", 22),
                                             (840, 120, "0 0;-120 80;-40 -30;0 0", 26),
                                             (600, 580, "0 0;60 -90;-110 -40;0 0", 30)]):
        a(f'<circle cx="{cx}" cy="{cy}" r="300" fill="url(#blob{i})">'
          f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}s" repeatCount="indefinite"/></circle>')
    a(f'<rect width="{W}" height="{H}" filter="url(#noise)" opacity="{t["noise_op"]}"/>')
    for _ in range(30):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(60, H - 10)
        r_, d, b = rnd.uniform(0.7, 1.8), rnd.uniform(7, 14), rnd.uniform(-14, 0)
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r_:.1f}" fill="{rnd.choice(acc)}" opacity="0">'
          f'<animate attributeName="cy" values="{y:.0f};{y - rnd.uniform(60, 140):.0f}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="0;{t["particle_op"]};0" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

    def glass(x, y, w, h, clip):
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{t["panel"]}" fill-opacity="{t["panel_op"]}" filter="url(#shadow)"/>')
        a(f'<g clip-path="url(#{clip})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#reflect)"/>')
        a(f'<rect x="{x - 260}" y="{y}" width="200" height="{h}" fill="url(#glare)" transform="skewX(-18)">'
          f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{w + 520} 0" keyTimes="0;.6;1" '
          f'dur="11s" begin="{rnd.uniform(1, 4):.1f}s" repeatCount="indefinite" additive="sum"/></rect></g>')
        a(f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{t["border_hi"]}"/>')

    def reveal(begin, dy=10):
        return (f'<animate attributeName="opacity" from="0" to="1" begin="{begin:.2f}s" dur=".6s" fill="freeze"/>'
                f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" begin="{begin:.2f}s" dur=".6s" fill="freeze"/>')

    # =========================================================== LEFT: identity scan
    glass(LX, LY, LW, LH, "lpanel")
    a(f'<text x="{PX}" y="48" font-family="{MONO}" font-size="13" fill="{t["muted"]}">~/sumit/<tspan fill="{t["text"]}">identity.scan</tspan></text>')
    # status text: decoding... -> verified
    a(f'<g font-family="{MONO}" font-size="12" text-anchor="end">'
      f'<text x="{PX + PW}" y="48" fill="{acc[1]}">decoding…<set attributeName="opacity" to="0" begin="{T_LOCK}s"/>'
      f'<animate attributeName="fill-opacity" values="1;.3;1" dur=".8s" repeatCount="indefinite"/></text>'
      f'<text x="{PX + PW}" y="48" fill="{acc[2]}" opacity="0">● verified<set attributeName="opacity" to="1" begin="{T_LOCK}s"/></text></g>')
    a(f'<line x1="{LX}" y1="60" x2="{LX + LW}" y2="60" stroke="{t["border"]}"/>')
    a(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="12" fill="{t["bg"]}" fill-opacity=".35" stroke="{t["border"]}"/>')

    a('<g clip-path="url(#ph)">')
    # floating wrapper
    a('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="6s" repeatCount="indefinite"/>')
    # ASCII (until the beam passes)
    a(f'<g clip-path="url(#unwipe)" filter="url(#glow)"><use href="#ascii" xlink:href="#ascii"/></g>')
    # real photo (above the beam), with glitch jitter loop
    a(f'<g clip-path="url(#wipe)"><g>'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;-7 0;6 0;-3 0;0 0" '
      f'keyTimes="0;.88;.9;.92;.95;1" dur="{GLITCH_EVERY}s" begin="{T_LOCK + 2}s" repeatCount="indefinite"/>'
      f'<image x="{PX}" y="{PY}" width="{PW}" height="{PH}" preserveAspectRatio="xMidYMid slice" '
      f'href="data:image/jpeg;base64,{photo_b64}"/>'
      f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="url(#vig)"/>'
      f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="url(#lines)"/></g></g>')
    # glitch: ascii flashes back over the photo + colour slices
    a(f'<g opacity="0" filter="url(#glow)"><use href="#ascii" xlink:href="#ascii"/>'
      f'<animate attributeName="opacity" values="0;0;.95;.1;.9;0" keyTimes="0;.88;.9;.92;.94;1" dur="{GLITCH_EVERY}s" '
      f'begin="{T_LOCK + 2}s" repeatCount="indefinite"/></g>')
    for gy, gh, col, dx in [(PY + 120, 14, acc[1], 10), (PY + 230, 8, acc[0], -12), (PY + 330, 18, acc[2], 8)]:
        a(f'<rect x="{PX}" y="{gy}" width="{PW}" height="{gh}" fill="{col}" opacity="0">'
          f'<animate attributeName="opacity" values="0;0;.45;0;.3;0" keyTimes="0;.88;.9;.92;.94;1" dur="{GLITCH_EVERY}s" '
          f'begin="{T_LOCK + 2}s" repeatCount="indefinite"/>'
          f'<animate attributeName="x" values="{PX};{PX};{PX + dx};{PX - dx};{PX}" keyTimes="0;.88;.9;.93;1" dur="{GLITCH_EVERY}s" '
          f'begin="{T_LOCK + 2}s" repeatCount="indefinite"/></rect>')
    a('</g>')
    # decode beam
    a(f'<rect x="{PX}" y="{PY - 60}" width="{PW}" height="60" fill="url(#beam)" opacity="0">'
      f'<set attributeName="opacity" to="1" begin="{T_WIPE}s"/>'
      f'<animate attributeName="y" from="{PY - 60}" to="{PY + PH - 60}" begin="{T_WIPE}s" dur="{D_WIPE}s" fill="freeze"/>'
      f'<set attributeName="opacity" to="0" begin="{T_LOCK}s"/></rect>')
    # ambient scanline after decode
    a(f'<rect x="{PX}" y="{PY - 70}" width="{PW}" height="70" fill="url(#scan)" opacity="0">'
      f'<set attributeName="opacity" to="1" begin="{T_LOCK}s"/>'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {PH + 70}" dur="4.5s" begin="{T_LOCK}s" repeatCount="indefinite"/></rect>')
    a('</g>')  # ph clip

    # face lock brackets (face sits ~x 160-268, y 125-295 in panel coords)
    fx0, fy0, fx1, fy1, L = 134, 94, 296, 302, 18
    a(f'<g opacity="0" fill="none" stroke="{acc[2]}" stroke-width="2" stroke-linecap="round">'
      f'<animate attributeName="opacity" values="0;1;.4;1" keyTimes="0;.2;.6;1" begin="{T_LOCK}s" dur=".9s" fill="freeze"/>'
      f'<path d="M{fx0} {fy0 + L}V{fy0}H{fx0 + L}M{fx1 - L} {fy0}H{fx1}V{fy0 + L}M{fx1} {fy1 - L}V{fy1}H{fx1 - L}M{fx0 + L} {fy1}H{fx0}V{fy1 - L}"/>'
      f'<animate attributeName="stroke-opacity" values="1;.35;1" dur="2.4s" begin="{T_LOCK + 1}s" repeatCount="indefinite"/></g>')
    a(f'<g opacity="0">{reveal(T_LOCK + 0.2, 4)}'
      f'<text x="{fx0}" y="{fy0 - 8}" font-family="{MONO}" font-size="11" fill="{acc[2]}">match 99.7%</text></g>')
    # verified chip at the bottom of the photo
    cx0, cy0 = PX + 14, PY + PH - 48
    a(f'<g opacity="0">{reveal(T_LOCK + 0.4, 8)}'
      f'<rect x="{cx0}" y="{cy0}" width="{PW - 28}" height="34" rx="10" fill="{t["panel"]}" fill-opacity=".78" stroke="{t["border_hi"]}"/>'
      f'<circle cx="{cx0 + 18}" cy="{cy0 + 17}" r="4" fill="{acc[2]}"><animate attributeName="r" values="4;6;4" dur="1.6s" repeatCount="indefinite"/></circle>'
      f'<text x="{cx0 + 32}" y="{cy0 + 22}" font-family="{MONO}" font-size="13" fill="{t["text"]}">sumit.kumar '
      f'<tspan fill="{t["muted"]}">· full-stack · AI</tspan></text></g>')

    # social icons
    a(f'<line x1="{LX}" y1="526" x2="{LX + LW}" y2="526" stroke="{t["border"]}"/>')
    icons = [
        '<circle cx="-5" cy="-6" r="2.4"/><circle cx="-5" cy="6" r="2.4"/><circle cx="5" cy="-2" r="2.4"/><path d="M-5 -3.6V3.6M5 0.4c0 4-10 1-10 3.2"/>',
        '<rect x="-8" y="-8" width="16" height="16" rx="3.5"/><path d="M-4 -1.5V4.5M-4 -4.2V-4M0 4.5V-1.5M0 1c0-3 4.5-3 4.5 0v3.5"/>',
        '<path d="M-6.5 -7L6.5 7M6.5 -7L-6.5 7"/>',
        '<circle r="7.5"/><ellipse rx="3.2" ry="7.5"/><path d="M-7.5 0H7.5"/>',
        '<rect x="-8" y="-6" width="16" height="12" rx="2.5"/><path d="M-7.5 -5L0 1L7.5 -5"/>',
    ]
    gapx = 64
    sx = LX + LW / 2 - gapx * (len(icons) - 1) / 2
    for i, ic in enumerate(icons):
        a(f'<g transform="translate({sx + i * gapx:.0f} 563)">'
          f'<rect x="-18" y="-18" width="36" height="36" rx="11" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>'
          f'<rect x="-18" y="-18" width="36" height="36" rx="11" fill="none" stroke="url(#acc)" stroke-width="1.5" opacity="0">'
          f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.1;.25;1" dur="6s" begin="{5 + i * 0.35:.2f}s" repeatCount="indefinite"/></rect>'
          f'<g fill="none" stroke="{t["text"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" opacity=".85">{ic}</g></g>')

    # =========================================================== RIGHT: terminal
    glass(TX, TY, TW, TH, "rpanel")
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        a(f'<circle cx="{TX + 24 + i * 20}" cy="40" r="6" fill="{c}" opacity=".9"/>')
    a(f'<text x="{TX + TW / 2 + 30}" y="44" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}" text-anchor="middle">sumit@delhi: ~/profile — zsh</text>')
    a(f'<line x1="{TX}" y1="60" x2="{TX + TW}" y2="60" stroke="{t["border"]}"/>')

    a(f'<text x="{X0}" y="99" font-family="{MONO}" font-size="17" clip-path="url(#who)">'
      f'<tspan fill="{acc[2]}">❯</tspan> <tspan fill="{acc[1]}">whoami</tspan></text>')
    a(f'<g opacity="0">{reveal(1.0)}<text x="{X0}" y="142" font-family="{SANS}" font-size="26" fill="{t["muted"]}">Hi 👋</text></g>')
    a(f'<g opacity="0">{reveal(1.3)}<text x="{X0 - 2}" y="192" font-family="{SANS}" font-size="46" font-weight="700" '
      f'letter-spacing="-1.2" fill="{t["text"]}">I’m <tspan fill="url(#acc)">{NAME}</tspan></text></g>')

    # typed roles
    a('<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="1.9s" dur=".3s" fill="freeze"/>')
    a(f'<text x="{X0}" y="{RY}" font-family="{MONO}" font-size="{rfs}" fill="{acc[2]}">❯</text>')
    for i, r in enumerate(ROLES):
        a(f'<text x="{RX}" y="{RY}" font-family="{MONO}" font-size="{rfs}" fill="{t["text"]}" textLength="{len(r) * rcw:.0f}" '
          f'lengthAdjust="spacingAndGlyphs" clip-path="url(#role{i})">{escape(r)}</text>')
    pairs = []
    for s, ty, hold, er, w in seg:
        pairs += [(s, RX), (s + ty, RX + w), (s + ty + hold, RX + w), (s + ty + hold + er, RX)]
    pairs = [(0, RX)] + pairs + [(TR, RX)]
    a(f'<rect x="{RX}" y="{RY - 18}" width="11" height="22" fill="{acc[1]}">'
      f'<animate attributeName="x" values="{";".join(f"{v:.1f}" for _, v in pairs)}" '
      f'keyTimes="{";".join(f"{k / TR:.4f}" for k, _ in pairs)}" dur="{TR:.2f}s" begin="2.2s" repeatCount="indefinite"/>'
      f'<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    a('</g>')

    a(f'<rect x="{X0}" y="254" width="0" height="1" fill="url(#acc)" opacity=".7">'
      f'<animate attributeName="width" from="0" to="{TW - 56}" begin="2.2s" dur="1s" fill="freeze"/></rect>')

    for i, (k, v) in enumerate(INFO):
        y = 286 + i * 28
        a(f'<g opacity="0">{reveal(2.5 + i * 0.22, 6)}'
          f'<text x="{X0}" y="{y}" font-family="{MONO}" font-size="14.5"><tspan fill="{acc[1]}">→</tspan> '
          f'<tspan fill="{t["muted"]}">{k}</tspan></text>'
          f'<text x="{X0 + 122}" y="{y}" font-family="{SANS}" font-size="16" fill="{t["text"]}">{escape(v)}</text></g>')

    a(f'<g opacity="0">{reveal(3.7, 6)}<text x="{X0}" y="440" font-family="{MONO}" font-size="13" fill="{t["faint"]}">// tech stack</text></g>')
    px, py = X0, 452
    for i, s in enumerate(SKILLS):
        w = len(s) * 8.0 + 34
        if px + w > TX + TW - 24:
            px, py = X0, py + 38
        b = 3.9 + i * 0.07
        a(f'<g opacity="0">{reveal(b, 6)}'
          f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="30" rx="15" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
        for sw, flt in ((2, ' filter="url(#soft)"'), (1, "")):
            a(f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="30" rx="15" fill="none" stroke="url(#acc)" stroke-width="{sw}"{flt} opacity="0">'
              f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.06;.16;1" dur="8s" begin="{5 + i * 0.45:.2f}s" repeatCount="indefinite"/></rect>')
        a(f'<circle cx="{px + 15:.1f}" cy="{py + 15}" r="2.6" fill="url(#acc)"/>'
          f'<text x="{px + 24 + (w - 34) / 2:.1f}" y="{py + 20}" font-family="{SANS}" font-size="14" font-weight="500" '
          f'fill="{t["text"]}" text-anchor="middle">{escape(s)}</text></g>')
        px += w + 8

    a(f'<g opacity="0">{reveal(4.8, 4)}<text x="{X0}" y="{TY + TH - 18}" font-family="{MONO}" font-size="14.5" fill="{t["muted"]}">'
      f'<tspan fill="{acc[2]}">❯</tspan> echo <tspan fill="{t["text"]}">"Let\'s build cool"</tspan></text>'
      f'<rect x="{X0 + 228}" y="{TY + TH - 32}" width="9" height="18" fill="{acc[1]}">'
      f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')

    a(f'<rect x="0" y="-140" width="{W}" height="140" fill="url(#scan)" opacity=".6">'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {H + 140}" dur="7s" repeatCount="indefinite"/></rect>')
    a('</g>')

    per = rperim(W - 1, H - 1, R)
    a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="{t["border_hi"]}"/>')
    a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="url(#acc)" stroke-width="1.6" '
      f'stroke-linecap="round" stroke-dasharray="240 {per - 240:.0f}">'
      f'<animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="8s" repeatCount="indefinite"/></rect>')
    for (x, y, w, h, d, sgn) in ((TX, TY, TW, TH, 10, 1), (LX, LY, LW, LH, 12, -1)):
        pt = rperim(w - 1, h - 1, 18)
        a(f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="18" fill="none" stroke="url(#acc)" stroke-width="1" opacity=".7" '
          f'stroke-dasharray="130 {pt - 130:.0f}">'
          f'<animate attributeName="stroke-dashoffset" from="0" to="{sgn * pt:.0f}" dur="{d}s" repeatCount="indefinite"/></rect>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    assets = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    lines = (assets / "portrait.txt").read_text().splitlines()
    photo = base64.b64encode((assets / "photo.jpg").read_bytes()).decode()
    for name in THEMES:
        svg = build(name, lines, photo)
        (assets / f"hero-{name}.svg").write_text(svg, encoding="utf-8")
        print(f"hero-{name}.svg", len(svg) // 1024, "KB")
