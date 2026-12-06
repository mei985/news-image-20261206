#!/usr/bin/env python3
"""Draw the front page for news-image-20261206.

Deterministic: no timestamps, no randomness, no network.
Run:  python3 draw_frontpage.py   -> writes entry.png (1024x1024 RGB)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RULE = (18, 18, 18)
GREY = (90, 86, 76)
RED = (150, 30, 25)
SKY = (196, 214, 228)
SAND = (214, 186, 138)
MOUNTAIN = (122, 96, 66)
DARK = (52, 40, 28)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using measured widths."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def draw_illustration(draw, x0, y0, x1, y1):
    """Desert mine scene, drawn in code: sky, sun, mountains, headframe."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun
    cx, cy, r = x0 + 62, y0 + 52, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 110))
    # far mountains
    draw.polygon([(x0, y1 - 78), (x0 + 90, y1 - 150), (x0 + 170, y1 - 96),
                  (x0 + 250, y1 - 158), (x1, y1 - 88), (x1, y1 - 78)],
                 fill=(168, 148, 118))
    # near mountains
    draw.polygon([(x0, y1 - 60), (x0 + 120, y1 - 118), (x0 + 210, y1 - 62),
                  (x0 + 300, y1 - 110), (x1, y1 - 58), (x1, y1 - 60)],
                 fill=MOUNTAIN)
    # ground
    draw.rectangle([x0, y1 - 58, x1, y1], fill=SAND)
    # mine headframe (right side)
    bx, by = x1 - 88, y1 - 58
    top = by - 118
    draw.line([(bx - 34, by), (bx - 12, top)], fill=DARK, width=5)
    draw.line([(bx + 34, by), (bx + 12, top)], fill=DARK, width=5)
    draw.line([(bx - 26, by - 44), (bx + 26, by - 44)], fill=DARK, width=4)
    draw.line([(bx - 34, by), (bx + 34, by)], fill=DARK, width=4)
    draw.line([(bx - 12, top), (bx + 12, top)], fill=DARK, width=4)
    draw.line([(bx - 26, by - 44), (bx + 12, top)], fill=DARK, width=3)
    draw.line([(bx + 26, by - 44), (bx - 12, top)], fill=DARK, width=3)
    # pulley wheel
    draw.ellipse([bx - 8, top - 16, bx + 8, top], outline=DARK, width=3)
    # cable down the shaft
    draw.line([(bx, top), (bx, by - 46)], fill=DARK, width=2)
    # small buildings
    draw.rectangle([x0 + 18, by - 34, x0 + 78, by], fill=(140, 108, 74))
    draw.rectangle([x0 + 88, by - 24, x0 + 138, by], fill=(160, 130, 94))
    # fence posts
    for fx in range(x0 + 8, x1 - 10, 26):
        draw.line([(fx, by - 16), (fx, by + 2)], fill=DARK, width=2)
    draw.line([(x0, by - 12), (x1, by - 12)], fill=DARK, width=2)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34  # margin
    R = W - M  # right edge

    # ---------- Masthead ----------
    f_mast = font(SERIF, 54)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)
    f_sub = font(SANS_B, 17)
    sub = "SUNDAY 6 DECEMBER 2026  ·  ONE PAGE, THE WHOLE WORLD"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 92), sub, font=f_sub, fill=RED)
    d.line([(M, 122), (R, 122)], fill=RULE, width=3)
    d.line([(M, 127), (R, 127)], fill=RULE, width=1)

    # ---------- Lead story ----------
    ly = 142
    f_kick = font(SANS_B, 14)
    d.text((M, ly), "PAKISTAN  ·  LEAD STORY", font=f_kick, fill=RED)
    f_head = font(SERIF, 33)
    y = para(d, M, ly + 26, "Gunmen storm Pakistan mine, kill eight and seize hostages",
             f_head, 600, 40)
    f_deck = font(SERIF_R, 16)
    deck = ("Gunmen blast through the gate of Barrick's Reko Diq mine in Balochistan "
            "before dawn and take about 30 workers hostage. Eight are killed — one "
            "Australian, two South Africans, five Pakistanis. All seven gunmen die; "
            "950 staff are rescued.")
    y = para(d, M, y + 8, deck, f_deck, 600, 22)
    f_src = font(SANS, 13)
    d.text((M, y + 6), "CNN · Associated Press · Reuters · The Times", font=f_src, fill=GREY)

    # illustration, right of lead text
    ix0, iy0, ix1, iy1 = 668, 142, R, 330
    draw_illustration(d, ix0, iy0, ix1, iy1)
    f_cap = font(SANS, 12)
    cap = "Reko Diq mine, Balochistan — illustration"
    d.text((ix0, iy1 + 6), cap, font=f_cap, fill=GREY)

    # rule under lead
    d.line([(M, 368), (R, 368)], fill=RULE, width=2)

    # ---------- 8-story grid ----------
    stories = [
        ("FORT HOOD, TEXAS",
         "Fort Hood gunman executed by firing squad",
         "Nidal Hasan, who killed 13 people in 2009, is put to death at the same base — the first US military execution since 1961 and the first by firing squad since WWII.",
         "AP · CNN · WSJ"),
        ("CHINA",
         "Tunnel fire in Fujian kills 26",
         "A truck's tyres catch fire in the Jikeng Tunnel late on Friday, trapping a bus behind it in thick smoke. Twenty-two die at the scene; four more die in hospital.",
         "Xinhua · CCTV · AFP"),
        ("STRAIT OF HORMUZ",
         "US F-16 goes down; pilot rescued",
         "A US fighter jet crashes near the Strait of Hormuz. The pilot is pulled from the water with the help of a drone boat; it is unclear if the jet was shot down.",
         "Reuters · WSJ"),
        ("LONDON",
         "MI6 chief: 600,000 Russian troops killed",
         "Britain's spy chief says Moscow has lost more than 600,000 troops killed in Ukraine and warns Russia is waging \u201ccognitive warfare\u201d across Europe.",
         "BBC"),
        ("WASHINGTON",
         "Trump picks Waltz as press secretary",
         "President Trump names UN ambassador Mike Waltz as his new White House press secretary, starting 1 January — his third senior communications appointment.",
         "AP · Reuters"),
        ("WASHINGTON",
         "Bolton jailed for six months",
         "Former national security adviser John Bolton is sentenced to six months in prison after being found guilty of mishandling classified material.",
         "AP · Reuters"),
        ("MARKETS",
         "Bitcoin slides below $41,000",
         "Bitcoin falls about 14% to $41,400, halving in a month as AI-driven fears over encryption rattle crypto markets.",
         "Reuters"),
        ("BANJUL",
         "Gambia votes as Barrow seeks third term",
         "Gambians go to the polls after protests over jobs pushed many young people toward dangerous boat journeys to Europe.",
         "Reuters"),
    ]
    f_gkick = font(SANS_B, 12)
    f_ghead = font(SERIF, 18)
    f_gbody = font(SANS, 13)
    f_gsrc = font(SANS, 12)
    gx0, gy0 = M, 380
    col_w = (R - M - 24) // 2
    row_h = 128
    for i, (kick, head, body, src) in enumerate(stories):
        col = i % 2
        row = i // 2
        x = gx0 + col * (col_w + 24)
        y = gy0 + row * row_h
        d.text((x, y), kick, font=f_gkick, fill=RED)
        y2 = para(d, x, y + 17, head, f_ghead, col_w, 22)
        y3 = para(d, x, y2 + 2, body, f_gbody, col_w, 17)
        d.text((x, y3 + 3), src, font=f_gsrc, fill=GREY)
        if col == 0:
            d.line([(x + col_w + 12, y), (x + col_w + 12, y + row_h - 14)],
                   fill=(200, 194, 180), width=1)
        if row < 3:
            d.line([(x, y + row_h - 8), (x + col_w, y + row_h - 8)],
                   fill=(200, 194, 180), width=1)

    # ---------- Also Today strip ----------
    ay = gy0 + 4 * row_h + 4
    d.line([(M, ay), (R, ay)], fill=RULE, width=2)
    f_at = font(SANS_B, 14)
    d.text((M, ay + 8), "ALSO TODAY", font=f_at, fill=RED)
    f_abody = font(SANS, 14)
    also = ("China uses a water cannon on a Philippine vessel in the South China Sea  ·  "
            "Rain floods Gaza tent camps housing 1.4m displaced people  ·  "
            "Hegseth presses Congress for a $1.5tn Pentagon budget  ·  "
            "England reach the Women's World Cup; Iceland qualify for the first time")
    para(d, M, ay + 30, also, f_abody, R - M, 18)
    d.line([(M, ay + 82), (R, ay + 82)], fill=RULE, width=2)

    # ---------- Footer ----------
    f_foot = font(SANS, 11)
    foot = ("Sources: Reuters · AP · CNN · BBC · Xinhua · CCTV · AFP · WSJ · The Times — "
            "real reporting, 5–6 Dec 2026. Illustration drawn in code; no photographs.")
    para(d, M, ay + 90, foot, f_foot, R - M, 15, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
