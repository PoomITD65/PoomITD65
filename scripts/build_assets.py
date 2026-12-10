"""Builds the static profile SVGs into ../assets.  Run:  python scripts/build_assets.py
Needs network once (embeds tech logos from skillicons.dev / simpleicons.org as data URIs,
because GitHub blocks external images inside an <img>-loaded SVG)."""
import base64, math, os, random, urllib.request
from theme import *
import art

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
os.makedirs(OUT, exist_ok=True)


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def fetch_data_uri(url):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-asset-builder"})
    raw = urllib.request.urlopen(req, timeout=30).read()
    return "data:image/svg+xml;base64," + base64.b64encode(raw).decode()


# ═════════════════════════════════════════════════════════════ tech stack
STACK = [
    ("Frontend", "#F472B6", [("angular", "Angular"), ("ts", "TypeScript"), ("tailwind", "Tailwind")]),
    ("Mobile",   "#2DD4BF", [("flutter", "Flutter"), ("dart", "Dart")]),
    ("Backend",  "#38BDF8", [("go", "Go"), ("fastapi", "FastAPI"), ("py", "Python"), ("php", "PHP")]),
    ("Database", "#FBBF24", [("postgres", "PostgreSQL"), ("mongodb", "MongoDB"), ("mysql", "MySQL"), ("firebase", "Firebase")]),
    ("Tools",    VIOLET,    [("git", "Git"), ("figma", "Figma")]),
]


def stack():
    rows, y, n, ROW = [], 90, 0, 56
    for r, (group, color, items) in enumerate(STACK):
        if r:
            rows.append(f'<rect x="26" y="{y-8}" width="{W-52}" height="1" fill="#FFFFFF" fill-opacity=".05"/>')
        rows.append(f'''<rect x="26" y="{y+9}" width="4" height="22" rx="2" fill="{color}"/>
<text x="42" y="{y+25.5}" font-family="{MONO}" font-size="13" font-weight="600" letter-spacing="1.5" fill="{color}">{group.upper()}</text>''')
        x = 170
        for sid, label in items:
            w = 50 + len(label) * 8.6 + 16
            uri = fetch_data_uri(f"https://skillicons.dev/icons?i={sid}&theme=dark")
            rows.append(f'''<g class="c" style="animation-delay:{n*.05:.2f}s" transform="translate({x:.0f},{y})">
  <rect width="{w:.0f}" height="40" rx="20" fill="#1C1540" stroke="{BORDER}"/>
  <image x="8" y="7" width="26" height="26" href="{uri}" xlink:href="{uri}"/>
  <text x="44" y="25.5" font-family="{SANS}" font-size="15" fill="{TXT}">{label}</text>
</g>''')
            x += w + 12
            n += 1
        y += ROW
    h = y - ROW + 40 + 26
    body = '<style>.c{opacity:0;animation:pop .45s ease-out forwards}@keyframes pop{from{opacity:0}to{opacity:1}}</style>' + "".join(rows)
    return card(h, "Tech Stack", "layers", body)


# ═════════════════════════════════════════════════════════════ pinned repositories
LANG = {"TypeScript": "#3178C6", "Dart": "#00B4AB", "Python": "#FFD43B", "Go": "#00ADD8"}


def thumb_globe():
    rnd = random.Random(3)
    cx = cy = 42; R = 28
    mer = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{R*abs(math.cos(a)):.1f}" ry="{R}"/>' for a in [.3, .8, 1.25])
    par = "".join(f'<ellipse cx="{cx}" cy="{cy+R*math.sin(a):.1f}" rx="{R*math.cos(a):.1f}" ry="{R*math.cos(a)*.24:.1f}"/>' for a in [-.7, 0, .7])
    pts = [(cx + R * math.sin(rnd.uniform(-1.3, 1.3)) * math.cos(t), cy + R * math.sin(t)) for t in [rnd.uniform(-1.1, 1.1) for _ in range(8)]]
    links = "".join(f'<path d="M{a[0]:.0f} {a[1]:.0f} Q{(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2-10:.0f} {b[0]:.0f} {b[1]:.0f}"/>' for a, b in zip(pts, pts[2:]))
    nodes = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.8" fill="#E0F2FE"/>' for x, y in pts)
    return f'''<rect width="84" height="84" rx="12" fill="#081430"/><rect width="84" height="84" rx="12" fill="url(#tg)"/>
<circle cx="{cx}" cy="{cy}" r="{R+10}" fill="url(#tglow)"/>
<circle cx="{cx}" cy="{cy}" r="{R}" fill="#0B2A5C" stroke="#38BDF8" stroke-opacity=".85"/>
<g fill="none" stroke="#38BDF8" stroke-opacity=".35">{mer}{par}</g>
<g fill="none" stroke="#A5F3FC" stroke-opacity=".6" stroke-dasharray="2 2">{links}</g>{nodes}
<circle class="ping" cx="{pts[0][0]:.0f}" cy="{pts[0][1]:.0f}" r="2.5" fill="none" stroke="#7DD3FC"/>'''


