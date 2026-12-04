#!/usr/bin/env python3
"""Thursday 3 December 2026, drawn as one broadsheet front page.

Every shape below is plotted with PIL primitives in this file: no
downloaded picture, font file beyond the system DejaVu pair, or map
data.  The canvas is painted at double size and reduced to the
1024x1024 entry so small type stays crisp.
"""
import math
from PIL import Image, ImageDraw, ImageFont

SS = 2                      # supersampling factor
PAGE = 1024
NAVY = (12, 32, 56)
CREAM = (246, 241, 230)
CARD = (255, 253, 246)
INK = (23, 24, 29)
MUTED = (96, 96, 100)
RULE = (198, 189, 168)
RED = (176, 32, 34)
GOLD = (198, 142, 40)
TEAL = (13, 106, 109)
GREEN = (20, 120, 60)
AMBER = (196, 118, 18)
SKY = (171, 203, 226)
SAND = (233, 214, 176)
SEA = (56, 108, 158)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def face(filename, points):
    return ImageFont.truetype(FONT_DIR + filename, round(points * SS))


def serif_bold(points):
    return face("DejaVuSerif-Bold.ttf", points)


def serif(points):
    return face("DejaVuSerif.ttf", points)


def sans_bold(points):
    return face("DejaVuSans-Bold.ttf", points)


def sans(points):
    return face("DejaVuSans.ttf", points)


sheet = Image.new("RGB", (PAGE * SS, PAGE * SS), CREAM)
pen = ImageDraw.Draw(sheet)


def box(x, y, w, h, fill=None, outline=None, width=1):
    pen.rectangle([x * SS, y * SS, (x + w) * SS, (y + h) * SS],
                  fill=fill, outline=outline, width=max(1, round(width * SS)))


def oval(x, y, w, h, fill=None, outline=None, width=1):
    pen.ellipse([x * SS, y * SS, (x + w) * SS, (y + h) * SS],
                fill=fill, outline=outline, width=max(1, round(width * SS)))


def poly(points, fill=None, outline=None, width=1):
    pts = [(x * SS, y * SS) for x, y in points]
    if fill:
        pen.polygon(pts, fill=fill)
    if outline:
        pen.line(pts + [pts[0]], fill=outline, width=max(1, round(width * SS)))


def stroke(points, fill=INK, width=1):
    pen.line([(x * SS, y * SS) for x, y in points], fill=fill,
             width=max(1, round(width * SS)))


def text(x, y, s, fnt, fill=INK, anchor="la"):
    pen.text((x * SS, y * SS), s, font=fnt, fill=fill, anchor=anchor)


def text_w(s, fnt):
    return pen.textlength(s, font=fnt) / SS


def wrapped(s, fnt, width):
    lines, current = [], ""
    for word in s.split():
        trial = (current + " " + word).strip()
        if text_w(trial, fnt) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def number_disc(x, y, n, radius=10):
    oval(x - radius, y - radius, radius * 2, radius * 2,
         fill=NAVY, outline=CARD, width=1.4)
    text(x, y - 6, str(n), sans_bold(11), CARD, anchor="ma")


def corner_tag(x, y, w, label):
    tw = text_w(label, sans_bold(8.5)) + 12
    box(x + w - tw, y, tw, 15, fill=RED)
    text(x + w - tw / 2, y + 2.5, label, sans_bold(8.5), CARD, anchor="ma")


STATUS_COLOUR = {"OFFICIAL": TEAL, "CONFIRMED": GREEN,
                 "REPORTED": AMBER, "CLAIM": RED}


def status_chip(right_x, y, label):
    tw = text_w(label, sans_bold(7.5)) + 14
    pen.rounded_rectangle([(right_x - tw) * SS, y * SS, right_x * SS,
                           (y + 13) * SS], radius=6 * SS,
                          fill=STATUS_COLOUR[label])
    text(right_x - tw / 2, y + 2, label, sans_bold(7.5), CARD, anchor="ma")


