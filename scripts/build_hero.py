"""Build the animated GitHub profile hero banner (assets/hero-dark.svg, assets/hero-light.svg).

Pure SVG + SMIL (no JavaScript), so it animates inside GitHub's README <img> sandbox.
Usage:  python scripts/build_hero.py assets/portrait.txt assets/portrait.txt assets
(portrait.txt comes from scripts/ascii_portrait.py <photo> assets/portrait.txt 72 47 sketch)
Edit NAME / ROLES / INFO / SKILLS below, then re-run to regenerate both SVGs.
"""
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

W, H, R = 1180, 610, 26
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono','DejaVu Sans Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"

NAME = "Sumit Kumar"
ROLES = [
    "Backend Engineer",
    "Java · Spring Boot Developer",
    "Python · FastAPI Engineer",
    "Shipped for DRDO · AAI · NICSI",
    "Open to SWE roles · 2027",
]
INFO = [
    ("location", "Delhi, India"),
    ("education", "B.Tech CSE · GGSIPU · 2027 · CGPA 8.2"),
    ("focus", "Spring Boot · Microservices @ NICSI"),
    ("portfolio", "sumitkumar-website.vercel.app"),
    ("email", "sumitkumar112206@gmail.com"),
]
SKILLS = ["Java", "Spring Boot", "Python", "FastAPI", "TypeScript", "Node.js",
          "React", "PostgreSQL", "Redis", "Docker", "Git", "Linux"]

THEMES = {
    "dark": dict(
        bg="#030712", panel="#0F172A", panel_op=0.62, pill="#111C33",
        border="rgba(255,255,255,0.08)", border_hi="rgba(255,255,255,0.14)",
        text="#F8FAFC", muted="#94A3B8", faint="#475569",
        acc=["#7C3AED", "#22D3EE", "#10B981"],
        ascii=["#67E8F9", "#A78BFA", "#22D3EE", "#6EE7B7"],
        blobs=["#2563EB", "#7C3AED", "#10B981"], blob_op=0.20,
        glow=1.6, glow_op=0.9, shadow="#000000", shadow_op=0.55,
        noise_op=0.06, reflect_op=0.07, scan_op=0.06, particle_op=0.8,
        dots=["#FF5F57", "#FEBC2E", "#28C840"],
    ),
    "light": dict(
        bg="#FFFFFF", panel="#F8FAFC", panel_op=0.85, pill="#FFFFFF",
        border="rgba(15,23,42,0.08)", border_hi="rgba(15,23,42,0.14)",
        text="#0F172A", muted="#475569", faint="#94A3B8",
        acc=["#2563EB", "#06B6D4", "#10B981"],
        ascii=["#2563EB", "#06B6D4", "#2563EB", "#0EA5E9"],
        blobs=["#3B82F6", "#8B5CF6", "#10B981"], blob_op=0.10,
        glow=0.8, glow_op=0.45, shadow="#0F172A", shadow_op=0.10,
        noise_op=0.035, reflect_op=0.55, scan_op=0.05, particle_op=0.5,
        dots=["#FF5F57", "#FEBC2E", "#28C840"],
    ),
}


def rounded_perimeter(w, h, r):
    import math
    return 2 * (w + h) - (8 - 2 * math.pi) * r


