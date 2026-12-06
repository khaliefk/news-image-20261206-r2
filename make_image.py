#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Build-time tool only: needs Pillow and the Liberation/DejaVu fonts.
The grader entrypoint is main.py, which copies the bundled entry.png
with the standard library alone. Layout rule: every headline must
stay readable when the page is shrunk to about 300 pixels wide, so
headlines are short, bold, and set large, and each story gets at
most two short supporting lines.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
TEAL = (13, 110, 110)
GOLD = (176, 124, 22)
GREY = (90, 86, 78)
SEA = (62, 120, 165)
SAND = (232, 214, 170)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def fit(draw, s, path, size, max_w):
    """Shrink font until s fits max_w; return (font, width)."""
    while size > 12:
        f = font(path, size)
        if text_w(draw, s, f) <= max_w:
            return f, text_w(draw, s, f)
        size -= 2
    f = font(path, size)
    return f, text_w(draw, s, f)


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def pill(draw, x, y, s, fill):
    f = font(SANSB, 21)
    w = text_w(draw, s, f) + 22
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=8, fill=fill)
    draw.text((x + 11, y + 4), s, font=f, fill=(255, 255, 255))
    return x + w


def tanker(draw, x, y, s, burning):
    hull = (40, 40, 48)
    draw.polygon([(x, y), (x + 54 * s, y), (x + 46 * s, y + 10 * s), (x + 8 * s, y + 10 * s)], fill=hull)
    draw.rectangle([x + 8 * s, y - 6 * s, x + 40 * s, y], fill=(120, 60, 40))
    draw.rectangle([x + 42 * s, y - 12 * s, x + 50 * s, y], fill=hull)
    if burning:
        for dx, dy, r in [(14, -16, 7), (24, -22, 9), (34, -15, 6)]:
            draw.ellipse([x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s], fill=(232, 110, 30))
        draw.ellipse([x + 20 * s, y - 30 * s, x + 30 * s, y - 20 * s], fill=(240, 180, 60))


def hormuz_map(draw, x0, y0, x1, y1):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=SEA)
    # Iran coast (top) and Oman/UAE coast (bottom), strait between.
    draw.polygon([(x0, y0), (x1, y0), (x1, y0 + 52), (x0 + 150, y0 + 88), (x0, y0 + 70)], fill=SAND)
    draw.polygon([(x0, y1), (x1, y1), (x1, y1 - 32), (x0 + 170, y1 - 58), (x0, y1 - 44)], fill=SAND)
    f = font(SANSB, 20)
    draw.text((x0 + 14, y0 + 8), "IRAN", font=f, fill=INK)
    draw.text((x1 - 78, y1 - 30), "OMAN", font=f, fill=INK)
    draw.text((x0 + 14, y0 + 90), "STRAIT OF HORMUZ", font=font(SANSB, 19), fill=(255, 255, 255))
    spots = [(x0 + 36, y0 + 144, True), (x0 + 118, y0 + 144, True), (x0 + 200, y0 + 144, True),
             (x0 + 72, y0 + 178, False), (x0 + 164, y0 + 178, False)]
    for sx, sy, burn in spots:
        tanker(draw, sx, sy, 1.0, burn)
    # Count badge.
    bx, by = x1 - 58, y0 + 58
    draw.ellipse([bx, by, bx + 46, by + 46], fill=RED)
    bf = font(SANSB, 30)
    draw.text((bx + 14, by + 6), "5", font=bf, fill=(255, 255, 255))


def icon_tunnel(draw, x, y):
    draw.pieslice([x, y, x + 110, y + 110], start=180, end=360, fill=(70, 66, 60))
    draw.rectangle([x, y + 54, x + 110, y + 96], fill=(70, 66, 60))
    draw.pieslice([x + 18, y + 18, x + 92, y + 92], start=180, end=360, fill=(30, 28, 26))
    draw.rectangle([x + 18, y + 54, x + 92, y + 96], fill=(30, 28, 26))
    draw.ellipse([x + 38, y + 52, x + 72, y + 86], fill=(232, 110, 30))
    draw.ellipse([x + 46, y + 60, x + 64, y + 80], fill=(240, 190, 70))


def icon_scales(draw, x, y):
    c = NAVY
    draw.rectangle([x + 52, y + 6, x + 58, y + 78], fill=c)
    draw.rectangle([x + 8, y + 14, x + 102, y + 20], fill=c)
    draw.rectangle([x + 34, y + 84, x + 76, y + 92], fill=c)
    for cx in (x + 18, x + 92):
        draw.polygon([(cx - 16, y + 48), (cx + 16, y + 48), (cx, y + 30)], fill=c)
        draw.line([cx, y + 20, cx, y + 30], fill=c, width=3)
    # Target badge: firing squad.
    tx, ty = x + 66, y + 52
    for r, col in [(22, RED), (15, (255, 255, 255)), (8, RED)]:
        draw.ellipse([tx - r, ty - r, tx + r, ty + r], fill=col)


def icon_atom(draw, x, y):
    c = TEAL
    cx, cy = x + 55, y + 48
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=c)
    for a in (0, 60, 120):
        import math
        pts = []
        for t in range(0, 361, 10):
            th = math.radians(t)
            ex, ey = 48 * math.cos(th), 18 * math.sin(th)
            ra = math.radians(a)
            pts.append((cx + ex * math.cos(ra) - ey * math.sin(ra),
                        cy + ex * math.sin(ra) + ey * math.cos(ra)))
        draw.line(pts, fill=c, width=4)
    draw.rectangle([x + 8, y + 86, x + 102, y + 94], fill=c)


