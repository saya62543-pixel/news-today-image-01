#!/usr/bin/env python3
"""Draw 'The World in One Day' - Sunday 6 December 2026, 1024x1024.
Original layout drawn from scratch with Pillow. All text is my own wording;
facts are from news reports dated 5-6 December 2026 (see sources on the image).
Stories dated 5 December are labelled 5 Dec; only items scheduled for, or
reported on, 6 December carry the TODAY badge. Deterministic: no randomness,
no timestamps, fixed fonts.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
CARD = (255, 253, 246)
INK = (18, 35, 63)
NAVY = (18, 35, 63)
RED = (179, 39, 30)
TEAL = (14, 110, 107)
BORDER = (216, 208, 184)
MUTED = (90, 92, 88)
SEA = (220, 235, 232)
LAND = (183, 207, 158)
LAND_LINE = (140, 168, 120)

FD = "/usr/share/fonts/truetype/dejavu/"
F_BIG = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 54)
F_MED = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 19)
F_MED_SM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 16)
F_SM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 15)
F_XS = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 11)
F_TINY = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
F_BODY = ImageFont.truetype(FD + "DejaVuSans.ttf", 12)
F_BODY_SM = ImageFont.truetype(FD + "DejaVuSans.ttf", 11)
F_SRC = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)
F_SERIF = ImageFont.truetype(FD + "DejaVuSerif.ttf", 17)
F_KICK = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
F_NUM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 26)
F_NUMLBL = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)

BADGE_FILL = {
    "CONFIRMED": (30, 125, 50),
    "OFFICIAL": (31, 93, 168),
    "CLAIM": (179, 39, 30),
    "REPORTED": (146, 110, 20),
    "TODAY": (106, 62, 150),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(x, y, label):
    w = d.textlength(label, font=F_TINY) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=BADGE_FILL[label])
    d.text((x + 6, y + 2), label, font=F_TINY, fill=(255, 255, 255))
    return w


def num_disc(x, y, n):
    d.ellipse([x, y, x + 22, y + 22], fill=RED)
    t = str(n)
    tw = d.textlength(t, font=F_XS)
    d.text((x + (22 - tw) / 2, y + 4), t, font=F_XS, fill=(255, 255, 255))


def card(x, y, w, h, n, kicker, headline, body, source, blabel, art, art_h=62,
         hfont=None, lh=21, bfont=None, blh=15):
    hfont = hfont or F_MED
    bfont = bfont or F_BODY
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=CARD, outline=BORDER, width=1)
    art(x + 1, y + 1, w - 2, art_h)
    num_disc(x + 8, y + 8, n)
    tx = x + 12
    ty = y + art_h + 10
    d.text((tx, ty), kicker, font=F_KICK, fill=RED)
    ty += 15
    for ln in wrap(headline, hfont, w - 24):
        d.text((tx, ty), ln, font=hfont, fill=INK)
        ty += lh
    ty += 2
    max_lines = max(0, (y + h - 34 - ty) // blh)
    for ln in wrap(body, bfont, w - 24)[:max_lines]:
        d.text((tx, ty), ln, font=bfont, fill=(52, 54, 60))
        ty += blh
    d.text((tx, y + h - 26), source, font=F_SRC, fill=MUTED)
    badge(x + w - 86, y + h - 28, blabel)


# ---------------- illustrations (simple flat shapes, drawn for this page) ----------------
def art_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 110, 107))
    cx = x + w // 2
    # drum (marble ballot) with candidate picture slot
    d.rectangle([cx - 52, y + int(h * 0.34), cx + 52, y + h - 2], fill=(240, 236, 220))
    d.rectangle([cx - 62, y + int(h * 0.16), cx + 62, y + int(h * 0.34)], fill=(200, 192, 168))
    d.rectangle([cx - 14, y + int(h * 0.22), cx + 14, y + int(h * 0.30)], fill=(60, 60, 66))
    # marbles dropping in
    for mx, my, r in ((cx - 78, y + 8, 7), (cx + 66, y + 4, 6), (cx - 30, y + 2, 5),
                      (cx + 30, y + 12, 5)):
        d.ellipse([mx - r, my, mx + r, my + 2 * r], fill=(240, 200, 90),
                  outline=(255, 255, 255), width=1)
    # check mark on the drum
    d.line([(cx - 26, y + int(h * 0.62)), (cx - 8, y + int(h * 0.84)),
            (cx + 28, y + int(h * 0.44))], fill=TEAL, width=5)


def art_jet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 90, 130))
    d.rectangle([x, y + 44, x + w, y + h], fill=(32, 68, 104))
    d.ellipse([x + w - 56, y + 6, x + w - 28, y + 34], fill=(240, 200, 90))
    cx, cy = x + w // 2, y + 28
    d.polygon([(cx - 60, cy - 2), (cx + 42, cy - 4), (cx + 64, cy), (cx + 42, cy + 4),
               (cx - 60, cy + 4)], fill=(235, 238, 240))
    d.polygon([(cx - 54, cy - 2), (cx - 40, cy - 18), (cx - 30, cy - 2)], fill=(235, 238, 240))
    d.polygon([(cx - 8, cy + 2), (cx + 12, cy + 2), (cx + 30, cy + 16), (cx + 6, cy + 14)],
              fill=(210, 216, 220))
    for sx in (x + 18, x + 96, x + 190, x + 258):
        d.ellipse([sx, y + 52, sx + 5, y + 57], fill=(255, 255, 255))


def art_strike(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 48))
    # city silhouettes
    for bx, bw, bh in ((x + 8, 44, 26), (x + 58, 34, 40), (x + 98, 52, 20),
                       (x + 156, 40, 34), (x + 202, 46, 26), (x + 254, 36, 30)):
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(70, 70, 80))
    # explosion burst
    cx, cy = x + w // 2, y + 18
    for ang in range(0, 360, 30):
        import math
        ex = cx + int(26 * math.cos(math.radians(ang)))
        ey = cy + int(16 * math.sin(math.radians(ang)))
        d.line([(cx, cy), (ex, ey)], fill=(250, 200, 60), width=4)
    d.ellipse([cx - 12, cy - 9, cx + 12, cy + 9], fill=(240, 120, 30))


def art_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    d.rectangle([x + 20, y + int(h * 0.62), x + w - 20, y + h], fill=(70, 70, 78))
    cx = x + w // 2
    d.ellipse([cx - 18, y + 2, cx + 18, y + int(h * 0.8)], fill=(240, 120, 30))
    d.ellipse([cx - 9, y + int(h * 0.32), cx + 9, y + int(h * 0.8)], fill=(250, 200, 60))


def art_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 84, 66))
    d.polygon([(x, y + h), (x + 60, y + 4), (x + 120, y + h)], fill=(140, 120, 92))
    d.polygon([(x + 90, y + h), (x + 160, y + 2), (x + w, y + h)], fill=(120, 102, 78))
    d.rectangle([x + 150, y + int(h * 0.66), x + 178, y + h], fill=(60, 52, 40))
    d.ellipse([x + w - 40, y + 4, x + w - 14, y + int(h * 0.62)], fill=(240, 200, 90))


def art_chess(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    # 4x2 board strip
    bs = h // 2
    for r in range(2):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * bs, y + r * bs, x + (c + 1) * bs, y + (r + 1) * bs],
                            fill=(52, 68, 92))
    # two kings: white left, black right
    for kx, col in ((x + bs // 2, (255, 255, 255)), (x + w - bs // 2, (30, 30, 34))):
        d.ellipse([kx - 9, y + 4, kx + 9, y + 22], fill=col, outline=(120, 120, 120), width=1)
        d.rectangle([kx - 7, y + 22, kx + 7, y + 30], fill=col, outline=(120, 120, 120), width=1)


def art_stadium(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 120, 60))
    d.rectangle([x + 10, y + 6, x + w - 10, y + h - 6], fill=(46, 140, 72))
    d.line([(x + w // 2, y + 6), (x + w // 2, y + h - 6)], fill=(255, 255, 255), width=2)
    d.ellipse([x + w // 2 - 14, y + h // 2 - 10, x + w // 2 + 14, y + h // 2 + 10],
              outline=(255, 255, 255), width=2)
    d.ellipse([x + w // 2 - 3, y + h // 2 - 3, x + w // 2 + 3, y + h // 2 + 3],
              fill=(255, 255, 255))


def art_podium(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 35, 63))
    cx = x + w // 2
    d.rectangle([cx - 34, y + int(h * 0.42), cx + 34, y + h - 2], fill=(120, 100, 80))
    d.rectangle([cx - 44, y + int(h * 0.30), cx + 44, y + int(h * 0.42)], fill=(150, 128, 100))
    d.line([(cx - 18, y + int(h * 0.30)), (cx - 26, y + int(h * 0.12))], fill=(200, 200, 200),
           width=3)
    d.ellipse([cx - 30, y + int(h * 0.06), cx - 20, y + int(h * 0.16)], fill=(200, 200, 200))
    d.rectangle([cx - 12, y + int(h * 0.55), cx + 12, y + int(h * 0.72)], fill=(240, 200, 90))


def art_virus(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 90, 86))
    cx, cy = x + w // 2, y + h // 2
    import math
    for ang in range(0, 360, 30):
        ex = cx + int(20 * math.cos(math.radians(ang)))
        ey = cy + int(14 * math.sin(math.radians(ang)))
        d.line([(cx, cy), (ex, ey)], fill=(250, 200, 60), width=3)
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(250, 200, 60))
    d.ellipse([cx - 12, cy - 9, cx + 12, cy + 9], fill=(240, 120, 30))


def art_eye(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 35, 63))
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 46, cy - 14, cx + 46, cy + 14], outline=(255, 255, 255), width=3)
    d.ellipse([cx - 12, cy - 10, cx + 12, cy + 10], fill=(240, 200, 90))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(18, 35, 63))


def art_temple(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 220, 150))
    cx = x + w // 2
    # gopuram-style stepped tower
    d.polygon([(cx - 26, y + h), (cx - 20, y + 6), (cx + 20, y + 6), (cx + 26, y + h)],
              fill=(179, 39, 30))
    for ty in range(y + 10, y + h - 6, 8):
        d.rectangle([cx - 22, ty, cx + 22, ty + 3], fill=(240, 200, 90))
    d.rectangle([cx - 8, y + int(h * 0.66), cx + 8, y + h], fill=(60, 40, 30))
    d.ellipse([cx - 4, y + 1, cx + 4, y + 9], fill=(240, 200, 90))


# ---------------- masthead ----------------
MX = 28
d.text((MX, 12), "THE WORLD IN ONE DAY", font=ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 20), fill=RED)
d.text((MX + 560, 16), "23 STORIES  ·  5 CONTINENTS  ·  TIMES UTC", font=F_XS, fill=NAVY)
d.text((MX, 38), "Sunday 6 December 2026", font=F_BIG, fill=INK)
d.text((MX, 104), "Gambia counts the marbles  ·  F-16 down near Hormuz  ·  Gukesh must win Game 10",
       font=F_SERIF, fill=(52, 54, 60))
d.line([(MX, 132), (W - MX, 132)], fill=RED, width=3)

# ---------------- numbers strip ----------------
NUMBERS = [
    ("1.1m", "Gambia voters", F_NUM),
    ("26", "killed in China tunnel fire", F_NUM),
    ("12,500", "Ebola cases", F_MED),
    ("5.5-3.5", "Sindarov leads Gukesh", F_MED),
    ("3-0", "Chelsea beat Liverpool", F_MED),
]
nx, ny, nw, nh, gap = MX, 142, 186, 44, 6
for i, (num, lbl, nf) in enumerate(NUMBERS):
    x = nx + i * (nw + gap)
    d.rounded_rectangle([x, ny, x + nw, ny + nh], radius=3, fill=CARD, outline=BORDER, width=1)
    num_w = d.textlength(num, font=nf)
    d.text((x + 10, ny + 6), num, font=nf, fill=RED)
    lx = x + 10 + num_w + 8
    for j, ln in enumerate(wrap(lbl, F_NUMLBL, x + nw - 8 - lx)):
        d.text((lx, ny + 6 + j * 13), ln, font=F_NUMLBL, fill=INK)

# ---------------- timeline strip ----------------
ty = 194
d.rectangle([MX, ty, W - MX, ty + 26], fill=NAVY)
d.text((MX + 10, ty + 6), "SAT 5 DEC IN UTC", font=F_XS, fill=(240, 200, 90))
TL_ITEMS = [
    "05:33  Waltz pick reported",
    "08:00  Gambia polls open",
    "12:30  Chelsea v Liverpool",
    "17:00  Gambia polls close",
    "19:00  Fort Hood due",
]
tl = "    •    ".join(TL_ITEMS)
while d.textlength(tl, font=F_SRC) > 800 and "    •    " in tl:
    tl = tl.rsplit("    •    ", 1)[0]
d.text((MX + 160, ty + 6), tl, font=F_SRC, fill=(255, 255, 255))

# ---------------- lead row ----------------
LY, LH = 228, 228
CW = 312
card(MX, LY, CW, LH, 1, "GAMBIA  ·  ELECTION — TODAY",
     "Gambia counts the marbles",
     "Gambians voted on Saturday, dropping marbles into drums. Barrow seeks a third term; the result is due on Sunday night.",
     "Reuters / AP — 6 Dec", "TODAY", art_ballot)
card(MX + CW + 8, LY, CW, LH, 2, "USA  ·  HORMUZ — 5 DEC",
     "F-16 down near Hormuz; pilot rescued",
     "A US fighter goes down off Oman and a drone boat recovers the pilot. Trump: the pilot is “in good shape”. Iran claims a second jet down — unverified.",
     "BBC / Al Jazeera — 5 Dec", "CONFIRMED", art_jet)
card(MX + 2 * (CW + 8), LY, CW, LH, 3, "UKRAINE  ·  WAR — 5 DEC",
     "Russian strikes kill five across Ukraine",
     "Attacks since Friday evening kill at least five and wound 19. Kyiv says 25 cruise missiles were shot down and 123 drones downed.",
     "AP — 5 Dec", "REPORTED", art_strike)

# ---------------- second row ----------------
RY, RH = 464, 168
RW = 234
card(MX, RY, RW, RH, 4, "CHINA  ·  DISASTER — 5 DEC", "Tunnel fire kills 26",
     "A lorry catches fire in a highway tunnel in Fujian; 26 people die.", "State media — 5 Dec", "REPORTED", art_fire, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + RW + 8, RY, RW, RH, 5, "PAKISTAN  ·  HOSTAGES — 5 DEC", "Gunmen seize 30",
     "Separatists storm Barrick's Reko Diq mine; five killed, about 30 staff held, among them Australians.", "Reuters / AP — 5 Dec", "REPORTED", art_mine, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 2 * (RW + 8), RY, RW, RH, 6, "CHESS  ·  GENEVA — TODAY", "Gukesh must win",
     "Sindarov leads 5.5–3.5 after nine games. Game 10 is Sunday at 15:00 in Geneva, Gukesh with White.", "FIDE — 6 Dec", "TODAY", art_chess, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 3 * (RW + 8), RY, RW, RH, 7, "ENGLAND  ·  DERBY DAY — TODAY", "Spurs host Arsenal",
     "Leaders Arsenal visit Tottenham at 16:30. Everton–Fulham and the Tyne–Wear derby kick off at 14:00.", "Premier League — 6 Dec", "TODAY", art_stadium, 36, F_MED_SM, 18, F_BODY_SM, 14)

# ---------------- third row ----------------
TY2, TH = 640, 164
card(MX, TY2, RW, TH, 8, "USA  ·  POLITICS — 5 DEC", "Trump names Waltz",
     "UN ambassador Mike Waltz starts 1 January. He left the security job after the Signal leak.", "CNN / AP — 5 Dec", "CONFIRMED", art_podium, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + RW + 8, TY2, RW, TH, 9, "AFRICA  ·  HEALTH — 5 DEC", "Ebola cases pass 12,500",
     "Africa CDC counts 12,500 confirmed cases and 6,166 deaths.", "Africa CDC — 5 Dec", "OFFICIAL", art_virus, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 2 * (RW + 8), TY2, RW, TH, 10, "UK  ·  AI — 5 DEC", "MI6 chief warns of AI risks",
     "Blaise Metreweli warns of “potentially catastrophic risks” from AI.", "AP — 5 Dec", "CONFIRMED", art_eye, 36, F_MED_SM, 18, F_BODY_SM, 14)
card(MX + 3 * (RW + 8), TY2, RW, TH, 11, "INDIA  ·  POLICE — TODAY", "Modi closes police chiefs' meet",
     "Last day of the 61st police chiefs' meet; Modi visits Madurai temple.", "PMO / PIB — 6 Dec", "OFFICIAL", art_temple, 36, F_MED_SM, 18, F_BODY_SM, 14)

# ---------------- bottom block: map + also list ----------------
BY = 812
d.rounded_rectangle([MX, BY, MX + 470, BY + 146], radius=4, fill=CARD, outline=BORDER, width=1)
d.text((MX + 12, BY + 8), "WHERE IT HAPPENED", font=F_KICK, fill=INK)
d.text((MX + 300, BY + 8), "PINS 1–11", font=F_SRC, fill=MUTED)
map_x, map_y, map_w, map_h = MX + 12, BY + 28, 446, 110
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=SEA)


def ll(lon, lat):
    return (map_x + (lon + 180) / 360 * map_w, map_y + (90 - lat) / 180 * map_h)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76), (-75, 72), (-65, 60),
     (-55, 47), (-60, 45), (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-90, 21), (-95, 19),
     (-105, 20), (-115, 28), (-125, 40), (-125, 48), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -20), (-70, -30), (-65, -40), (-70, -50),
     (-65, -55), (-55, -35), (-50, -30), (-40, -20), (-35, -8), (-40, -3), (-50, 0), (-60, 5), (-70, 10)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 20), (43, 12),
     (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (32, -28), (25, -33), (18, -35),
     (15, -25), (12, -15), (13, -5), (9, 4), (-8, 5), (-15, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 60), (25, 65),
     (30, 70), (35, 68), (40, 65), (45, 60), (40, 55), (35, 50), (30, 46), (25, 40), (20, 40),
     (15, 44), (10, 44), (5, 43), (0, 40), (-5, 36)],
    [(40, 65), (50, 70), (60, 72), (75, 73), (90, 75), (110, 76), (130, 72), (150, 70), (170, 68),
     (178, 65), (170, 60), (160, 55), (150, 50), (140, 45), (135, 40), (130, 35), (127, 33),
     (122, 30), (120, 25), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 15), (75, 8), (70, 20), (65, 25), (60, 25), (55, 26), (50, 28), (45, 25), (40, 20),
     (35, 15), (40, 12), (43, 12)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32), (135, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15),
     (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]
for poly in CONTINENTS:
    d.polygon([ll(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND_LINE)

PINS = {
    1: (-16, 13), 2: (57, 27), 3: (31, 49), 4: (118, 26), 5: (68, 31),
    6: (8, 47), 7: (-2, 51), 8: (-77, 39), 9: (25, -2), 10: (-1, 51), 11: (80, 14),
}
PIN_SHIFT = {10: (17, -13)}  # pin 10 shares London with pin 7: offset its disc
for n, (lon, lat) in PINS.items():
    px, py = ll(lon, lat)
    dx, dy = PIN_SHIFT.get(n, (0, 0))
    if (dx, dy) != (0, 0):
        d.line([(px, py), (px + dx, py + dy)], fill=RED, width=1)
    px, py = px + dx, py + dy
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
    t = str(n)
    tw = d.textlength(t, font=F_TINY)
    d.text((px - tw / 2, py - 5), t, font=F_TINY, fill=(255, 255, 255))

# also list, two columns, one line each; truncate at word boundaries
lx = MX + 482
d.rounded_rectangle([lx, BY, W - MX, BY + 146], radius=4, fill=CARD, outline=BORDER, width=1)
d.text((lx + 12, BY + 8), "ALSO ON SATURDAY 5 DECEMBER", font=F_KICK, fill=INK)
ALSO_L = [
    ("12", "USA", "Fort Hood firing squad due"),
    ("13", "ENGLAND", "Chelsea 3–0 Liverpool"),
    ("14", "UN", "Keep humans in charge of nukes"),
    ("15", "QATAR", "Doha Forum decries US–Iran war"),
    ("16", "LEBANON", "Hezbollah blocks Beirut roads"),
    ("17", "YEMEN", "Houthi warning on US action"),
]
ALSO_R = [
    ("18", "USA", "Trump's $1.5tn defence budget ask"),
    ("19", "INDIA", "India rebuts Bangladesh meddling claim"),
    ("20", "PHILIPPINES", "ICC death-squad case"),
    ("21", "SYRIA", "Israeli forces kill six"),
    ("22", "GAZA", "Force “in 30–60 days”"),
    ("23", "USA", "Man shot by ICE officer in Texas"),
]


def also_col(items, cx, cw):
    ay = BY + 30
    for n, place, txt in items:
        d.text((cx, ay), n, font=F_XS, fill=RED)
        px = cx + 20
        d.text((px, ay), place, font=F_XS, fill=INK)
        tx = px + d.textlength(place, font=F_XS) + 6
        words = txt.split()
        while words and d.textlength(" ".join(words), font=F_SRC) > cx + cw - tx:
            words.pop()
        d.text((tx, ay), " ".join(words), font=F_SRC, fill=(52, 54, 60))
        ay += 14


also_col(ALSO_L, lx + 12, 232)
also_col(ALSO_R, lx + 248, 232)

# ---------------- footer ----------------
fy = 966
d.rectangle([MX, fy, W - MX, fy + 26], fill=(242, 226, 214))
d.text((MX + 8, fy + 5), "DATE CHECK — NOT 6 DECEMBER, SO LEFT OUT:", font=F_XS, fill=RED)
dc = "Buffett dies at 96 (1 Dec)  ·  Henna joins UNESCO list (3 Dec)  ·  Sarov blast kills five (4 Dec)  ·  Bolton jailed (4 Dec)  ·  González returns (3 Dec)  ·  Nepal flood toll (3 Dec)  ·  El Niño warning (3 Dec)"
d.text((MX + 8, fy + 17), dc, font=F_SRC, fill=INK)
d.text((MX, fy + 32), "CONFIRMED 2+ outlets   ·   OFFICIAL government / agency / court   ·   CLAIM one side, unverified   ·   REPORTED single source   ·   TODAY scheduled for 6 Dec",
       font=F_SRC, fill=MUTED)
d.text((MX, fy + 46), "THE WORLD IN ONE DAY — Sunday 6 December 2026  ·  23 stories  ·  sources as labelled  ·  Made 18:00 UTC Sat 5 Dec; 6 Dec news as reported by then  ·  Drawings are illustrations, not photos",
       font=F_SRC, fill=MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