# ---------------------------------------------------------------- scenes
def draw_scene(kind, x, y, w, h, _clipped=False):
    """A small flat editorial drawing for one story, inside its box.

    The drawing is painted on its own layer first and only the part
    inside the box is pasted onto the page, so a tall building, a
    tent or a planet can never bleed over the headline below it.
    """
    global pen
    if not _clipped:
        layer = Image.new("RGB", (round(w * SS), round(h * SS)), CARD)
        page_pen = pen
        pen = ImageDraw.Draw(layer)
        draw_scene(kind, 0, 0, w, h, _clipped=True)
        pen = page_pen
        sheet.paste(layer, (round(x * SS), round(y * SS)))
        return
    cx = x + w / 2
    ground = y + h - 12
    if kind == "mall":
        box(x, y, w, h, fill=(188, 210, 226))
        box(x + 14, y + 20, w - 74, h - 32, fill=(208, 218, 228))
        box(x + 14, y + 14, w - 74, 9, fill=(58, 80, 110))
        text(x + 40, y + 15.5, "OASIS MALL - OBOLON", sans_bold(7.5), CARD)
        for row in range(3):
            for col in range(7):
                box(x + 24 + col * (w - 104) / 7, y + 30 + row * 20,
                    15, 13, fill=(72, 112, 152))
        box(x + w - 52, y + 10, 24, 9, fill=(38, 40, 46))
        stroke([(x + w - 52, y + 11), (x + w - 64, y + 4)], width=2)
        stroke([(x + w - 28, y + 11), (x + w - 16, y + 4)], width=2)
        oval(x + w - 44, y + 20, 8, 8, fill=RED)
        for radius, colour in ((30, (218, 88, 18)), (21, (240, 140, 30)),
                               (12, (250, 202, 72))):
            oval(cx + 52 - radius, ground - radius, radius * 2,
                 radius * 1.45, fill=colour)
        box(x, ground, w, 12, fill=(88, 94, 104))
        box(x + 10, ground - 9, 36, 10, fill=RED)
        oval(x + 15, ground - 2, 8, 8, fill=INK)
        oval(x + 33, ground - 2, 8, 8, fill=INK)
    elif kind == "tower":
        box(x, y, w, h, fill=(26, 38, 68))
        for sx, sy in ((18, 8), (70, 14), (150, 6), (205, 16)):
            oval(x + sx % max(20, int(w - 10)), y + sy, 2.4, 2.4, fill=CARD)
        box(cx - 34, y + 8, 68, h - 8, fill=(196, 202, 212))
        for row in range(3):
            for col in range(4):
                lit = (row * 4 + col) % 3 == 0
                box(cx - 27 + col * 15, y + 14 + row * 10, 9, 6,
                    fill=(250, 214, 110) if lit else (70, 92, 122))
        poly([(cx + 6, y + 8), (cx + 34, y + 24), (cx + 12, y + 34)],
             fill=(240, 140, 30))
        stroke([(x + 8, y + 6), (cx + 8, y + 16)], fill=(250, 202, 72), width=2)
        box(x, ground + 4, w, 8, fill=(40, 48, 64))
    elif kind == "parliament":
        box(x, y, w, h, fill=(238, 228, 204))
        box(x + 12, y + 24, 82, h - 36, fill=SAND)
        pen.pieslice([(x + 26) * SS, (y + 2) * SS, (x + 80) * SS,
                      (y + 44) * SS], 180, 360, fill=(188, 138, 68))
        for col in range(5):
            box(x + 20 + col * 14, y + 28, 6, max(5, h - 42),
                fill=(122, 100, 70))
        for row in range(4):
            for col in range(13):
                angle = math.pi * col / 12
                px = x + w - 56 + (46 - row * 9) * math.cos(angle)
                py = ground - (42 - row * 9) * math.sin(angle)
                oval(px - 3.2, py - 3.2, 6.4, 6.4,
                     fill=TEAL if col < 8 else (204, 168, 88))
        box(x, ground, w, 12, fill=(168, 156, 126))
    elif kind == "bitcoin":
        box(x, y, w, h, fill=(24, 28, 44))
        pts = [(x + 10, y + 12), (x + w * 0.3, y + 18),
               (x + w * 0.48, y + 10), (x + w * 0.66, y + h - 26),
               (x + w * 0.82, y + h - 18), (x + w - 12, y + h - 10)]
        stroke(pts, fill=RED, width=3)
        oval(x + 16, y + h - 44, 34, 34, fill=(244, 166, 32),
             outline=(250, 214, 110), width=2)
        text(x + 33, y + h - 39, "B", serif_bold(20), (90, 52, 8), anchor="ma")
        stroke([(x + 10, ground + 4), (x + w - 10, ground + 4)],
               fill=(120, 130, 150), width=1.4)
    elif kind == "elnino":
        box(x, y, w, h, fill=(250, 196, 128))
        oval(x + 26, y + 4, 30, 30, fill=(244, 140, 40))
        box(x, y + h - 15, w, 15, fill=(196, 84, 52))
        for i in range(5):
            stroke([(x + 10 + i * w / 5, y + h - 6),
                    (x + 30 + i * w / 5, y + h - 6)], fill=CARD, width=2)
        text(x + 66, y + h - 13, "PACIFIC +3.6C", sans_bold(9), CARD)
    elif kind == "ethiopia":
        box(x, y, w, h, fill=(226, 236, 226))
        box(x + 18, y + 20, w - 36, h - 20, fill=(222, 214, 192))
        poly([(x + 10, y + 22), (cx, y + 8), (x + w - 10, y + 22)],
             fill=(120, 104, 78))
        for col in range(6):
            box(x + 28 + col * (w - 64) / 6, y + 26, 7, max(5, h - 32),
                fill=(150, 138, 112))
        box(x + 24, y + 5, 36, 5, fill=(24, 130, 70))
        box(x + 24, y + 10, 36, 4, fill=(244, 196, 48))
        box(x + 24, y + 14, 36, 4, fill=RED)
    elif kind == "nepal":
        box(x, y, w, h, fill=SKY)
        poly([(x, ground), (x + 54, y + 8), (x + 108, ground)],
             fill=(108, 140, 162))
        poly([(x + 68, ground), (x + 128, y + 14), (x + w, ground)],
             fill=(88, 120, 146))
        poly([(x + 43, y + 19), (x + 54, y + 8), (x + 65, y + 19)], fill=CARD)
        box(x + w - 54, y + 8, 40, h - 26, fill=CARD, outline=MUTED)
        for i in range(5):
            stroke([(x + w - 47, y + 17 + i * 8), (x + w - 21, y + 17 + i * 8)],
                   fill=MUTED, width=1.5)
        box(x, ground, w, 12, fill=SEA)
    elif kind == "gaza":
        box(x, y, w, h, fill=(148, 174, 196))
        for i in range(9):
            stroke([(x + 12 + i * (w - 24) / 9, y + 3),
                    (x + 5 + i * (w - 24) / 9, y + 22)],
                   fill=(66, 108, 160), width=1.7)
        for i in range(4):
            tx = x + 10 + i * (w - 24) / 4
            poly([(tx, ground - 4), (tx + 24, y + 24), (tx + 48, ground - 4)],
                 fill=CARD, outline=MUTED)
            poly([(tx + 17, ground - 4), (tx + 24, y + 36),
                  (tx + 31, ground - 4)], fill=(92, 92, 98))
        box(x, ground - 4, w, 16, fill=SEA)
        for i in range(5):
            stroke([(x + 8 + i * w / 5, ground + 4),
                    (x + 28 + i * w / 5, ground + 4)], fill=CARD, width=1.7)
    elif kind == "chip":
        box(x, y, w, h, fill=(22, 30, 50))
        box(cx - 32, y + 12, 64, h - 24, fill=(38, 92, 62),
             outline=GOLD, width=2)
        box(cx - 17, y + 20, 34, h - 40, fill=(18, 50, 36))
        text(cx, y + h / 2 - 10, "AI", sans_bold(14), GOLD, anchor="ma")
        for i in range(6):
            px = cx - 30 + i * 12
            stroke([(px, y + 12), (px, y + 4)], fill=GOLD, width=2)
            stroke([(px, y + h - 12), (px, y + h - 4)], fill=GOLD, width=2)
        text(x + w - 30, y + 2, "?", serif_bold(28), (250, 212, 82))
    elif kind == "train":
        box(x, y, w, h, fill=(238, 220, 188))
        box(x + 10, y + 24, w - 20, 24, fill=(38, 92, 62))
        box(x + 10, y + 18, w - 20, 8, fill=(122, 40, 42))
        for i in range(7):
            box(x + 18 + i * (w - 44) / 7, y + 31, 16, 10,
                fill=(250, 230, 168))
        stroke([(x + 6, ground + 4), (x + w - 6, ground + 4)], width=2.4)
        for i in range(8):
            px = x + 14 + i * (w - 28) / 8
            stroke([(px, ground), (px, ground + 8)], fill=MUTED, width=2)
        box(x + 24, y + 3, 25, 14, fill=RED)
        oval(x + 32, y + 6, 9, 9, fill=(250, 212, 82))
        box(x + 58, y + 3, 25, 14, fill=(200, 40, 52))
        box(x + 58, y + 10, 25, 4, fill=(40, 62, 142))
    elif kind == "nuclear":
        box(x, y, w, h, fill=(224, 234, 242))
        pen.pieslice([(cx - 58) * SS, (y - 16) * SS, (cx + 58) * SS,
                      (y + 52) * SS], 180, 360, fill=(44, 84, 140))
        stroke([(cx, y + 18), (cx, ground + 6)], fill=INK, width=3)
        stroke([(cx, ground + 6), (cx + 14, ground + 6)], fill=INK, width=3)
        oval(cx - 8, y + 6, 16, 16, outline=(250, 212, 82), width=2.4)
        oval(cx - 3, y + 11, 6, 6, fill=(250, 212, 82))
        box(x, ground + 6, w, 6, fill=(150, 164, 178))
    elif kind == "plane":
        box(x, y, w, h, fill=(176, 208, 232))
        poly([(x + 22, y + 30), (cx + 22, y + 12), (x + w - 16, y + 10),
              (cx + 38, y + 26), (cx + 10, y + 32)],
             fill=CARD, outline=MUTED)
        poly([(cx - 2, y + 28), (cx - 26, ground + 2), (cx + 20, ground + 2)],
             fill=(44, 84, 140))
        for i in range(5):
            oval(cx + 8 + i * 13, y + 18 - i, 6, 6, fill=(70, 110, 152))
        box(x, ground + 4, w, 8, fill=(104, 142, 96))
        text(x + 14, ground - 8, "CARACAS", sans_bold(9), NAVY)
    elif kind == "clipper":
        box(x, y, w, h, fill=(11, 20, 46))
        for sx, sy in ((20, 10), (62, 26), (122, 8), (182, 20), (210, 40)):
            oval(x + sx % max(20, int(w - 10)), y + sy % max(12, int(h - 10)),
                 2.4, 2.4, fill=CARD)
        oval(x + 10, y + h - 48, 66, 66, fill=(48, 110, 192))
        oval(x + 24, y + h - 40, 23, 14, fill=(70, 162, 92))
        oval(x + 46, y + h - 25, 18, 12, fill=(70, 162, 92))
        stroke([(x + 28, y + h - 6), (cx + 32, y + 15), (x + w - 14, y + 9)],
               fill=(250, 212, 82), width=1.8)
        box(cx + 24, y + 7, 16, 27, fill=(212, 218, 228))
        poly([(cx + 40, y + 11), (cx + 70, y + 3), (cx + 70, y + 20),
              (cx + 40, y + 26)], fill=(90, 142, 202))
        poly([(cx + 24, y + 11), (cx - 4, y + 3), (cx - 4, y + 20),
              (cx + 24, y + 26)], fill=(90, 142, 202))
    else:
        raise ValueError(kind)


