#!/usr/bin/env python3
"""Generates the animated SVGs used by the profile README.

Edit the data below (stats, projects, phrases) and run:  python3 scripts/build_svgs.py
Only SVG + SMIL/CSS animation is used, because GitHub shows README images without JavaScript.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def kt(*times: float) -> str:
    return ";".join(f"{t:.4f}".rstrip("0").rstrip(".") if t else "0" for t in times)


# --------------------------------------------------------------------------- hero
PHRASES = [
    "building TechBelievers.com · 128 free tools",
    "java · spring boot · typescript · react",
    "open source: india-utils on npm + maven",
]
CHIPS = ["Java", "Spring Boot", "TypeScript", "React", "Laravel", "Android"]


def hero() -> str:
    w, h, cycle = 1200, 340, 12.0
    cw, x0, y = 14.2, 112, 214
    parts = []
    n = len(PHRASES)
    slot = cycle / n
    for i, p in enumerate(PHRASES):
        length = len(p) * cw
        a, b, c, d = (i * slot) / cycle, (i * slot + 1.6) / cycle, (i * slot + 3.2) / cycle, (i * slot + 3.7) / cycle
        if i == 0:
            times, vals = kt(0, b, c, d, 1), [0, length, length, 0, 0]
        else:
            times, vals = kt(0, a, b, c, d, 1), [0, 0, length, length, 0, 0]
        wv = ";".join(f"{v:.1f}" for v in vals)
        xv = ";".join(f"{x0 + v:.1f}" for v in vals)
        vis_t = [0] + ([a] if i else []) + ([(i + 1) / n] if i < n - 1 else [])
        vis_v = ([0, 1] if i else [1]) + ([0] if i < n - 1 else [])
        parts.append(f"""
  <clipPath id="type{i}"><rect x="{x0}" y="{y - 26}" height="36" width="0">
    <animate attributeName="width" values="{wv}" keyTimes="{times}" dur="{cycle}s" repeatCount="indefinite"/></rect></clipPath>
  <text clip-path="url(#type{i})" x="{x0}" y="{y}" textLength="{length:.1f}" lengthAdjust="spacing" font-family="{MONO}" font-size="24" fill="#e6edf3">{esc(p)}</text>
  <rect x="{x0}" y="{y - 21}" width="12" height="27" rx="2" fill="#e879f9" opacity="0">
    <animate attributeName="x" values="{xv}" keyTimes="{times}" dur="{cycle}s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="{';'.join(map(str, vis_v))}" keyTimes="{kt(*vis_t)}" calcMode="discrete" dur="{cycle}s" repeatCount="indefinite"/>
  </rect>""")

    chips, cx = [], 80
    for j, label in enumerate(CHIPS):
        cwid = len(label) * 8.6 + 30
        chips.append(f"""
  <g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{0.4 + j * 0.12:.2f}s" dur=".5s" fill="freeze"/>
    <rect x="{cx}" y="258" width="{cwid:.0f}" height="32" rx="16" fill="#ffffff" fill-opacity=".06" stroke="#8b5cf6" stroke-opacity=".45"/>
    <text x="{cx + cwid / 2:.0f}" y="279" text-anchor="middle" font-family="{SANS}" font-size="15" fill="#c9d1d9">{esc(label)}</text></g>""")
        cx += cwid + 10

    code = [
        [("const ", "#c678dd"), ("raj", "#e5c07b"), (" = {", "#abb2bf")],
        [("  building", "#61afef"), (": ", "#abb2bf"), ('"TechBelievers.com"', "#98c379"), (",", "#abb2bf")],
        [("  stack", "#61afef"), (": [", "#abb2bf"), ('"Java"', "#98c379"), (", ", "#abb2bf"), ('"TS"', "#98c379"), ("],", "#abb2bf")],
        [("  openSource", "#61afef"), (": ", "#abb2bf"), ('"india-utils"', "#98c379"), (",", "#abb2bf")],
        [("  based", "#61afef"), (": ", "#abb2bf"), ('"Pune, IN"', "#98c379"), (",", "#abb2bf")],
        [("};", "#abb2bf")],
    ]
    code_lines = "".join(
        f'<text x="20" y="{62 + k * 24}" font-family="{MONO}" font-size="14" xml:space="preserve">'
        + "".join(f'<tspan fill="{col}">{esc(t)}</tspan>' for t, col in line)
        + "</text>"
        for k, line in enumerate(code)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Raj Patil, building TechBelievers.com">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#070b18"/><stop offset=".55" stop-color="#0f1733"/><stop offset="1" stop-color="#1b0f33"/></linearGradient>
  <linearGradient id="name" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="700" y2="0" spreadMethod="reflect">
    <stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#818cf8"/><stop offset="1" stop-color="#e879f9"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1400 0" dur="7s" repeatCount="indefinite"/></linearGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#22d3ee" stop-opacity=".7"/><stop offset=".5" stop-color="#8b5cf6" stop-opacity=".35"/><stop offset="1" stop-color="#e879f9" stop-opacity=".7"/></linearGradient>
  <radialGradient id="orbA"><stop offset="0" stop-color="#6366f1" stop-opacity=".55"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
  <radialGradient id="orbB"><stop offset="0" stop-color="#06b6d4" stop-opacity=".45"/><stop offset="1" stop-color="#06b6d4" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern>
  <clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w + 40}" height="{h + 40}" fill="url(#grid)">
    <animateTransform attributeName="transform" type="translate" values="0 0;-40 -40" dur="6s" repeatCount="indefinite"/></rect>
  <circle cx="960" cy="40" r="300" fill="url(#orbA)"><animate attributeName="cx" values="960;860;960" dur="14s" repeatCount="indefinite"/></circle>
  <circle cx="160" cy="340" r="260" fill="url(#orbB)"><animate attributeName="cy" values="340;290;340" dur="11s" repeatCount="indefinite"/></circle>

  <circle cx="88" cy="62" r="5" fill="#3fb950"><animate attributeName="r" values="4;6;4" dur="1.8s" repeatCount="indefinite"/></circle>
  <circle cx="88" cy="62" r="5" fill="none" stroke="#3fb950"><animate attributeName="r" values="5;13" dur="1.8s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="1.8s" repeatCount="indefinite"/></circle>
  <text x="104" y="67" font-family="{SANS}" font-size="13" letter-spacing="2.5" fill="#8b949e">PUNE, INDIA  ·  OPEN TO OPPORTUNITIES</text>

  <text x="80" y="150" font-family="{SANS}" font-size="64" font-weight="800" fill="url(#name)" textLength="530" lengthAdjust="spacingAndGlyphs">Hi, I'm Raj Patil</text>
  <text x="628" y="146" font-size="52"><tspan>👋</tspan>
    <animateTransform attributeName="transform" type="rotate" values="0 655 130;18 655 130;-8 655 130;18 655 130;0 655 130;0 655 130" keyTimes="0;.1;.2;.3;.4;1" dur="3s" repeatCount="indefinite"/></text>

  <text x="80" y="{y}" font-family="{MONO}" font-size="24" fill="#22d3ee">❯</text>{''.join(parts)}
{''.join(chips)}

  <g transform="translate(830 64)">
    <animateTransform attributeName="transform" type="translate" values="830 64;830 54;830 64" dur="6s" repeatCount="indefinite"/>
    <rect width="330" height="200" rx="14" fill="#0d1117" fill-opacity=".85" stroke="#30363d"/>
    <rect width="330" height="34" rx="14" fill="#161b22"/><rect y="20" width="330" height="14" fill="#161b22"/>
    <circle cx="20" cy="17" r="5.5" fill="#ff5f57"/><circle cx="38" cy="17" r="5.5" fill="#febc2e"/><circle cx="56" cy="17" r="5.5" fill="#28c840"/>
    <text x="165" y="22" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#8b949e">raj.ts</text>
    {code_lines}
  </g>
</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="url(#edge)" stroke-width="1.5"/>
</svg>
"""