def thumb_docs():
    return f'''<rect width="84" height="84" rx="12" fill="#1A1030"/><rect width="84" height="84" rx="12" fill="url(#tg)"/>
<circle cx="42" cy="44" r="34" fill="url(#tglow)"/>
<path d="M14 30 a4 4 0 0 1 4 -4 h14 l5 5 h29 a4 4 0 0 1 4 4 v31 a4 4 0 0 1 -4 4 h-48 a4 4 0 0 1 -4 -4z" fill="#4C1D95"/>
<rect x="26" y="14" width="30" height="40" rx="3" fill="#EDE9FE" transform="rotate(-8 41 34)"/>
<rect x="32" y="18" width="30" height="40" rx="3" fill="#FFFFFF"/>
<g fill="#A78BFA"><rect x="37" y="25" width="16" height="3" rx="1.5"/><rect x="37" y="32" width="20" height="2.5" rx="1.2"/><rect x="37" y="38" width="18" height="2.5" rx="1.2"/><rect x="37" y="44" width="12" height="2.5" rx="1.2"/></g>
<rect class="scan" x="30" y="20" width="34" height="3" rx="1.5" fill="#F0ABFC"/>
<path d="M14 42 h56 v24 a4 4 0 0 1 -4 4 h-48 a4 4 0 0 1 -4 -4z" fill="#7C3AED"/>
<path d="M14 42 h56 v3 h-56z" fill="#A78BFA"/>'''


def thumb_pm():
    rnd = random.Random(5)
    dots = "".join(
        f'<circle class="pm" style="animation-delay:-{rnd.uniform(0, 4):.1f}s" cx="{rnd.uniform(12, 72):.0f}" cy="{rnd.uniform(10, 46):.0f}" r="{rnd.choice([1.2, 1.6, 2.2, 3])}" fill="{rnd.choice(["#F0ABFC", "#C4B5FD", "#E9D5FF"])}"/>'
        for _ in range(16))
    return f'''<rect width="84" height="84" rx="12" fill="#1A0F2E"/><rect width="84" height="84" rx="12" fill="url(#tg)"/>
<circle cx="42" cy="34" r="30" fill="url(#tglow)"/>
{dots}
<rect x="14" y="52" width="56" height="22" rx="5" fill="#0F172A" stroke="#F472B6" stroke-opacity=".7"/>
<path d="M18 66 L26 66 L30 58 L36 70 L42 60 L48 64 L54 56 L66 56" fill="none" stroke="#F472B6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'''


PINNED = [
    ("pin-1-smartasset.svg", "SmartAsset", "Go · Angular", thumb_globe, "#38BDF8",
     ["BLE asset tracking with", "ESP32 gateways, a Go API", "and a live Angular UI."]),
    ("pin-2-schooldms.svg", "School DMS", "Go · Angular", thumb_docs, VIOLET,
     ["Multi-tenant document", "management SaaS for", "schools, with OCR + AI."]),
    ("pin-3-pm01.svg", "PM0.1 ML", "Python · FastAPI", thumb_pm, "#F472B6",
     ["Senior project: predicts", "PM0.1 from low-cost", "sensors — R² 95.6%."]),
]