# ---------------------------------------------------------------- header
box(0, 0, PAGE, 82, fill=NAVY)
box(0, 82, PAGE, 3, fill=RED)
text(14, 7, "THE WORLD IN ONE DAY", sans_bold(11), GOLD)
text(1010, 7, "46 DATED STORIES - 14 REGIONS - 13 DRAWN SCENES - TIMES UTC",
     sans_bold(10.5), CREAM, anchor="ra")
text(14, 22, "Thursday 3 December 2026", serif_bold(43), CARD)
text(14, 67, "Kyiv mall strike kills five  -  Riyadh tower hit  -  "
             "India backs 850 seats  -  Bitcoin plunges  -  Clipper flies by",
     serif(13), (242, 216, 164))

# day in numbers
NUMBERS = [("5", "killed at Kyiv mall", RED),
           ("177-65", "India upper-house vote", GOLD),
           ("-13.7%", "Bitcoin, two-year low", (200, 90, 20)),
           ("181,000", "US jobless claims", TEAL),
           ("3,915", "Nepal missing declared dead", (92, 62, 142)),
           ("4,902", "Gaza families flooded out", SEA)]
box(8, 89, 1008, 34, fill=CARD, outline=RULE)
text(14, 93, "THURSDAY", sans_bold(9.5), RED)
text(14, 105, "IN NUMBERS", sans_bold(9.5), RED)
for i, (big, small, colour) in enumerate(NUMBERS):
    nx = 106 + i * 152
    if i:
        stroke([(nx - 9, 93), (nx - 9, 119)], fill=RULE)
    text(nx, 91, big, serif_bold(18), colour)
    text(nx, 111, small, sans(8.3), MUTED)