# ----------------------------------------------------------------------- terminal
STATS = [
    ("Free tools", "128", "text · image · developer · SEO · design"),
    ("Monthly users", "60K+", ""),
    ("Tech jobs", "live", "hand-picked, updated daily"),
    ("Sign-up", "not needed", ""),
    ("Price", "₹0", "free forever"),
]


def terminal() -> str:
    w, cycle = 1200, 14.0
    cw, fs, x = 11.4, 19, 32
    rows_y = [130 + k * 34 for k in range(len(STATS))]
    cmd_y = [88, rows_y[-1] + 52]
    final_y = cmd_y[1] + 38
    h = final_y + 40
    end_a, end_b = 0.94, 0.97

    def fade(t: float) -> str:
        a = t / cycle
        return (f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt(0, a, a + 0.02, end_a, end_b, 1)}" '
                f'dur="{cycle}s" repeatCount="indefinite"/>')

    def command(i: int, text: str, y: int, t0: float, t1: float) -> str:
        length = len(text) * cw
        a, b = t0 / cycle, t1 / cycle
        return f"""
  <g opacity="0">{fade(t0 - 0.3)}
    <text x="{x}" y="{y}" font-family="{MONO}" font-size="{fs}"><tspan fill="#3fb950">➜</tspan><tspan fill="#22d3ee" dx="10">~</tspan></text>
    <clipPath id="cmd{i}"><rect x="{x + 52}" y="{y - 22}" height="30" width="0">
      <animate attributeName="width" values="0;0;{length:.1f};{length:.1f};0;0" keyTimes="{kt(0, a, b, end_a, end_b, 1)}" dur="{cycle}s" repeatCount="indefinite"/></rect></clipPath>
    <text clip-path="url(#cmd{i})" x="{x + 52}" y="{y}" textLength="{length:.1f}" lengthAdjust="spacing" font-family="{MONO}" font-size="{fs}" fill="#e6edf3">{esc(text)}</text>
  </g>"""

    body = [command(0, "techbelievers --status", cmd_y[0], 0.6, 2.0)]
    for k, (key, val, note) in enumerate(STATS):
        dots = "." * (16 - len(key))
        body.append(f"""
  <g opacity="0">{fade(2.4 + k * 0.35)}
    <text x="{x + 20}" y="{rows_y[k]}" font-family="{MONO}" font-size="{fs}" xml:space="preserve"><tspan fill="#3fb950">✔ </tspan><tspan fill="#c9d1d9">{esc(key)} </tspan><tspan fill="#484f58">{dots} </tspan><tspan fill="#22d3ee" font-weight="700">{esc(val)}</tspan>{f'<tspan fill="#6e7681">   # {esc(note)}</tspan>' if note else ''}</text>
  </g>""")
    body.append(command(1, "open https://techbelievers.com", cmd_y[1], 4.8, 6.6))
    body.append(f"""
  <g opacity="0">{fade(7.1)}
    <text x="{x + 20}" y="{final_y}" font-family="{MONO}" font-size="{fs}"><tspan fill="#e879f9">→ </tspan><tspan fill="#c9d1d9">launching… see you there </tspan><tspan>🚀</tspan></text>
    <rect x="{x + 20 + 28 * cw + 40}" y="{final_y - 18}" width="11" height="22" fill="#e6edf3"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="TechBelievers.com: 128 free tools, 60K+ monthly users, live tech jobs, no sign-up, free forever">
<defs>
  <linearGradient id="tedge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity=".55"/><stop offset="1" stop-color="#e879f9" stop-opacity=".55"/></linearGradient>
  <radialGradient id="glow" cx=".85" cy=".2" r=".6"><stop offset="0" stop-color="#8b5cf6" stop-opacity=".18"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></radialGradient>
  <clipPath id="tclip"><rect width="{w}" height="{h}" rx="14"/></clipPath>
</defs>
<g clip-path="url(#tclip)">
  <rect width="{w}" height="{h}" fill="#0d1117"/><rect width="{w}" height="{h}" fill="url(#glow)"/>
  <rect width="{w}" height="44" fill="#161b22"/><line x1="0" y1="44" x2="{w}" y2="44" stroke="#30363d"/>
  <circle cx="26" cy="22" r="7" fill="#ff5f57"/><circle cx="48" cy="22" r="7" fill="#febc2e"/><circle cx="70" cy="22" r="7" fill="#28c840"/>
  <text x="{w / 2:.0f}" y="27" text-anchor="middle" font-family="{MONO}" font-size="14" fill="#8b949e">raj@techbelievers: ~ — zsh</text>
  {''.join(body)}
</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="14" fill="none" stroke="url(#tedge)" stroke-width="1.5"/>
</svg>
"""


# -------------------------------------------------------------------------- cards
CARDS = [
    ("techbelievers", "🌐", "TechBelievers.com", "CURRENTLY BUILDING",
     ["128 free browser tools, daily tech jobs,", "guides and interview kits. No sign-up."],
     ["Laravel", "SEO", "Web"], ("#22d3ee", "#8b5cf6")),
    ("india-utils", "🇮🇳", "india-utils", "OPEN SOURCE · MIT",
     ["Validate GSTIN, PAN, IFSC, UPI and more.", "Lakh/crore formatting. npm + Maven Central."],
     ["TypeScript", "Java", "Spring Boot"], ("#ff9933", "#22c55e")),
    ("silentquotes", "💬", "silentquotes", "ANDROID APP",
     ["Android app to discover and share", "quotes, images and thoughts."],
     ["Java", "Android"], ("#f472b6", "#a855f7")),
    ("asiacountries", "🗺️", "AsiaCountries", "ANDROID · ROOM",
     ["Country data from a REST API, cached", "for offline use with the Room library."],
     ["Java", "Android", "Room"], ("#2dd4bf", "#3b82f6")),
]


def card(slug, icon, title, label, desc, tags, colors) -> str:
    w, h = 500, 230
    c1, c2 = colors
    tag_svg, tx = [], 28
    for t in tags:
        tw = len(t) * 8 + 26
        tag_svg.append(f'<rect x="{tx}" y="178" width="{tw:.0f}" height="28" rx="14" fill="{c1}" fill-opacity=".12" stroke="{c1}" stroke-opacity=".5"/>'
                       f'<text x="{tx + tw / 2:.0f}" y="197" text-anchor="middle" font-family="{SANS}" font-size="14" fill="#e6edf3">{esc(t)}</text>')
        tx += tw + 8
    lines = "".join(f'<text x="28" y="{124 + k * 24}" font-family="{SANS}" font-size="16" fill="#8b949e">{esc(d)}</text>' for k, d in enumerate(desc))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}: {esc(' '.join(desc))}">
