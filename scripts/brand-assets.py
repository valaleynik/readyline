"""Builds the social media brand kit (profile pictures, cover banners, logo exports) into an output folder.

    python3 scripts/brand-assets.py /tmp/readyline-brand

Needs rsvg-convert and the Space Grotesk font installed (fc-list | grep "Space Grotesk").
"""
import os, re, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BRAND = os.path.join(ROOT, "web/public/brand")
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/readyline-brand"

MIDNIGHT, COBALT, MINT, CLOUD, MUTED = "#101935", "#2350F5", "#0FA77E", "#F4F6FB", "#545E7A"
R_GLYPH = "M70 0V496H194V440H212Q223 470 248.5 484.0Q274 498 308 498H368V386H306Q258 386 227.0 360.5Q196 335 196 282V0Z"
TAGLINE = "Know you're ready for your NJ insurance exam."
SUB = "Lessons and practice questions traced to New Jersey insurance law"
URL = "readylineprep.com"


def inner(path):
    s = open(path).read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    body = s[s.index(">") + 1 : s.rindex("</svg>")]
    return vb, body


LOGO_VB, LOGO = inner(os.path.join(BRAND, "readyline-logo.svg"))
_, LOGO_DARK = inner(os.path.join(BRAND, "readyline-logo-dark.svg"))
LOGO_W, LOGO_H = map(float, LOGO_VB.split()[2:])


def logo(x, y, w, dark=False):
    h = w * LOGO_H / LOGO_W
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h:.1f}" viewBox="{LOGO_VB}">{LOGO_DARK if dark else LOGO}</svg>'


def mark(cx, cy, size, fg="#FFFFFF", dot=MINT):
    """The "r." mark centred on (cx, cy); size is the height of the r."""
    s = size / 498  # glyph units to px
    gw = 368 * s
    dot_r = size * 0.26
    gap = size * 0.12
    total = gw + gap + 2 * dot_r
    x0 = cx - total / 2
    base = cy + size / 2
    return (
        f'<path fill="{fg}" transform="translate({x0 - 70 * s:.2f},{base:.2f}) scale({s:.5f},{-s:.5f})" d="{R_GLYPH}"/>'
        f'<circle cx="{x0 + gw + gap + dot_r:.2f}" cy="{base - dot_r:.2f}" r="{dot_r:.2f}" fill="{dot}"/>'
    )


def text(x, y, size, content, weight=700, fill=MIDNIGHT, anchor="start", family="Space Grotesk"):
    content = content.replace("&", "&amp;").replace("'", "&#8217;")
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{-0.02 * size:.2f}">{content}</text>')


def render(name, w, h, body, bg=None):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
    if bg:
        svg += f'<rect width="{w}" height="{h}" fill="{bg}"/>'
    svg += body + "</svg>"
    os.makedirs(os.path.dirname(os.path.join(OUT, name)), exist_ok=True)
    src = os.path.join(OUT, name.replace(".png", ".svg"))
    open(src, "w").write(svg)
    subprocess.run(["rsvg-convert", "-o", os.path.join(OUT, name), src], check=True)
    os.remove(src)


def banner(name, w, h, safe):
    """Cover banner: everything stays inside the safe box (x, y, width, height) that every crop shows."""
    sx, sy, sw, sh = safe
    # Space Grotesk bold runs about 0.56 of the font size per character
    title = min(sw / (len(TAGLINE) * 0.56), sh * 0.24)
    sub = title * 0.46
    lw = min(sw * 0.3, title * 6.2)
    lh = lw * LOGO_H / LOGO_W
    block = lh + title * 0.55 + title + sub * 1.9
    top = sy + (sh - block) / 2
    body = logo(sx, top, lw)
    body += text(sx + sw, top + lh * 0.72, round(sub * 1.05), URL, weight=500, fill=COBALT, anchor="end")
    base = top + lh + title * 0.55 + title * 0.8
    body += text(sx, base, round(title), TAGLINE)
    body += text(sx, base + sub * 1.9, round(sub), SUB, weight=500, fill=MUTED)
    # the brand's one accent: a cobalt edge with a mint "on track" segment
    bar = max(4, h * 0.03)
    body += f'<rect x="0" y="{h - bar:.1f}" width="{w}" height="{bar:.1f}" fill="{COBALT}"/>'
    body += f'<rect x="0" y="{h - bar:.1f}" width="{w * 0.18:.1f}" height="{bar:.1f}" fill="{MINT}"/>'
    render(name, w, h, body, bg="#FFFFFF")


