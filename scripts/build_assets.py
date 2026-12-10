"""Builds the static profile SVGs into ../assets.  Run:  python scripts/build_assets.py
Needs network once (embeds tech logos from skillicons.dev / simpleicons.org as data URIs,
because GitHub blocks external images inside an <img>-loaded SVG)."""
import base64, math, os, random, urllib.request
from theme import *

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


# ═════════════════════════════════════════════════════════════ banner
def banner():
    W, H = 1200, 400
    rnd = random.Random(7)
    stars = []
    for i in range(90):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, 250), rnd.choice([.6, .8, 1, 1.3, 1.7])
        stars.append(f'<circle class="tw t{i%3}" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#F3EDFF"/>')
    petals = []
    for i in range(16):
        x = rnd.uniform(380, 1260); d = rnd.uniform(0, 12); dur = rnd.uniform(9, 15); s = rnd.uniform(.7, 1.4)
        c = rnd.choice([VIOLET, "#D8B4FE", "#E879F9", LILAC])
        petals.append(f'<g transform="translate({x:.0f},-20) scale({s:.2f})"><ellipse class="pt" style="animation-delay:-{d:.1f}s;animation-duration:{dur:.1f}s" rx="4.5" ry="2.2" fill="{c}" opacity=".85"/></g>')
    pines = []
    for x, h in [(470, 70), (500, 95), (532, 60), (585, 85), (900, 80), (935, 105), (968, 70), (640, 55), (860, 60)]:
        base = 330
        pts = []
        for k in range(3):
            top = base - h + k * h * .28
            wdt = 12 + k * 9
            pts.append(f'<path d="M{x} {top:.0f} L{x+wdt} {top+h*.42:.0f} L{x-wdt} {top+h*.42:.0f}Z"/>')
        pines.append(f'<g fill="#120A2C">{"".join(pts)}<rect x="{x-2}" y="{base-h*.15:.0f}" width="4" height="{h*.2:.0f}"/></g>')

    # pagoda: five tiers with up-curved eaves
    tiers, y, bw = [], 300, 74
    for i in range(5):
        h = 24 - i * 1.5
        ew = bw + 26
        tiers.append(f'<rect x="{-bw/2+6:.0f}" y="{y-h:.0f}" width="{bw-12:.0f}" height="{h:.0f}"/>')
        tiers.append(f'<path d="M{-ew/2:.0f} {y-h-2:.0f} Q{-ew/2+14:.0f} {y-h-6:.0f} {-bw/2+4:.0f} {y-h-12:.0f} L{bw/2-4:.0f} {y-h-12:.0f} Q{ew/2-14:.0f} {y-h-6:.0f} {ew/2:.0f} {y-h-2:.0f} Q{ew/2-6:.0f} {y-h-6:.0f} {ew/2-10:.0f} {y-h-6:.0f} L{-ew/2+10:.0f} {y-h-6:.0f} Q{-ew/2+6:.0f} {y-h-6:.0f} {-ew/2:.0f} {y-h-2:.0f}Z"/>')
        tiers.append(f'<rect x="-10" y="{y-h+6:.0f}" width="20" height="{h-6:.0f}" fill="#F0ABFC" fill-opacity=".35"/>' if i < 3 else "")
        y -= h + 12; bw -= 10
    tiers.append(f'<rect x="-1.5" y="{y-48:.0f}" width="3" height="50"/>')
    for k in range(5):
        tiers.append(f'<circle cx="0" cy="{y-8-k*8:.0f}" r="{4-k*.5:.1f}"/>')
    pagoda = f'<g transform="translate(735,0)" fill="#140B30">{"".join(tiers)}</g>'

    # swordsman (original stylised silhouette), feet at origin, facing left
    sword_man = f'''
<g transform="translate(1020,356)">
  <ellipse cx="-10" cy="-150" rx="150" ry="170" fill="url(#back)"/>
  <path d="M-150 4 C-110 -20 -50 -26 10 -22 C70 -20 130 -10 190 10 L190 60 L-170 60Z" fill="#07041A"/>
  <g class="scarf" fill="#0A0620">
    <path d="M14 -206 C50 -214 80 -200 120 -214 C104 -196 74 -192 44 -194 C34 -195 22 -198 14 -200Z"/>
    <path d="M14 -200 C46 -198 70 -182 106 -186 C88 -172 60 -176 36 -184 C28 -187 20 -192 14 -196Z"/>
  </g>
  <g fill="#07041A" filter="url(#rim)">
    <path d="M30 -136 L104 -176 L107 -171 L34 -130Z"/>
    <rect x="24" y="-142" width="5" height="16" rx="1" transform="rotate(-28 26 -134)"/>
    <path d="M-16 -128 L46 -128 L76 -4 L80 2 L30 2 L10 -66 L-2 -66 L-20 2 L-74 2 L-70 -4Z"/>
    <path d="M-36 -206 C-20 -212 18 -212 34 -206 L48 -168 L44 -124 L-42 -124 L-46 -168Z"/>
    <path d="M-30 -200 C-52 -186 -70 -160 -78 -126 C-66 -118 -52 -118 -42 -126 L-30 -170Z"/>
    <path d="M30 -200 C46 -190 54 -170 56 -146 C50 -136 40 -134 32 -138 L28 -172Z"/>
    <circle cx="0" cy="-220" r="13"/>
    <path d="M-66 -226 Q-24 -236 0 -262 Q24 -236 66 -226 Q30 -232 0 -232 Q-30 -232 -66 -226Z"/>
    <path d="M-12 -232 L-14 -222 L14 -222 L12 -232Z"/>
  </g>
  <rect x="-44" y="-128" width="90" height="7" fill="#1E1446"/>
  <g stroke="#2A1D5A" stroke-width="1.2" fill="none">
    <path d="M6 -120 L4 -70"/><path d="M28 -120 L50 -10"/><path d="M-10 -120 L-40 -8"/>
  </g>
  <path d="M-62 -122 L-42 -150" stroke="#07041A" stroke-width="7" stroke-linecap="round"/>
  <path d="M-66 -118 L-56 -128" stroke="#C4B5FD" stroke-width="3" stroke-linecap="round"/>
  <path class="blade" d="M-64 -120 Q-150 -66 -250 -34" stroke="url(#blade)" stroke-width="5" fill="none" stroke-linecap="round" filter="url(#bglow)"/>
  <path d="M-64 -120 Q-150 -66 -250 -34" stroke="#F8F2FF" stroke-width="1.4" fill="none" stroke-linecap="round"/>
</g>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
  .tw{{animation:tw 3.2s ease-in-out infinite}} .t1{{animation-delay:-1.1s}} .t2{{animation-delay:-2.2s;animation-duration:4.4s}}
  @keyframes tw{{0%,100%{{opacity:.95}}50%{{opacity:.15}}}}
  .pt{{animation:fall 12s linear infinite}}
  @keyframes fall{{0%{{transform:translate(0,0) rotate(0)}}100%{{transform:translate(-420px,460px) rotate(720deg)}}}}
  .moon{{animation:pulse 6s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:.85}}}}
  .cl{{animation:drift 40s linear infinite}} .cl2{{animation:drift 60s linear infinite reverse}}
  @keyframes drift{{0%{{transform:translateX(-80px)}}50%{{transform:translateX(80px)}}100%{{transform:translateX(-80px)}}}}
  .scarf{{transform-origin:14px -200px;animation:sway 3.2s ease-in-out infinite}}
  @keyframes sway{{0%,100%{{transform:rotate(0)}}50%{{transform:rotate(-4deg)}}}}
  .blade{{animation:gl 2.6s ease-in-out infinite}}
  @keyframes gl{{0%,100%{{opacity:.75}}50%{{opacity:1}}}}
  .in{{opacity:0;animation:rise 1s .2s ease-out forwards}} .in2{{animation-delay:.6s}}
  @keyframes rise{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
</style>
<defs>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="22"/></clipPath>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#080517"/><stop offset=".55" stop-color="#22104A"/><stop offset="1" stop-color="#4A2289"/>
  </linearGradient>
  <radialGradient id="moonf" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#E9DDFF"/><stop offset="1" stop-color="#C9B3FF"/></radialGradient>
  <radialGradient id="moonglow"><stop offset="0" stop-color="#C084FC" stop-opacity=".7"/><stop offset=".45" stop-color="#8B5CF6" stop-opacity=".25"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>
  <linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A78BFA" stop-opacity="0"/><stop offset="1" stop-color="#A78BFA" stop-opacity=".28"/></linearGradient>
  <linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#05030F" stop-opacity=".88"/><stop offset=".45" stop-color="#05030F" stop-opacity=".35"/><stop offset=".7" stop-color="#05030F" stop-opacity="0"/></linearGradient>
  <linearGradient id="blade" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5D0FE"/><stop offset="1" stop-color="#A855F7"/></linearGradient>
  <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DDD0FF"/></linearGradient>
  <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="#E879F9" stop-opacity="0"/></linearGradient>
  <filter id="bglow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="rim" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="-2.5" dy="-1.5" stdDeviation="1.2" flood-color="#B98CFF" flood-opacity=".95"/></filter>
  <radialGradient id="back"><stop offset="0" stop-color="#8B5CF6" stop-opacity=".35"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>
  <filter id="soft"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  {"".join(stars)}
  <circle class="moon" cx="800" cy="120" r="150" fill="url(#moonglow)"/>
  <circle cx="800" cy="120" r="58" fill="url(#moonf)"/>
  <circle cx="780" cy="105" r="9" fill="#CDB8FF" opacity=".45"/><circle cx="822" cy="138" r="12" fill="#CDB8FF" opacity=".35"/><circle cx="812" cy="96" r="5" fill="#CDB8FF" opacity=".4"/>
  <g filter="url(#soft)" opacity=".55">
    <ellipse class="cl" cx="760" cy="150" rx="150" ry="10" fill="#6D4BC4"/>
    <ellipse class="cl2" cx="560" cy="110" rx="120" ry="8" fill="#5B3AA8"/>
  </g>
  <path d="M0 300 C120 250 220 270 330 240 C430 214 520 250 620 222 C720 196 820 240 930 214 C1040 190 1120 230 1200 210 V400 H0Z" fill="#2B1660" opacity=".85"/>
  {pagoda}
  <path d="M0 330 C140 300 260 318 400 296 C520 278 640 306 760 296 C880 286 1000 300 1200 282 V400 H0Z" fill="#1A0E3E"/>
  {"".join(pines)}
  <rect y="250" width="{W}" height="110" fill="url(#fog)"/>
  <path d="M0 352 C200 340 420 360 640 348 C820 338 980 356 1200 344 V400 H0Z" fill="#0D0722"/>
  {sword_man}
  {"".join(petals)}
  <rect width="{W}" height="{H}" fill="url(#shade)"/>
  <rect y="{H-3}" width="{W}" height="3" fill="url(#edge)"/>
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="21.5" fill="none" stroke="{VIOLET}" stroke-opacity=".45" stroke-width="1.5"/>
<g class="in">
  <text x="64" y="150" font-family="{MONO}" font-size="14" fill="{LILAC}" letter-spacing="3">DEVELOPER · GAMER · ANIME LOVER</text>
  <text x="62" y="214" font-family="{SANS}" font-size="56" font-weight="800" fill="url(#name)" letter-spacing="-.5">Pumipath Muangthong</text>
</g>
<g class="in in2">
  <text x="64" y="256" font-family="{SANS}" font-size="21" font-style="italic" fill="#DCD2FF">/ Design &amp; Develop for a Better Tomorrow /</text>
  <rect x="64" y="284" width="64" height="3" rx="1.5" fill="{VIOLET}"/>
  <rect x="136" y="284" width="18" height="3" rx="1.5" fill="{VIOLET}" opacity=".5"/>
</g>
</svg>'''