def pinned(name, lang, thumb, accent, desc):
    w, h = 292, 172
    d = "".join(f'<text x="114" y="{72+i*18}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(desc))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>.ping{{animation:ping 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes ping{{0%{{transform:scale(1);opacity:1}}100%{{transform:scale(4);opacity:0}}}}
.pm{{animation:drift 4s ease-in-out infinite}}@keyframes drift{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(3px,-4px)}}}}
.scan{{animation:scan 2.6s ease-in-out infinite}}@keyframes scan{{0%,100%{{transform:translateY(0);opacity:.9}}50%{{transform:translateY(34px);opacity:.5}}}}</style>
<defs>
  <linearGradient id="b" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="{CARD_A}"/><stop offset="1" stop-color="{CARD_B}"/></linearGradient>
  <linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{accent}" stop-opacity=".25"/><stop offset="1" stop-color="#4C1D95" stop-opacity=".35"/></linearGradient>
  <radialGradient id="tglow"><stop offset=".4" stop-color="{accent}" stop-opacity=".35"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="url(#b)" stroke="{BORDER}" stroke-width="1.5"/>
<g transform="translate(16,18)">{thumb()}<rect x=".5" y=".5" width="83" height="83" rx="11.5" fill="none" stroke="{accent}" stroke-opacity=".45"/></g>
<text x="114" y="38" font-family="{SANS}" font-size="16" font-weight="700" fill="{TXT}">{esc(name)}</text>
<rect x="{w-62}" y="22" width="46" height="20" rx="10" fill="none" stroke="{MUTED}" stroke-opacity=".55"/>
<text x="{w-39}" y="36" text-anchor="middle" font-family="{SANS}" font-size="11" fill="{MUTED}">Public</text>
{d}
<line x1="16" y1="130" x2="{w-16}" y2="130" stroke="#FFFFFF" stroke-opacity=".06"/>
<circle cx="22" cy="150" r="5.5" fill="{LANG[lang.split(' · ')[0]]}"/>
<text x="34" y="154.5" font-family="{SANS}" font-size="13" fill="{MUTED}">{lang}</text>
<text x="{w-16}" y="154.5" text-anchor="end" font-family="{SANS}" font-size="13" fill="{LILAC}">View →</text>
</svg>'''


# ═════════════════════════════════════════════════════════════ contact
CONTACT = [("btn-email.svg", "Email", "gmail", "EA4335"), ("btn-github.svg", "GitHub", "github", "FFFFFF"),
           ("btn-facebook.svg", "Facebook", "facebook", "0866FF"), ("btn-instagram.svg", "Instagram", "instagram", "E4405F")]


def button(label, slug, color):
    uri = fetch_data_uri(f"https://cdn.simpleicons.org/{slug}/{color}")
    w = 58 + len(label) * 9.4 + 20
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w:.0f}" height="48" viewBox="0 0 {w:.0f} 48">
<defs><linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="#241A4D"/><stop offset="1" stop-color="#17112F"/></linearGradient></defs>
<rect x="1" y="1" width="{w-2:.0f}" height="46" rx="23" fill="url(#b)" stroke="{BORDER}" stroke-width="1.5"/>
<image x="20" y="13" width="22" height="22" href="{uri}" xlink:href="{uri}"/>
<text x="54" y="30" font-family="{SANS}" font-size="16" fill="{TXT}">{label}</text>
</svg>'''


def contact_header():
    return card(84, "Connect with Me", "send", "")


# ═════════════════════════════════════════════════════════════ footer
def footer():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="64" viewBox="0 0 {W} 64">
<style>.t{{fill:#57507A}}@media (prefers-color-scheme: dark){{.t{{fill:{MUTED}}}}}</style>
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient></defs>
<rect y="8" width="{W}" height="1" fill="{VIOLET}" fill-opacity=".25"/>
<text class="t" x="2" y="42" font-family="{SANS}" font-size="14">© 2026 Pumipath Muangthong</text>
<rect x="{W-300}" y="37" width="80" height="2" rx="1" fill="url(#l)"/>
<text x="{W-2}" y="42" text-anchor="end" font-family="{SANS}" font-size="15" font-style="italic" fill="{VIOLET}">Code · Create · Inspire</text>
</svg>'''


if __name__ == "__main__":
    save("banner.svg", art.banner())
    save("about.svg", art.about())
    save("tech-stack.svg", stack())
    for fn, *args in PINNED:
        save(fn, pinned(*args))
    save("pinned.svg", card(84, "Pinned Repositories", "bookmark", "", right_label="View all"))
    for fn, *args in CONTACT:
        save(fn, button(*args))
    save("contact.svg", contact_header())
    save("footer.svg", footer())
    print("assets written to", OUT)