def main():
    # profile pictures: full-bleed square, mark centred so it survives a circle crop
    render("profile/readyline-profile-cobalt-1080.png", 1080, 1080, mark(540, 540, 380), bg=COBALT)
    render("profile/readyline-profile-white-1080.png", 1080, 1080, mark(540, 540, 380, fg=MIDNIGHT, dot=MINT), bg="#FFFFFF")
    render("profile/readyline-profile-midnight-1080.png", 1080, 1080, mark(540, 540, 380), bg=MIDNIGHT)

    # cover banners at 2x where platforms recommend it; safe boxes keep text clear of crops and profile photos
    banner("covers/linkedin-company-cover-1128x191.png", 1128, 191, (330, 22, 740, 150))
    banner("covers/linkedin-personal-cover-1584x396.png", 1584, 396, (480, 60, 1010, 280))
    banner("covers/facebook-cover-1640x624.png", 1640, 624, (250, 110, 1140, 400))
    banner("covers/x-header-1500x500.png", 1500, 500, (380, 90, 1020, 300))
    banner("covers/youtube-banner-2560x1440.png", 2560, 1440, (507, 509, 1546, 423))

    # logo exports
    for w in (600, 1200, 2400):
        render(f"logo/readyline-logo-{w}.png", w, round(w * LOGO_H / LOGO_W), logo(0, 0, w))
        render(f"logo/readyline-logo-white-{w}.png", w, round(w * LOGO_H / LOGO_W), logo(0, 0, w, dark=True))
    render("logo/readyline-logo-on-white-1600x600.png", 1600, 600, logo(200, 300 - 1200 * LOGO_H / LOGO_W / 2, 1200), bg="#FFFFFF")
    render("logo/readyline-logo-on-midnight-1600x600.png", 1600, 600, logo(200, 300 - 1200 * LOGO_H / LOGO_W / 2, 1200, dark=True), bg=MIDNIGHT)
    for f in ("readyline-logo.svg", "readyline-logo-dark.svg", "readyline-mark.svg"):
        open(os.path.join(OUT, "logo", f.replace("-dark", "-white")), "w").write(open(os.path.join(BRAND, f)).read())

    # link preview for the website and shared posts
    og = logo(80, 80, 420)
    og += text(80, 360, 64, "Know you're ready for your")
    og += text(80, 440, 64, "NJ insurance exam.")
    og += text(80, 530, 30, SUB, weight=500, fill=MUTED)
    og += f'<rect x="0" y="606" width="1200" height="24" fill="{COBALT}"/><rect x="0" y="606" width="216" height="24" fill="{MINT}"/>'
    render("web/og-image-1200x630.png", 1200, 630, og, bg="#FFFFFF")

    # link preview for the free quiz (shared referral links point here)
    q = logo(80, 72, 300, dark=True)
    q += text(80, 300, 72, "How ready are you", fill="#FFFFFF")
    q += text(80, 384, 72, "for the NJ Life exam?", fill="#FFFFFF")
    q += text(80, 470, 32, "Take the free 10-question quiz. About five minutes.", weight=500, fill="#B7C0D8")
    for i in range(10):
        q += f'<rect x="{80 + i * 54}" y="532" width="46" height="10" rx="5" fill="{MINT if i < 3 else "#2A3557"}"/>'
    render("web/quiz-og-1200x630.png", 1200, 630, q, bg=MIDNIGHT)

    open(os.path.join(OUT, "COLORS.txt"), "w").write(
        "Readyline brand colors\n\n"
        f"Midnight (text, wordmark)  {MIDNIGHT}\nCobalt (primary, 'line' box)  {COBALT}\nMint (accent dot, on track)  {MINT}\n"
        f"Cloud (light backgrounds)  {CLOUD}\nMuted text  {MUTED}\n\n"
        "Fonts: Space Grotesk (headlines, bold 700), Inter (body text). Both free on Google Fonts.\n"
        "Profile pictures: use readyline-profile-cobalt-1080.png everywhere so the icon is the same on every platform.\n"
    )
    print("brand kit written to", OUT)


main()
