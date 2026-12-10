"""Shared palette, fonts and card chrome for the profile SVGs."""
from xml.sax.saxutils import escape as esc

SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Inter','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code','SF Mono',Consolas,Menlo,monospace"

BG = "#0B0818"
CARD_A, CARD_B = "#18112F", "#100B22"
BORDER = "#3A2D70"
PURPLE, VIOLET, LILAC = "#7C3AED", "#A855F7", "#C4B5FD"
TXT, MUTED, DIM = "#EDE9FE", "#A49CC6", "#6E6694"

W = 900  # standard card width

# Lucide-style icon paths (24x24, stroke)
ICON = {
    "user": '<circle cx="12" cy="7" r="4"/><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/>',
    "layers": '<path d="M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "bookmark": '<path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/>',
    "send": '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "gamepad": '<path d="M6 11h4"/><path d="M8 9v4"/><path d="M15 12h.01"/><path d="M18 10h.01"/><path d="M17.32 5H6.68a4 4 0 0 0-3.978 3.59C2.604 9.416 2 14.456 2 16a3 3 0 0 0 3 3c1 0 1.5-.5 2-1l1.414-1.414A2 2 0 0 1 9.828 16h4.344a2 2 0 0 1 1.414.586L17 18c.5.5 1 1 2 1a3 3 0 0 0 3-3c0-1.545-.604-6.584-.685-7.258A4 4 0 0 0 17.32 5z"/>',
    "rocket": '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/>',
    "book": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>',
    "commit": '<circle cx="12" cy="12" r="3"/><path d="M3 12h6"/><path d="M15 12h6"/>',
    "activity": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "flame": '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
}


def icon(name, x, y, size=24, color=LILAC, width=2):
    s = size / 24
    return (f'<g transform="translate({x},{y}) scale({s:.3f})" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</g>')


def card(h, title, icon_name, body, w=W, extra_defs="", stripes=False, right_label=""):
    """A rounded purple glass card with an icon + title header."""
    stripe = ""
    if stripes:
        stripe = "".join(
            f'<path d="M{w-200+i*26} 1 h14 l-34 46 h-14z" fill="{VIOLET}" fill-opacity="{.10+i*.07:.2f}"/>'
            for i in range(6))
    right = ""
    if right_label:
        right = (f'<text x="{w-52}" y="47" text-anchor="end" font-family="{SANS}" font-size="15" fill="{LILAC}">{esc(right_label)}</text>'
                 + icon("arrow", w - 44, 33, 18, LILAC))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
  <linearGradient id="cbg" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="{CARD_A}"/><stop offset="1" stop-color="{CARD_B}"/></linearGradient>
  <linearGradient id="cedge" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".9"/><stop offset=".5" stop-color="{BORDER}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".6"/></linearGradient>
  <linearGradient id="hline" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient>
  <radialGradient id="cglow" cx="0" cy="0" r="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".22"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
  <clipPath id="cclip"><rect width="{w}" height="{h}" rx="18"/></clipPath>
  {extra_defs}
</defs>
<g clip-path="url(#cclip)">
  <rect width="{w}" height="{h}" fill="url(#cbg)"/>
  <rect width="{w*0.7:.0f}" height="{h}" fill="url(#cglow)"/>
  {stripe}
</g>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="url(#cedge)" stroke-width="1.5"/>
{icon(icon_name, 26, 26, 26, VIOLET, 2.2)}
<text x="66" y="48" font-family="{SANS}" font-size="22" font-weight="700" fill="{TXT}">{esc(title)}</text>
{right}
<rect x="26" y="70" width="{w-52}" height="1" fill="url(#hline)"/>
{body}
</svg>'''