# ═════════════════════════════════════════════════════════════ about
def about():
    rows = [("code", "Full-Stack Developer — Angular, Flutter, Go &amp; FastAPI"),
            ("gamepad", "Passionate about technology, games and anime"),
            ("rocket", "Always learning — currently exploring Go &amp; cloud deployment")]
    body = ""
    for i, (ic, t) in enumerate(rows):
        y = 104 + i * 38
        body += f'<g class="r" style="animation-delay:{.15+i*.18:.2f}s">{icon(ic, 34, y-18, 22, LILAC, 1.8)}<text x="72" y="{y}" font-family="{SANS}" font-size="17" fill="{TXT}">{t}</text></g>'
    body = '<style>.r{opacity:0;animation:in .6s ease-out forwards}@keyframes in{from{opacity:0;transform:translateX(-8px)}to{opacity:1;transform:none}}</style>' + body
    return card(214, "About Me", "user", body, stripes=True)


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


# ═════════════════════════════════════════════════════════════ featured project
def featured():
    rnd = random.Random(3)
    # network globe illustration, 280x190
    cx, cy, R = 140, 95, 66
    meridians = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{R*abs(math.cos(a)):.1f}" ry="{R}" />' for a in [0.25, 0.75, 1.2])
    parallels = "".join(f'<ellipse cx="{cx}" cy="{cy+R*math.sin(a):.1f}" rx="{R*math.cos(a):.1f}" ry="{R*math.cos(a)*.22:.1f}"/>' for a in [-0.8, -0.4, 0, 0.4, 0.8])
    nodes = []
    pts = []
    for i in range(14):
        th, ph = rnd.uniform(-1.2, 1.2), rnd.uniform(-1.4, 1.4)
        px, py = cx + R * math.sin(ph) * math.cos(th), cy + R * math.sin(th)
        pts.append((px, py))
    links = "".join(f'<path d="M{a[0]:.0f} {a[1]:.0f} Q{(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2-24:.0f} {b[0]:.0f} {b[1]:.0f}"/>' for a, b in zip(pts, pts[3:]))
    for i, (px, py) in enumerate(pts):
        nodes.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="2.6" fill="#E0F2FE"/>')
        if i % 4 == 0:
            nodes.append(f'<circle class="ping" style="animation-delay:-{i*.4:.1f}s" cx="{px:.0f}" cy="{py:.0f}" r="3" fill="none" stroke="#7DD3FC"/>')
    illo = f'''<g transform="translate(26,92)">
  <rect width="280" height="190" rx="12" fill="#081430"/>
  <rect width="280" height="190" rx="12" fill="url(#illo)"/>
  <circle cx="{cx}" cy="{cy}" r="{R+30}" fill="url(#gglow)"/>
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="#0B2A5C" fill-opacity=".7" stroke="#38BDF8" stroke-opacity=".8"/>
  <g fill="none" stroke="#38BDF8" stroke-opacity=".35" stroke-width="1">{meridians}{parallels}</g>
  <g fill="none" stroke="#A5F3FC" stroke-opacity=".55" stroke-width="1" stroke-dasharray="3 3">{links}</g>
  {"".join(nodes)}
  <g fill="none" stroke="#7DD3FC" stroke-opacity=".5"><rect x="18" y="22" width="44" height="26" rx="4"/><rect x="214" y="140" width="48" height="28" rx="4"/></g>
  <g fill="#7DD3FC" fill-opacity=".6"><rect x="24" y="30" width="22" height="3"/><rect x="24" y="37" width="30" height="3"/><rect x="220" y="148" width="30" height="3"/><rect x="220" y="155" width="20" height="3"/></g>
  <rect x=".5" y=".5" width="279" height="189" rx="11.5" fill="none" stroke="#38BDF8" stroke-opacity=".35"/>
</g>'''
    tags = ""
    tx = 336
    for label, col in [("Go", "#00ADD8"), ("Angular", "#DD0031"), ("PostgreSQL", "#4169E1"), ("ESP32 · BLE", "#14B8A6")]:
        w = len(label) * 8 + 26
        tags += f'<rect x="{tx}" y="196" width="{w}" height="26" rx="8" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-opacity=".55"/><text x="{tx+w/2}" y="213.5" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="600" fill="{TXT}">{label}</text>'
        tx += w + 8
    body = f'''<style>.ping{{animation:ping 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes ping{{0%{{transform:scale(1);opacity:1}}100%{{transform:scale(4);opacity:0}}}}</style>
{illo}
<text x="336" y="118" font-family="{SANS}" font-size="21" font-weight="700" fill="{TXT}">SmartAsset</text>
<rect x="460" y="100" width="58" height="24" rx="12" fill="none" stroke="{MUTED}" stroke-opacity=".6"/>
<text x="489" y="116.5" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{MUTED}">Public</text>
<text x="336" y="150" font-family="{SANS}" font-size="15.5" fill="{TXT}" fill-opacity=".9">Asset tracking with BLE beacons + a full asset-management workflow:</text>
<text x="336" y="173" font-family="{SANS}" font-size="15.5" fill="{TXT}" fill-opacity=".9">ESP32 gateways → Go API → PostgreSQL → live Angular dashboard.</text>
{tags}
{icon("book", 336, 244, 17, MUTED, 1.8)}
<text x="360" y="257" font-family="{SANS}" font-size="13.5" fill="{MUTED}">Lead developer · firmware to frontend · architecture overview</text>'''
    defs = '''<linearGradient id="illo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1E3A8A" stop-opacity=".5"/><stop offset="1" stop-color="#4C1D95" stop-opacity=".35"/></linearGradient>
<radialGradient id="gglow"><stop offset=".5" stop-color="#38BDF8" stop-opacity=".35"/><stop offset="1" stop-color="#38BDF8" stop-opacity="0"/></radialGradient>'''
    return card(306, "Featured Project", "bookmark", body, extra_defs=defs, right_label="View repo")