<defs>
  <linearGradient id="b-{slug}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <linearGradient id="bg-{slug}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#111827"/><stop offset="1" stop-color="#0b0f19"/></linearGradient>
  <linearGradient id="shine-{slug}" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <radialGradient id="g-{slug}" cx="1" cy="0" r="1"><stop offset="0" stop-color="{c2}" stop-opacity=".28"/><stop offset="1" stop-color="{c2}" stop-opacity="0"/></radialGradient>
  <clipPath id="c-{slug}"><rect width="{w}" height="{h}" rx="16"/></clipPath>
</defs>
<g clip-path="url(#c-{slug})">
  <rect width="{w}" height="{h}" fill="url(#bg-{slug})"/><rect width="{w}" height="{h}" fill="url(#g-{slug})"/>
  <rect width="{w}" height="4" fill="url(#b-{slug})"/>
  <rect x="-260" y="0" width="200" height="{h}" fill="url(#shine-{slug})" transform="skewX(-20)">
    <animate attributeName="x" values="-260;-260;{w + 200}" keyTimes="0;.6;1" dur="7s" repeatCount="indefinite"/></rect>
  <circle cx="52" cy="58" r="24" fill="url(#b-{slug})" fill-opacity=".18" stroke="url(#b-{slug})"/>
  <text x="52" y="66" text-anchor="middle" font-size="22">{icon}</text>
  <text x="90" y="52" font-family="{SANS}" font-size="12" font-weight="600" letter-spacing="2" fill="{c1}">{esc(label)}</text>
  <text x="90" y="80" font-family="{SANS}" font-size="26" font-weight="700" fill="#f0f6fc">{esc(title)}</text>
  <text x="{w - 30}" y="52" text-anchor="end" font-family="{SANS}" font-size="20" fill="#8b949e">↗</text>
  {lines}
  {''.join(tag_svg)}
