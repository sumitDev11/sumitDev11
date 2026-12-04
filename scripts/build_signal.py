"""Build the "career spectrum analyzer": assets/signal-dark.svg + assets/signal-light.svg

The idea: Sumit's career started on magnetic-field signals at DRDO (live FFT plots), so his
experience is drawn as a live oscilloscope trace plus an FFT spectrum whose three dominant
peaks are the three internships. Pure SVG + SMIL, GitHub-safe.

Build: python scripts/build_signal.py assets
"""
import math
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_hero import MONO, SANS, THEMES, rperim

W, H, R = 1000, 420, 24
PEAKS = [  # (bar index, date, org, line 2)
    (11, "SEP–OCT 2025", "DRDO · SSPL", "magnetic analyzer · FFT · SNR · PyQt5"),
    (32, "SUMMER 2026", "Airports Authority of India", "FareLens · XGBoost + SHAP · FastAPI"),
    (53, "JUL–SEP 2026", "MeitY · NICSI", "project monitoring · Spring Boot · React"),
]
NBARS = 64
SX0, SX1, BASE = 44, 956, 362


def wave(n_pts, width, seed):
    rnd = random.Random(seed)
    pts = []
    for i in range(n_pts + 1):
        x = width * i / n_pts
        u = x / width * 2 * math.pi * 2  # path repeats twice across width -> seamless loop
        y = (math.sin(u * 3) * 0.45 + math.sin(u * 7 + 1) * 0.22 + math.sin(u * 13) * 0.12
             + math.sin(u * 2) * 0.25 * math.sin(u * 19) + rnd.uniform(-0.05, 0.05))
        pts.append((x, y))
    # force seamless wrap
    pts[-1] = (pts[-1][0], pts[0][1])
    return pts