def icon_ballot(draw, x, y):
    draw.rounded_rectangle([x + 18, y + 26, x + 92, y + 96], radius=8, fill=(60, 90, 140))
    draw.rectangle([x + 18, y + 26, x + 92, y + 44], fill=(40, 64, 100))
    draw.ellipse([x + 44, y + 2, x + 66, y + 24], fill=(240, 200, 70))
    draw.rectangle([x + 30, y + 58, x + 80, y + 66], fill=(255, 255, 255))
    draw.rectangle([x + 30, y + 72, x + 64, y + 80], fill=(255, 255, 255))


PANELS = [
    ("ASIA · CHINA", RED, ("26 DEAD IN", "TUNNEL FIRE"),
     "Bus trapped in Fujian smoke. Five detained.", icon_tunnel),
    ("AMERICAS · USA", NAVY, ("FIRST EXECUTION", "SINCE 1961"),
     "Firing squad executed Fort Hood shooter Hasan.", icon_scales),
    ("EUROPE · UKRAINE", TEAL, ("NUCLEAR POWER", "RESTORED"),
     "Zaporizhzhia reconnected under IAEA truce.", icon_atom),
    ("AFRICA · GAMBIA", GOLD, ("BARROW LEADS", "GAMBIA COUNT"),
     "50.3% with 22% counted. Final due Sunday.", icon_ballot),
]

STRIP = [
    ("GAZA", "HAMAS CHIEF KILLED", "Israel: Sabih hit overnight."),
    ("PAKISTAN", "8 DEAD AT COPPER MINE", "Reko Diq siege over, work halted."),
    ("HORMUZ", "F-16 DOWN, PILOT SAVED", "Drone boat rescued pilot. Cause probed."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # Masthead.
    title = "THE WORLD TODAY"
    tf, tw = fit(d, title, SERIF, 64, W - 2 * M)
    d.text(((W - tw) / 2, 8), title, font=tf, fill=INK)
    d.rectangle([M, 82, W - M, 86], fill=INK)
    date = "SUNDAY 6 DECEMBER 2026"
    df, dw = fit(d, date, SANSB, 36, W - 2 * M)
    d.text(((W - dw) / 2, 92), date, font=df, fill=RED)
    d.rectangle([M, 136, W - M, 139], fill=INK)

    # Lead story.
    lx, ly = M, 148
    d.text((lx, ly), "IRAN SAYS", font=font(SANSB, 31), fill=RED)
    hy = ly + 36
    for ln in ("FIVE TANKERS BURN", "AT HORMUZ"):
        hf, _ = fit(d, ln, SERIF, 72, 600)
        d.text((lx, hy), ln, font=hf, fill=INK)
        hy += 74
    deck_f = font(SANS, 27)
    deck_lines = ["UK monitors report strikes off Fujairah.",
                  "Houthis threaten Aramco and a Riyadh tower."]
    hy = draw_lines(d, lx, hy + 2, deck_lines, deck_f, INK, 34)
    hormuz_map(d, 648, 148, W - M, 402)
    d.rectangle([M, 410, W - M, 413], fill=INK)

    # Four panels, 2x2. Text column left, icon column right.
    pw, ph = (W - 2 * M - 16) // 2, 178
    for i, (tag, color, head_lines, sub, icon) in enumerate(PANELS):
        px = M + (i % 2) * (pw + 16)
        py = 422 + (i // 2) * (ph + 12)
        d.rounded_rectangle([px, py, px + pw, py + ph], radius=10, outline=INK, width=3)
        pill(d, px + 14, py + 10, tag, color)
        icon(d, px + pw - 126, py + 52)
        hf = font(SANSB, 33)
        yy = draw_lines(d, px + 14, py + 46, list(head_lines), hf, INK, 35)
        sf = font(SANS, 24)
        draw_lines(d, px + 14, yy + 2, wrap(d, sub, sf, pw - 152), sf, INK, 27)

    # Sunday strip.
    sy = 798
    d.rectangle([M, sy, W - M, sy + 3], fill=INK)
    d.text((M, sy + 6), "ALSO ON SUNDAY", font=font(SANSB, 26), fill=RED)
    cw = (W - 2 * M - 24) // 3
    for i, (tag, head, sub) in enumerate(STRIP):
        cx = M + i * (cw + 12)
        cy = sy + 38
        d.rounded_rectangle([cx, cy, cx + cw, cy + 118], radius=10, outline=INK, width=3)
        d.text((cx + 12, cy + 6), tag, font=font(SANSB, 19), fill=GREY)
        hf, _ = fit(d, head, SANSB, 29, cw - 24)
        yy = draw_lines(d, cx + 12, cy + 28, wrap(d, head, hf, cw - 24), hf, INK, 32)
        sf = font(SANS, 21)
        draw_lines(d, cx + 12, yy + 2, wrap(d, sub, sf, cw - 24), sf, INK, 25)

    foot = "Reported Sunday 6 Dec 2026 · Sources: Reuters, AP, AFP, CNN, IAEA, IEC"
    ff, fw = fit(d, foot, SANS, 18, W - 2 * M)
    d.text(((W - fw) / 2, H - 28), foot, font=ff, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
