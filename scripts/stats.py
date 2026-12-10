"""Generates the live GitHub stats card from public data.
Usage:  python scripts/stats.py <username> <out.svg>
Uses GITHUB_TOKEN from the environment if present (higher API rate limit)."""
import base64, datetime as dt, json, math, os, re, sys, urllib.request
from theme import *

USER = sys.argv[1] if len(sys.argv) > 1 else "PoomITD65"
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "stats.svg")
TOKEN = os.environ.get("GITHUB_TOKEN")


def get(url, api=True):
    h = {"User-Agent": "profile-stats"}
    if api:
        h["Accept"] = "application/vnd.github+json"
        if TOKEN:
            h["Authorization"] = f"Bearer {TOKEN}"
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30).read()


def api(path):
    return json.loads(get("https://api.github.com" + path))


# ---------------------------------------------------------------- data
user = api(f"/users/{USER}")
repos = user["public_repos"]
commits = api(f"/search/commits?q=author:{USER}&per_page=1")["total_count"]

html = get(f"https://github.com/users/{USER}/contributions", api=False).decode()
days = {}  # id -> (date, level)
for m in re.finditer(r'data-date="(\d{4}-\d\d-\d\d)"\s+id="([^"]+)"\s+data-level="(\d)"', html):
    days[m.group(2)] = [m.group(1), int(m.group(3)), 0]
for m in re.finditer(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html):
    if m.group(1) in days:
        n = re.match(r"\s*(\d+)", m.group(2))
        days[m.group(1)][2] = int(n.group(1)) if n else 0
cal = sorted((dt.date.fromisoformat(d), lvl, n) for d, lvl, n in days.values())
total = sum(n for _, _, n in cal)
active = sum(1 for _, _, n in cal if n > 0)
best = run = 0
for _, _, n in cal:
    run = run + 1 if n > 0 else 0
    best = max(best, run)

# ---------------------------------------------------------------- render
H = 300
LV = ["#1F1940", "#3B2A7A", "#5B3BB8", "#8B5CF6", "#C4A1FF"]

# ring (share of days with activity)
frac = active / max(len(cal), 1)
r, cx, cy = 62, 112, 182
circ = 2 * math.pi * r
try:
    gh = "data:image/svg+xml;base64," + base64.b64encode(get("https://cdn.simpleicons.org/github/FFFFFF", api=False)).decode()
    logo = f'<image x="{cx-28}" y="{cy-28}" width="56" height="56" href="{gh}" xlink:href="{gh}"/>'
except Exception:
    logo = ""
ring = f'''<circle cx="{cx}" cy="{cy}" r="{r+20}" fill="url(#rg)"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#251C4F" stroke-width="13"/>
<circle class="arc" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#ring)" stroke-width="13" stroke-linecap="round"
  stroke-dasharray="{circ*max(frac,.02):.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})"/>
<circle cx="{cx}" cy="{cy}" r="{r-18}" fill="#120C29"/>
{logo}'''

metrics = [("book", f"{repos}", "Repositories"), ("commit", f"{commits:,}", "Commits"),
           ("activity", f"{total:,}", "Contributions · 1y"), ("flame", f"{best}", "Longest streak (days)")]
mx = 230
mrows = ""
for i, (ic, val, lab) in enumerate(metrics):
    y = 100 + i * 45
    mrows += f'''{icon(ic, mx, y, 22, "#FBBF24" if i == 0 else LILAC, 1.8)}
<text x="{mx+34}" y="{y+12}" font-family="{SANS}" font-size="19" font-weight="700" fill="{TXT}">{val}</text>
<text x="{mx+34}" y="{y+29}" font-family="{SANS}" font-size="12" fill="{MUTED}">{lab}</text>'''

# heatmap
hx, hy = 436, 116
ncols = ((cal[-1][0] - cal[0][0]).days + (cal[0][0].weekday() + 1) % 7) // 7 + 1 if cal else 53
step = (W - 26 - hx) / ncols
cell = round(step * .8, 1)
cells, months = [], []
if cal:
    start = cal[0][0] - dt.timedelta(days=(cal[0][0].weekday() + 1) % 7)  # Sunday-aligned
    last_month = None
    for d, lvl, n in cal:
        col = (d - start).days // 7
        row = (d.weekday() + 1) % 7
        x, y = hx + col * step, hy + row * step
        cells.append(f'<rect class="h" style="animation-delay:{col*0.015:.2f}s" x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="1.6" fill="{LV[lvl]}"><title>{n} on {d}</title></rect>')
        if d.day <= 7 and row == 0 and d.month != last_month:
            months.append(f'<text x="{x:.1f}" y="{hy+7*step+18:.0f}" font-family="{SANS}" font-size="11.5" fill="{MUTED}">{d.strftime("%b")}</text>')
            last_month = d.month
legend = "".join(f'<rect x="{W-26-36-5*12+i*12}" y="{hy+7*step+32:.0f}" width="9" height="9" rx="2" fill="{c}"/>' for i, c in enumerate(LV))

body = f'''<style>
  .arc{{animation:draw 1.4s ease-out}} @keyframes draw{{from{{stroke-dasharray:0 {circ:.1f}}}}}
  .h{{opacity:0;animation:in .4s ease-out forwards}} @keyframes in{{to{{opacity:1}}}}
</style>
{ring}
<text x="{cx}" y="{cy+r+32}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{MUTED}">{active} active days this year</text>
<line x1="410" y1="96" x2="410" y2="270" stroke="#FFFFFF" stroke-opacity=".07"/>
{mrows}
<text x="{hx}" y="100" font-family="{SANS}" font-size="15" font-weight="600" fill="{TXT}">Contributions in the last year</text>
{"".join(cells)}
{"".join(months)}
<text x="{W-26-36-5*12-6}" y="{hy+7*step+40:.0f}" text-anchor="end" font-family="{SANS}" font-size="11" fill="{MUTED}">Less</text>
{legend}
<text x="{W-26}" y="{hy+7*step+40:.0f}" text-anchor="end" font-family="{SANS}" font-size="11" fill="{MUTED}">More</text>'''

defs = f'''<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C084FC"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
<radialGradient id="rg"><stop offset=".6" stop-color="{PURPLE}" stop-opacity=".35"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>'''
stamp = dt.datetime.now(dt.timezone.utc).strftime("updated %d %b %Y")
svg = card(H, "GitHub Stats", "chart", body, extra_defs=defs, right_label="")
svg = svg.replace("</svg>", f'<text x="{W-26}" y="47" text-anchor="end" font-family="{SANS}" font-size="12" fill="{DIM}">{stamp}</text></svg>')
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(svg)
print(f"stats: repos={repos} commits={commits} contributions={total} active={active} streak={best} -> {OUT}")