# timeline
box(8, 127, 1008, 17, fill=(238, 231, 214), outline=RULE)
text(14, 130.5, "THURSDAY IN UTC", sans_bold(9), RED)
text(128, 130.5,
     "~04:00 Riyadh debris    <07:00 Kyiv mall    09:00 India vote    "
     "13:30 jobless data    15:00 Huang hearing    20:14 Clipper    "
     "22:45 Gonzalez lands", sans(9.6), INK)

# ---------------------------------------------------------------- hero
HERO_Y, HERO_H = 148, 168
box(8, HERO_Y, 660, HERO_H, fill=CARD, outline=RULE)
draw_scene("mall", 14, HERO_Y + 6, 318, 112)
number_disc(28, HERO_Y + 20, 1)
corner_tag(14, HERO_Y + 6, 318, "5 KILLED - 31 HURT")
text(14, HERO_Y + 123, "A daytime drone hit Obolon's Oasis mall minutes",
     sans(10), INK)
text(14, HERO_Y + 136, "after an all-clear; crews searched into the afternoon.",
     sans(10), INK)
text(14, HERO_Y + 151, "Thu 3 Dec - Reuters - AP", sans(8.6), MUTED)
text(344, HERO_Y + 8, "UKRAINE - WAR", sans_bold(9.5), RED)
status_chip(660, HERO_Y + 6, "CONFIRMED")
hero_head = wrapped("Russian drone strikes Kyiv shopping mall, killing five",
                    serif_bold(21), 316)
