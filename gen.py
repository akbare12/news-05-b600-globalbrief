#!/usr/bin/env python3
"""Render entry.png: one-page global briefing for Saturday 5 December 2026.

Layout family C (22 stories, 13 pictured): dark-teal masthead, red ticker,
seven-number KPI strip, three stacked heroes on the left, pinned world map
plus a dark ALSO panel on the right, ten pictured cards below, DATE CHECK
box and label legend in the footer.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (222, 212, 190)
INK = (26, 30, 36)
TEAL = (13, 59, 62)
TEAL2 = (18, 84, 88)
RED = (179, 35, 27)
CREAM = (248, 243, 228)
CARD = (252, 249, 240)
GOLD = (201, 138, 44)
GREY = (92, 96, 102)
LINE = (196, 184, 156)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text(draw, xy, text, font, fill, width, leading, max_lines=99):
    x, y = xy
    for line in wrap(draw, text, font, width)[:max_lines]:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


PILL_COLORS = {
    "CONFIRMED": (22, 112, 62),
    "REPORTED": (36, 84, 150),
    "CLAIM": (176, 96, 16),
    "SCHEDULED": (110, 52, 140),
    "4 DEC": (96, 96, 96),
}


def pill(draw, x, y, label):
    font = F(SANS_B, 10)
    w = draw.textlength(label, font=font) + 14
    draw.rounded_rectangle([x, y, x + w, y + 17], 8, fill=PILL_COLORS[label])
    draw.text((x + 7, y + 2.5), label, font=font, fill=(255, 255, 255))
    return x + w


def num_badge(draw, x, y, n, color=RED):
    draw.ellipse([x, y, x + 30, y + 30], fill=color)
    font = F(SANS_B, 15)
    t = str(n)
    tw = draw.textlength(t, font=font)
    draw.text((x + (30 - tw) / 2, y + 5), t, font=font, fill=(255, 255, 255))


# --- miniature scenes -------------------------------------------------------
def scene(draw, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    skies = {
        "ballot": (250, 214, 140), "barrage": (44, 52, 78), "court": (196, 214, 232),
        "jet": (170, 205, 235), "tunnel": (70, 58, 52), "mine": (222, 196, 158),
        "bitcoin": (38, 40, 58), "power": (52, 56, 84), "forum": (240, 222, 186),
        "tanker": (150, 198, 226), "plant": (206, 200, 188), "intercept": (58, 66, 96),
        "podium": (188, 204, 224),
    }
    draw.rectangle(box, fill=skies[kind])
    gy = y1 - max(10, h // 6)
    if kind == "ballot":
        draw.rectangle([x0, gy, x1, y1], fill=(176, 122, 62))
        draw.ellipse([x0 + w * .62, y0 + h * .10, x0 + w * .86, y0 + h * .42], fill=(246, 178, 64))
        for i, c in enumerate([(30, 120, 70), (200, 60, 50), (40, 80, 170)]):
            bx = x0 + w * (0.14 + i * 0.27)
            draw.rounded_rectangle([bx, y0 + h * .48, bx + w * .20, gy], 4, fill=c)
            draw.ellipse([bx + w * .05, y0 + h * .34, bx + w * .15, y0 + h * .48], fill=(240, 240, 235))
            draw.rectangle([bx + w * .03, y0 + h * .58, bx + w * .17, y0 + h * .66], fill=(255, 255, 255))
    elif kind == "barrage":
        for i in range(7):
            bx = x0 + 8 + i * (w - 16) / 7
            bh = h * (0.34 + (i * 37 % 40) / 100)
            draw.rectangle([bx, gy - bh, bx + w / 9, gy], fill=(24, 28, 44))
            for r in range(3):
                draw.rectangle([bx + 4, gy - bh + 6 + r * 12, bx + 10, gy - bh + 11 + r * 12],
                               fill=(250, 214, 110))
        draw.rectangle([x0, gy, x1, y1], fill=(18, 20, 34))
        for sx, sy in [(0.18, 0.14), (0.42, 0.08), (0.68, 0.18), (0.86, 0.10)]:
            ex, ey = x0 + w * sx, y0 + h * sy
            draw.line([ex - w * .12, ey - h * .10, ex, ey], fill=(255, 170, 80), width=3)
            draw.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(255, 120, 50))
    elif kind == "court":
        draw.rectangle([x0, gy, x1, y1], fill=(120, 140, 120))
        cx = (x0 + x1) / 2
        draw.polygon([(cx - w * .36, y0 + h * .34), (cx, y0 + h * .12), (cx + w * .36, y0 + h * .34)],
                     fill=(240, 238, 230))
        for i in range(5):
            px = cx - w * .30 + i * w * .15
            draw.rectangle([px, y0 + h * .36, px + w * .07, gy - 4], fill=(248, 246, 238))
        draw.rectangle([cx - w * .38, gy - 6, cx + w * .38, gy], fill=(220, 216, 204))
        draw.line([cx, y0 + h * .12, cx, y0 + h * .02], fill=INK, width=3)
        draw.rectangle([cx, y0 + h * .02, cx + w * .16, y0 + h * .13], fill=RED)
        for i in range(3):
            draw.rectangle([cx, y0 + h * (.02 + i * .037), cx + w * .16, y0 + h * (.037 + i * .037)],
                           fill=(255, 255, 255) if i % 2 else RED)
    elif kind == "jet":
        draw.rectangle([x0, gy, x1, y1], fill=(38, 104, 160))
        for i in range(5):
            draw.arc([x0 + i * w / 5, gy + 2, x0 + (i + 1) * w / 5, gy + 14], 180, 360,
                     fill=(210, 235, 250), width=2)
        cx, cy = x0 + w * .5, y0 + h * .42
        draw.polygon([(cx - w * .34, cy + h * .10), (cx + w * .30, cy - h * .16),
                      (cx + w * .38, cy - h * .04), (cx - w * .10, cy + h * .16)], fill=(96, 108, 124))
        draw.polygon([(cx - w * .02, cy + h * .02), (cx + w * .14, cy + h * .26),
                      (cx + w * .24, cy + h * .24), (cx + w * .10, cy - h * .04)], fill=(70, 82, 100))
        draw.ellipse([cx + w * .16, cy - h * .13, cx + w * .30, cy - h * .03], fill=(180, 220, 245))
        draw.line([cx - w * .34, cy + h * .10, cx - w * .48, cy + h * .22], fill=(240, 240, 240), width=4)
        bx = x0 + w * .78
        draw.rounded_rectangle([bx, gy - 8, bx + w * .16, gy + 4], 4, fill=(240, 170, 60))
    elif kind == "tunnel":
        draw.rectangle([x0, gy, x1, y1], fill=(46, 40, 38))
        draw.pieslice([x0 + w * .14, y0 + h * .10, x0 + w * .86, y0 + h * 1.05], 180, 360,
                      fill=(20, 16, 14))
        draw.arc([x0 + w * .14, y0 + h * .10, x0 + w * .86, y0 + h * 1.05], 180, 360,
                 fill=(150, 140, 130), width=6)
        for fx, fh, c in [(.36, .42, (240, 110, 30)), (.50, .56, (250, 160, 40)), (.63, .38, (235, 80, 25))]:
            px = x0 + w * fx
            draw.polygon([(px - w * .07, gy), (px, gy - h * fh), (px + w * .07, gy)], fill=c)
        draw.rounded_rectangle([x0 + w * .40, gy - h * .16, x0 + w * .62, gy], 3, fill=(90, 90, 96))
    elif kind == "mine":
        draw.polygon([(x0, gy), (x0 + w * .34, y0 + h * .16), (x0 + w * .58, gy)], fill=(150, 112, 78))
        draw.polygon([(x0 + w * .42, gy), (x0 + w * .72, y0 + h * .26), (x1, gy)], fill=(172, 132, 92))
        draw.rectangle([x0, gy, x1, y1], fill=(128, 96, 64))
        tx = x0 + w * .60
        draw.line([tx, gy, tx + w * .10, y0 + h * .30], fill=INK, width=4)
        draw.line([tx + w * .10, y0 + h * .30, tx + w * .30, y0 + h * .30], fill=INK, width=4)
        draw.line([tx + w * .28, y0 + h * .30, tx + w * .28, y0 + h * .52], fill=INK, width=2)
        draw.rectangle([tx + w * .22, y0 + h * .52, tx + w * .34, y0 + h * .64], fill=(200, 90, 40))
        draw.ellipse([x0 + w * .10, y0 + h * .08, x0 + w * .26, y0 + h * .30], fill=(250, 200, 90))
    elif kind == "bitcoin":
        pts = [(0.06, 0.30), (0.26, 0.42), (0.44, 0.38), (0.62, 0.60), (0.80, 0.74), (0.95, 0.82)]
        draw.line([(x0 + w * a, y0 + h * b) for a, b in pts], fill=(240, 90, 80), width=4)
        for a, b in pts:
            draw.ellipse([x0 + w * a - 4, y0 + h * b - 4, x0 + w * a + 4, y0 + h * b + 4],
                         fill=(255, 200, 120))
        cx, cy, r = x0 + w * .24, y0 + h * .68, min(w, h) * .20
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 178, 64), outline=(190, 130, 30), width=3)
        f = F(SANS_B, int(r * 1.15))
        draw.text((cx - draw.textlength("B", font=f) / 2, cy - r * .72), "B", font=f, fill=(120, 76, 10))
    elif kind == "power":
        draw.rectangle([x0, gy, x1, y1], fill=(30, 32, 52))
        for px in (0.24, 0.58, 0.86):
            cx = x0 + w * px
            draw.line([cx - w * .09, gy, cx, y0 + h * .18], fill=(170, 178, 200), width=3)
            draw.line([cx + w * .09, gy, cx, y0 + h * .18], fill=(170, 178, 200), width=3)
            draw.line([cx - w * .13, y0 + h * .30, cx + w * .13, y0 + h * .30], fill=(170, 178, 200), width=3)
        draw.arc([x0 + w * .02, y0 + h * .16, x0 + w * .98, y0 + h * .52], 15, 165,
                 fill=(140, 150, 180), width=2)
        draw.ellipse([x0 + w * .78, y0 + h * .06, x0 + w * .92, y0 + h * .28], fill=(238, 238, 220))
        draw.ellipse([x0 + w * .84, y0 + h * .04, x0 + w * .96, y0 + h * .24], fill=skies[kind])
    elif kind == "forum":
        draw.rectangle([x0, gy, x1, y1], fill=(186, 158, 110))
        cx = (x0 + x1) / 2
        draw.pieslice([cx - w * .30, y0 + h * .08, cx + w * .30, y0 + h * .78], 180, 360, fill=(44, 120, 124))
        draw.rectangle([cx - w * .34, y0 + h * .44, cx + w * .34, gy], fill=(244, 236, 218))
        for i in range(5):
            px = cx - w * .26 + i * w * .13
            draw.rounded_rectangle([px, y0 + h * .54, px + w * .07, gy - 3], 6, fill=(90, 130, 140))
        draw.line([cx, y0 + h * .08, cx, y0 + h * .01], fill=INK, width=3)
        draw.rectangle([cx, y0 + h * .01, cx + w * .14, y0 + h * .10], fill=(120, 40, 60))
    elif kind == "tanker":
        draw.rectangle([x0, gy, x1, y1], fill=(30, 96, 150))
        draw.polygon([(x0 + w * .10, gy - h * .16), (x0 + w * .86, gy - h * .16),
                      (x0 + w * .76, gy + 2), (x0 + w * .20, gy + 2)], fill=(70, 74, 84))
        draw.rectangle([x0 + w * .66, gy - h * .40, x0 + w * .80, gy - h * .16], fill=(238, 238, 232))
        for i in range(4):
            tx = x0 + w * (0.20 + i * 0.12)
            draw.rectangle([tx, gy - h * .26, tx + w * .09, gy - h * .16], fill=(150, 70, 50))
        for fx, fh in [(.30, .44), (.44, .58)]:
            px = x0 + w * fx
            draw.polygon([(px - w * .06, gy - h * .24), (px, gy - h * fh), (px + w * .06, gy - h * .24)],
                         fill=(245, 130, 40))
            draw.ellipse([px - w * .05, gy - h * (fh + .16), px + w * .07, gy - h * fh], fill=(90, 90, 96))
    elif kind == "plant":
        draw.rectangle([x0, gy, x1, y1], fill=(150, 146, 132))
        for i, tx in enumerate((0.18, 0.46, 0.74)):
            px = x0 + w * tx
            draw.polygon([(px, gy), (px + w * .05, y0 + h * .30), (px + w * .15, y0 + h * .30),
                          (px + w * .20, gy)], fill=(176, 172, 160))
        cx, cy = x0 + w * .50, y0 + h * .22
        for dx, dy, r in [(0, 0, .16), (-.13, .05, .11), (.13, .04, .12)]:
            draw.ellipse([cx + w * dx - w * r, cy + h * dy - h * r * .8,
                          cx + w * dx + w * r, cy + h * dy + h * r * .8], fill=(110, 108, 104))
        draw.polygon([(cx - w * .05, cy + h * .10), (cx, cy - h * .02), (cx + w * .05, cy + h * .10)],
                     fill=(245, 140, 45))
    elif kind == "intercept":
        for i in range(6):
            bx = x0 + 6 + i * (w - 12) / 6
            bh = h * (0.30 + (i * 29 % 34) / 100)
            draw.rectangle([bx, gy - bh, bx + w / 8, gy], fill=(28, 34, 56))
            draw.rectangle([bx + 4, gy - bh + 8, bx + 10, gy - bh + 14], fill=(250, 214, 110))
        draw.rectangle([x0, gy, x1, y1], fill=(20, 24, 42))
        ex, ey = x0 + w * .58, y0 + h * .26
        draw.line([x0 + w * .06, y0 + h * .08, ex, ey], fill=(255, 170, 90), width=3)
        draw.line([x0 + w * .30, gy - 4, ex, ey], fill=(150, 220, 255), width=3)
        for r, c in [(16, (255, 120, 50)), (10, (255, 190, 80)), (5, (255, 240, 200))]:
            draw.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)
    elif kind == "podium":
        draw.rectangle([x0, gy, x1, y1], fill=(140, 152, 168))
        for i in range(4):
            px = x0 + w * (0.10 + i * 0.22)
            draw.rectangle([px, y0 + h * .14, px + w * .12, gy], fill=(240, 242, 246))
        cx = (x0 + x1) / 2
        draw.polygon([(cx - w * .17, gy), (cx - w * .12, y0 + h * .52),
                      (cx + w * .12, y0 + h * .52), (cx + w * .17, gy)], fill=(52, 62, 92))
        draw.ellipse([cx - w * .07, y0 + h * .26, cx + w * .07, y0 + h * .50], fill=(232, 190, 160))
        draw.pieslice([cx - w * .075, y0 + h * .22, cx + w * .075, y0 + h * .44], 180, 360, fill=(70, 58, 48))
        draw.line([cx - w * .16, y0 + h * .44, cx - w * .05, y0 + h * .54], fill=INK, width=3)
        draw.line([cx + w * .16, y0 + h * .44, cx + w * .05, y0 + h * .54], fill=INK, width=3)

HEROES = [
    (1, "GAMBIA - POLITICS", "CONFIRMED", "ballot",
     "Gambia votes as Barrow seeks a third term",
     "1.15M voters choose among 7 candidates, dropping marbles into drums to vote.",
     "Why it matters: a test of West African democracy."),
    (2, "UKRAINE - WAR", "CONFIRMED", "barrage",
     "Kyiv and Kaniv hit in overnight barrage",
     "123 drones and 25 cruise missiles launched; 4 killed. Kaniv dam damage is a CLAIM.",
     "Why it matters: air defences face renewed strain."),
    (3, "USA - JUSTICE", "SCHEDULED", "court",
     "Fort Hood execution set for 1pm CST",
     "Hasan, who killed 13 in 2009, faces a firing squad - first since 1961. Not yet carried out.",
     "Why it matters: a landmark for military justice."),
]

SMALL = [
    (4, "HORMUZ-DEFENCE", "CLAIM", "jet", "US F-16 down off Oman",
     "Pilot ejected, rescued by drone boat; cause disputed."),
    (5, "FUJIAN-FIRE", "CONFIRMED", "tunnel", "Tunnel truck fire kills 26",
     "A blaze in a Fujian tunnel leaves 26 people dead."),
    (6, "REKO DIQ", "REPORTED", "mine", "Mine attack: 5 dead, hostages held",
     "~24-30 hostages incl. foreigners; 950+ secured."),
    (7, "MARKETS-CRYPTO", "REPORTED", "bitcoin", "Bitcoin below $50,000",
     "Traded ~$41-45k intraday on quantum/AI encryption fears."),
    (8, "UKRAINE-ENERGY", "CONFIRMED", "power", "All-day power cuts nationwide",
     "Grid strikes force day-long blackouts across Ukraine."),
    (9, "DOHA-FORUM", "REPORTED", "forum", "Doha Forum opens amid stalemate",
     "Iran/US deadlock in focus as Araghchi attends."),
    (10, "FUJAIRAH-SHIPS", "REPORTED", "tanker", "Tankers hit off Fujairah",
     "Ships struck and ablaze near the Strait of Hormuz."),
    (11, "SAROV-RUSSIA", "REPORTED", "plant", "Sarov explosion kills 5",
     "Radiation reported normal after the blast."),
    (12, "RIYADH-DEFENCE", "REPORTED", "intercept", "Missile downed over Riyadh",
     "Houthi missile intercepted for a third night."),
    (13, "WASHINGTON", "REPORTED", "podium", "Waltz named press secretary",
     "Waltz tapped as White House press secretary."),
]

ALSO = [
    (14, "Qassem protest campaign", "REPORTED"),
    (15, "Artex hack claim; China denies", "CLAIM"),
    (16, "Bolton: 6 months in prison", "4 DEC"),
    (17, "US jobs fall by 6,000 in November", "4 DEC"),
    (18, "Tunisia migrant deaths reach 23", "4 DEC"),
    (19, "Kaniv dam hit, traffic closed", "CLAIM"),
    (20, "Farasan pier hit, limited damage", "REPORTED"),
    (21, "Gambia's marble ballot explained", "CONFIRMED"),
    (22, "Hormuz F-16: rival cause claims", "CLAIM"),
]

KPIS = [
    ("1.15M", "Gambia voters"),
    ("123", "drones over Ukraine"),
    ("25", "cruise missiles"),
    ("4", "killed Kyiv/Kaniv"),
    ("26", "Fujian tunnel deaths"),
    ("~30", "Reko Diq hostages"),
    ("1961", "last US military execution"),
]


def world_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 8, fill=(24, 58, 84))
    land = (122, 168, 140)
    # stylised continents: (cx, cy, rx, ry) in panel fractions
    w, h = x1 - x0, y1 - y0
    continents = [
        [(0.05, 0.30), (0.13, 0.17), (0.26, 0.18), (0.31, 0.30), (0.25, 0.44), (0.18, 0.49), (0.10, 0.43)],
        [(0.20, 0.56), (0.29, 0.54), (0.31, 0.69), (0.26, 0.87), (0.21, 0.80), (0.18, 0.66)],
        [(0.43, 0.26), (0.50, 0.16), (0.58, 0.21), (0.56, 0.34), (0.47, 0.37), (0.42, 0.31)],
        [(0.43, 0.44), (0.55, 0.42), (0.59, 0.57), (0.53, 0.79), (0.48, 0.81), (0.43, 0.62)],
        [(0.57, 0.20), (0.78, 0.13), (0.93, 0.24), (0.89, 0.42), (0.77, 0.53), (0.68, 0.44), (0.59, 0.36)],
        [(0.82, 0.70), (0.93, 0.68), (0.96, 0.80), (0.85, 0.85)],
    ]
    for poly in continents:
        draw.polygon([(x0 + w * px, y0 + h * py) for px, py in poly], fill=land)
    pins = [(1, 0.435, 0.55), (2, 0.555, 0.27), (3, 0.17, 0.40), (4, 0.64, 0.45),
            (5, 0.82, 0.47), (6, 0.69, 0.42), (9, 0.605, 0.52), (10, 0.665, 0.40),
            (11, 0.63, 0.24), (12, 0.585, 0.46)]
    font = F(SANS_B, 10)
    for n, cx, cy in pins:
        px, py = x0 + w * cx, y0 + h * cy
        draw.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        t = str(n)
        draw.text((px - draw.textlength(t, font=font) / 2, py - 6), t, font=font, fill=(255, 255, 255))
    draw.text((x0 + 10, y0 + 7), "WHERE IT HAPPENED", font=F(SANS_B, 13), fill=CREAM)
    draw.text((x0 + 10, y1 - 20), "Pins match story numbers", font=F(SANS, 10.5), fill=(196, 216, 228))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 104], fill=(250, 245, 230))
    d.rectangle([0, 100, W, 104], fill=GOLD)
    d.text((18, 14), "GLOBAL BRIEFING", font=F(SERIF_B, 46), fill=(88, 26, 38))
    d.text((20, 70), "22 stories  -  13 pictured  -  the day on one page",
           font=F(SANS, 16), fill=TEAL2)
    d.text((1010 - d.textlength("Saturday", font=F(SANS_B, 19)), 12), "Saturday",
           font=F(SANS_B, 19), fill=RED)
    date = "5 December 2026"
    d.text((1010 - d.textlength(date, font=F(SERIF_B, 31)), 36), date,
           font=F(SERIF_B, 31), fill=TEAL)
    tag = "NEWS-IMAGE EDITION"
    d.text((1010 - d.textlength(tag, font=F(SANS_B, 12)), 76), tag,
           font=F(SANS_B, 12), fill=GREY)

    # ticker
    d.rectangle([0, 104, W, 132], fill=TEAL)
    ticker = "GAMBIA VOTES   |   KYIV: 123 DRONES   |   FORT HOOD 1PM CST   |   BITCOIN BELOW $50K   |   DOHA FORUM OPENS"
    d.text((16, 109), ticker, font=F(SANS_B, 14.5), fill=CREAM)

    # KPI strip
    d.rectangle([0, 132, W, 190], fill=TEAL)
    kw = W / len(KPIS)
    for i, (num, label) in enumerate(KPIS):
        kx = i * kw
        if i:
            d.line([kx, 140, kx, 182], fill=LINE, width=2)
        nf = F(SERIF_B, 25)
        d.text((kx + (kw - d.textlength(num, font=nf)) / 2, 136), num, font=nf,
               fill=(255, 196, 110) if i % 2 else CREAM)
        lines = wrap(d, label, F(SANS, 11), kw - 12)
        ly = 166
        for line in lines[:2]:
            d.text((kx + (kw - d.textlength(line, font=F(SANS, 11))) / 2, ly), line,
                   font=F(SANS, 11), fill=(190, 216, 210))
            ly += 12

    d.rectangle([0, 190, W, H], fill=(54, 46, 54))

    # heroes (left column)
    hy = 198
    for n, kicker, label, kind, title, body, why in HEROES:
        box = [376, hy, 1012, hy + 140]
        d.rounded_rectangle(box, 8, fill=CARD, outline=LINE, width=2)
        scene(d, (792, hy + 8, 1004, hy + 132), kind)
        num_badge(d, 798, hy + 14, n)
        tx = 392
        d.text((tx, hy + 10), kicker, font=F(SANS_B, 12), fill=TEAL2)
        pill(d, 780 - 12 - (d.textlength(label, font=F(SANS_B, 10)) + 14), hy + 8, label)
        ty = draw_text(d, (tx, hy + 27), title, F(SERIF_B, 23), INK, 388, 26, 2)
        ty = draw_text(d, (tx, ty + 2), body, F(SANS, 13), (52, 56, 62), 388, 16, 2)
        draw_text(d, (tx, hy + 116), why, F(SANS_I, 12.5), (120, 74, 20), 388, 15, 1)
        hy += 148

    # map + ALSO (right column)
    world_map(d, [12, 198, 364, 406])
    d.rounded_rectangle([12, 414, 364, 634], 8, fill=(250, 245, 230), outline=TEAL, width=2)
    d.text((26, 424), "ALSO TODAY", font=F(SERIF_B, 19), fill=TEAL)
    d.text((364 - 14 - d.textlength("14-22", font=F(SANS_B, 13)), 428), "14-22",
           font=F(SANS_B, 13), fill=TEAL2)
    ay = 450
    for n, text, label in ALSO:
        d.ellipse([26, ay + 1, 44, ay + 19], fill=TEAL)
        nf = F(SANS_B, 10.5)
        d.text((35 - d.textlength(str(n), font=nf) / 2, ay + 3), str(n), font=nf, fill=CREAM)
        draw_text(d, (52, ay + 1), text, F(SANS, 12), INK, 214, 14, 1)
        pill(d, 364 - 12 - (d.textlength(label, font=F(SANS_B, 10)) + 14), ay, label)
        ay += 19.5

    # small pictured cards: 2 rows x 5
    cy = 644
    for row in range(2):
        cx = 12
        for col in range(5):
            n, kicker, label, kind, title, body = SMALL[row * 5 + col]
            box = [cx, cy, cx + 196, cy + 148]
            d.rounded_rectangle(box, 8, fill=CARD, outline=LINE, width=2)
            scene(d, (cx + 6, cy + 6, cx + 190, cy + 64), kind)
            num_badge(d, cx + 10, cy + 10, n)
            d.text((cx + 10, cy + 68), kicker, font=F(SANS_B, 10), fill=TEAL2)
            pill(d, cx + 196 - 8 - (d.textlength(label, font=F(SANS_B, 10)) + 14), cy + 66, label)
            ty = draw_text(d, (cx + 10, cy + 86), title, F(SANS_B, 14.5), INK, 178, 17, 2)
            draw_text(d, (cx + 10, max(ty + 1, cy + 119)), body, F(SANS, 10.5),
                      (70, 74, 80), 178, 13, 2)
            cx += 203
        cy += 156

    # DATE CHECK + legend
    d.rounded_rectangle([12, 956, 700, 1000], 8, fill=(250, 240, 214), outline=GOLD, width=2)
    d.text((24, 962), "DATE CHECK:", font=F(SANS_B, 12.5), fill=RED)
    draw_text(d, (118, 962),
              "Bolton, US jobs -6,000, Tunisia deaths: 4 Dec finals, not today's leads.",
              F(SANS, 12), INK, 570, 15, 1)
    d.text((24, 980), "Hormuz cause and Kaniv dam damage remain CLAIM, not confirmed fact.",
           font=F(SANS, 12), fill=INK)
    lx = 712
    d.text((lx, 956), "HOW TO READ THE LABELS", font=F(SANS_B, 11), fill=(255, 196, 110))
    lx2 = 712
    for label in ("CONFIRMED", "REPORTED"):
        lx2 = pill(d, lx2, 972, label) + 6
    lx2 = 712
    for label in ("CLAIM", "SCHEDULED"):
        lx2 = pill(d, lx2, 992, label) + 6

    d.text((12, 1006), "Sources: wire and agency reports cross-checked 5 Dec 2026. "
           "Labels show verification status at publication.",
           font=F(SANS, 10.5), fill=(210, 204, 214))
    img.save("entry.png")
    print("entry.png written", img.size)


if __name__ == "__main__":
    main()