</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="url(#b-{slug})" stroke-opacity=".6" stroke-width="1.5"/>
</svg>
"""


# ------------------------------------------------------------- divider & footer
def divider() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="10" viewBox="0 0 1200 10" aria-hidden="true">
<defs>
  <linearGradient id="d" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity="0"/><stop offset=".5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#e879f9" stop-opacity="0"/></linearGradient>
  <linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<rect y="4" width="1200" height="2" rx="1" fill="url(#d)"/>
<rect x="-160" y="3" width="160" height="4" rx="2" fill="url(#s)"><animate attributeName="x" values="-160;1200" dur="4s" repeatCount="indefinite"/></rect>
</svg>
"""


def footer() -> str:
    def wave(y, amp, col, op, dur, rev=False):
        d = f"M0 {y} " + " ".join(f"Q {150 + i * 300} {y - amp if i % 2 == 0 else y + amp} {300 + i * 300} {y}" for i in range(8)) + f" V 140 H 0 Z"
        vals = "0 0;-600 0" if not rev else "-600 0;0 0"
        return f'<path d="{d}" fill="{col}" fill-opacity="{op}"><animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}s" repeatCount="indefinite"/></path>'

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="140" viewBox="0 0 1200 140" role="img" aria-label="Thanks for stopping by">
<defs><linearGradient id="fw" x1="0" x2="1"><stop offset="0" stop-color="#22d3ee"/><stop offset=".5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#e879f9"/></linearGradient>
<clipPath id="fc"><rect width="1200" height="140" rx="14"/></clipPath></defs>
<g clip-path="url(#fc)">
  {wave(70, 18, "url(#fw)", .25, 9)}
  {wave(84, 14, "url(#fw)", .35, 13, True)}
  {wave(98, 10, "#0d1117", .9, 7)}
  <text x="600" y="128" text-anchor="middle" font-family="{SANS}" font-size="16" letter-spacing="1.5" fill="#c9d1d9">thanks for stopping by  ·  techbelievers.com</text>
</g>
</svg>
"""


def main() -> None:
    OUT.mkdir(exist_ok=True)
    files = {"hero.svg": hero(), "terminal.svg": terminal(), "divider.svg": divider(), "footer.svg": footer()}
    for c in CARDS:
        files[f"card-{c[0]}.svg"] = card(*c)
    for name, svg in files.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"assets/{name}  {len(svg.encode()):,} bytes")


if __name__ == "__main__":
    main()
