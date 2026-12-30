"""Regenerate the artwork in ../assets.  Edit colours or text here, then run:
   python scripts/build_assets.py
"""
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
NAVY, NAVY2, VIOLET, PURPLE, BLUE, CYAN = "#0b1026", "#161b45", "#8b5cf6", "#a855f7", "#3b82f6", "#22d3ee"
SANS = "'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, Menlo, monospace"

LETTERS = [  # M, R, S on a 100 x 120 grid
    "M0 120V0L50 62L100 0V120",
    "M0 120V0H55C103 0 103 64 55 64H0M50 64L92 120",
    "M90 18C72 -8 6 -6 6 30C6 62 94 56 94 90C94 127 26 130 2 102",
]


def defs():
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY}"/><stop offset="1" stop-color="{NAVY2}"/></linearGradient>
<linearGradient id="face" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="370" y2="120"><stop offset="0" stop-color="{PURPLE}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".45"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
</defs>'''


def monogram(animated):
    """Extruded MRS: 370 x 120 units plus 16 units of depth."""
    def word(dx, dy, colour, width):
        return "".join(
            f'<path transform="translate({i * 135 + dx} {dy})" d="{d}" stroke="{colour}" stroke-width="{width}"/>'
            for i, d in enumerate(LETTERS))

    layers = "".join(word(n, n, "#2a1b63" if n > 7 else "#4c2f9e", 22) for n in range(16, 0, -1))
    body = layers + word(0, 0, "url(#face)", 22) + word(-3, -3, "#e0f7ff", 2)
    bob = ('<animateTransform attributeName="transform" type="translate" values="0 0;0 -10;0 0" '
           'dur="6s" repeatCount="indefinite"/>') if animated else ""
    return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{bob}{body}</g>'


def orbit(cx, cy, rx, ry, animated):
    path = f"M{cx - rx} {cy}a{rx} {ry} 0 1 0 {2 * rx} 0a{rx} {ry} 0 1 0 {-2 * rx} 0"
    ring = f'<path d="{path}" fill="none" stroke="{CYAN}" stroke-opacity=".35" stroke-width="1.5"/>'
    if not animated:
        return ring + f'<circle cx="{cx + rx}" cy="{cy}" r="5" fill="{CYAN}"/>'
    return ring + f'<circle r="5" fill="{CYAN}"><animateMotion dur="9s" repeatCount="indefinite" path="{path}"/></circle>'


def svg(width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{label}"><title>{label}</title>{defs()}{body}</svg>\n')


def card(width, height):
    return (f'<rect width="{width}" height="{height}" rx="22" fill="url(#bg)"/>'
            f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="21" fill="none" stroke="{VIOLET}" stroke-opacity=".4"/>')


def typing(animated):
    phrases = ["Python Developer", "Aspiring AI Engineer", "CSE Undergraduate, 2027", "Open to internships and full-time"]
    size, char, x, y, slot = 26, 15.6, 54, 225, 4.0
    total = slot * len(phrases)
    if not animated:
        return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{CYAN}">{phrases[0]}</text>'
    out = []
    for i, text in enumerate(phrases):
        w = round(len(text) * char)
        start = i * slot
        # type for 1.6 s, hold 1.6 s, erase 0.7 s
        points = [(0, 0), (start, 0), (start + 1.6, w), (start + 3.2, w), (start + 3.9, 0), (total, 0)]
        if i == 0:
            points = points[1:]
        keys = ";".join(f"{t / total:.4f}" for t, _ in points)
        values = ";".join(str(v) for _, v in points)
        out.append(
            f'<clipPath id="c{i}"><rect x="{x}" y="{y - 30}" height="42" width="{w if i == 0 else 0}">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" keyTimes="{keys}" values="{values}"/></rect></clipPath>'
            f'<text clip-path="url(#c{i})" x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'textLength="{w}" lengthAdjust="spacingAndGlyphs" fill="{CYAN}">{text}</text>')
    return "".join(out)


def hero(animated):
    body = card(900, 340)
    body += '<circle cx="735" cy="170" r="165" fill="url(#glow)"/>'
    body += (f'<g font-family="{SANS}"><text x="54" y="94" font-size="22" fill="#a5b4fc">Hello, I am</text>'
             f'<text x="52" y="162" font-size="58" font-weight="700" fill="#f8fafc">M. Ramya Sree</text>'
             f'<text x="54" y="286" font-size="20" fill="#cbd5e1">Bengaluru, India  |  Open to roles anywhere in India</text></g>')
    body += typing(animated)
    body += orbit(735, 170, 150, 100, animated)
    body += f'<g transform="translate(606 128) scale(.68)">{monogram(animated)}</g>'
    return svg(900, 340, "M. Ramya Sree, Python Developer in Bengaluru, India", body)


def badge_art(animated):
    body = card(600, 600) + '<circle cx="300" cy="300" r="280" fill="url(#glow)"/>'
    body += orbit(300, 300, 250, 150, animated)
    body += f'<g transform="translate(78 235) scale(1.17)">{monogram(animated)}</g>'
    body += f'<text x="300" y="525" text-anchor="middle" font-family="{MONO}" font-size="26" fill="#cbd5e1">Python Developer</text>'
    return svg(600, 600, "3D monogram with the initials MRS", body)


def divider():
    body = (f'<rect y="5" width="900" height="2" fill="{VIOLET}" opacity=".45"/>'
            f'<rect y="4" width="140" height="4" rx="2" fill="{CYAN}" x="380">'
            '<animate attributeName="x" values="0;760;0" dur="8s" repeatCount="indefinite"/></rect>')
    return svg(900, 12, "section divider", body)


ASSETS.mkdir(exist_ok=True)
for name, content in {
    "hero.svg": hero(True), "hero-static.svg": hero(False),
    "monogram-animated.svg": badge_art(True), "monogram-static.svg": badge_art(False),
    "divider.svg": divider(),
}.items():
    (ASSETS / name).write_text(content, encoding="utf-8")
print("Assets written to", ASSETS)