assert len(hero_head) <= 3, hero_head
for i, line in enumerate(hero_head):
    text(344, HERO_Y + 25 + i * 23, line, serif_bold(21), INK)
box(344, HERO_Y + 98, 316, 16, fill=NAVY)
text(350, HERO_Y + 100.5, "THIRD STRAIGHT DAY OF DAYTIME RAIDS",
     sans_bold(9), CARD)
text(344, HERO_Y + 119, "WHY IT MATTERS: Civilian sites bear the weight as",
     sans_bold(9.3), RED)
text(344, HERO_Y + 132, "raids widen above a busy metro hub in winter.",
     sans(9.3), INK)
text(344, HERO_Y + 148, "Toll rose from four during Thursday.", sans(9), MUTED)

# map card: coarse hand-plotted continents, pins are story numbers
CONTINENTS = [
    [(-168, 66), (-140, 70), (-122, 71), (-108, 68), (-94, 69), (-84, 66),
     (-79, 62), (-76, 58), (-65, 50), (-60, 46), (-70, 42), (-74, 39),
     (-76, 35), (-80, 31), (-81, 26), (-85, 30), (-90, 29), (-95, 29),
     (-97, 25), (-95, 18), (-90, 21), (-87, 21), (-88, 15), (-83, 9),
     (-79, 9), (-84, 15), (-91, 14), (-96, 16), (-103, 19), (-106, 22),
     (-110, 24), (-114, 30), (-118, 34), (-123, 40), (-124, 47),
     (-131, 56), (-151, 60), (-166, 60)],
    [(-79, 9), (-72, 12), (-63, 10), (-52, 5), (-44, -3), (-35, -8),
     (-39, -14), (-40, -22), (-48, -27), (-53, -34), (-58, -39),
     (-65, -42), (-66, -48), (-69, -54), (-72, -54), (-74, -49),
     (-73, -42), (-72, -34), (-70, -24), (-70, -18), (-75, -15),
     (-78, -9), (-80, -3), (-78, 3)],
    [(-17, 15), (-16, 22), (-13, 28), (-9, 32), (-5, 35), (2, 37),
     (10, 37), (12, 34), (21, 32), (30, 31), (33, 28), (36, 23),
     (39, 19), (43, 12), (48, 11), (51, 12), (48, 4), (42, -3),
     (40, -11), (39, -18), (35, -23), (31, -29), (26, -34), (19, -35),
     (16, -30), (14, -22), (12, -15), (9, -3), (8, 4), (3, 6),
     (-4, 5), (-9, 5), (-14, 8), (-17, 12)],
    [(-9, 37), (-9, 43), (-2, 44), (0, 47), (-5, 49), (0, 50), (3, 52),
     (7, 54), (8, 57), (11, 59), (5, 60), (6, 63), (12, 66), (17, 69),
     (26, 71), (34, 69), (44, 68), (56, 68), (70, 70), (82, 73),
     (97, 76), (112, 74), (127, 72), (142, 72), (157, 70), (171, 67),
     (178, 66), (169, 60), (159, 54), (155, 50), (142, 49), (141, 44),
     (139, 39), (134, 35), (128, 33), (122, 30), (119, 24), (110, 20),
     (108, 12), (104, 7), (100, 6), (97, 11), (94, 17), (91, 22),
     (87, 21), (83, 17), (79, 11), (76, 9), (73, 17), (70, 22),
     (65, 25), (60, 25), (56, 27), (51, 27), (49, 30), (47, 29),
     (43, 20), (42, 14), (39, 21), (35, 29), (36, 36), (30, 36),
     (27, 37), (22, 37), (19, 41), (15, 38), (12, 44), (7, 44),
     (3, 43), (0, 39), (-3, 37)],
    [(113, -22), (114, -29), (116, -34), (120, -34), (126, -32),
     (132, -32), (137, -35), (141, -38), (146, -38), (150, -37),
     (153, -30), (153, -24), (149, -20), (145, -17), (142, -11),
     (136, -12), (131, -11), (125, -14), (121, -18), (117, -21)],
]
MAP_X, MAP_W = 674, 342
box(MAP_X, HERO_Y, MAP_W, HERO_H, fill=(238, 240, 234), outline=RULE)
text(MAP_X + 8, HERO_Y + 5, "WHERE IT HAPPENED", sans_bold(9.5), NAVY)
text(MAP_X + MAP_W - 8, HERO_Y + 5, "pins = story numbers", sans(8.3),
     MUTED, anchor="ra")


