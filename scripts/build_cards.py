"""Static custom cards: assets/impact-{dark,light}.svg and assets/footer-{dark,light}.svg

impact = the four engineering domains (the core story of the profile) + verified numbers.
Build: python scripts/build_cards.py assets
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_hero import MONO, SANS, THEMES, rperim

DOMAINS = [
    ("DEFENCE RESEARCH", "DRDO · SSPL", "Scientific signal analysis:", "FFT, SNR, live plotting"),
    ("AVIATION TECH", "Airports Authority of India", "Fare prediction with", "XGBoost + SHAP on FastAPI"),
    ("GOVT. ENTERPRISE", "MeitY · NICSI", "Project monitoring:", "Spring Boot, React, RBAC"),
    ("AI PRODUCTS", "HireHeaven · MockMate AI", "GenAI recruitment &", "mock-interview platforms"),
]
NUMBERS = [  # value, label   (LeetCode figures verified from the public profile, Dec 2026)
    ("640+", "LeetCode solved · C++"),
    ("119", "day max streak"),
    ("3", "govt. internships"),
    ("Top 10", "across India · NICSI pick"),
    ("2027", "B.Tech CSE graduate"),
]


def frame(t, w, h, title_left, title_right, r=22):
    acc = t["acc"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title_left)}">',
         f'<title>{escape(title_left)}</title><defs>',
         f'<clipPath id="card"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>',
         f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="500" y2="0" spreadMethod="reflect">'
         f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
         f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;500 0;0 0" dur="10s" repeatCount="indefinite"/></linearGradient>',
         f'<radialGradient id="b0"><stop offset="0" stop-color="{t["blobs"][0]}" stop-opacity="{t["blob_op"]}"/><stop offset="1" stop-color="{t["blobs"][0]}" stop-opacity="0"/></radialGradient>',
         f'<radialGradient id="b1"><stop offset="0" stop-color="{t["blobs"][1]}" stop-opacity="{t["blob_op"]}"/><stop offset="1" stop-color="{t["blobs"][1]}" stop-opacity="0"/></radialGradient>',
         '</defs><g clip-path="url(#card)">',
         f'<rect width="{w}" height="{h}" fill="{t["bg"]}"/>',
         f'<circle cx="{w * .15}" cy="0" r="260" fill="url(#b0)"><animateTransform attributeName="transform" type="translate" values="0 0;80 40;0 0" dur="18s" repeatCount="indefinite"/></circle>',
         f'<circle cx="{w * .85}" cy="{h}" r="260" fill="url(#b1)"><animateTransform attributeName="transform" type="translate" values="0 0;-80 -30;0 0" dur="22s" repeatCount="indefinite"/></circle>',
         f'<rect x="10" y="10" width="{w - 20}" height="{h - 20}" rx="{r - 6}" fill="{t["panel"]}" fill-opacity="{t["panel_op"]}" stroke="{t["border_hi"]}"/>']
    if title_left:
        o.append(f'<text x="32" y="42" font-family="{MONO}" font-size="13" fill="{acc[2]}">$ <tspan fill="{t["text"]}">{escape(title_left)}</tspan></text>')
    if title_right:
        o.append(f'<text x="{w - 32}" y="42" font-family="{MONO}" font-size="12" fill="{t["faint"]}" text-anchor="end">{escape(title_right)}</text>')
    return o


def close(o, t, w, h, r=22, dur=9):
    per = rperim(w - 1, h - 1, r)
    o.append('</g>')
    o.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="none" stroke="{t["border"]}"/>')
    o.append(f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{r}" fill="none" stroke="url(#acc)" stroke-width="1.5" '
             f'stroke-dasharray="180 {per - 180:.0f}"><animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="{dur}s" repeatCount="indefinite"/></rect>')
    o.append('</svg>')
    return "\n".join(o)


def reveal(b, dy=8):
    return (f'<animate attributeName="opacity" from="0" to="1" begin="{b:.2f}s" dur=".6s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 {dy}" to="0 0" begin="{b:.2f}s" dur=".6s" fill="freeze"/>')


def impact(name):
    t = THEMES[name]
    acc = t["acc"]
    W, H = 1000, 330
    o = frame(t, W, H, "./engineering --impact", "four domains · one engineer")
    cw, gap, x0, y0, ch = 226, 12, 32, 62, 128
    for i, (dom, org, l1, l2) in enumerate(DOMAINS):
        x = x0 + i * (cw + gap)
        o.append(f'<g opacity="0">{reveal(0.3 + i * 0.2)}')
        o.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="14" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
        o.append(f'<rect x="{x}" y="{y0}" width="{cw}" height="{ch}" rx="14" fill="none" stroke="url(#acc)" stroke-width="1.4" opacity="0">'
                 f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.08;.25;1" dur="8s" begin="{2 + i * 2}s" repeatCount="indefinite"/></rect>')
        o.append(f'<rect x="{x + 18}" y="{y0 + 18}" width="28" height="3" rx="1.5" fill="url(#acc)"/>')
        o.append(f'<text x="{x + 18}" y="{y0 + 44}" font-family="{MONO}" font-size="11.5" letter-spacing="1.2" fill="{acc[1]}">{dom}</text>')
        o.append(f'<text x="{x + 18}" y="{y0 + 68}" font-family="{SANS}" font-size="15" font-weight="600" fill="{t["text"]}">{escape(org)}</text>')
        o.append(f'<text x="{x + 18}" y="{y0 + 92}" font-family="{SANS}" font-size="13" fill="{t["muted"]}">{escape(l1)}</text>')
        o.append(f'<text x="{x + 18}" y="{y0 + 110}" font-family="{SANS}" font-size="13" fill="{t["muted"]}">{escape(l2)}</text>')
        o.append('</g>')
    # numbers
    ny = 214
    o.append(f'<line x1="32" y1="{ny}" x2="{W - 32}" y2="{ny}" stroke="{t["border"]}"/>')
    nw = (W - 64) / len(NUMBERS)
    for i, (v, lab) in enumerate(NUMBERS):
        cx = 32 + nw * i + nw / 2
        o.append(f'<g opacity="0">{reveal(1.2 + i * 0.15, 6)}')
        o.append(f'<text x="{cx:.0f}" y="{ny + 52}" font-family="{SANS}" font-size="34" font-weight="700" letter-spacing="-1" '
                 f'fill="url(#acc)" text-anchor="middle">{escape(v)}</text>')
        o.append(f'<text x="{cx:.0f}" y="{ny + 78}" font-family="{MONO}" font-size="12" fill="{t["muted"]}" text-anchor="middle">{escape(lab)}</text>')
        o.append('</g>')
        if i:
            o.append(f'<line x1="{32 + nw * i:.0f}" y1="{ny + 22}" x2="{32 + nw * i:.0f}" y2="{ny + 86}" stroke="{t["border"]}"/>')
    return close(o, t, W, H)


def footer(name):
    t = THEMES[name]
    acc = t["acc"]
    W, H = 1000, 150
    o = frame(t, W, H, "", "")
    # waveform line
    import math
    pts = " ".join(f"{30 + i * 4.7:.1f},{100 + math.sin(i / 6) * 8 * math.sin(i / 37):.1f}" for i in range(200))
    o.append(f'<polyline points="{pts}" fill="none" stroke="url(#acc)" stroke-width="1.5" opacity=".55"/>')
    o.append(f'<text x="{W / 2}" y="58" font-family="{MONO}" font-size="16" fill="{t["muted"]}" text-anchor="middle">'
             f'<tspan fill="{acc[2]}">sumit@delhi</tspan>:<tspan fill="{acc[0]}">~</tspan>$ echo '
             f'<tspan fill="{t["text"]}">"Thanks for visiting. Let\'s build cool."</tspan></text>')
    o.append(f'<rect x="{W / 2 + 268}" y="44" width="9" height="18" fill="{acc[2]}">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1.1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    o.append(f'<text x="{W / 2}" y="128" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}" text-anchor="middle">'
             f'full-stack · AI · DSA in C++ · open to SWE / AI roles · 2027</text>')
    return close(o, t, W, H, dur=7)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    for n in THEMES:
        (out / f"impact-{n}.svg").write_text(impact(n), encoding="utf-8")
        (out / f"footer-{n}.svg").write_text(footer(n), encoding="utf-8")
    print("impact + footer built")
