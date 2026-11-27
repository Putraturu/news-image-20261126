#!/usr/bin/env python3
"""Build a deterministic 1024x1024 newspaper-front-page infographic."""

import math
import os
from PIL import Image, ImageDraw, ImageFont

WIDTH = HEIGHT = 1024
PAPER = (244, 241, 232)
CARD = (255, 255, 255)
INK = (19, 26, 37)
MUTED = (91, 99, 111)
BORDER = (214, 209, 197)
CREAM = (247, 243, 232)
FLAME = (226, 91, 42)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD_PATH = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG_PATH = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def bold(size):
    return ImageFont.truetype(BOLD_PATH, size)


def regular(size):
    return ImageFont.truetype(REG_PATH, size)


def tint(color, amount):
    return tuple(round(c + (255 - c) * amount) for c in color)


class Icon:
    def __init__(self, draw, x, y, size, color):
        self.d = draw
        self.x = x
        self.y = y
        self.s = size
        self.c = color
        self.pale = tint(color, 0.62)

    def p(self, u, v):
        return (
            int(round(self.x + u * self.s / 100.0)),
            int(round(self.y + v * self.s / 100.0)),
        )

    def w(self, width):
        return max(1, int(round(width * self.s / 100.0)))

    def box(self, u0, v0, u1, v1):
        return (*self.p(u0, v0), *self.p(u1, v1))

    def line(self, points, fill=None, width=2):
        self.d.line([self.p(u, v) for u, v in points], fill=fill or self.c,
                    width=self.w(width), joint="curve")

    def poly(self, points, fill):
        self.d.polygon([self.p(u, v) for u, v in points], fill=fill)

    def ellipse(self, u0, v0, u1, v1, fill=None, outline=None, width=2):
        self.d.ellipse(self.box(u0, v0, u1, v1), fill=fill, outline=outline,
                       width=self.w(width))

    def rect(self, u0, v0, u1, v1, fill, outline=None, width=1):
        self.d.rectangle(self.box(u0, v0, u1, v1), fill=fill, outline=outline,
                         width=self.w(width))


def tanker(i):
    i.line([(6, 76), (20, 72), (34, 76), (48, 72), (62, 76), (76, 72), (92, 76)],
           fill=i.pale, width=3)
    i.line([(6, 86), (20, 82), (34, 86), (48, 82), (62, 86), (76, 82), (92, 86)],
           fill=i.pale, width=3)
    i.poly([(8, 62), (92, 62), (83, 78), (17, 78)], fill=INK)
    i.rect(16, 56, 84, 62, fill=i.c)
    for u in (24, 44, 64):
        i.rect(u, 44, u + 14, 56, fill=i.pale, outline=i.c, width=2)
    i.rect(74, 32, 86, 56, fill=INK)
    i.rect(77, 36, 83, 41, fill=i.c)
    i.poly([(27, 44), (22, 32), (28, 35), (31, 18), (40, 35), (35, 32), (39, 44)],
           fill=FLAME)
    i.poly([(31, 42), (29, 33), (33, 28), (36, 42)], fill=CREAM)


def drone(i):
    for u, v in ((18, 24), (82, 24), (18, 76), (82, 76)):
        i.ellipse(u - 11, v - 5, u + 11, v + 5, outline=i.c, width=3)
    for points in (((32, 36), (23, 27)), ((68, 36), (77, 27)),
                   ((32, 64), (23, 73)), ((68, 64), (77, 73))):
        i.line(points, width=4)
    i.rect(35, 30, 65, 70, fill=INK)
    i.rect(41, 36, 59, 42, fill=i.c)
    i.ellipse(42, 68, 58, 84, fill=i.c)
    i.ellipse(47, 73, 53, 79, fill=INK)


def tariff(i):
    i.rect(10, 28, 90, 42, fill=i.c)
    i.rect(10, 47, 90, 61, fill=INK)
    i.rect(10, 66, 90, 80, fill=i.c)
    i.line([(50, 8), (50, 24)], width=4)
    i.poly([(44, 18), (50, 28), (56, 18)], fill=INK)
    i.ellipse(29, 30, 43, 44, outline=CREAM, width=3)
    i.ellipse(57, 49, 71, 63, outline=CREAM, width=3)
    i.line([(68, 31), (32, 63)], fill=CREAM, width=3)


def crossed_arrows(i):
    i.line([(18, 18), (80, 80)], fill=INK, width=8)
    i.poly([(68, 82), (86, 82), (86, 64)], fill=INK)
    i.line([(82, 18), (20, 80)], fill=i.c, width=8)
    i.poly([(32, 14), (14, 14), (14, 32)], fill=i.c)
    i.ellipse(41, 41, 59, 59, fill=CARD, outline=i.c, width=3)


def europe(i):
    for n in range(12):
        a = math.radians(-90 + n * 30)
        cx, cy = 50 + 35 * math.cos(a), 50 + 35 * math.sin(a)
        pts = []
        for k in range(10):
            r = 8 if k % 2 == 0 else 3.5
            b = math.radians(-90 + k * 36)
            pts.append((cx + r * math.cos(b), cy + r * math.sin(b)))
        i.poly(pts, fill=i.c)
    i.d.arc(i.box(29, 29, 67, 67), 45, 315, fill=INK, width=i.w(5))
    i.line([(27, 43), (58, 43)], fill=INK, width=4)
    i.line([(27, 55), (58, 55)], fill=INK, width=4)


