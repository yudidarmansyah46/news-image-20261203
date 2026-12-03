#!/usr/bin/env python3
"""Draw THE WORLD TODAY front page for Thursday 3 December 2026.

Run: python3 draw.py  -> writes entry.png (1024x1024) next to this file.
Only Pillow is needed, and only at draw time: the shipped main.py is
stdlib-only and copies the finished entry.png to the output.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (158, 22, 22)
BLUE = (24, 58, 110)
GREY = (90, 86, 78)
RULE = (60, 56, 48)
LIGHT = (232, 226, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=200) or [""])
    out = []
    for line in lines:
        while draw.textlength(line, font=fnt) > width and " " in line:
            approx = int(len(line) * width / max(1, draw.textlength(line, font=fnt)))
            cut = line.rfind(" ", 0, max(1, approx))
            if cut <= 0:
                break
            out.append(line[:cut])
            line = line[cut + 1:]
        out.append(line)
    return out


def para(draw, x, y, width, text, fnt, fill=INK, leading=4):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def rule(draw, x0, y, x1, weight=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=weight)


def box(draw, x0, y0, x1, y1, fill=None, outline=RULE, weight=2):
    draw.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=weight)


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_BOLD, 14)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 19


def skyline(draw, x0, y0, x1, y1):
    """Dawn skyline kept strictly inside its box: sun, towers, one dome."""
    draw.rectangle([x0, y0, x1, y1], fill=(214, 196, 168))
    draw.ellipse([x0 + 24, y0 + 6, x0 + 84, y0 + 66], fill=(232, 190, 110))
    for bx, bw, bh in [(0, 46, 46), (58, 40, 62), (110, 52, 42), (174, 44, 66),
                       (230, 56, 44), (298, 40, 60), (350, 48, 46), (410, 48, 58),
                       (470, 40, 74), (522, 52, 48), (586, 44, 66), (642, 50, 52),
                       (704, 42, 70), (758, 56, 46), (826, 44, 62), (882, 40, 50)]:
        draw.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(74, 62, 52))
    draw.polygon([(x0 + 52, y1 - 62), (x0 + 104, y1 - 62), (x0 + 78, y1 - 80)],
                 fill=(158, 22, 22))
    draw.ellipse([x0 + 230, y1 - 60, x0 + 286, y1 - 30], fill=BLUE)
    draw.rectangle([x0 + 254, y1 - 72, x0 + 262, y1 - 60], fill=BLUE)


def train_scene(draw, x0, y0, x1, y1):
    """Armoured train, kept strictly inside its box."""
    draw.rectangle([x0, y0, x1, y1], fill=(198, 214, 226))
    draw.rectangle([x0, y1 - 12, x1, y1 - 8], fill=(90, 86, 78))
    draw.rectangle([x0 + 24, y0 + 12, x1 - 24, y1 - 14], fill=BLUE)
    for wx in range(x0 + 38, x1 - 40, 34):
        draw.rectangle([wx, y0 + 20, wx + 22, y0 + 34], fill=(232, 226, 214))
    for cx in (x0 + 60, x0 + 160, x0 + 260):
        draw.ellipse([cx - 7, y1 - 19, cx + 7, y1 - 5], fill=INK)
    draw.polygon([(x0 + 8, y0 + 4), (x0 + 20, y0 + 4), (x0 + 14, y0 + 16)],
                 fill=RED)


def scales(draw, x, y, w=64, h=52):
    """Small balance-of-justice icon, inside a w-by-h area at (x, y)."""
    cx = x + w // 2
    top, bot = y + 4, y + h - 6
    draw.line([(cx, top), (cx, bot)], fill=INK, width=3)
    draw.line([(cx - 26, top + 10), (cx + 26, top + 10)], fill=INK, width=3)
    draw.line([(cx - 26, top + 10), (cx - 36, top + 26)], fill=INK, width=2)
    draw.line([(cx - 26, top + 10), (cx - 16, top + 26)], fill=INK, width=2)
    draw.line([(cx + 26, top + 10), (cx + 16, top + 26)], fill=INK, width=2)
    draw.line([(cx + 26, top + 10), (cx + 36, top + 26)], fill=INK, width=2)
    draw.arc([cx - 38, top + 20, cx - 14, top + 34], 0, 180, fill=INK, width=2)
    draw.arc([cx + 14, top + 20, cx + 38, top + 34], 0, 180, fill=INK, width=2)
    draw.rectangle([cx - 22, bot, cx + 22, bot + 5], fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 34

    # Masthead: 14..128
    d.text((m, 14), "THE WORLD TODAY", font=font(SERIF, 72), fill=INK)
    rule(d, m, 96, W - m, 4)
    d.text((m, 104), "THURSDAY 3 DECEMBER 2026  •  ONE DAY, ONE PAGE  •  No. 337",
           font=font(SANS_BOLD, 16), fill=GREY)
    d.text((W - m - 118, 104), "PRICE: FREE", font=font(SANS_BOLD, 16), fill=RED)
    rule(d, m, 128, W - m, 2)

    # ---- LEAD: Ukraine talks, 140..389 ----
    y = 140
    y = kicker(d, m, y, "Lead  •  Moscow — Abu Dhabi")
    y = para(d, m, y, 956, "PEACE TALKS, NO BREAKTHROUGH",
             font(SERIF, 40), leading=2)
    y = para(d, m, y + 2, 956,
             "Putin meets Witkoff and Kushner for five hours; Kremlin says no "
             "deal — trilateral talks resume in Abu Dhabi",
             font(SERIF_REG, 20), leading=3)
    y += 8
    skyline(d, m, y, W - m, y + 84)
    y += 92
    y = para(d, m, y, 956,
             "MOSCOW — After five hours with President Putin, President Trump's "
             "envoys Steve Witkoff and Jared Kushner left the Kremlin with no "
             "breakthrough, Moscow confirmed on Wednesday. Kushner said the talks "
             "produced “some good ideas how to bridge” the differences.",
             font(SANS, 16), leading=4)
    rule(d, m, y + 6, W - m, 2)

    # ---- Row: Kyiv | Kim-Xi ----
    y += 20
    col_w = 466
    x2 = m + col_w + 24
    top = y
    y = kicker(d, m, y, "Kyiv  •  Under fire")
    y = para(d, m, y, col_w, "DRONES HIT KYIV: 8 DEAD", font(SERIF, 28), leading=2)
    y = para(d, m, y + 2, col_w,
             "Russian drones struck the capital on Wednesday, killing at least "
             "eight in Kyiv and 19 across Ukraine. The German embassy was "
             "damaged and cars burned near the National Opera — a day after the "
             "British ambassador's residence was hit.",
             font(SANS, 15), leading=4)
    y2 = kicker(d, x2, top, "Beijing  •  State visit")
    y2 = para(d, x2, y2, col_w, "KIM MEETS XI IN BEIJING", font(SERIF, 28), leading=2)
    train_scene(d, x2, y2 + 2, x2 + col_w, y2 + 66)
    y2 += 74
    y2 = para(d, x2, y2, col_w,
              "Xi Jinping said “important” agreements were reached with Kim Jong "
              "Un at Zhongnanhai on Wednesday to deepen ties — Kim's first state "
              "visit to China, and the first by a North Korean leader in 44 years.",
              font(SANS, 15), leading=4)
    y = max(y, y2) + 6
    rule(d, m, y, W - m, 2)

    # ---- Row: UN Lebanon | Epstein | India ----
    y += 14
    top = y
    cw = 300
    xs = [m, m + cw + 14, m + 2 * (cw + 14)]
    y = kicker(d, xs[0], y, "Geneva  •  UN report")
    y = para(d, xs[0], y, cw, "UN: WAR CRIMES IN LEBANON", font(SERIF, 20), leading=2)
    scales(d, xs[0], y + 2)
    y = para(d, xs[0] + 76, y + 2, cw - 76,
             "UN rights chief Volker Türk's report finds reasonable grounds that "
             "Israel committed war crimes in Lebanon, and possibly crimes against "
             "humanity; Hezbollah attacks also war crimes.",
             font(SANS, 12), leading=3)
    y = para(d, xs[0], y + 4, cw,
             "Published Tuesday, it covers March to June: at least 3,798 killed "
             "in Lebanon. Türk pressed states on Wednesday to act.",
             font(SANS, 12), leading=3)

    yb = kicker(d, xs[1], top, "Washington  •  Congress")
    yb = para(d, xs[1], yb, cw, "EPSTEIN FILES BILL GOES TO TRUMP",
              font(SERIF, 20), leading=2)
    yb = para(d, xs[1], yb + 2, cw,
              "The Senate passed the Epstein Files Transparency Act by unanimous "
              "consent on Wednesday, a day after the House voted 419–4. The bill "
              "lets victims, Congress and state attorneys general sue the Justice "
              "Department to force release of withheld files.",
              font(SANS, 12), leading=3)

    yc = kicker(d, xs[2], top, "New Delhi  •  Parliament")
    yc = para(d, xs[2], yc, cw, "INDIA VOTES TO REDRAW ITS MAP",
              font(SERIF, 20), leading=2)
    yc = para(d, xs[2], yc + 2, cw,
              "The Lok Sabha passed delimitation 363–166 on Tuesday, lifting the "
              "House ceiling from 550 seats to 850 and locking in a 33% women's "
              "quota. The Rajya Sabha took up the bill on Wednesday.",
              font(SANS, 12), leading=3)
    y = max(y, yb, yc) + 8
    rule(d, m, y, W - m, 2)

    # ---- Bottom strip: markets + sport ----
    y += 10
    box(d, m, y, W - m, y + 72, fill=LIGHT, outline=RULE, weight=1)
    d.text((m + 14, y + 8), "MARKETS & SPORT", font=font(SANS_BOLD, 14), fill=RED)
    d.text((m + 14, y + 30),
           "Yen breaks 160 to the dollar, weakest since July — Japan's Katayama "
           "meets US Treasury chief Bessent online today.",
           font=font(SANS, 15), fill=INK)
    d.text((m + 14, y + 52),
           "Arsenal 1–1 Brentford: lead cut to four points  •  India–NZ 2nd Test "
           "drawn, series 0–0.",
           font=font(SANS, 15), fill=INK)
    y += 86
    rule(d, m, y, W - m, 4)
    d.text((m, y + 8), "THE WORLD TODAY  •  Thursday 3 December 2026",
           font=font(SANS_BOLD, 14), fill=GREY)
    d.text((W - m - 260, y + 8), "Tomorrow: the world, again.",
           font=font(SERIF_REG, 14), fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
