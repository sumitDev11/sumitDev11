"""Header pieces under the hero:
  assets/headline-{dark,light}.svg     - title strip: headline, chips, status, tagline
  assets/btn-<key>-{dark,light}.svg     - matching social buttons (wrapped in <a> in the README)

Build: python scripts/build_links.py assets
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_hero import MONO, SANS, THEMES, rperim

BUTTONS = {  # key: (label, handle, brand colour, icon)
    "portfolio": ("Portfolio", "sumitkumar-website", "#00C98D", "globe"),
    "linkedin": ("LinkedIn", "sumit-kumar", "#0A66C2", "linkedin"),
    "leetcode": ("LeetCode", "640+ solved · C++", "#FFA116", "code"),
    "x": ("X", "@AIDev_Sumit", None, "x"),
    "email": ("Email", "say hello", "#2F81F7", "mail"),
}

ICONS = {
    "globe": '<circle r="8"/><ellipse rx="3.4" ry="8"/><path d="M-8 0H8M-6.5 -4.5H6.5M-6.5 4.5H6.5"/>',
    "linkedin": '<rect x="-8" y="-8" width="16" height="16" rx="3.5"/><path d="M-4 -1.5V4.5M-4 -4.3V-4.1M0 4.5V-1.5M0 1.2c0-3.2 4.6-3.2 4.6 0v3.3"/>',
    "code": '<path d="M-3.5 -6L-8.5 0L-3.5 6M3.5 -6L8.5 0L3.5 6M1.5 -8L-1.5 8"/>',
    "x": '<path d="M-6.5 -7L6.5 7M6.5 -7L-6.5 7"/>',
    "mail": '<rect x="-8.5" y="-6.5" width="17" height="13" rx="2.5"/><path d="M-8 -5.5L0 1L8 -5.5"/>',
}


def defs(t, w, h, r):
    acc = t["acc"]
    return (f'<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>'
            f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w / 2:.0f}" y2="0" spreadMethod="reflect">'
            f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;{w / 2:.0f} 0;0 0" dur="8s" repeatCount="indefinite"/></linearGradient>'
            f'<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="#fff" stop-opacity="{.07 if t["bg"] != "#FFFFFF" else .6}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>')


def headline(name):
    t = THEMES[name]
    acc = t["acc"]
    W, H, R = 1000, 150, 18
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="Software Engineer, Full-Stack and AI Developer, GenAI and Agentic AI. Ex-intern at DRDO, AAI and MeitY-NICSI. CSE 2027. Open to SWE and AI roles.">',
         '<title>Software Engineer · Full-Stack &amp; AI Developer</title>', defs(t, W, H, R), '<g clip-path="url(#c)">',
         f'<rect width="{W}" height="{H}" fill="{t["panel"]}"/>',
         f'<rect x="-300" y="0" width="240" height="{H}" fill="url(#gl)" transform="skewX(-20)">'
         f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;1600 0" keyTimes="0;.55;1" dur="9s" repeatCount="indefinite" additive="sum"/></rect>',
         f'<rect x="0" y="0" width="5" height="{H}" fill="url(#acc)"/>']
    # line 1: headline with role separators
    parts = ["Software Engineer", "Full-Stack & AI Developer", "GenAI & Agentic AI"]
    o.append(f'<text x="36" y="50" font-family="{SANS}" font-size="25" font-weight="700" letter-spacing="-.4" fill="{t["text"]}">')
    for i, ptxt in enumerate(parts):
        if i:
            o.append(f'<tspan fill="{acc[2]}" font-weight="400">  /  </tspan>')
        o.append(f'<tspan>{escape(ptxt)}</tspan>')
    o.append('</text>')
    # line 2: tagline
    o.append(f'<text x="36" y="80" font-family="{SANS}" font-size="15" font-style="italic" fill="{t["muted"]}">'
             f'Turning complex problems into scalable, intelligent and reliable software systems.</text>')
    # line 3: chips
    x = 36
    for i, (txt, col) in enumerate((("ex-intern", None), ("DRDO", acc[1]), ("AAI", acc[1]), ("MeitY · NICSI", acc[1]), ("CSE '27", acc[0]))):
        w = len(txt) * 7.6 + 22
        stroke = col or t["border_hi"]
        o.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{.3 + i * .12:.2f}s" dur=".5s" fill="freeze"/>'
                 f'<rect x="{x:.0f}" y="100" width="{w:.0f}" height="28" rx="14" fill="{t["pill"]}" stroke="{stroke}"/>'
                 f'<text x="{x + w / 2:.0f}" y="118.5" font-family="{MONO}" font-size="12.5" fill="{col or t["muted"]}" text-anchor="middle">{escape(txt)}</text></g>')
        x += w + 8
    # status pill (right)
    sw = 236
    sx = W - 32 - sw
    o.append(f'<rect x="{sx}" y="100" width="{sw}" height="28" rx="14" fill="{acc[2]}" fill-opacity=".12" stroke="{acc[2]}"/>'
             f'<circle cx="{sx + 18}" cy="114" r="4" fill="{acc[2]}"><animate attributeName="r" values="4;6.5;4" dur="1.6s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="1;.4;1" dur="1.6s" repeatCount="indefinite"/></circle>'
             f'<text x="{sx + 32}" y="118.5" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{acc[2]}">OPEN TO SWE / AI · 2027</text>')
    # corner terminal hint
    o.append(f'<text x="{W - 32}" y="36" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}" text-anchor="end">~/sumit/headline.txt</text>')
    o.append('</g>')
    per = rperim(W - 1, H - 1, R)
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="{t["border_hi"]}"/>'
             f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="url(#acc)" stroke-width="1.4" '
             f'stroke-dasharray="160 {per - 160:.0f}"><animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="7s" repeatCount="indefinite"/></rect>')
    o.append('</svg>')
    return "\n".join(o)


def button(name, key, idx):
    t = THEMES[name]
    label, handle, brand, icon = BUTTONS[key]
    brand = brand or t["text"]
    W, H, R = 190, 60, 14
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(label)}: {escape(handle)}">',
         f'<title>{escape(label)}</title>', defs(t, W, H, R), '<g clip-path="url(#c)">',
         f'<rect width="{W}" height="{H}" fill="{t["panel"]}"/>',
         f'<rect x="-120" y="0" width="70" height="{H}" fill="url(#gl)" transform="skewX(-20)">'
         f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0;{W + 220} 0" keyTimes="0;.7;1" dur="6s" begin="{idx * .4:.1f}s" repeatCount="indefinite" additive="sum"/></rect>',
         # icon tile
         f'<rect x="12" y="12" width="36" height="36" rx="10" fill="{brand}" fill-opacity=".14" stroke="{brand}" stroke-opacity=".6"/>',
         f'<g transform="translate(30 30)" fill="none" stroke="{brand}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>',
         f'<text x="60" y="27" font-family="{SANS}" font-size="15" font-weight="700" fill="{t["text"]}">{escape(label)}</text>',
         f'<text x="60" y="45" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{escape(handle)}</text>',
         f'<path d="M{W - 24} 26 L{W - 18} 30 L{W - 24} 34" fill="none" stroke="{t["faint"]}" stroke-width="1.8" stroke-linecap="round">'
         f'<animateTransform attributeName="transform" type="translate" values="0 0;3 0;0 0" dur="1.6s" repeatCount="indefinite"/></path>',
         '</g>']
    per = rperim(W - 1, H - 1, R)
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="{t["border_hi"]}"/>'
             f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="{R}" fill="none" stroke="{brand}" stroke-width="1.4" opacity=".9" '
             f'stroke-dasharray="60 {per - 60:.0f}"><animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="5s" begin="{idx * .5:.1f}s" repeatCount="indefinite"/></rect>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    for n in THEMES:
        (out / f"headline-{n}.svg").write_text(headline(n), encoding="utf-8")
        for i, k in enumerate(BUTTONS):
            (out / f"btn-{k}-{n}.svg").write_text(button(n, k, i), encoding="utf-8")
    print("headline + buttons built")