def build(theme_name):
    t = THEMES[theme_name]
    acc = t["acc"]
    rnd = random.Random(11)
    o = []
    a = o.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
      f'aria-label="Career spectrum: DRDO Sep 2025, AAI Jun 2026, NICSI Jul 2026">')
    a('<title>Career spectrum: DRDO → AAI → NICSI</title>')
    a('<defs>')
    a(f'<clipPath id="card"><rect width="{W}" height="{H}" rx="{R}"/></clipPath>')
    a(f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">'
      f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/></linearGradient>')
    a(f'<linearGradient id="accmove" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="500" y2="0" spreadMethod="reflect">'
      f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
      f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;500 0;0 0" dur="10s" repeatCount="indefinite"/></linearGradient>')
    a(f'<linearGradient id="bar" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{acc[0]}" stop-opacity=".25"/>'
      f'<stop offset="1" stop-color="{acc[1]}"/></linearGradient>')
    a(f'<linearGradient id="barhot" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{acc[1]}" stop-opacity=".4"/>'
      f'<stop offset="1" stop-color="{acc[2]}"/></linearGradient>')
    a(f'<linearGradient id="head" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{acc[1]}" stop-opacity="0"/>'
      f'<stop offset="1" stop-color="{acc[1]}" stop-opacity=".22"/></linearGradient>')
    a('<linearGradient id="reflect" x1="0" y1="0" x2="0" y2="1">'
      f'<stop offset="0" stop-color="#FFFFFF" stop-opacity="{t["reflect_op"]}"/><stop offset=".35" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>')
    for i, c in enumerate(t["blobs"]):
        a(f'<radialGradient id="blob{i}"><stop offset="0" stop-color="{c}" stop-opacity="{t["blob_op"]}"/>'
          f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>')
    a('<filter id="noise" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
      '<feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.2 -.35"/></filter>')
    a(f'<filter id="glow" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="{t["glow"] * 1.6}" result="b"/>'
      f'<feComponentTransfer in="b" result="b2"><feFuncA type="linear" slope="{t["glow_op"]}"/></feComponentTransfer>'
      '<feMerge><feMergeNode in="b2"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    a('<clipPath id="scope"><rect x="28" y="72" width="944" height="104" rx="10"/></clipPath>')
    a('</defs>')

    a('<g clip-path="url(#card)">')
    a(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    for i, (cx, cy, vals, dur) in enumerate([(160, 60, "0 0;80 40;0 0", 20), (860, 120, "0 0;-90 50;0 0", 24),
                                             (520, 400, "0 0;70 -60;0 0", 28)]):
        a(f'<circle cx="{cx}" cy="{cy}" r="280" fill="url(#blob{i})"><animateTransform attributeName="transform" '
          f'type="translate" values="{vals}" dur="{dur}s" repeatCount="indefinite"/></circle>')
    a(f'<rect width="{W}" height="{H}" filter="url(#noise)" opacity="{t["noise_op"]}"/>')
    a(f'<rect x="12" y="12" width="{W - 24}" height="{H - 24}" rx="18" fill="{t["panel"]}" fill-opacity="{t["panel_op"]}"/>')
    a(f'<rect x="12" y="12" width="{W - 24}" height="{H - 24}" rx="18" fill="url(#reflect)"/>')
    a(f'<rect x="12.5" y="12.5" width="{W - 25}" height="{H - 25}" rx="17.5" fill="none" stroke="{t["border_hi"]}"/>')

    # header
    a(f'<text x="32" y="44" font-family="{MONO}" font-size="13" fill="{t["muted"]}">~/sumit/<tspan fill="{t["text"]}">signal.trace</tspan>'
      f'<tspan fill="{t["faint"]}">  — from magnetic-field signals to microservices</tspan></text>')
    a(f'<circle cx="{W - 136}" cy="40" r="4" fill="{acc[2]}"><animate attributeName="opacity" values="1;.25;1" dur="1.4s" repeatCount="indefinite"/></circle>')
    a(f'<text x="{W - 32}" y="44" font-family="{MONO}" font-size="12" fill="{acc[2]}" text-anchor="end">LIVE · 3 peaks</text>')

    # ---------------- oscilloscope
    a(f'<rect x="28" y="72" width="944" height="104" rx="10" fill="{t["bg"]}" fill-opacity=".35" stroke="{t["border"]}"/>')
    a(f'<g stroke="{t["border"]}" stroke-width="1">')
    for gx in range(28 + 59, 972, 59):
        a(f'<line x1="{gx}" y1="72" x2="{gx}" y2="176"/>')
    for gy in (98, 124, 150):
        a(f'<line x1="28" y1="{gy}" x2="972" y2="{gy}"/>')
    a('</g>')
    pts = wave(400, 1888, 3)
    d = "M" + " L".join(f"{28 + x:.1f} {124 - y * 40:.1f}" for x, y in pts)
    a('<g clip-path="url(#scope)">')
    a(f'<g filter="url(#glow)"><path d="{d}" fill="none" stroke="url(#acc)" stroke-width="2" stroke-linejoin="round">'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;-944 0" dur="6s" repeatCount="indefinite"/></path></g>')
    pts2 = wave(400, 1888, 9)
    d2 = "M" + " L".join(f"{28 + x:.1f} {124 - y * 22:.1f}" for x, y in pts2)
    a(f'<path d="{d2}" fill="none" stroke="{acc[0]}" stroke-opacity=".35" stroke-width="1.2">'
      f'<animateTransform attributeName="transform" type="translate" values="-944 0;0 0" dur="9s" repeatCount="indefinite"/></path>')
    a(f'<rect x="28" y="72" width="70" height="104" fill="url(#head)">'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;874 0" dur="3.5s" repeatCount="indefinite"/></rect>')
    a('</g>')
    a(f'<text x="40" y="90" font-family="{MONO}" font-size="10.5" fill="{t["faint"]}">CH1 · B-field (nT)</text>')
    a(f'<text x="960" y="90" font-family="{MONO}" font-size="10.5" fill="{t["faint"]}" text-anchor="end">SNR +25–30% · filtered</text>')

    # ---------------- milestone cards
    bw = (SX1 - SX0) / NBARS
    cards_y, card_w, card_h = 194, 292, 66
    for k, (idx, date, org, line2) in enumerate(PEAKS):
        org, line2 = escape(org), escape(line2)
        bx = SX0 + idx * bw + bw / 2
        cx = min(max(bx - card_w / 2, 28), W - 28 - card_w)
        beg = 0.6 + k * 0.5
        a(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{beg}s" dur=".6s" fill="freeze"/>'
          f'<animateTransform attributeName="transform" type="translate" from="0 8" to="0 0" begin="{beg}s" dur=".6s" fill="freeze"/>')
        a(f'<rect x="{cx:.1f}" y="{cards_y}" width="{card_w}" height="{card_h}" rx="12" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
        a(f'<rect x="{cx:.1f}" y="{cards_y}" width="{card_w}" height="{card_h}" rx="12" fill="none" stroke="url(#accmove)" stroke-width="1.4" opacity="0">'
          f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.1;.3;1" dur="6s" begin="{2.5 + k * 2}s" repeatCount="indefinite"/></rect>')
        a(f'<text x="{cx + 16:.1f}" y="{cards_y + 25}" font-family="{MONO}" font-size="11.5" fill="{acc[1]}">{date}'
          f'<tspan fill="{t["faint"]}">  ·  peak {k + 1}</tspan></text>')
        a(f'<text x="{cx + 16:.1f}" y="{cards_y + 46}" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["text"]}">{org}</text>')
        a(f'<text x="{cx + 16:.1f}" y="{cards_y + 61}" font-family="{SANS}" font-size="11.5" fill="{t["muted"]}">{line2}</text>')
        # leader line from card to peak
        a(f'<path d="M{bx:.1f} {cards_y + card_h} V{BASE - 92}" stroke="{acc[2]}" stroke-width="1" stroke-dasharray="3 3" opacity=".7">'
          f'<animate attributeName="stroke-dashoffset" from="0" to="-12" dur="1s" repeatCount="indefinite"/></path>')
        a(f'<circle cx="{bx:.1f}" cy="{BASE - 92}" r="3.5" fill="{acc[2]}"><animate attributeName="r" values="3;5;3" dur="1.8s" repeatCount="indefinite"/></circle>')
        a('</g>')

    # ---------------- spectrum
    a(f'<line x1="{SX0}" y1="{BASE + .5}" x2="{SX1}" y2="{BASE + .5}" stroke="{t["border_hi"]}"/>')
    peak_idx = [p[0] for p in PEAKS]
    for i in range(NBARS):
        env = 0.12 + sum(math.exp(-((i - p) ** 2) / 10) for p in peak_idx) * 0.88
        env = min(env, 1.0)
        hot = any(abs(i - p) <= 1 for p in peak_idx)
        maxh = 86
        vals = []
        for _ in range(6):
            vals.append(maxh * env * rnd.uniform(0.55, 1.0) if not hot or abs(i - min(peak_idx, key=lambda p: abs(i - p))) else maxh * rnd.uniform(0.92, 1.0))
        vals.append(vals[0])
        x = SX0 + i * bw + 1.5
        hs = ";".join(f"{v:.1f}" for v in vals)
        ys = ";".join(f"{BASE - v:.1f}" for v in vals)
        dur = rnd.uniform(2.2, 3.4)
        a(f'<rect x="{x:.1f}" y="{BASE - vals[0]:.1f}" width="{bw - 3:.1f}" height="{vals[0]:.1f}" rx="2" fill="url(#{"barhot" if hot else "bar"})"'
          f'{" filter=" + chr(34) + "url(#glow)" + chr(34) if hot else ""}>'
          f'<animate attributeName="height" values="{hs}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
          f'<animate attributeName="y" values="{ys}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    # playhead
    a(f'<rect x="{SX0}" y="{BASE - 96}" width="2" height="96" fill="url(#acc)" opacity=".6">'
      f'<animate attributeName="x" values="{SX0};{SX1}" dur="5s" repeatCount="indefinite"/></rect>')
    # axis
    a(f'<text x="{SX0}" y="{BASE + 24}" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}">signals · FFT · PyQt5</text>')
    a(f'<text x="{W / 2}" y="{BASE + 24}" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}" text-anchor="middle">ML · FastAPI · PostgreSQL</text>')
    a(f'<text x="{SX1}" y="{BASE + 24}" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}" text-anchor="end">Spring Boot · Next.js · GenAI →</text>')
    a('</g>')

    per = rperim(W - 1, H - 1, R)
    a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="{t["border"]}"/>')
    a(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="url(#acc)" stroke-width="1.5" '
      f'stroke-dasharray="200 {per - 200:.0f}"><animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="9s" repeatCount="indefinite"/></rect>')
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    assets = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    for name in THEMES:
        svg = build(name)
        (assets / f"signal-{name}.svg").write_text(svg, encoding="utf-8")
        print(f"signal-{name}.svg", len(svg) // 1024, "KB")
