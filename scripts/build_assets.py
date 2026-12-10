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
STACK = [("angular", "Angular"), ("ts", "TypeScript"), ("tailwind", "Tailwind"), ("flutter", "Flutter"),
         ("dart", "Dart"), ("go", "Go"), ("fastapi", "FastAPI"), ("py", "Python"), ("php", "PHP"),
         ("postgres", "PostgreSQL"), ("mongodb", "MongoDB"), ("mysql", "MySQL"), ("firebase", "Firebase"),
         ("git", "Git"), ("figma", "Figma")]


def stack():
    chips, x, y = [], 26, 92
    for i, (sid, label) in enumerate(STACK):
        w = 50 + len(label) * 8.6 + 16
        if x + w > W - 26:
            x, y = 26, y + 52
        uri = fetch_data_uri(f"https://skillicons.dev/icons?i={sid}&theme=dark")
        chips.append(f'''<g class="c" style="animation-delay:{i*.05:.2f}s" transform="translate({x:.0f},{y})">
  <rect width="{w:.0f}" height="40" rx="20" fill="#1C1540" stroke="{BORDER}"/>
  <image x="8" y="7" width="26" height="26" href="{uri}" xlink:href="{uri}"/>
  <text x="44" y="25.5" font-family="{SANS}" font-size="15" fill="{TXT}">{label}</text>
</g>''')
        x += w + 12
    h = y + 40 + 28
    body = '<style>.c{opacity:0;animation:pop .45s ease-out forwards}@keyframes pop{from{opacity:0}to{opacity:1}}</style>' + "".join(chips)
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


def thumb_cafe():
    return f'''<rect width="84" height="84" rx="12" fill="#1A1030"/><rect width="84" height="84" rx="12" fill="url(#tg)"/>
<circle cx="42" cy="46" r="34" fill="url(#tglow)"/>
<g fill="none" stroke="#E9D5FF" stroke-width="2.4" stroke-linecap="round" class="steam">
  <path d="M33 30 c-4 -5 4 -8 0 -13"/><path d="M42 28 c-4 -5 4 -8 0 -13"/><path d="M51 30 c-4 -5 4 -8 0 -13"/>
</g>
<path d="M22 36 h40 v12 a16 16 0 0 1 -16 16 h-8 a16 16 0 0 1 -16 -16z" fill="#7C3AED"/>
<path d="M22 36 h40 v5 h-40z" fill="#A78BFA"/>
<path d="M62 40 h4 a7 7 0 0 1 0 14 h-5" fill="none" stroke="#7C3AED" stroke-width="4"/>
<ellipse cx="42" cy="70" rx="26" ry="4" fill="#C4B5FD" opacity=".35"/>'''


def thumb_spend():
    return f'''<rect width="84" height="84" rx="12" fill="#0B1A24"/><rect width="84" height="84" rx="12" fill="url(#tg)"/>
<circle cx="42" cy="42" r="34" fill="url(#tglow)"/>
<rect x="24" y="12" width="36" height="62" rx="7" fill="#0F172A" stroke="#5EEAD4" stroke-width="2"/>
<rect x="36" y="16" width="12" height="2.5" rx="1.2" fill="#5EEAD4" opacity=".6"/>
<g fill="#2DD4BF"><rect x="30" y="50" width="5" height="14" rx="1"/><rect x="38" y="42" width="5" height="22" rx="1"/><rect x="46" y="54" width="5" height="10" rx="1"/></g>
<path d="M30 38 L38 32 L45 36 L54 26" fill="none" stroke="#C4B5FD" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="62" cy="64" r="10" fill="#FBBF24"/><text x="62" y="68.5" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="800" fill="#78350F">฿</text>'''


PINNED = [
    ("pin-smartasset.svg", "SmartAsset", "Go", thumb_globe, "#38BDF8",
     ["BLE asset tracking with", "ESP32 gateways, a Go API", "and a live Angular UI."]),
    ("pin-ppcafe.svg", "PPcafe", "TypeScript", thumb_cafe, VIOLET,
     ["Café management system", "— orders, menu and", "back-office in one place."]),
    ("pin-spendlog.svg", "SpendLog", "Dart", thumb_spend, "#2DD4BF",
     ["Personal expense tracker", "mobile app built with", "Flutter."]),
]


def pinned(name, lang, thumb, accent, desc):
    w, h = 292, 172
    d = "".join(f'<text x="114" y="{72+i*18}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(l)}</text>' for i, l in enumerate(desc))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>.ping{{animation:ping 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes ping{{0%{{transform:scale(1);opacity:1}}100%{{transform:scale(4);opacity:0}}}}
.steam path{{animation:st 2.4s ease-in-out infinite}}.steam path:nth-child(2){{animation-delay:-.8s}}.steam path:nth-child(3){{animation-delay:-1.6s}}@keyframes st{{0%,100%{{opacity:.2;transform:translateY(2px)}}50%{{opacity:1;transform:translateY(-2px)}}}}</style>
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
<circle cx="22" cy="150" r="5.5" fill="{LANG[lang]}"/>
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
    save("stack.svg", stack())
    for fn, *args in PINNED:
        save(fn, pinned(*args))
    save("pinned.svg", card(84, "Pinned Repositories", "bookmark", "", right_label="View all"))
    for fn, *args in CONTACT:
        save(fn, button(*args))
    save("contact.svg", contact_header())
    save("footer.svg", footer())
    print("assets written to", OUT)
