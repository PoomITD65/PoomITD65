"""Raster-based cards built from the artwork in ../art (banner + about)."""
import base64, io, os, random, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from theme import *

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(os.path.dirname(HERE), "art")
FONT_DIR = os.path.join(HERE, "fonts")
BRUSH = os.path.join(FONT_DIR, "KaushanScript-Regular.ttf")
BRUSH_URL = "https://github.com/google/fonts/raw/main/ofl/kaushanscript/KaushanScript-Regular.ttf"


def _font(size):
    if not os.path.exists(BRUSH):
        os.makedirs(FONT_DIR, exist_ok=True)
        urllib.request.urlretrieve(BRUSH_URL, BRUSH)
    return ImageFont.truetype(BRUSH, size)


def _jpeg_uri(img, q=84):
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "JPEG", quality=q, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def _glow_text(size, text, font, fill, glow, blur, pos):
    """Text on a transparent layer with a coloured glow behind it."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text(pos, text, font=font, fill=glow)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    ImageDraw.Draw(layer).text(pos, text, font=font, fill=fill)
    return layer


# ═════════════════════════════════════════════════════════════ banner
def banner():
    W, H = 1800, 600
    src = Image.open(os.path.join(ART, "banner.jpg")).convert("RGB")
    sw, sh = src.size
    ch = int(sw * H / W)
    src = src.crop((0, 30, sw, 30 + ch)).resize((W, H), Image.LANCZOS)

    # darken the left side so the lettering reads over the blossoms
    shade = Image.new("L", (W, H))
    for x in range(W):
        a = max(0, 1 - x / (W * .62))
        ImageDraw.Draw(shade).line([(x, 0), (x, H)], fill=int(200 * a ** 1.4))
    dark = Image.new("RGB", (W, H), (8, 4, 24))
    img = Image.composite(dark, src, shade).convert("RGBA")

    # lettering on a big canvas, then tilted like the mockup
    tw, th = 1500, 460
    txt = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    name = _font(92)
    sub = _font(38)
    txt = Image.alpha_composite(txt, _glow_text((tw, th), "Pumipath Muangthong", name, (255, 255, 255, 255), (168, 85, 247, 230), 12, (40, 90)))
    txt = Image.alpha_composite(txt, _glow_text((tw, th), "/ Design & Develop for a Better Tomorrow /", sub, (236, 228, 255, 255), (124, 58, 237, 200), 8, (64, 230)))
    # brush swoosh under the subtitle
    sw_layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(sw_layer)
    for i in range(240):
        t = i / 239
        x = 230 + t * 560
        y = 320 - 22 * t - 10 * (t - .5) ** 2
        r = 7 * (1 - abs(t - .35) * 1.3) + 1.5
        d.ellipse([x - r, y - r * .55, x + r, y + r * .55], fill=(168, 85, 247, 255))
    glow = sw_layer.filter(ImageFilter.GaussianBlur(10))
    txt = Image.alpha_composite(txt, glow)
    txt = Image.alpha_composite(txt, sw_layer)
    txt = txt.rotate(6, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(txt, (30, 110))

    uri = _jpeg_uri(img, 86)
    rnd = random.Random(11)
    petals = "".join(
        f'<g transform="translate({rnd.uniform(500, 1260):.0f},-20) scale({rnd.uniform(.7, 1.5):.2f})">'
        f'<ellipse class="pt" style="animation-delay:-{rnd.uniform(0, 14):.1f}s;animation-duration:{rnd.uniform(10, 16):.1f}s" rx="5" ry="2.4" fill="{rnd.choice(["#E9D5FF", "#D8B4FE", "#F0ABFC"])}" opacity=".9"/></g>'
        for _ in range(14))
    vw, vh = 1200, 400
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{vw}" height="{vh}" viewBox="0 0 {vw} {vh}">
<style>
  .pt{{animation:fall 12s linear infinite}}
  @keyframes fall{{0%{{transform:translate(0,0) rotate(0)}}100%{{transform:translate(-380px,460px) rotate(720deg)}}}}
  .moon{{animation:pulse 5s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{opacity:.15}}50%{{opacity:.45}}}}
</style>
<defs>
  <clipPath id="c"><rect width="{vw}" height="{vh}" rx="20"/></clipPath>
  <radialGradient id="mg"><stop offset="0" stop-color="#E9D5FF" stop-opacity=".9"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></radialGradient>
  <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="#E879F9" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#c)">
  <image width="{vw}" height="{vh}" href="{uri}" xlink:href="{uri}" preserveAspectRatio="xMidYMid slice"/>
  <circle class="moon" cx="{vw*0.44:.0f}" cy="{vh*0.21:.0f}" r="120" fill="url(#mg)"/>
  {petals}
  <rect y="{vh-3}" width="{vw}" height="3" fill="url(#edge)"/>
</g>
<rect x=".75" y=".75" width="{vw-1.5}" height="{vh-1.5}" rx="19.5" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-width="1.5"/>
</svg>'''


# ═════════════════════════════════════════════════════════════ about
def about():
    H = 220
    art = Image.open(os.path.join(ART, "about.jpg")).convert("RGB")
    aw = round(art.width * H / art.height)
    art = art.resize((aw * 2, H * 2), Image.LANCZOS)  # 2x for sharpness
    uri = _jpeg_uri(art, 86)
    x0 = W - aw + 70
    lines = ["Software Developer &amp; Game Enthusiast.",
             "Passionate about Technology and Anime.",
             "Always learning, always improving."]
    body = "".join(
        f'<text class="r" style="animation-delay:{.15 + i * .18:.2f}s" x="34" y="{110 + i * 30}" font-family="{SANS}" font-size="17" fill="{TXT}">{t}</text>'
        for i, t in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>.r{{opacity:0;animation:in .6s ease-out forwards}}@keyframes in{{from{{opacity:0;transform:translateX(-8px)}}to{{opacity:1;transform:none}}}}</style>
<defs>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  <linearGradient id="fade" x1="0" x2="1">
    <stop offset="0" stop-color="#0E0A22"/><stop offset=".30" stop-color="#0E0A22" stop-opacity=".92"/>
    <stop offset=".46" stop-color="#0E0A22" stop-opacity=".25"/><stop offset=".6" stop-color="#0E0A22" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".9"/><stop offset=".5" stop-color="{BORDER}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".7"/></linearGradient>
  <linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".55"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient>
</defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="#0E0A22"/>
  <image x="{x0}" y="0" width="{aw}" height="{H}" href="{uri}" xlink:href="{uri}"/>
  <rect width="{W}" height="{H}" fill="url(#fade)"/>
</g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="url(#edge)" stroke-width="1.5"/>
{icon("user", 30, 28, 26, VIOLET, 2.2)}
<text x="70" y="50" font-family="{SANS}" font-size="22" font-weight="700" fill="{TXT}">About Me</text>
<rect x="30" y="72" width="{W*0.55:.0f}" height="1" fill="url(#hl)"/>
{body}
</svg>'''