def project(lon, lat):
    return (MAP_X + 10 + (lon + 180) / 360 * (MAP_W - 20),
            HERO_Y + 22 + (79 - lat) / 141 * 104)


for continent in CONTINENTS:
    poly([project(lon, lat) for lon, lat in continent],
         fill=(217, 204, 171), outline=(158, 146, 116))
PINS = {1: (31, 51), 2: (47, 25), 3: (78, 21), 4: (-40, 8), 5: (-150, -2),
        6: (39, 9), 7: (85, 28), 8: (35, 31), 9: (-77, 39), 10: (116, 40),
        11: (13, 56), 12: (-67, 11), 13: (-25, -18)}
for n, (lon, lat) in PINS.items():
    px, py = project(lon, lat)
    oval(px - 8.5, py - 8.5, 17, 17, fill=RED, outline=CARD, width=1.3)
    text(px, py - 5.5, str(n), sans_bold(9), CARD, anchor="ma")
text(MAP_X + 8, HERO_Y + 132, "1 Kyiv  2 Riyadh  3 Delhi  4 markets  5 Pacific",
     sans(9.3), INK)
text(MAP_X + 8, HERO_Y + 146,
     "6 Addis Ababa  7 Kathmandu  8 Gaza  9 Washington", sans(9.3), INK)
text(MAP_X + 8, HERO_Y + 160,
     "10 Beijing  11 Copenhagen  12 Caracas  13 flyby", sans(9.3), INK)