def virus(i):
    for n in range(12):
        a = math.radians(n * 30)
        x0, y0 = 50 + 18 * math.cos(a), 50 + 18 * math.sin(a)
        x1, y1 = 50 + 31 * math.cos(a), 50 + 31 * math.sin(a)
        i.line([(x0, y0), (x1, y1)], width=3)
        i.ellipse(x1 - 3, y1 - 3, x1 + 3, y1 + 3, fill=i.c)
    i.ellipse(30, 30, 70, 70, fill=i.pale, outline=i.c, width=4)
    for u, v in ((42, 42), (59, 45), (49, 60)):
        i.ellipse(u - 4, v - 4, u + 4, v + 4, fill=INK)


STORIES = [
    ("PERSIAN GULF", "IRGC ATTACKS\nGULF TANKERS",
     "Record pace near Hormuz; oil fouls UAE beaches",
     (193, 68, 46), tanker),
    ("KUWAIT", "DRONE KILLS\nTWO TECHNICIANS",
     "Italian defence technicians killed; Iran blamed",
     (197, 133, 41), drone),
    ("US TRADE", "NEW TARIFFS\nON 14 ECONOMIES",
     "China, Japan, EU reject; 20% may double to 40%",
     (26, 116, 126), tariff),
    ("DIPLOMACY", "TRUMP URGES\nPUTIN: END WAR",
     "End aggression in Europe; NK suspends some aid",
     (74, 86, 153), crossed_arrows),
    ("EUROPE", "BUDGET AND\nECB LEADERSHIP",
     "7-year budget, Ukraine aid; de Cos, first Spaniard",
     (44, 89, 164), europe),
    ("DR CONGO", "EBOLA CASES\nPASS 12,000",
     "Fighting disrupts aid as outbreak widens",
     (39, 125, 85), virus),
]


def wrap(draw, text, font, max_width):
    lines = []
    current = ""
    for word in text.split():
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fitted(draw, text, max_width, start, minimum, fontmaker):
    for size in range(start, minimum - 1, -1):
        font = fontmaker(size)
        if draw.textlength(text, font=font) <= max_width:
            return font
    return fontmaker(minimum)


def right(draw, xy, text, font, fill):
    x, y = xy
    draw.text((x - draw.textlength(text, font=font), y), text, font=font, fill=fill)


def build():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle((0, 0, WIDTH, 169), fill=INK)
    d.rectangle((0, 0, WIDTH, 5), fill=FLAME)
    d.rectangle((0, 170, WIDTH, 173), fill=FLAME)
    d.text((28, 20), "WORLD NEWS", font=bold(48), fill=CREAM)
    right(d, (996, 30), "THE DAILY BRIEF", bold(19), (199, 207, 219))
    d.text((30, 84), "26 November 2026", font=bold(58), fill=(255, 255, 255))
    right(d, (996, 104), "GLOBAL EDITION", bold(21), FLAME)

    d.text((28, 180), "THE DAY IN SIX STORIES", font=bold(15), fill=INK)
    right(d, (996, 181), "WORLD  /  DIPLOMACY  /  TRADE  /  HEALTH", regular(13), MUTED)

    positions = [(26 + col * 494, 202 + row * 264)
                 for row in range(3) for col in range(2)]
    for index, ((x, y), (tag, headline, label, accent, draw_icon)) in enumerate(
            zip(positions, STORIES), start=1):
        w, h = 478, 246
        d.rectangle((x, y, x + w, y + h), fill=CARD, outline=BORDER, width=1)
        d.rectangle((x, y, x + 5, y + h), fill=accent)

        ix, iy, isize = x + 22, y + 22, 88
        d.rounded_rectangle((ix, iy, ix + isize, iy + isize), radius=10,
                            fill=tint(accent, 0.87))
        draw_icon(Icon(d, ix, iy, isize, accent))

        d.text((x + 126, y + 27), tag, font=bold(14), fill=accent)
        hfont = bold(24)
        for line_no, line in enumerate(headline.split("\n")):
            d.text((x + 126, y + 54 + line_no * 38), line, font=hfont, fill=INK)

        d.line((x + 22, y + 150, x + w - 22, y + 150), fill=BORDER, width=1)
        lfont = fitted(d, label, w - 44, 17, 14, regular)
        assert d.textlength(label, font=lfont) <= w - 44, label
        d.text((x + 22, y + 167), label, font=lfont, fill=MUTED)
        right(d, (x + w - 22, y + 224), "%02d / 06" % index, bold(13), MUTED)

    d.text((28, 1000), "Compiled from the day's reporting  ·  26 November 2026",
           font=regular(13), fill=MUTED)
    right(d, (996, 1000), "SIX STORIES, ONE DAY", bold(13), INK)

    output = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(output, "PNG", optimize=True, compress_level=9)
    print(output)


if __name__ == "__main__":
    build()
