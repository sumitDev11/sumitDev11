"""'About Me' as a live API call: assets/about-api-{dark,light}.svg

A request to GET /v1/engineers/sumitDev11 shows a loading spinner, then the response
streams in line by line as syntax-highlighted JSON. Edit PROFILE below and rebuild.

Build: python scripts/build_about_api.py assets
"""
import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build_hero import MONO, SANS, THEMES, rperim

PROFILE = {
    "name": "Sumit Kumar",
    "roles": ["Full-Stack Developer", "AI / GenAI Engineer", "Software Engineer"],
    "location": "Delhi, India",
    "education": {"degree": "B.Tech CSE", "college": "GTB4CEC, GGSIPU", "cgpa": 8.2, "graduating": 2027},
    "interned_at": ["DRDO · SSPL", "Airports Authority of India", "MeitY · NICSI"],
    "languages": ["Java", "Python", "C++", "TypeScript", "JavaScript", "C", "SQL"],
    "ai_ml": ["GenAI", "Agentic AI", "RAG", "NLP Embeddings", "LSTMs", "Vector DBs", "XGBoost", "SHAP"],
    "backend": ["Spring Boot", "Node.js", "Express", "FastAPI", "Django", "REST APIs"],
    "frontend": ["React", "Next.js", "Redux", "Tailwind CSS", "HTML5", "CSS3"],
    "databases": ["PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite", "pgvector"],
    "devops": ["Docker", "Linux", "Git", "GitHub", "Vercel"],
    "dsa": {"language": "C++", "leetcode_solved": "640+", "max_streak_days": 119},
    "open_to_work": True,
    "motto": "Turning complex problems into scalable, intelligent systems.",
}

SYNTAX = {
    "dark": dict(key="#79C0FF", str="#7EE787", num="#FFA657", bool="#FF7B72", punc="#8B949E", gutter="#484F58"),
    "light": dict(key="#0550AE", str="#116329", num="#953800", bool="#CF222E", punc="#59636E", gutter="#AFB8C1"),
}


def tokens(obj):
    """Pretty-print PROFILE as lines of (type, text) tokens; nested dicts stay on one line."""
    def val(v):
        if isinstance(v, bool):
            return [("bool", "true" if v else "false")]
        if isinstance(v, (int, float)):
            return [("num", str(v))]
        if isinstance(v, str):
            return [("str", json.dumps(v, ensure_ascii=False))]
        if isinstance(v, list):
            out = [("punc", "[")]
            for i, x in enumerate(v):
                out += val(x) + ([("punc", ", ")] if i < len(v) - 1 else [])
            return out + [("punc", "]")]
        if isinstance(v, dict):
            out = [("punc", "{ ")]
            items = list(v.items())
            for i, (k, x) in enumerate(items):
                out += [("key", json.dumps(k)), ("punc", ": ")] + val(x) + ([("punc", ", ")] if i < len(items) - 1 else [])
            return out + [("punc", " }")]
        raise TypeError(v)

    lines = [[("punc", "{")]]
    items = list(obj.items())
    for i, (k, v) in enumerate(items):
        lines.append([("punc", "  "), ("key", json.dumps(k)), ("punc", ": ")] + val(v) + ([("punc", ",")] if i < len(items) - 1 else []))
    lines.append([("punc", "}")])
    return lines