# ---------------------------------------------------------------- grid
STORIES = [
    ("tower", "SAUDI ARABIA - WAR", "Houthi missile debris tears into Riyadh tower",
     "Debris shot down over the capital at dawn hurt four people.",
     "Saudi civil defence - Al Jazeera", "OFFICIAL", "4 HURT"),
    ("parliament", "INDIA - PARLIAMENT", "India's upper house backs 850-seat lower house",
     "Vote was 177-65; a 33% women's quota comes with the new seat map.",
     "The Hindu - DD News", "CONFIRMED", "177-65 VOTE"),
    ("bitcoin", "GLOBAL - MARKETS", "Bitcoin plunges to a two-year low",
     "Down 13.7% to about $51,500 on code-breaking fears.",
     "Reuters - Al Jazeera", "CONFIRMED", "-13.7%"),
    ("elnino", "GLOBAL - CLIMATE", "UN: strongest El Nino on record",
     "WMO says it peaks Dec-Jan and lasts into 2027.",
     "WMO - AFP - Reuters", "OFFICIAL", "RECORD EL NINO"),
    ("ethiopia", "AFRICA - CONSTITUTION", "Ethiopia's MPs vote for a presidential system",
     "Abiy Ahmed is to be sworn in as president in April 2027.",
     "Reuters - Al Jazeera - Fana", "OFFICIAL", "PRESIDENT ABIY"),
    ("nepal", "SOUTH ASIA - DISASTER", "Nepal declares 3,915 flood missing dead",
     "The count includes 623 foreigners from 19 countries.",
     "Disaster authority - AFP", "OFFICIAL", "3,915 DEAD"),
    ("gaza", "MIDDLE EAST - HUMANITARIAN", "Storm floods Gaza tent camps; a boy, 5, drowns",
     "Tents swamped around Khan Younis; 4,902 families hit.",
     "Gaza emergency body - Al Jazeera", "REPORTED", "BOY, 5, DROWNS"),
    ("chip", "US - TECH AND CHINA", "Senate grills Nvidia's Huang over China chips",
     "He admits chips were smuggled in; senators probe 'spy' links.",
     "Senate hearing - BBC - PBS", "CONFIRMED", "SENATE HEARING"),
    ("train", "CHINA - NORTH KOREA", "Kim Jong Un wraps three-day China visit",
     "He tours Tianjin port and a smart factory, then takes his train home.",
     "AP - Korea Herald", "CONFIRMED", "VISIT ENDS"),
    ("nuclear", "EUROPE - DEFENCE", "Denmark signs up to France's nuclear deterrence",
     "Copenhagen joins the French umbrella; no warheads on Danish soil.",
     "Reuters - France 24", "CONFIRMED", "NUCLEAR PACT"),
    ("plane", "LATIN AMERICA - POLITICS", "Gonzalez flies home to Venezuela from exile",
     "The 2024 opposition candidate lands in Caracas on Thursday night.",
     "AP - EFE", "CONFIRMED", "BACK FROM EXILE"),
    ("clipper", "SPACE - SCIENCE", "NASA's Europa Clipper swings past Earth",
     "It passes 3,200 km up at 20:14 UTC, bound for Jupiter's moon Europa.",
     "NASA - AP", "OFFICIAL", "20:14 UTC"),
]
GRID_Y, CARD_W, CARD_H, GAP = 322, 248, 126, 6
for i, (kind, kicker, headline, detail, source, status, tag) in enumerate(STORIES):
    col, row = i % 4, i // 4
    cx0 = 8 + col * (CARD_W + GAP)
    cy0 = GRID_Y + row * (CARD_H + GAP)
    box(cx0, cy0, CARD_W, CARD_H, fill=CARD, outline=RULE)
    draw_scene(kind, cx0 + 4, cy0 + 4, CARD_W - 8, 44)
    number_disc(cx0 + 17, cy0 + 17, i + 2, radius=9.5)
    corner_tag(cx0 + 4, cy0 + 4, CARD_W - 8, tag)
    text(cx0 + 8, cy0 + 51, kicker, sans_bold(7.8), RED)
    head_lines = wrapped(headline, serif_bold(13.2), CARD_W - 16)
    assert len(head_lines) <= 2, (headline, head_lines)
    hy = cy0 + 61
    for line in head_lines:
        text(cx0 + 8, hy, line, serif_bold(13.2), INK)
        hy += 15
    detail_lines = wrapped(detail, sans(8.9), CARD_W - 16)
    assert len(detail_lines) <= 2, (detail, detail_lines)
    for line in detail_lines:
        text(cx0 + 8, hy + 1, line, sans(8.9), (58, 58, 62))
        hy += 11
    text(cx0 + 8, cy0 + CARD_H - 13, source, sans(7.9), MUTED)
    status_chip(cx0 + CARD_W - 8, cy0 + CARD_H - 15, status)