# ═════════════════════════════════════════════════════════════ small project cards
LANG = {"TypeScript": "#3178C6", "Dart": "#00B4AB", "Python": "#FFD43B", "Go": "#00ADD8"}
PROJECTS = [
    ("proj-ppcafe.svg", "PPcafe", "Web app", "TypeScript", ["Café management system — orders,", "menu and back-office."]),
    ("proj-spendlog.svg", "SpendLog", "Mobile", "Dart", ["Personal expense tracker", "built with Flutter."]),
    ("proj-ml.svg", "Ultrafine Particles", "ML", "Python", ["Senior project — predicts ultrafine", "particles from weather data."]),
    ("proj-discord.svg", "BOT_Discord", "Bot", "Go", ["Discord bot — a playground", "for practicing Go."]),
]


def project(name, tag, lang, desc):
    w, h = 440, 168
    d = "".join(f'<text x="24" y="{88+i*21}" font-family="{SANS}" font-size="14.5" fill="{MUTED}">{l}</text>' for i, l in enumerate(desc))
    tw = len(tag) * 7.6 + 22
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
  <linearGradient id="b" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="{CARD_A}"/><stop offset="1" stop-color="{CARD_B}"/></linearGradient>
  <radialGradient id="g" cx="1" cy="0" r="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".25"/><stop offset=".6" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#b)" stroke="{BORDER}" stroke-width="1.5"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="url(#g)"/>
{icon("book", 24, 26, 20, LILAC, 1.8)}
<text x="54" y="42" font-family="{SANS}" font-size="18" font-weight="700" fill="{TXT}">{name}</text>
<rect x="{w-24-tw:.0f}" y="24" width="{tw:.0f}" height="24" rx="12" fill="{VIOLET}" fill-opacity=".14" stroke="{VIOLET}" stroke-opacity=".5"/>
<text x="{w-24-tw/2:.0f}" y="40.5" text-anchor="middle" font-family="{SANS}" font-size="12" font-weight="600" fill="{LILAC}">{tag}</text>
{d}
<circle cx="30" cy="{h-28}" r="6" fill="{LANG[lang]}"/>
<text x="44" y="{h-23}" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{lang}</text>
<text x="{w-24}" y="{h-23}" text-anchor="end" font-family="{SANS}" font-size="13.5" fill="{LILAC}">View →</text>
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
    save("banner.svg", banner())
    save("about.svg", about())
    save("stack.svg", stack())
    save("featured.svg", featured())
    for fn, *args in PROJECTS:
        save(fn, project(*args))
    for fn, *args in CONTACT:
        save(fn, button(*args))
    save("contact.svg", contact_header())
    save("footer.svg", footer())
    print("assets written to", OUT)