def build(name):
    t, sx = THEMES[name], SYNTAX[name]
    acc = t["acc"]
    lines = tokens(PROFILE)
    W, LH, FS = 1000, 21, 13.5
    BODY_Y = 156
    H = BODY_Y + len(lines) * LH + 46
    T0 = 1.6        # response starts streaming
    STEP = 0.11
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="About Sumit Kumar as a JSON API response">',
         '<title>GET /v1/engineers/sumitDev11: About Sumit Kumar</title><defs>',
         f'<clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>',
         f'<linearGradient id="acc" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="500" y2="0" spreadMethod="reflect">'
         f'<stop offset="0" stop-color="{acc[0]}"/><stop offset=".5" stop-color="{acc[1]}"/><stop offset="1" stop-color="{acc[2]}"/>'
         f'<animateTransform attributeName="gradientTransform" type="translate" values="0 0;500 0;0 0" dur="9s" repeatCount="indefinite"/></linearGradient>',
         f'<radialGradient id="b0"><stop offset="0" stop-color="{t["blobs"][0]}" stop-opacity="{t["blob_op"]}"/><stop offset="1" stop-color="{t["blobs"][0]}" stop-opacity="0"/></radialGradient>',
         f'<radialGradient id="b1"><stop offset="0" stop-color="{t["blobs"][1]}" stop-opacity="{t["blob_op"]}"/><stop offset="1" stop-color="{t["blobs"][1]}" stop-opacity="0"/></radialGradient>']
    for i in range(len(lines)):
        y = BODY_Y + i * LH - 13
        o.append(f'<clipPath id="l{i}"><rect x="64" y="{y}" width="0" height="{LH + 1}">'
                 f'<animate attributeName="width" from="0" to="{W - 90}" begin="{T0 + i * STEP:.2f}s" dur=".45s" fill="freeze"/></rect></clipPath>')
    o.append('</defs><g clip-path="url(#card)">')
    o.append(f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>')
    o.append(f'<circle cx="120" cy="40" r="300" fill="url(#b0)"><animateTransform attributeName="transform" type="translate" values="0 0;60 60;0 0" dur="18s" repeatCount="indefinite"/></circle>')
    o.append(f'<circle cx="900" cy="{H}" r="320" fill="url(#b1)"><animateTransform attributeName="transform" type="translate" values="0 0;-60 -50;0 0" dur="22s" repeatCount="indefinite"/></circle>')
    o.append(f'<rect x="12" y="12" width="{W - 24}" height="{H - 24}" rx="14" fill="{t["panel"]}" fill-opacity="{t["panel_op"]}" stroke="{t["border_hi"]}"/>')

    # title bar with tab
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        o.append(f'<circle cx="{36 + i * 18}" cy="36" r="5.5" fill="{c}" opacity=".9"/>')
    o.append(f'<rect x="100" y="22" width="150" height="28" rx="7" fill="{t["pill"]}" stroke="{t["border"]}"/>'
             f'<circle cx="116" cy="36" r="3.5" fill="{acc[2]}"/>'
             f'<text x="128" y="40.5" font-family="{MONO}" font-size="12" fill="{t["text"]}">about-me.http</text>')
    o.append(f'<text x="{W - 32}" y="40.5" font-family="{MONO}" font-size="11.5" fill="{t["faint"]}" text-anchor="end">REST client · application/json</text>')
    o.append(f'<line x1="12" y1="60" x2="{W - 12}" y2="60" stroke="{t["border"]}"/>')

    # request bar
    o.append(f'<rect x="32" y="74" width="{W - 64}" height="40" rx="10" fill="{t["pill"]}" stroke="{t["border_hi"]}"/>')
    o.append(f'<rect x="40" y="81" width="54" height="26" rx="6" fill="{acc[2]}" fill-opacity=".15" stroke="{acc[2]}"/>'
             f'<text x="67" y="98.5" font-family="{MONO}" font-size="13" font-weight="700" fill="{acc[2]}" text-anchor="middle">GET</text>')
    o.append(f'<text x="108" y="99" font-family="{MONO}" font-size="14.5" fill="{t["text"]}">'
             f'<tspan fill="{t["muted"]}">http://localhost:8080</tspan>/v1/engineers/<tspan fill="{acc[1]}">sumitDev11</tspan></text>')
    # send button pulse
    o.append(f'<rect x="{W - 120}" y="81" width="80" height="26" rx="6" fill="url(#acc)">'
             f'<animate attributeName="opacity" values="1;.55;1" dur=".5s" begin=".3s" repeatCount="2"/></rect>'
             f'<text x="{W - 80}" y="98.5" font-family="{SANS}" font-size="13" font-weight="700" fill="{t["bg"]}" text-anchor="middle">Send ▸</text>')

    # status row: spinner, then 200 OK
    o.append(f'<g><set attributeName="opacity" to="0" begin="{T0}s"/>'
             f'<circle cx="44" cy="134" r="7" fill="none" stroke="{acc[1]}" stroke-width="2.4" stroke-dasharray="30 14">'
             f'<animateTransform attributeName="transform" type="rotate" from="0 44 134" to="360 44 134" dur=".8s" repeatCount="indefinite"/></circle>'
             f'<text x="60" y="138.5" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">sending request…</text></g>')
    o.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{T0}s"/>'
             f'<rect x="32" y="123" width="72" height="22" rx="11" fill="{acc[2]}" fill-opacity=".15" stroke="{acc[2]}"/>'
             f'<text x="68" y="138.5" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{acc[2]}" text-anchor="middle">200 OK</text>'
             f'<text x="116" y="138.5" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">'
             f'time <tspan fill="{t["text"]}">42 ms</tspan> · size <tspan fill="{t["text"]}">1.2 KB</tspan> · cache <tspan fill="{acc[2]}">HIT</tspan></text></g>')
    o.append(f'<text x="{W - 32}" y="138.5" font-family="{MONO}" font-size="12" fill="{t["faint"]}" text-anchor="end">Pretty · Raw · Preview</text>')
    o.append(f'<line x1="32" y1="152" x2="{W - 32}" y2="152" stroke="{t["border"]}" opacity="0"><set attributeName="opacity" to="1" begin="{T0}s"/></line>')

    # JSON body
    for i, line in enumerate(lines):
        y = BODY_Y + i * LH + 4
        o.append(f'<text x="48" y="{y}" font-family="{MONO}" font-size="12" fill="{sx["gutter"]}" text-anchor="end" opacity="0">'
                 f'{i + 1}<set attributeName="opacity" to="1" begin="{T0 + i * STEP:.2f}s"/></text>')
        spans = "".join(f'<tspan fill="{sx[k]}">{escape(txt)}</tspan>' for k, txt in line)
        o.append(f'<text x="66" y="{y}" font-family="{MONO}" font-size="{FS}" xml:space="preserve" clip-path="url(#l{i})">{spans}</text>')
    # highlight sweep on "open_to_work": true
    otw = next(i for i, l in enumerate(lines) if any(txt == '"open_to_work"' for _, txt in l))
    o.append(f'<rect x="60" y="{BODY_Y + otw * LH - 12}" width="250" height="{LH}" rx="4" fill="{acc[2]}" opacity="0">'
             f'<animate attributeName="opacity" values="0;.14;0" dur="2.4s" begin="{T0 + len(lines) * STEP + .4:.2f}s" repeatCount="indefinite"/></rect>')
    # end cursor
    end = T0 + len(lines) * STEP + .4
    o.append(f'<rect x="80" y="{BODY_Y + (len(lines) - 1) * LH - 10}" width="8" height="16" fill="{acc[2]}" opacity="0">'
             f'<set attributeName="opacity" to="1" begin="{end:.2f}s"/>'
             f'<animate attributeName="fill-opacity" values="1;0;1" dur="1.1s" calcMode="discrete" begin="{end:.2f}s" repeatCount="indefinite"/></rect>')
    o.append('</g>')
    per = rperim(W - 1, H - 1, 20)
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{t["border"]}"/>')
    o.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="url(#acc)" stroke-width="1.5" '
             f'stroke-dasharray="180 {per - 180:.0f}"><animate attributeName="stroke-dashoffset" from="0" to="{-per:.0f}" dur="9s" repeatCount="indefinite"/></rect>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
    for n in THEMES:
        (out / f"about-api-{n}.svg").write_text(build(n), encoding="utf-8")
    print("about-api built")