# ---------------------------------------------------------------- briefs
BRIEFS = [
    ("US", "Jobless claims 181,000, lowest since 1969", "REUTERS"),
    ("EU", "Ministers agree 8 steps to curb Russian visas", "EU COUNCIL"),
    ("S. KOREA", "Court upholds Kim Keon Hee's 5-year term", "REUTERS"),
    ("W. PAPUA", "Unrest leaves at least 37 dead", "REUTERS"),
    ("HAITI", "Troops retake Carrefour power plant", "REUTERS"),
    ("AUSTRALIA", "M5.3 quake rattles Mackay, Queensland", "GEOSCI. AUST."),
    ("NORWAY", "Drops Nobel Peace Prize committee chair", "AP"),
    ("GERMANY", "Berlin summons Russian ambassador", "REUTERS"),
    ("BRUSSELS", "EU charges Meta over scam advertisements", "EU COMM."),
    ("US", "Trump grants 63 pardons, incl. Joe Louis", "WHITE HOUSE"),
    ("ISRAEL", "Six MPs back Bennett bid to oust Netanyahu", "AL JAZEERA"),
    ("UAE-ISRAEL", "Flydubai resumes Tel Aviv flights", "REUTERS"),
    ("SAUDI", "Four Syrian officers killed in naval drill", "AFP"),
    ("BANGLADESH", "Hasina verdict delayed to 31 December", "AL JAZEERA"),
    ("MALAYSIA", "Ex-PM Muhyiddin acquitted of sedition", "THE STAR"),
    ("MEXICO", "Four mayors arrested in extortion sweep", "AP"),
    ("ARGENTINA", "BHP and Lundin OK $8.7bn copper mine", "BHP"),
    ("BRAZIL", "Crime groups in 423 of 773 Amazon towns", "AL JAZEERA"),
    ("CHESS", "Game 8 drawn; Sindarov leads Gukesh 5-3", "FIDE"),
    ("SWIMMING", "Zhang Zhanshuo sets 400m world record", "WORLD AQ."),
    ("GOLF", "Tiger Woods returns with a 77", "PGA TOUR"),
    ("OIL", "Brent falls 2.5% to $92.94", "RIGZONE"),
    ("WALL ST", "Mixed close; chip stocks jump 3.9%", "NASDAQ"),
    ("CANADA", "Fast-track bills clear the Commons", "CBC"),
    ("FRANCE", "Votes 134-0 to probe Haiti's 1825 debt", "AFP"),
    ("UK", "Palestine Action activists found guilty", "AL JAZEERA"),
    ("ITALY", "50-vehicle pileup in fog near Verona", "EURONEWS"),
    ("SERBIA", "Two Russians held in crypto raid", "REUTERS"),
    ("PERU", "700-year-old burials unearthed near Lima", "AFP"),
    ("PLESETSK", "Soyuz lofts 16 satellites", "LAUNCH LIB."),
    ("JAKARTA", "Prabowo claims $200bn rare-earth find", "AL JAZEERA"),
    ("SYDNEY", "Heat passes 41C; fire danger in 4 states", "BOM"),
    ("UNESCO", "North Korea's taekwondo added to heritage list", "AFP"),
]
BRIEF_Y = GRID_Y + 3 * (CARD_H + GAP) + 2
box(8, BRIEF_Y, 1008, 18, fill=NAVY)
text(14, BRIEF_Y + 3.5, "ALSO ON THURSDAY 3 DECEMBER", sans_bold(11), CARD)
text(1010, BRIEF_Y + 3.5, "33 MORE STORIES - EACH WITH ITS SOURCE",
     sans_bold(9.5), GOLD, anchor="ra")
ROWS = 11
for i, (place, headline, source) in enumerate(BRIEFS):
    col, row = i // ROWS, i % ROWS
    bx = 14 + col * 338
    by = BRIEF_Y + 23 + row * 16.5
    if row % 2 == 0:
        box(bx - 6, by - 2, 332, 16, fill=(242, 237, 223))
    text(bx, by, str(14 + i), sans_bold(8.8), RED)
    text(bx + 23, by, place, sans_bold(8.2), TEAL)
    head_x = bx + 23 + text_w(place, sans_bold(8.2)) + 7
    room = bx + 326 - text_w(source, sans(7.6)) - 7 - head_x
    assert text_w(headline, sans(9.2)) <= room, (headline, room)
    text(head_x, by, headline, sans(9.2), INK)
    text(bx + 326, by, source, sans(7.6), MUTED, anchor="ra")

# ---------------------------------------------------------------- footer
DATE_Y = BRIEF_Y + 23 + ROWS * 16.5 + 5
box(8, DATE_Y, 1008, 34, fill=(250, 240, 237), outline=RED, width=1.3)
text(14, DATE_Y + 4, "DATE CHECK - NOT THURSDAY:", sans_bold(9.6), RED)
text(205, DATE_Y + 4,
     "Tue 1 Dec: November's 2C record (Copernicus), Mauritania boat capsize.",
     sans(9.6), INK)
text(14, DATE_Y + 19,
     "Wed 2 Dec: Kyiv toll of 24 dead, UAE quits Sudan Quad, MLB lockout.  "
     "Left out on purpose - all 46 stories above are Thursday's.",
     sans(9.6), INK)
LEGEND_Y = DATE_Y + 42
for i, (label, meaning) in enumerate([
        ("OFFICIAL", "authority's own word or count"),
        ("CONFIRMED", "two or more outlets"),
        ("REPORTED", "one outlet or monitor"),
        ("CLAIM", "one side's word, unverified")]):
    lx = 14 + i * 252
    chip_w = text_w(label, sans_bold(7.5)) + 14
    status_chip(lx + chip_w, LEGEND_Y, label)
    text(lx + chip_w + 6, LEGEND_Y + 1, meaning, sans(9), MUTED)
text(14, LEGEND_Y + 19,
     "Every story happened or was first reported on Thursday 3 December "
     "2026, in some time zone. Scenes are drawings, not photographs.",
     sans(9), MUTED)
text(1010, LEGEND_Y + 19, "one image - one day", serif_bold(10), RED,
     anchor="ra")

final = sheet.resize((PAGE, PAGE), Image.LANCZOS)
final.save("entry.png", optimize=True)
print("entry.png written")