def build(theme_name, ascii_lines):
    t = THEMES[theme_name]
    rnd = random.Random(7)
    o = []
    a = o.append

    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
      f'role="img" aria-label="{NAME}: Backend Engineer · Java · Python · SQL">')
    a(f'<title>{NAME}: Backend Engineer</title>')

    # ------------------------------------------------------------------ defs
    a('<defs>')
    a(f'<clipPath id="card"><rect width="{W}" height="{H}" rx="{R}"/></clipPath>')
    acc = t["acc"]
    a(f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="600" y2="0" spreadMethod="reflect">'
      f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;600 0;0 0" dur="10s" repeatCount="indefinite"/>'
      f'</linearGradient>')
    asc = t["ascii"]
    a(f'<linearGradient id="asc" gradientUnits="userSpaceOnUse" x1="40" y1="70" x2="440" y2="520" spreadMethod="reflect">'
      + "".join(f'<stop offset="{i / (len(asc) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(asc))
      + '<animateTransform attributeName="gradientTransform" type="translate" values="0 0;400 450;0 0" dur="9s" repeatCount="indefinite"/>'
      '</linearGradient>')
    a('<linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="0">'
      f'<stop offset="0" stop-color="{acc[0]}" stop-opacity="0"/><stop offset=".5" stop-color="{acc[1]}"/>'
      f'<stop offset="1" stop-color="{acc[2]}" stop-opacity="0"/></linearGradient>')
    a('<linearGradient id="reflect" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="{t["reflect_op"]}"/>'
      '<stop offset=".35" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>')
    a('<linearGradient id="glare" x1="0" y1="0" x2="1" y2="0">'
      '<stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>'
      f'<stop offset=".5" stop-color="#FFFFFF" stop-opacity="{0.06 if theme_name == "dark" else 0.5}"/>'
      '<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>')
    a('<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="{acc[1]}" stop-opacity="0"/>'
      f'<stop offset=".9" stop-color="{acc[1]}" stop-opacity="{t["scan_op"]}"/>'
      f'<stop offset="1" stop-color="{acc[1]}" stop-opacity="{t["scan_op"] * 2.5}"/></linearGradient>')
    for i, c in enumerate(t["blobs"]):
        a(f'<radialGradient id="blob{i}"><stop offset="0" stop-color="{c}" stop-opacity="{t["blob_op"]}"/>'
          f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    a(f'<pattern id="lines" width="4" height="3" patternUnits="userSpaceOnUse">'
      f'<rect width="4" height="1" fill="{t["bg"]}" fill-opacity="{0.45 if theme_name == "dark" else 0.35}"/></pattern>')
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

    # ASCII geometry
    cols = max(len(l) for l in ascii_lines)
    rows = len(ascii_lines)
    ax, ay, aw = 48, 82, 380
    cw = aw / cols
    fs = cw / 0.6
    lh = min(cw / 0.56, 444 / rows)
    step = 0.06
    for i in range(rows):
        a(f'<clipPath id="r{i}"><rect x="{ax}" y="{ay + i * lh - lh:.2f}" width="0" height="{lh + 1:.2f}">'
          f'<animate attributeName="width" from="0" to="{aw + 4}" begin="{0.3 + i * step:.3f}s" dur="0.32s" fill="freeze"/>'
          f'</rect></clipPath>')

    # typing roles timing
    rfs, rcw = 20, 12.0
    seg = []
    tcur = 0.0
    for r in ROLES:
        ty, hold, er, gap = len(r) * 0.055, 1.7, len(r) * 0.025, 0.35
        seg.append((tcur, ty, hold, er, len(r) * rcw))
        tcur += ty + hold + er + gap
    TR = tcur
    for i, (s, ty, hold, er, w) in enumerate(seg):
        kt = [0, s / TR, (s + ty) / TR, (s + ty + hold) / TR, (s + ty + hold + er) / TR, 1]
        kt = ";".join(f"{k:.4f}" for k in kt)
        a(f'<clipPath id="role{i}"><rect x="527" y="222" height="30" width="0">'
          f'<animate attributeName="width" values="0;0;{w:.1f};{w:.1f};0;0" keyTimes="{kt}" dur="{TR:.2f}s" begin="2.2s" repeatCount="indefinite"/>'
          f'</rect></clipPath>')
    a('<clipPath id="who"><rect x="500" y="88" height="24" width="0">'
      '<animate attributeName="width" from="0" to="140" begin="0.4s" dur="0.6s" fill="freeze"/></rect></clipPath>')
    a('<clipPath id="lpanel"><rect x="28" y="28" width="420" height="554" rx="18"/></clipPath>')
    a('<clipPath id="rpanel"><rect x="468" y="28" width="684" height="554" rx="18"/></clipPath>')
    a('</defs>')

    # ------------------------------------------------------------- background
    a('<g clip-path="url(#card)">')
    a(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    blob_pos = [(260, 120, "0 0;90 60;-40 120;0 0", 22), (980, 140, "0 0;-120 80;-40 -30;0 0", 26),
                (700, 560, "0 0;60 -90;-110 -40;0 0", 30)]
    for i, (cx, cy, vals, dur) in enumerate(blob_pos):
        a(f'<circle cx="{cx}" cy="{cy}" r="330" fill="url(#blob{i})">'
          f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}s" repeatCount="indefinite"/></circle>')
    a(f'<rect width="{W}" height="{H}" filter="url(#noise)" opacity="{t["noise_op"]}"/>')
    # particles
    for _ in range(34):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(60, H - 10)
        r_, d, b = rnd.uniform(0.7, 1.8), rnd.uniform(7, 14), rnd.uniform(-14, 0)
        c = rnd.choice(acc)
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r_:.1f}" fill="{c}" opacity="0">'
          f'<animate attributeName="cy" values="{y:.0f};{y - rnd.uniform(60, 140):.0f}" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="0;{t["particle_op"]};0" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

    # ----------------------------------------------------------- left panel
    def glass(x, y, w, h, clip):
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{t["panel"]}" fill-opacity="{t["panel_op"]}" filter="url(#shadow)"/>')
        a(f'<g clip-path="url(#{clip})">')
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#reflect)"/>')
        a(f'<rect x="{x - 260}" y="{y}" width="200" height="{h}" fill="url(#glare)" transform="skewX(-18)">'
          f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{w + 520} 0" keyTimes="0;.6;1" dur="11s" begin="{rnd.uniform(1, 4):.1f}s" repeatCount="indefinite" additive="sum"/></rect>')
        a('</g>')
        a(f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="17.5" fill="none" stroke="{t["border_hi"]}"/>')

    glass(28, 28, 420, 554, "lpanel")
    a(f'<text x="48" y="56" font-family="{MONO}" font-size="12" fill="{t["muted"]}">~/sumit/<tspan fill="{t["text"]}">portrait.ascii</tspan></text>')
    a(f'<text x="428" y="56" font-family="{MONO}" font-size="12" fill="{t["faint"]}" text-anchor="end">{cols}×{rows}</text>')
    a(f'<line x1="28" y1="68" x2="448" y2="68" stroke="{t["border"]}"/>')

    # ASCII portrait
    a('<g clip-path="url(#lpanel)"><g>')
    a('<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="6s" repeatCount="indefinite"/>')
    a(f'<g font-family="{MONO}" font-size="{fs:.2f}" fill="url(#asc)" filter="url(#glow)">')
    for i, line in enumerate(ascii_lines):
        line = line.ljust(cols)
        if not line.strip():
            continue
        a(f'<text x="{ax}" y="{ay + i * lh:.2f}" textLength="{aw}" lengthAdjust="spacingAndGlyphs" '
          f'xml:space="preserve" clip-path="url(#r{i})">{escape(line)}</text>')
    a('</g>')
    a(f'<rect x="{ax}" y="{ay - 10}" width="{aw}" height="{rows * lh + 10:.0f}" fill="url(#lines)"/>')
    # typing cursor that rides the reveal, then rests and blinks
    rv = ";".join(f"{ay + i * lh - lh + 1:.1f}" for i in range(rows))
    a(f'<rect x="{ax}" y="{ay - lh}" width="{cw * 1.2:.1f}" height="{lh:.1f}" fill="{acc[1]}" opacity="0">'
      f'<set attributeName="opacity" to="1" begin="0.3s"/>'
      f'<animate attributeName="x" values="{ax};{ax + aw}" dur="{step}s" begin="0.3s" repeatCount="{rows}"/>'
      f'<animate attributeName="y" values="{rv}" calcMode="discrete" dur="{rows * step:.2f}s" begin="0.3s" fill="freeze"/>'
      f'<set attributeName="opacity" to="0" begin="{0.3 + rows * step:.2f}s"/></rect>')
    a('</g></g>')
    # scanline over portrait
    a(f'<g clip-path="url(#lpanel)"><rect x="28" y="-80" width="420" height="80" fill="url(#scan)">'
      f'<animateTransform attributeName="transform" type="translate" values="0 40;0 700" dur="5s" repeatCount="indefinite"/></rect></g>')

    # social icons (bottom of left panel)
    a(f'<line x1="28" y1="530" x2="448" y2="530" stroke="{t["border"]}"/>')
    icons = [
        # git branch
        lambda: (f'<circle cx="-5" cy="-6" r="2.4"/><circle cx="-5" cy="6" r="2.4"/><circle cx="5" cy="-2" r="2.4"/>'
                 f'<path d="M-5 -3.6V3.6M5 0.4c0 4-10 1-10 3.2"/>'),
        # linkedin
        lambda: (f'<rect x="-8" y="-8" width="16" height="16" rx="3.5"/>'
                 f'<path d="M-4 -1.5V4.5M-4 -4.2V-4M0 4.5V-1.5M0 1c0-3 4.5-3 4.5 0v3.5"/>'),
        # X
        lambda: '<path d="M-6.5 -7L6.5 7M6.5 -7L-6.5 7"/>',
        # globe
        lambda: (f'<circle r="7.5"/><ellipse rx="3.2" ry="7.5"/><path d="M-7.5 0H7.5"/>'),
        # mail
        lambda: '<rect x="-8" y="-6" width="16" height="12" rx="2.5"/><path d="M-7.5 -5L0 1L7.5 -5"/>',
    ]
    labels = ["github", "linkedin", "x", "web", "mail"]
    n = len(icons)
    gapx = 64
    sx = 238 - gapx * (n - 1) / 2
    for i, ic in enumerate(icons):
        cx = sx + i * gapx
        a(f'<g transform="translate({cx:.0f} 556)">')
        a(f'<rect x="-17" y="-17" width="34" height="34" rx="10" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
        a(f'<rect x="-17" y="-17" width="34" height="34" rx="10" fill="none" stroke="url(#acc)" stroke-width="1.5" opacity="0">'
          f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.1;.25;1" dur="6s" begin="{4 + i * 0.35:.2f}s" repeatCount="indefinite"/></rect>')
        a(f'<g fill="none" stroke="{t["text"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" opacity=".85">{ic()}</g>')
        a('</g>')

    # ---------------------------------------------------------- terminal
    glass(468, 28, 684, 554, "rpanel")
    for i, c in enumerate(t["dots"]):
        a(f'<circle cx="{494 + i * 20}" cy="48" r="6" fill="{c}" opacity=".9"/>')
    a(f'<text x="810" y="52" font-family="{MONO}" font-size="12" fill="{t["muted"]}" text-anchor="middle">sumit@delhi: ~/profile — zsh</text>')
    a(f'<line x1="468" y1="68" x2="1152" y2="68" stroke="{t["border"]}"/>')

    def reveal(begin, dy=10):
        return (f'<animate attributeName="opacity" from="0" to="1" begin="{begin:.2f}s" dur=".6s" fill="freeze"/>'
                f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" begin="{begin:.2f}s" dur=".6s" fill="freeze"/>')

    # $ whoami
    a(f'<text x="500" y="106" font-family="{MONO}" font-size="16" fill="{t["text"]}" clip-path="url(#who)">'
      f'<tspan fill="{acc[2]}">❯</tspan> <tspan fill="{acc[1]}">whoami</tspan></text>')

    a(f'<g opacity="0">{reveal(1.0)}<text x="500" y="152" font-family="{SANS}" font-size="26" fill="{t["muted"]}">Hi 👋</text></g>')
    a(f'<g opacity="0">{reveal(1.3)}<text x="498" y="200" font-family="{SANS}" font-size="44" font-weight="700" '
      f'letter-spacing="-1" fill="{t["text"]}">I’m <tspan fill="url(#acc)">{NAME}</tspan></text></g>')

    # typed roles
    a(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="1.9s" dur=".3s" fill="freeze"/>')
    a(f'<text x="500" y="244" font-family="{MONO}" font-size="{rfs}" fill="{acc[2]}">❯</text>')
    for i, r in enumerate(ROLES):
        a(f'<text x="527" y="244" font-family="{MONO}" font-size="{rfs}" fill="{t["text"]}" textLength="{len(r) * rcw:.0f}" '
          f'lengthAdjust="spacingAndGlyphs" clip-path="url(#role{i})">{escape(r)}</text>')
    vals, kts = [], []
    for s, ty, hold, er, w in seg:
        vals += [527, 527, 527 + w, 527 + w, 527]
        kts += [s, s, s + ty, s + ty + hold, s + ty + hold + er]
    vals.append(527)
    kts.append(TR)
    kts[0] = 0
    pairs = sorted(zip(kts, vals), key=lambda p: p[0])
    a(f'<rect x="527" y="226" width="11" height="23" fill="{acc[1]}">'
      f'<animate attributeName="x" values="{";".join(f"{v:.1f}" for _, v in pairs)}" '
      f'keyTimes="{";".join(f"{k / TR:.4f}" for k, _ in pairs)}" dur="{TR:.2f}s" begin="2.2s" repeatCount="indefinite"/>'
      f'<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    a('</g>')

    # divider
    a(f'<rect x="500" y="270" width="0" height="1" fill="url(#acc)" opacity=".7">'
      f'<animate attributeName="width" from="0" to="620" begin="2.2s" dur="1s" fill="freeze"/></rect>')

    # info rows
    for i, (k, v) in enumerate(INFO):
        y = 302 + i * 27
        a(f'<g opacity="0">{reveal(2.5 + i * 0.22, 6)}'
          f'<text x="500" y="{y}" font-family="{MONO}" font-size="14"><tspan fill="{acc[1]}">→</tspan> '
          f'<tspan fill="{t["muted"]}">{k}</tspan></text>'
          f'<text x="640" y="{y}" font-family="{SANS}" font-size="15" fill="{t["text"]}">{escape(v)}</text></g>')

    # skills
    a(f'<g opacity="0">{reveal(3.7, 6)}<text x="500" y="444" font-family="{MONO}" font-size="13" fill="{t["faint"]}">// tech stack</text></g>')
    px, py = 500, 456
    for i, s in enumerate(SKILLS):
        w = len(s) * 7.7 + 30
        if px + w > 1124:
            px, py = 500, py + 39
        b = 3.9 + i * 0.07
        a(f'<g opacity="0">{reveal(b, 6)}')
        a(f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="30" rx="15" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
        a(f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="30" rx="15" fill="none" stroke="url(#acc)" stroke-width="2" filter="url(#soft)" opacity="0">'
          f'<animate attributeName="opacity" values="0;.9;0;0" keyTimes="0;.06;.16;1" dur="8s" begin="{5 + i * 0.45:.2f}s" repeatCount="indefinite"/></rect>')
        a(f'<rect x="{px:.1f}" y="{py}" width="{w:.1f}" height="30" rx="15" fill="none" stroke="url(#acc)" stroke-width="1" opacity="0">'
          f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.06;.16;1" dur="8s" begin="{5 + i * 0.45:.2f}s" repeatCount="indefinite"/></rect>')
        a(f'<circle cx="{px + 14:.1f}" cy="{py + 15}" r="2.5" fill="url(#acc)"/>')
        a(f'<text x="{px + 22 + (w - 30) / 2:.1f}" y="{py + 20}" font-family="{SANS}" font-size="13" font-weight="500" '
          f'fill="{t["text"]}" text-anchor="middle">{escape(s)}</text></g>')
        px += w + 9

    # prompt + blinking cursor
    a(f'<g opacity="0">{reveal(4.8, 4)}<text x="500" y="562" font-family="{MONO}" font-size="14" fill="{t["muted"]}">'
      f'<tspan fill="{acc[2]}">❯</tspan> status: <tspan fill="{acc[2]}">● online</tspan> · open to SWE roles</text>'
      f'<rect x="806" y="549" width="9" height="17" fill="{acc[1]}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect></g>')

    # global scanline
    a(f'<rect x="0" y="-140" width="{W}" height="140" fill="url(#scan)" opacity=".7">'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {H + 140}" dur="7s" repeatCount="indefinite"/></rect>')
    a('</g>')

    # card border + shimmer
    per = rounded_perimeter(W - 1, H - 1, R)
    a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="{t["border_hi"]}"/>')
    a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="url(#acc)" stroke-width="1.6" '
      f'stroke-linecap="round" stroke-dasharray="260 {per - 260:.0f}">'
      f'<animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="8s" repeatCount="indefinite"/></rect>')
    pt = rounded_perimeter(683, 553, 18)
    a(f'<rect x="468.5" y="28.5" width="683" height="553" rx="18" fill="none" stroke="url(#acc)" stroke-width="1" opacity=".7" '
      f'stroke-dasharray="140 {pt - 140:.0f}">'
      f'<animate attributeName="stroke-dashoffset" from="0" to="{pt:.0f}" dur="10s" repeatCount="indefinite"/></rect>')

    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    dark_txt, light_txt, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    for name, src in (("dark", dark_txt), ("light", light_txt)):
        lines = Path(src).read_text().splitlines()
        svg = build(name, lines)
        (out / f"hero-{name}.svg").write_text(svg, encoding="utf-8")
        print(name, len(svg) // 1024, "KB")
