#!/usr/bin/env python3
"""Draw the news-image-20261129 front page.

Build-time only (needs Pillow). Writes repo/entry.png: a 1024x1024
newspaper front page, "The World in One Picture — Sunday 29 November
2026", drawn entirely in code. Deterministic: fixed palette, fixed
fonts, no timestamps, no randomness, no network.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26
CREAM = (247, 242, 231)
INK = (18, 18, 18)
RED = (179, 39, 30)
BLUE = (27, 42, 74)
GREY = (90, 90, 86)
GREEN = (31, 122, 60)
DARK_BLUE = (24, 38, 68)
GOLD = (201, 162, 39)
ORANGE = (214, 110, 44)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if text_w(draw, trial, fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def headline(draw, x, y, text, max_w, size, max_lines=2):
    """Serif-bold headline, shrinking until it fits in max_lines."""
    while size > 18:
        fnt = font(SERIF_B, size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            break
        size -= 2
    fnt = font(SERIF_B, size)
    lines = wrap(draw, text, fnt, max_w)
    lh = int(size * 1.12)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=INK)
        y += lh
    return y


def kicker(draw, x, y, text, size=15):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + int(size * 1.5)


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def thumb_frame(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    right = W - MARGIN

    # ---------- Masthead ----------
    name = "THE WORLD IN ONE PICTURE"
    nf = font(SERIF_B, 56)
    nw = text_w(d, name, nf)
    d.text(((W - nw) // 2, 18), name, font=nf, fill=INK)
    rule(d, MARGIN, right, 92, width=3)
    rule(d, MARGIN, right, 97, width=1)
    df = font(SANS_B, 15)
    d.text((MARGIN, 104), "SUNDAY, 29 NOVEMBER 2026", font=df, fill=INK)
    mid = "ONE DAY · ONE PAGE · ALL THE NEWS"
    d.text(((W - text_w(d, mid, df)) // 2, 104), mid, font=df, fill=INK)
    pr = "PRICE: FREE"
    d.text((right - text_w(d, pr, df), 104), pr, font=df, fill=INK)

    # ---------- Lead: Spain votes ----------
    y = 132
    y = kicker(d, MARGIN, y, "SPAIN · SNAP ELECTION", size=16)
    y = headline(d, MARGIN, y + 2,
                 "SPAIN VOTES — AND THE FAR RIGHT KNOCKS ON THE DOOR",
                 right - MARGIN, 50, max_lines=2)
    # Left column: deck + body (must end before the 470 rule)
    lx, lw = MARGIN, 556
    ly = 282
    ly = draw_wrapped(
        d, lx, ly,
        "38.7 million Spaniards vote in a snap election that could "
        "put the far right in government for the first time since "
        "Franco.",
        font(SERIF_I, 21), lw, leading=28)
    ly += 10
    draw_wrapped(
        d, lx, ly,
        "Polls open at 09:00 and close at 20:00 CET, with 350 Congress "
        "seats at stake and 176 needed for a majority — the day's "
        "defining contest in Europe.",
        font(SERIF, 17), lw, leading=23)
    # Right: hero illustration
    hx0, hy0, hx1, hy1 = 600, 282, right, 440
    d.rectangle([hx0, hy0, hx1, hy1], fill=BLUE)
    # Spanish bands across the top of the panel
    d.rectangle([hx0, hy0, hx1, hy0 + 14], fill=RED)
    d.rectangle([hx0, hy0 + 14, hx1, hy0 + 30], fill=GOLD)
    d.rectangle([hx0, hy0 + 30, hx1, hy0 + 44], fill=RED)
    # Hemicycle arc of seats
    cx, cy = (hx0 + hx1) // 2, hy1 - 18
    for ring, r in ((0, 108), (1, 84), (2, 60)):
        for k in range(9):
            ang = math.pi * (0.12 + 0.76 * k / 8.0)
            sx = cx + int(r * math.cos(ang))
            sy = cy - int(r * 0.62 * math.sin(ang))
            col = RED if (ring == 0 and k >= 6) else CREAM
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=col)
    # Ballot box
    bx0, by0, bx1, by1 = hx0 + 128, hy0 + 66, hx1 - 128, hy0 + 132
    d.rectangle([bx0, by0, bx1, by1], fill=CREAM, outline=INK, width=2)
    d.rectangle([bx0, by0, bx1, by0 + 10], fill=RED)
    d.line([(bx0 + 40, by0 + 2), (bx1 - 40, by0 + 2)], fill=INK, width=3)
    # Ballot paper going in (base overlapping the slot)
    d.polygon([(bx0 + 150, by0 - 20), (bx0 + 196, by0 - 20),
               (bx0 + 186, by0 + 6), (bx0 + 140, by0 + 6)],
              fill=(255, 255, 255), outline=INK)
    d.line([(bx0 + 156, by0 - 10), (bx0 + 184, by0 - 10)], fill=INK, width=2)
    d.line([(bx0 + 158, by0 - 3), (bx0 + 180, by0 - 3)], fill=INK, width=2)
    # Caption (one line, must end before the 470 rule)
    cf = font(SERIF_I, 13)
    cap = "38.7m vote today; 350 seats, 176 for a majority."
    d.text((hx0, hy1 + 10), cap, font=cf, fill=INK)
    rule(d, MARGIN, right, 470, width=2)

    # ---------- Second row: Taiwan | Hormuz ----------
    col_w = (right - MARGIN - 18) // 2
    # Taiwan
    tx = MARGIN
    ty = 484
    ty = kicker(d, tx, ty, "TAIWAN · ELECTION + REFERENDUM", size=14)
    ty = headline(d, tx, ty + 1,
                  "KMT WINS THE LOCALS — AND NUCLEAR POWER IS BACK",
                  col_w, 25, max_lines=2)
    th_y = ty + 6
    d.rectangle([tx, th_y, tx + col_w, 645], fill=(233, 226, 208))
    thumb_frame(d, tx, th_y, tx + col_w, 645)
    # Cooling tower silhouette
    d.polygon([(tx + 90, 645), (tx + 110, th_y + 24), (tx + 150, th_y + 24),
               (tx + 170, 645)], fill=GREY)
    d.ellipse([tx + 104, th_y + 16, tx + 156, th_y + 32], fill=GREY)
    # Ballot box
    d.rectangle([tx + 210, 600, tx + 300, 645], fill=CREAM,
                outline=INK, width=2)
    d.rectangle([tx + 210, 600, tx + 300, 610], fill=RED)
    # Green tick
    d.line([(tx + 330, 620), (tx + 352, 640), (tx + 400, 585)],
           fill=GREEN, width=8)
    # Hormuz
    hx = MARGIN + col_w + 18
    ty = 484
    ty = kicker(d, hx, ty, "HORMUZ · THE STRAIT ON EDGE", size=14)
    ty = headline(d, hx, ty + 1,
                  "TWO MORE TANKERS HIT MINES OFF KHASAB",
                  col_w, 25, max_lines=2)
    th_y = ty + 6
    d.rectangle([hx, th_y, hx + col_w, 645], fill=DARK_BLUE)
    thumb_frame(d, hx, th_y, hx + col_w, 645)
    # Sea + tanker
    d.rectangle([hx, 612, hx + col_w, 645], fill=(58, 84, 120))
    d.rectangle([hx + 60, 588, hx + 380, 612], fill=INK)
    d.rectangle([hx + 250, 566, hx + 300, 588], fill=INK)
    d.line([(hx + 60, 612), (hx + 380, 612)], fill=RED, width=3)
    # Mines
    for mx, my in ((hx + 60, 575), (hx + 420, 600)):
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=INK)
        for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12)):
            d.line([(mx, my), (mx + dx, my + dy)], fill=INK, width=2)
    # Smoke plume
    d.ellipse([hx + 300, 560, hx + 340, 596], fill=GREY)
    d.ellipse([hx + 322, 548, hx + 356, 584], fill=(120, 120, 114))
    rule(d, MARGIN, right, 658, width=2)

    # ---------- Third row: Kunar | Israel | Kuwait ----------
    cw = 312
    cols = [MARGIN, MARGIN + cw + 18, MARGIN + 2 * (cw + 18)]
    # Kunar
    cx0 = cols[0]
    cy = 672
    cy = kicker(d, cx0, cy, "AFGHANISTAN · KUNAR", size=13)
    cy = headline(d, cx0, cy + 1,
                  "SCHOOL BLAST KILLS 10, MOSTLY CHILDREN",
                  cw, 22, max_lines=2)
    ky0 = cy + 6
    d.rectangle([cx0, ky0, cx0 + cw, 824], fill=(226, 220, 206))
    thumb_frame(d, cx0, ky0, cx0 + cw, 824)
    # Schoolhouse
    d.rectangle([cx0 + 60, 776, cx0 + 190, 824], fill=CREAM,
                outline=INK, width=2)
    d.polygon([(cx0 + 50, 776), (cx0 + 125, 748), (cx0 + 200, 776)],
              fill=RED, outline=INK)
    d.rectangle([cx0 + 112, 796, cx0 + 138, 824], fill=INK)
    # Blast plume
    d.ellipse([cx0 + 210, 748, cx0 + 270, 800], fill=ORANGE)
    d.ellipse([cx0 + 232, 736, cx0 + 288, 784], fill=(120, 120, 114))
    # Israel
    cx0 = cols[1]
    cy = 672
    cy = kicker(d, cx0, cy, "ISRAEL · UNITY TALKS", size=13)
    cy = headline(d, cx0, cy + 1,
                  "NETANYAHU OFFERS EISENKOT TOP JOB FIRST",
                  cw, 22, max_lines=2)
    ky0 = cy + 6
    d.rectangle([cx0, ky0, cx0 + cw, 824], fill=(214, 220, 232))
    thumb_frame(d, cx0, ky0, cx0 + cw, 824)
    # Dome
    d.pieslice([cx0 + 116, 748, cx0 + 196, 800], 180, 360, fill=BLUE)
    d.rectangle([cx0 + 116, 796, cx0 + 196, 824], fill=BLUE)
    # Two facing silhouettes across a table
    d.ellipse([cx0 + 52, 768, cx0 + 76, 792], fill=INK)
    d.polygon([(cx0 + 44, 824), (cx0 + 84, 824), (cx0 + 78, 792),
               (cx0 + 50, 792)], fill=INK)
    d.ellipse([cx0 + 236, 768, cx0 + 260, 792], fill=INK)
    d.polygon([(cx0 + 228, 824), (cx0 + 268, 824), (cx0 + 262, 792),
               (cx0 + 234, 792)], fill=INK)
    d.rectangle([cx0 + 84, 800, cx0 + 228, 808], fill=INK)
    # Kuwait
    cx0 = cols[2]
    cy = 672
    cy = kicker(d, cx0, cy, "KUWAIT · DRONE DEBRIS", size=13)
    cy = headline(d, cx0, cy + 1,
                  "TWO ITALIANS KILLED AS INTERCEPTED DRONES FALL",
                  cw, 22, max_lines=2)
    ky0 = cy + 6
    d.rectangle([cx0, ky0, cx0 + cw, 824], fill=(20, 24, 40))
    thumb_frame(d, cx0, ky0, cx0 + cw, 824)
    # Skyline
    for bx, bw, bh in ((8, 44, 26), (60, 36, 40), (104, 52, 30),
                       (164, 40, 48), (212, 44, 34), (264, 36, 22)):
        d.rectangle([cx0 + bx, 824 - bh, cx0 + bx + bw, 824],
                    fill=(70, 76, 96))
    # Breaking drone
    d.ellipse([cx0 + 130, 748, cx0 + 182, 768], fill=(200, 200, 200))
    d.line([(cx0 + 130, 758), (cx0 + 96, 748)], fill=(200, 200, 200),
           width=4)
    d.line([(cx0 + 182, 758), (cx0 + 216, 748)], fill=(200, 200, 200),
           width=4)
    d.line([(cx0 + 156, 768), (cx0 + 190, 790)], fill=ORANGE, width=3)
    # Falling sparks
    for sx, sy in ((150, 776), (190, 792), (120, 800), (210, 782),
                   (170, 806)):
        d.ellipse([cx0 + sx - 3, sy - 3, cx0 + sx + 3, sy + 3],
                  fill=ORANGE)
    rule(d, MARGIN, right, 836, width=2)

    # ---------- In Brief ----------
    d.rectangle([MARGIN, 842, right, 872], fill=INK)
    d.text((MARGIN + 10, 847), "IN BRIEF", font=font(SANS_B, 20),
           fill=(255, 255, 255))
    briefs_l = [
        "CALIFORNIA — Magnitude 5.0 quake off the coast",
        "GAZA — Funerals for two MSF watchmen killed",
        "CLOUD ONE — Hackers breach US Air Force cloud",
        "BLACK FRIDAY — US online spend hits $13.1bn",
    ]
    briefs_r = [
        "DAVIS CUP — Spain reach the final, 2-0",
        "NEW ZEALAND — Election deadlock, kingmaker",
        "PERU — Eight killed in helicopter crash",
        "CANARY ISLANDS — 8 migrants dead off coast",
    ]
    bf = font(SANS, 15)
    by = 882
    for i, (bl, br) in enumerate(zip(briefs_l, briefs_r)):
        yy = by + i * 24
        for bx, txt in ((MARGIN, bl), (MARGIN + 502, br)):
            d.rectangle([bx, yy + 4, bx + 9, yy + 13], fill=RED)
            d.text((bx + 16, yy), txt, font=bf, fill=INK)
    rule(d, MARGIN, right, 980, width=1)

    # ---------- Footer ----------
    ff = font(SERIF_I, 13)
    ft = "Drawn entirely in code · No photographs · Headlines as reported on Sunday 29 November 2026"
    d.text(((W - text_w(d, ft, ff)) // 2, 986), ft, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
