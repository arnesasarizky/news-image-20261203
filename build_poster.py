#!/usr/bin/env python3
"""Build the news-image-20261203 poster: Thursday 3 December 2026 in one image.

Draws a 1024x1024 broadsheet poster with PIL only. Deterministic: fixed seed,
no network, no timestamps, no external assets. Every scene is drawn from
primitives; no photographs, no copied artwork.
"""
import math
import random
from PIL import Image, ImageChops, ImageDraw, ImageFont

W, H = 1024, 1024
SEED = 20261203
rng = random.Random(SEED)

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/dejavu/"
F_SERIF = FD + "DejaVuSerif.ttf"
F_SERIF_B = FD + "DejaVuSerif-Bold.ttf"
F_SANS = FD + "DejaVuSans.ttf"
F_SANS_B = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- palette
NAVY = (20, 38, 63)
NAVY2 = (27, 52, 84)
PAPER = (247, 242, 231)
PAPER2 = (240, 233, 216)
INK = (24, 24, 22)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
CREAM = (250, 246, 236)
GREY = (90, 88, 82)

CHIP = {
    "OFFICIAL": (31, 92, 158),
    "CONFIRMED": (32, 122, 64),
    "REPORTED": (176, 124, 18),
    "CLAIM": (178, 34, 34),
    "SCHEDULED": (106, 76, 158),
}

# ---------------------------------------------------------------- data
# (n, region, field, kicker, headline, body, source, status, badge)
PICTURED = [
    (1, "EUROPE", "WAR", "KYIV \u00b7 UKRAINE",
     "Kyiv counts 24 dead as the drone war escalates",
     "Daylight strikes hit Kyiv and Kharkiv: 10 dead in the capital, six at a bus station, 90+ hurt.",
     "RTE \u00b7 BBC \u00b7 AP", "CONFIRMED", "24 DEAD"),
    (2, "EAST ASIA", "DIPLOMACY", "BEIJING \u00b7 TIANJIN",
     "Kim Jong Un ends Beijing visit, heads home by train",
     "First state visit by a North Korean leader since 1982 ends after tea with Xi, a Tianjin tour and a night cruise. Beijing calls it a complete success.",
     "REUTERS \u00b7 YONHAP", "CONFIRMED", "STATE VISIT"),
    (3, "WORLD", "CLIMATE", "GLOBAL \u00b7 COPERNICUS",
     "November is the first month on record above 2\u00b0C",
     "Copernicus puts November 2.05\u00b0C above pre-industrial levels, beating the old record by 0.27\u00b0C.",
     "COPERNICUS \u00b7 AFP", "OFFICIAL", "+2.05\u00b0C"),
    (4, "EAST ASIA", "JUSTICE", "SEOUL \u00b7 THU 10:15 KST",
     "Ex-first lady Kim Keon Hee's 5-year term made final",
     "Top court upholds five years for luxury gifts taken for favours; with a separate four-year term her total is now nine years. Ruling falls on the martial-law anniversary.",
     "REUTERS \u00b7 SBS", "OFFICIAL", "5 YEARS"),
    (5, "MIDDLE EAST", "SECURITY", "RIYADH \u00b7 EARLY THU",
     "Houthi missile debris hits Riyadh office tower, 4 hurt",
     "Saudi defences destroy a cruise missile over the capital, but debris falls on a tower in Olaya district. Two Saudis and two Egyptians are hurt.",
     "SPA \u00b7 REUTERS", "CONFIRMED", "4 INJURED"),
    (6, "MIDDLE EAST", "HUMANITARIAN", "GAZA \u00b7 THURSDAY",
     "Winter rain floods 20,000 Gaza tents",
     "A storm swamps tents and hospital wards; 67 sites hit, 4,902 families affected. A boy, 5, drowns.",
     "REUTERS \u00b7 MSF", "REPORTED", "20,000+"),
    (7, "AFRICA", "MIGRATION", "OFF MAURITANIA",
     "Atlantic boat toll put at 224, 171 survive",
     "A pirogue from Bargny, Senegal, capsizes near Nouadhibou on the Canary route: 395 aboard, 171 alive. Spain counts a record 15,754 November arrivals.",
     "BBC \u00b7 IOM", "REPORTED", "224 DEAD"),
    (8, "LATIN AMERICA", "SECURITY", "HAITI \u00b7 THURSDAY",
     "Salvadoran troops move on Carrefour",
     "Police, army and Salvadoran soldiers move on Carrefour, held by gangs for three years.",
     "FRANCE 24", "REPORTED", "TROOPS IN"),
    (9, "MIDDLE EAST", "LAW", "GENEVA \u00b7 UN REPORT",
     "UN: war crimes in Lebanon by Israel and Hezbollah",
     "UN rights office finds reasonable grounds: Israel may have committed war crimes and crimes against humanity; Hezbollah attacks on civilians were war crimes.",
     "UN OHCHR", "OFFICIAL", "UN REPORT"),
    (10, "SOUTH ASIA", "DISASTER", "KATHMANDU \u00b7 THURSDAY",
     "Nepal's flood toll revised to 5,379 as 3,915 declared dead",
     "Missing since August's glacier flood are declared dead after a law change cut the wait from 12 years to six weeks. 623 of them were foreigners.",
     "REUTERS \u00b7 AFP", "OFFICIAL", "3,915 DEAD"),
    (11, "OCEANIA", "DISASTER", "MACKAY \u00b7 12:21 AEST",
     "M5.3 quake shakes Mackay, Queensland",
     "Offshore, 5 km deep near the Lindeman Islands; felt from Gladstone to Townsville, homes cracked, no tsunami threat. Biggest local tremor in a decade.",
     "ABC AUSTRALIA", "CONFIRMED", "M5.3"),
    (12, "WORLD", "SCIENCE", "20:14 UTC \u00b7 TONIGHT",
     "Europa Clipper slingshots past Earth tonight",
     "NASA's Jupiter probe passes 3,200 km west of Africa at 20:14 UTC, gaining speed for its 2030 arrival. All nine instruments switch on for the flyby.",
     "NASA \u00b7 JPL", "SCHEDULED", "20:14 UTC"),
    (13, "SOUTH ASIA", "PARLIAMENT", "NEW DELHI \u00b7 THURSDAY",
     "Rajya Sabha passes 850-seat bills, 177\u201365",
     "Parliament clears delimitation: Lok Sabha ceiling rises 550 to 850, with 33% of seats reserved for women from 2029. States must now ratify it.",
     "REUTERS \u00b7 THE HINDU", "CONFIRMED", "850 SEATS"),
]

# briefs: (n, region, field, headline, source)
BRIEFS = [
    (14, "N. AMERICA", "LAW", "Epstein files bill II passes Senate; on Trump's desk", "AP"),
    (15, "N. AMERICA", "LAW", "Supreme Court hears AR-15 ban cases; justices split", "REUTERS"),
    (16, "N. AMERICA", "JUSTICE", "Appeals court clears Fort Hood gunman's execution", "AP"),
    (17, "N. AMERICA", "TECHNOLOGY", "Nvidia's Huang grilled 12 hours over AI chips in China", "REUTERS"),
    (18, "MIDDLE EAST", "ENERGY", "IRGC claims mines hit tankers in Hormuz; Brent $95.53", "REUTERS"),
    (19, "EAST ASIA", "MARKETS", "Yen slides to 161.47 per dollar, a four-month low", "REUTERS"),
    (20, "EAST ASIA", "MARKETS", "S. Korea inflation eases to 2.7% in Nov, core 2.9%", "YONHAP"),
    (21, "SE ASIA", "POLITICS", "Sara Duterte impeachment trial opens in Manila", "REUTERS"),
    (22, "OCEANIA", "SECURITY", "ASIO warns of copycat attack risk in Australia", "ABC"),
    (23, "SE ASIA", "LAW", "Australian held on gun charge in Vietnam", "ABC"),
    (24, "LATIN AMERICA", "DISASTER", "Floods force Tijuana evacuations in Mexico", "AP"),
    (25, "LATIN AMERICA", "CULTURE", "Crowds strip a sunken cargo ship off Cuba", "AP"),
    (26, "N. AMERICA", "LAW", "Judge ends trans-sports case against Maine", "AP"),
    (27, "AFRICA", "MIGRATION", "Fire hurts deportees from US in C. African Rep.", "AP"),
    (28, "WORLD", "CULTURE", "Baklava joins UNESCO heritage list", "UNESCO"),
    (29, "AFRICA", "WAR", "40+ killed in Niger State village attacks", "REUTERS"),
    (30, "AFRICA", "WAR", "Kabila-led rebels hold S. Kivu towns; 6,000 flee", "REUTERS"),
    (31, "AFRICA", "POLITICS", "Sudan opposition decries poll fees", "REUTERS"),
    (32, "MIDDLE EAST", "POLITICS", "Eisenkot bloc 48 seats; mandate ends Sunday", "REUTERS"),
    (33, "MIDDLE EAST", "DIPLOMACY", "Trump clears US military aid to Syria", "REUTERS"),
    (34, "MIDDLE EAST", "POLITICS", "Hezbollah protest in Beirut, second night", "REUTERS"),
    (35, "MIDDLE EAST", "WAR", "Houthi drone attack kills 4 children in Yemen", "ARAB NEWS"),
    (36, "EUROPE", "CULTURE", "Nobel body chief gets no new term in Oslo", "REUTERS"),
    (37, "AFRICA", "LAW", "122 bodies in S. Africa funeral-fraud probe", "BBC"),
    (38, "EUROPE", "POLITICS", "UK Parliament bans smart glasses on its grounds", "BBC"),
    (39, "WORLD", "SPORT", "Gukesh faces must-win Game 8 today", "FIDE"),
    (40, "EUROPE", "SPORT", "Haaland's 178th City goal passes Brook", "AP"),
    (41, "WORLD", "MARKETS", "Dec Fed hike now near-certain, markets say", "POLYMARKET"),
    (42, "SOUTH ASIA", "MARKETS", "Rupee opens at 92.90; RBI rate call Friday", "REUTERS"),
    (43, "SOUTH ASIA", "POLITICS", "Hasina puts off return home to 31 Dec", "REUTERS"),
    (44, "AFRICA", "TECHNOLOGY", "Senegal asks TikTok to remove bot content", "REUTERS"),
    (45, "OCEANIA", "POLITICS", "PNG parliament rejects Bougainville independence", "WIRE"),
    (46, "EUROPE", "WAR", "Ukraine hits two S-400 launchers inside Russia", "WIRE"),
]

TIMELINE = [
    ("02:21", "Mackay M5.3 quake"),
    ("03:15", "Kim Keon Hee term upheld"),
    ("08:49", "Gaza tents flooded"),
    ("09:16", "Rajya Sabha passes bills"),
    ("15:00", "Huang Senate hearing"),
    ("20:14", "Clipper flyby"),
]

NUMBERS = [
    ("24", "killed across Ukraine"),
    ("2.05\u00b0C", "November above pre-industrial"),
    ("9 years", "Kim Keon Hee in all"),
    ("20,000+", "Gaza tents flooded"),
    ("161.47", "yen per dollar, Wed low"),
    ("$95.53", "Brent, Thu 02:05 GMT"),
]

DATECHECK = [
    ("Buffett (96) & Michael Caine (93) died", "1 Dec"),
    ("Estonia shut its Russia border", "1 Dec"),
    ("Kim reached Beijing", "1 Dec"),
    ("Myanmar school-bus crash, 24 dead", "30 Nov"),
    ("Alaska M7.4 quake", "29\u201330 Nov"),
    ("Mexico M6.8 quake", "30 Nov"),
    ("Gukesh\u2013Sindarov Game 7 played", "2 Dec"),
]

# map pins: (story n, lon, lat)
PINS = [
    (1, 30.5, 50.4), (2, 116.4, 39.9), (4, 127.0, 37.5), (5, 46.7, 24.7),
    (6, 34.5, 31.5), (7, -17.0, 20.9), (8, -72.3, 18.5), (9, 35.5, 33.9),
    (10, 85.3, 27.7), (11, 149.2, -21.1), (12, -30.0, 10.0), (13, 77.2, 28.6),
]

ALL = PICTURED + [(n, r, f, "", "", "", s, "") for (n, r, f, _, s) in
                  [(b[0], b[1], b[2], b[3], b[4]) for b in BRIEFS]]
REGIONS = {}
for _n, r, _f, *_rest in ALL:
    REGIONS[r] = REGIONS.get(r, 0) + 1
FIELDS = sorted({f for _n, _r, f, *_rest in ALL})
assert len(PICTURED) + len(BRIEFS) == 46, "story total must be 46"
assert sum(REGIONS.values()) == 46, "region strip must sum to 46"
assert [b[0] for b in BRIEFS] == list(range(14, 47)), "briefs must be 14..46"


# ---------------------------------------------------------------- text helpers
def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def vgrad(draw, box, stops):
    """Vertical multi-stop gradient inside box. stops: [(pos0-1, (r,g,b)), ...]"""
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for y in range(y0, y1):
        t = (y - y0) / h
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                f = 0 if p1 == p0 else (t - p0) / (p1 - p0)
                col = tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
                break
        else:
            col = stops[-1][1]
        draw.line([(x0, y), (x1, y)], fill=col)


def halftone(draw, box, colour, spacing=7, rmax=2, seed=1):
    """Seeded dot texture inside box for colour richness."""
    r2 = random.Random(seed)
    x0, y0, x1, y1 = box
    for yy in range(y0, y1, spacing):
        for xx in range(x0, x1, spacing):
            if r2.random() < 0.55:
                r = r2.randint(1, rmax)
                draw.ellipse([xx, yy, xx + r, yy + r], fill=colour)


def sun(draw, cx, cy, r, core=(255, 214, 120), glow=(255, 190, 90)):
    for i in range(3, 0, -1):
        rr = r * (1 + i * 0.25)
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                     fill=tuple(int(glow[k] * (1 - i * 0.06)) for k in range(3)))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=core)


def cloud(draw, x, y, s, col=(250, 250, 246)):
    draw.ellipse([x, y, x + 3 * s, y + 1.6 * s], fill=col)
    draw.ellipse([x + 0.7 * s, y - 0.7 * s, x + 2.6 * s, y + 1.2 * s], fill=col)


def building(draw, x, y, w, h, col, win=(255, 224, 140), lit=0.7):
    draw.rectangle([x, y, x + w, y + h], fill=col)
    draw.rectangle([x, y, x + w, y + 3], fill=tuple(max(0, c - 30) for c in col))
    r2 = random.Random(x * 7 + y)
    for wy in range(y + 8, y + h - 6, 9):
        for wx in range(x + 4, x + w - 5, 8):
            if r2.random() < lit:
                draw.rectangle([wx, wy, wx + 4, wy + 5], fill=win)


def pine(draw, x, y, s, col=(34, 90, 52)):
    draw.polygon([(x, y - 2.4 * s), (x - 1.1 * s, y), (x + 1.1 * s, y)], fill=col)
    draw.polygon([(x, y - 1.6 * s), (x - 1.3 * s, y + 0.9 * s), (x + 1.3 * s, y + 0.9 * s)], fill=col)
    draw.rectangle([x - 0.15 * s, y + 0.9 * s, x + 0.15 * s, y + 1.5 * s], fill=(90, 60, 30))

# ---------------------------------------------------------------- scenes
def scene_kyiv(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (58, 74, 110)), (0.55, (196, 128, 84)), (1, (232, 178, 120))])
    sun(d, x1 - 42, y0 + 30, 15)
    cloud(d, x0 + 18, y0 + 16, 9, (226, 214, 198))
    cloud(d, x0 + 150, y0 + 34, 7, (214, 198, 182))
    # opera house: columns + dome
    hx, hy, hw, hh = x0 + 26, y1 - 66, 150, 66
    d.rectangle([hx, hy, hx + hw, y1], fill=(214, 196, 158))
    d.polygon([(hx + 8, hy), (hx + hw - 8, hy), (hx + hw // 2, hy - 22)], fill=(150, 96, 62))
    d.ellipse([hx + hw // 2 - 12, hy - 34, hx + hw // 2 + 12, hy - 10], fill=(212, 164, 74))
    for i in range(5):
        cx = hx + 16 + i * 30
        d.rectangle([cx, hy + 10, cx + 9, y1], fill=(240, 228, 198))
    d.rectangle([hx, hy + 6, hx + hw, hy + 10], fill=(150, 96, 62))
    # flag on house: blue over yellow
    d.rectangle([hx + hw // 2 - 2, hy - 52, hx + hw // 2 + 2, hy - 34], fill=(60, 60, 60))
    d.polygon([(hx + hw // 2 + 2, hy - 52), (hx + hw // 2 + 26, hy - 46), (hx + hw // 2 + 2, hy - 40)], fill=(60, 120, 200))
    d.polygon([(hx + hw // 2 + 2, hy - 46), (hx + hw // 2 + 26, hy - 46), (hx + hw // 2 + 2, hy - 40)], fill=(245, 200, 60))
    # city blocks right
    building(d, x1 - 118, y1 - 92, 34, 92, (96, 96, 118), lit=0.5)
    building(d, x1 - 80, y1 - 70, 30, 70, (120, 110, 110), lit=0.6)
    building(d, x1 - 46, y1 - 104, 36, 104, (84, 84, 104), lit=0.5)
    # smoke plume + fire glow (kept inside the scene box)
    for i, (sx, sy, sr) in enumerate([(x1 - 96, y1 - 78, 9), (x1 - 88, y1 - 92, 12), (x1 - 76, y1 - 106, 14)]):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(70, 66, 66))
    d.ellipse([x1 - 106, y1 - 66, x1 - 86, y1 - 48], fill=(255, 150, 40))
    d.ellipse([x1 - 100, y1 - 60, x1 - 92, y1 - 52], fill=(255, 220, 90))
    # drones
    for dx, dy in [(x0 + 60, y0 + 22), (x0 + 210, y0 + 12), (x0 + 260, y0 + 40)]:
        d.polygon([(dx, dy), (dx + 12, dy + 3), (dx, dy + 6), (dx - 12, dy + 3)], fill=(40, 40, 44))


def scene_train(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (150, 200, 226)), (0.6, (196, 224, 200)), (1, (150, 190, 140))])
    sun(d, x0 + 44, y0 + 28, 13)
    cloud(d, x0 + 20, y0 + 14, 8)
    cloud(d, x0 + 180, y0 + 30, 6)
    # mountains
    d.polygon([(x0, y1 - 40), (x0 + 70, y0 + 42), (x0 + 150, y1 - 40)], fill=(110, 150, 120))
    d.polygon([(x0 + 110, y1 - 40), (x0 + 200, y0 + 30), (x0 + 300, y1 - 40)], fill=(88, 132, 104))
    d.polygon([(x0 + 58, y0 + 52), (x0 + 70, y0 + 42), (x0 + 82, y0 + 52)], fill=(250, 250, 246))
    d.polygon([(x0 + 188, y0 + 40), (x0 + 200, y0 + 30), (x0 + 212, y0 + 40)], fill=(250, 250, 246))
    # bridge + green train
    d.rectangle([x0, y1 - 58, x1, y1 - 50], fill=(120, 84, 52))
    for px in range(x0 + 6, x1 - 6, 18):
        d.rectangle([px, y1 - 50, px + 4, y1 - 30], fill=(120, 84, 52))
    ty = y1 - 88
    d.rectangle([x0 + 16, ty, x1 - 16, ty + 30], fill=(34, 110, 66))
    d.rectangle([x0 + 16, ty, x1 - 16, ty + 6], fill=(20, 80, 48))
    for wx in range(x0 + 26, x1 - 26, 22):
        d.rectangle([wx, ty + 10, wx + 14, ty + 22], fill=(255, 240, 180))
    d.polygon([(x1 - 16, ty), (x1 - 2, ty + 8), (x1 - 2, ty + 30), (x1 - 16, ty + 30)], fill=(20, 80, 48))
    # red flag + sign
    d.rectangle([x1 - 34, y0 + 10, x1 - 31, y0 + 44], fill=(60, 60, 60))
    d.polygon([(x1 - 31, y0 + 10), (x1 - 8, y0 + 17), (x1 - 31, y0 + 24)], fill=(200, 40, 40))
    d.rounded_rectangle([x0 + 150, y0 + 8, x0 + 236, y0 + 26], radius=4, fill=(250, 248, 240), outline=(60, 60, 60))
    d.text((x0 + 193, y0 + 17), "TO PYONGYANG", font=font(F_SANS_B, 10), fill=(30, 90, 50), anchor="mm")


def scene_climate(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (16, 28, 52)), (1, (34, 58, 96))])
    # bar chart: monthly anomalies rising to Nov 2.05
    vals = [0.9, 1.0, 1.1, 1.05, 1.2, 1.3, 1.45, 1.5, 1.6, 1.75, 2.05]
    bx, bw = x0 + 18, 20
    base = y1 - 26
    top = y0 + 30
    for i, v in enumerate(vals):
        h = (v / 2.2) * (base - top)
        col = (232, 90, 60) if i == len(vals) - 1 else (232, 176, 84) if v > 1.5 else (240, 200, 110)
        d.rectangle([bx + i * (bw + 4), base - h, bx + i * (bw + 4) + bw, base], fill=col)
    # 2C dashed line
    y2 = base - (2.0 / 2.2) * (base - top)
    for xx in range(x0 + 12, x1 - 8, 12):
        d.line([(xx, y2), (xx + 7, y2)], fill=(255, 90, 70), width=2)
    d.text((x1 - 10, y2 - 12), "2\u00b0C", font=font(F_SANS_B, 11), fill=(255, 120, 90), anchor="ra")
    d.text((x0 + 34, y0 + 10), "MONTHLY ANOMALY vs PRE-INDUSTRIAL", font=font(F_SANS_B, 9), fill=(200, 210, 225))
    # thermometer
    tx = x1 - 34
    d.rounded_rectangle([tx, y0 + 34, tx + 12, y1 - 40], radius=6, fill=(240, 240, 236))
    d.rectangle([tx + 2, y0 + 60, tx + 10, y1 - 42], fill=(220, 60, 50))
    d.ellipse([tx - 6, y1 - 52, tx + 18, y1 - 28], fill=(220, 60, 50))
    # stars
    r2 = random.Random(31)
    for _ in range(24):
        sx, sy = r2.randint(x0 + 6, x1 - 6), r2.randint(y0 + 4, y0 + 26)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))


def scene_court(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (168, 204, 232)), (0.7, (214, 226, 232)), (1, (190, 200, 190))])
    cloud(d, x0 + 24, y0 + 12, 8)
    cloud(d, x0 + 210, y0 + 26, 6)
    # courthouse
    hx, hy, hw = x0 + 34, y1 - 78, 150
    d.rectangle([hx, hy, hx + hw, y1], fill=(226, 214, 186))
    d.polygon([(hx - 6, hy), (hx + hw + 6, hy), (hx + hw // 2, hy - 26)], fill=(168, 60, 52))
    for i in range(5):
        cx = hx + 14 + i * 28
        d.rectangle([cx, hy + 8, cx + 10, y1], fill=(246, 240, 222))
    d.rectangle([hx, hy + 4, hx + hw, hy + 8], fill=(168, 60, 52))
    # gavel
    d.rectangle([x1 - 78, y0 + 34, x1 - 30, y0 + 46], fill=(120, 74, 40))
    d.rectangle([x1 - 62, y0 + 46, x1 - 58, y0 + 78], fill=(90, 56, 30))
    d.ellipse([x1 - 74, y0 + 76, x1 - 46, y0 + 88], fill=(150, 100, 60))
    # taegeuk circle (Korean flag motif)
    cx, cy, r = x1 - 52, y0 + 96, 16
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 250, 246), outline=(40, 40, 40))
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 90, 270, fill=(200, 40, 40))
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 270, 90, fill=(40, 80, 180))


def scene_riyadh(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (14, 22, 48)), (0.6, (44, 58, 96)), (1, (90, 90, 110))])
    r2 = random.Random(51)
    for _ in range(30):
        sx, sy = r2.randint(x0 + 4, x1 - 4), r2.randint(y0 + 4, y0 + 40)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # skyline
    building(d, x0 + 10, y1 - 70, 30, 70, (40, 48, 76), lit=0.8)
    building(d, x0 + 46, y1 - 92, 34, 92, (56, 62, 92), lit=0.8)
    building(d, x0 + 200, y1 - 80, 32, 80, (48, 54, 84), lit=0.8)
    building(d, x0 + 238, y1 - 60, 28, 60, (62, 66, 96), lit=0.8)
    # Faisaliah-like tower with glass orb
    tx = x0 + 108
    d.polygon([(tx, y0 + 18), (tx + 16, y0 + 34), (tx + 32, y0 + 18)], fill=(70, 76, 108))
    d.rectangle([tx + 4, y0 + 34, tx + 28, y1], fill=(84, 88, 122))
    d.ellipse([tx + 2, y0 + 22, tx + 30, y0 + 50], fill=(180, 210, 235))
    d.ellipse([tx + 8, y0 + 28, tx + 24, y0 + 44], fill=(120, 170, 210))
    for wy in range(y0 + 56, y1 - 8, 10):
        for wx in range(tx + 8, tx + 24, 8):
            d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 224, 140))
    # debris streak + smoke
    d.line([(x1 - 20, y0 + 8), (x0 + 150, y0 + 66)], fill=(255, 160, 60), width=3)
    d.line([(x1 - 40, y0 + 4), (x0 + 150, y0 + 66)], fill=(255, 200, 120), width=2)
    for i, (sx, sy, sr) in enumerate([(x0 + 150, y0 + 66, 10), (x0 + 142, y0 + 78, 14), (x0 + 152, y0 + 92, 18)]):
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 116, 110))
    d.ellipse([x0 + 142, y0 + 62, x0 + 158, y0 + 76], fill=(255, 140, 40))


def scene_gaza(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (96, 112, 130)), (0.55, (140, 150, 158)), (1, (120, 130, 120))])
    # storm clouds
    for cx in (x0 + 10, x0 + 110, x0 + 210):
        d.ellipse([cx, y0 + 6, cx + 90, y0 + 34], fill=(70, 80, 92))
    # rain streaks
    r2 = random.Random(61)
    for _ in range(46):
        rx, ry = r2.randint(x0, x1), r2.randint(y0 + 30, y1 - 40)
        d.line([(rx, ry), (rx - 3, ry + 12)], fill=(200, 214, 228), width=1)
    # flooded ground
    d.rectangle([x0, y1 - 34, x1, y1], fill=(110, 140, 160))
    for wx in range(x0 + 10, x1 - 10, 26):
        d.ellipse([wx, y1 - 26, wx + 18, y1 - 18], fill=(160, 190, 210))
    # tents
    for i, tx in enumerate((x0 + 14, x0 + 88, x0 + 162, x0 + 226)):
        col = [(226, 200, 150), (200, 190, 170), (214, 182, 140), (190, 200, 190)][i]
        d.polygon([(tx, y1 - 34), (tx + 30, y1 - 72), (tx + 60, y1 - 34)], fill=col)
        d.polygon([(tx + 30, y1 - 72), (tx + 39, y1 - 56), (tx + 30, y1 - 34)], fill=(120, 100, 80))
        d.line([(tx + 30, y1 - 72), (tx + 30, y1 - 34)], fill=(90, 76, 60))
    # puddle reflections
    d.ellipse([x0 + 60, y1 - 18, x0 + 120, y1 - 8], fill=(180, 205, 225))


def scene_boat(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (250, 190, 110)), (0.5, (240, 150, 90)), (1, (70, 120, 170))])
    sun(d, x1 - 46, y0 + 30, 16, core=(255, 236, 170))
    # sea
    d.rectangle([x0, y1 - 74, x1, y1], fill=(36, 92, 138))
    for wy in range(y1 - 70, y1 - 4, 12):
        for wx in range(x0 + 6, x1 - 6, 34):
            d.arc([wx, wy, wx + 26, wy + 10], 180, 360, fill=(150, 200, 230), width=2)
    # wooden pirogue, tilted
    d.polygon([(x0 + 40, y1 - 66), (x0 + 250, y1 - 78), (x0 + 268, y1 - 52), (x0 + 56, y1 - 44)], fill=(150, 96, 52))
    d.polygon([(x0 + 40, y1 - 66), (x0 + 250, y1 - 78), (x0 + 258, y1 - 66), (x0 + 52, y1 - 56)], fill=(120, 72, 38))
    for px in range(x0 + 60, x0 + 250, 26):
        d.line([(px, y1 - 62), (px + 8, y1 - 74)], fill=(90, 54, 28))
    # figures in boat
    for fx in range(x0 + 80, x0 + 240, 22):
        d.ellipse([fx, y1 - 92, fx + 10, y1 - 82], fill=(60, 40, 28))
        d.rectangle([fx - 1, y1 - 82, fx + 11, y1 - 68], fill=(200, 120, 60))
    # life ring
    rx, ry = x0 + 200, y1 - 30
    d.ellipse([rx, ry, rx + 26, ry + 26], fill=(240, 240, 236))
    d.ellipse([rx + 8, ry + 8, rx + 18, ry + 18], fill=(36, 92, 138))
    d.arc([rx, ry, rx + 26, ry + 26], 0, 90, fill=(220, 60, 50), width=5)
    d.arc([rx, ry, rx + 26, ry + 26], 180, 270, fill=(220, 60, 50), width=5)


def scene_haiti(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (150, 196, 226)), (0.6, (200, 214, 190)), (1, (150, 170, 130))])
    sun(d, x1 - 44, y0 + 26, 13)
    cloud(d, x0 + 16, y0 + 12, 8)
    # hills
    d.polygon([(x0, y1 - 30), (x0 + 90, y0 + 56), (x0 + 190, y1 - 30)], fill=(110, 150, 100))
    d.polygon([(x0 + 140, y1 - 30), (x0 + 240, y0 + 66), (x1, y1 - 30)], fill=(90, 130, 86))
    pine(d, x0 + 260, y1 - 44, 10)
    pine(d, x0 + 30, y1 - 40, 8)
    # road
    d.rectangle([x0, y1 - 30, x1, y1], fill=(120, 108, 92))
    d.line([(x0, y1 - 15), (x1, y1 - 15)], fill=(250, 240, 200), width=2)
    # armoured vehicle
    vx, vy = x0 + 56, y1 - 74
    d.rounded_rectangle([vx, vy, vx + 120, vy + 34], radius=6, fill=(74, 96, 58))
    d.rectangle([vx + 26, vy - 16, vx + 78, vy], fill=(60, 80, 48))
    d.rectangle([vx + 34, vy - 12, vx + 52, vy - 2], fill=(180, 210, 230))
    d.ellipse([vx + 16, vy + 30, vx + 36, vy + 44], fill=(30, 30, 30))
    d.ellipse([vx + 84, vy + 30, vx + 104, vy + 44], fill=(30, 30, 30))
    # soldiers
    for sx in (x0 + 200, x0 + 222, x0 + 244):
        d.ellipse([sx, vy - 22, sx + 10, vy - 12], fill=(60, 44, 30))
        d.rectangle([sx - 1, vy - 12, sx + 11, vy + 8], fill=(84, 100, 62))
    # flag blue over red
    d.rectangle([x0 + 286, y0 + 12, x0 + 289, y0 + 46], fill=(60, 60, 60))
    d.polygon([(x0 + 289, y0 + 12), (x0 + 312, y0 + 18), (x0 + 289, y0 + 24)], fill=(40, 80, 180))
    d.polygon([(x0 + 289, y0 + 24), (x0 + 312, y0 + 18), (x0 + 289, y0 + 30)], fill=(200, 50, 50))


def scene_lebanon(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (170, 205, 230)), (0.6, (216, 226, 210)), (1, (180, 190, 160))])
    cloud(d, x0 + 20, y0 + 14, 8)
    cloud(d, x0 + 200, y0 + 30, 6)
    # mountains
    d.polygon([(x0, y1 - 36), (x0 + 80, y0 + 46), (x0 + 170, y1 - 36)], fill=(140, 160, 150))
    d.polygon([(x0 + 68, y0 + 56), (x0 + 80, y0 + 46), (x0 + 92, y0 + 56)], fill=(250, 250, 246))
    # UN-style building + scales
    bx, by, bw = x0 + 150, y1 - 84, 130
    d.rectangle([bx, by, bx + bw, y1], fill=(226, 220, 200))
    for i in range(4):
        cx = bx + 14 + i * 30
        d.rectangle([cx, by + 10, cx + 10, y1], fill=(246, 240, 222))
    d.polygon([(bx - 6, by), (bx + bw + 6, by), (bx + bw // 2, by - 20)], fill=(60, 90, 140))
    # scales of justice
    sx, sy = x0 + 60, y1 - 70
    d.rectangle([sx - 2, sy - 26, sx + 2, sy + 26], fill=(90, 70, 40))
    d.line([(sx - 26, sy - 26), (sx + 26, sy - 26)], fill=(90, 70, 40), width=3)
    d.ellipse([sx - 36, sy - 8, sx - 16, sy + 8], fill=(200, 160, 60))
    d.ellipse([sx + 16, sy - 8, sx + 36, sy + 8], fill=(200, 160, 60))
    d.line([(sx - 26, sy - 26), (sx - 26, sy - 8)], fill=(90, 70, 40), width=2)
    d.line([(sx + 26, sy - 26), (sx + 26, sy - 8)], fill=(90, 70, 40), width=2)
    # cedar
    pine(d, x0 + 300, y1 - 40, 12, col=(30, 80, 46))


def scene_nepal(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (140, 190, 225)), (0.55, (200, 220, 225)), (1, (150, 180, 160))])
    sun(d, x1 - 44, y0 + 28, 14)
    # Himalaya peaks
    d.polygon([(x0, y1 - 40), (x0 + 90, y0 + 34), (x0 + 180, y1 - 40)], fill=(120, 140, 160))
    d.polygon([(x0 + 130, y1 - 40), (x0 + 230, y0 + 22), (x1, y1 - 40)], fill=(96, 118, 140))
    d.polygon([(x0 + 78, y0 + 44), (x0 + 90, y0 + 34), (x0 + 102, y0 + 44)], fill=(250, 250, 246))
    d.polygon([(x0 + 216, y0 + 32), (x0 + 230, y0 + 22), (x0 + 244, y0 + 32)], fill=(250, 250, 246))
    # river valley
    d.polygon([(x0 + 120, y1 - 40), (x0 + 170, y1 - 40), (x0 + 210, y1), (x0 + 90, y1)], fill=(90, 150, 190))
    # prayer flags
    cols = [(220, 60, 50), (240, 200, 60), (60, 120, 200), (240, 240, 240), (60, 160, 90)]
    for i in range(9):
        fx = x0 + 14 + i * 16
        fy = y0 + 58 + (i % 2) * 4
        d.polygon([(fx, fy), (fx + 13, fy), (fx + 13, fy + 12), (fx, fy + 12)], fill=cols[i % 5])
    d.line([(x0 + 10, y0 + 56), (x0 + 160, y0 + 56)], fill=(60, 60, 60), width=1)
    # rescue tents
    for tx in (x0 + 200, x0 + 252):
        d.polygon([(tx, y1 - 8), (tx + 26, y1 - 36), (tx + 52, y1 - 8)], fill=(230, 120, 60))


def scene_quake(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (150, 198, 226)), (0.6, (190, 220, 225)), (1, (120, 170, 190))])
    sun(d, x1 - 44, y0 + 26, 13)
    cloud(d, x0 + 18, y0 + 12, 8)
    # sea + coast
    d.rectangle([x0, y1 - 52, x1, y1], fill=(44, 110, 160))
    for wy in range(y1 - 48, y1 - 4, 10):
        for wx in range(x0 + 6, x1 - 6, 30):
            d.arc([wx, wy, wx + 22, wy + 8], 180, 360, fill=(160, 205, 235), width=2)
    d.polygon([(x0, y1 - 52), (x0 + 120, y1 - 70), (x0 + 200, y1 - 52)], fill=(210, 190, 150))
    # house with crack
    hx, hy = x0 + 30, y1 - 108
    d.rectangle([hx, hy, hx + 74, y1 - 52], fill=(240, 226, 200))
    d.polygon([(hx - 6, hy), (hx + 80, hy), (hx + 37, hy - 22)], fill=(180, 80, 60))
    d.rectangle([hx + 28, y1 - 78, hx + 46, y1 - 52], fill=(120, 80, 50))
    d.line([(hx + 20, hy + 8), (hx + 30, hy + 22), (hx + 22, hy + 34), (hx + 34, hy + 48)], fill=(60, 40, 30), width=2)
    d.rectangle([hx + 12, hy + 14, hx + 22, hy + 24], fill=(140, 180, 210))
    d.rectangle([hx + 52, hy + 14, hx + 62, hy + 24], fill=(140, 180, 210))
    # seismograph strip
    d.rectangle([x0 + 150, y0 + 14, x1 - 10, y0 + 44], fill=(250, 248, 240), outline=(60, 60, 60))
    pts = []
    for i in range(40):
        px = x0 + 154 + i * 4
        py = y0 + 29 + (14 if i == 20 else 6 if i in (19, 21) else 2) * (1 if i % 2 else -1)
        pts.append((px, py))
    d.line(pts, fill=(200, 40, 40), width=2)
    d.text((x0 + 156, y0 + 17), "M5.3", font=font(F_SANS_B, 9), fill=(200, 40, 40))


def scene_clipper(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (8, 12, 34)), (1, (24, 36, 72))])
    r2 = random.Random(121)
    for _ in range(60):
        sx, sy = r2.randint(x0 + 4, x1 - 4), r2.randint(y0 + 4, y1 - 4)
        s = r2.randint(1, 2)
        d.ellipse([sx, sy, sx + s, sy + s], fill=(255, 255, 255))
    # Earth
    ex, ey, er = x0 + 66, y1 - 34, 32
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(52, 110, 190))
    d.ellipse([ex - er + 8, ey - er + 5, ex - er + 26, ey - er + 18], fill=(70, 150, 90))
    d.ellipse([ex - er + 18, ey - er + 20, ex - er + 36, ey - er + 32], fill=(70, 150, 90))
    d.ellipse([ex - er + 4, ey - er + 24, ex - er + 16, ey - er + 34], fill=(240, 230, 200))
    d.arc([ex - er, ey - er, ex + er, ey + er], 200, 340, fill=(160, 200, 240), width=3)
    # spacecraft with panels
    sx, sy = x0 + 138, y0 + 30
    d.rectangle([sx - 42, sy - 5, sx - 10, sy + 5], fill=(40, 90, 160))
    d.rectangle([sx + 10, sy - 5, sx + 42, sy + 5], fill=(40, 90, 160))
    for px in range(sx - 42, sx + 42, 8):
        d.line([(px, sy - 5), (px, sy + 5)], fill=(120, 170, 220), width=1)
    d.rectangle([sx - 10, sy - 9, sx + 10, sy + 9], fill=(220, 200, 140))
    d.ellipse([sx - 3, sy - 14, sx + 3, sy - 8], fill=(200, 220, 240))
    # trajectory arc
    d.arc([x0 + 30, y0 + 8, x1 - 14, y1 - 8], 300, 60, fill=(255, 200, 90), width=2)


def scene_parliament(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, [(0, (168, 202, 230)), (0.6, (222, 214, 190)), (1, (190, 180, 150))])
    sun(d, x1 - 42, y0 + 26, 13)
    cloud(d, x0 + 16, y0 + 12, 8)
    # parliament building, red sandstone
    hx, hy, hw = x0 + 40, y1 - 80, 220
    d.rectangle([hx, hy, hx + hw, y1], fill=(186, 96, 62))
    d.polygon([(hx + 20, hy), (hx + hw - 20, hy), (hx + hw // 2, hy - 26)], fill=(150, 70, 46))
    d.ellipse([hx + hw // 2 - 14, hy - 40, hx + hw // 2 + 14, hy - 12], fill=(220, 180, 120))
    for i in range(6):
        cx = hx + 16 + i * 34
        d.rectangle([cx, hy + 10, cx + 12, y1], fill=(232, 200, 160))
    d.rectangle([hx, hy + 6, hx + hw, hy + 10], fill=(150, 70, 46))
    # ballot box + raised hands
    d.rectangle([x0 + 262, y1 - 44, x0 + 296, y1 - 12], fill=(60, 90, 140))
    d.rectangle([x0 + 266, y1 - 52, x0 + 292, y1 - 44], fill=(40, 70, 110))
    d.rectangle([x0 + 276, y1 - 62, x0 + 282, y1 - 52], fill=(250, 250, 246))


SCENES = {1: scene_kyiv, 2: scene_train, 3: scene_climate, 4: scene_court,
          5: scene_riyadh, 6: scene_gaza, 7: scene_boat, 8: scene_haiti,
          9: scene_lebanon, 10: scene_nepal, 11: scene_quake, 12: scene_clipper,
          13: scene_parliament}

# ---------------------------------------------------------------- layout
def chip_draw(d, x, y, label, right=True):
    f = font(F_SANS_B, 9)
    w = d.textlength(label, font=f) + 10
    x0 = x - w if right else x
    d.rounded_rectangle([x0, y, x0 + w, y + 13], radius=3, fill=CHIP[label])
    d.text((x0 + w / 2, y + 6.5), label, font=f, fill=(255, 255, 255), anchor="mm")
    return w


def fit_lines(d, text_s, sizes, width, max_lines):
    for sz in sizes:
        f = font(F_SERIF_B, sz)
        lines = wrap(d, text_s, f, width)
        if len(lines) <= max_lines:
            return f, lines
    f = font(F_SERIF_B, sizes[-1])
    return f, wrap(d, text_s, f, width)[:max_lines]


def draw_card(d, box, story, big):
    n, region, field, kicker, headline, body, source, status, badge = story
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y1], fill=CREAM, outline=(60, 58, 50), width=1)
    ih = 140 if big else 84
    SCENES[n](d, (x0 + 1, y0 + 1, x1 - 1, y0 + ih))
    # number badge
    cx, cy, r = x0 + 16, y0 + 16, 12 if big else 10
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    d.text((cx, cy), str(n), font=font(F_SANS_B, 13 if big else 11), fill=(255, 255, 255), anchor="mm")
    # badge chip top-right of scene
    bf = font(F_SANS_B, 10 if big else 8)
    bw = d.textlength(badge, font=bf) + 10
    d.rectangle([x1 - bw - 4, y0 + ih - 18, x1 - 4, y0 + ih - 4], fill=RED)
    d.text((x1 - bw / 2 - 4, y0 + ih - 11), badge, font=bf, fill=(255, 255, 255), anchor="mm")
    ty = y0 + ih + 6
    # kicker (small cards: region + field only, so it never clips)
    kf = font(F_SANS_B, 11 if big else 9)
    kicker_s = f"{region} \u00b7 {field} \u2014 {kicker}" if big else f"{region} \u00b7 {field}"
    d.text((x0 + 8, ty), kicker_s, font=kf, fill=RED)
    ty += 15 if big else 12
    # headline
    hf, lines = fit_lines(d, headline, [19, 18, 17] if big else [13, 12, 11],
                          (x1 - x0 - 16), 3 if big else 2)
    for ln in lines:
        d.text((x0 + 8, ty), ln, font=hf, fill=INK)
        ty += (22 if big else 15)
    # body
    bf2 = font(F_SANS, 11 if big else 9)
    blines = wrap(d, body, bf2, x1 - x0 - 16)
    maxb = 2 if big else 1
    for ln in blines[:maxb]:
        d.text((x0 + 8, ty), ln, font=bf2, fill=(52, 50, 46))
        ty += (14 if big else 12)
    # source + status chip, bottom-anchored
    sf = font(F_SANS, 9 if big else 8)
    d.text((x0 + 8, y1 - 13), source, font=sf, fill=GREY)
    chip_draw(d, x1 - 6, y1 - 15, status)


# simplified continents (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-80, 73), (-70, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 30), (-90, 20), (-95, 16), (-100, 18), (-105, 22), (-112, 28), (-120, 34), (-125, 42), (-125, 49), (-135, 58), (-150, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-25, 70), (-35, 76), (-55, 76), (-60, 74)],
    [(-80, 10), (-75, 7), (-70, 12), (-60, 8), (-52, 5), (-50, 0), (-40, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -52), (-73, -45), (-73, -30), (-70, -18), (-77, -12), (-80, -5), (-80, 5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (48, 11), (51, 12), (43, 0), (40, -10), (35, -18), (32, -28), (28, -33), (20, -35), (15, -27), (12, -18), (9, -2), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (35, 65), (45, 68), (60, 69), (70, 72), (80, 73), (100, 76), (120, 73), (140, 72), (160, 70), (178, 66), (170, 60), (160, 55), (150, 60), (142, 55), (140, 45), (135, 42), (130, 35), (127, 35), (122, 30), (120, 25), (110, 20), (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (85, 20), (80, 15), (77, 8), (75, 12), (72, 20), (66, 25), (60, 25), (56, 26), (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (26, 38), (22, 37), (18, 40), (12, 44), (8, 44), (3, 42), (0, 39), (-2, 37), (-9, 37)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35), (140, -38), (147, -39), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 41), (143, 43), (141, 45), (140, 40), (137, 37), (133, 35)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10), (125, -9), (130, -5), (135, -4), (140, -8), (138, -2), (132, 0), (128, 2), (125, 1), (120, 0), (115, 0), (110, 2), (105, 0), (100, 3)],
]


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle([x0, y0, x1, y1], fill=(232, 236, 238), outline=(60, 58, 50), width=1)
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED \u2014 PINS 1\u201313",
           font=font(F_SANS_B, 10), fill=RED)
    mx0, my0, mx1, my1 = x0 + 4, y0 + 20, x1 - 4, y1 - 14
    d.rectangle([mx0, my0, mx1, my1], fill=(214, 226, 232))
    # graticule
    for lon in range(-150, 181, 30):
        gx = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        d.line([(gx, my0), (gx, my1)], fill=(190, 205, 214), width=1)
    for lat in (-30, 0, 30, 60):
        gy = my0 + (75 - lat) / 135 * (my1 - my0)
        d.line([(mx0, gy), (mx1, gy)], fill=(190, 205, 214), width=1)
    # continents
    for poly in CONTINENTS:
        pts = [(mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (75 - lat) / 135 * (my1 - my0)) for lon, lat in poly]
        d.polygon(pts, fill=(206, 192, 152), outline=(150, 135, 105))
    # pins
    pf = font(F_SANS_B, 8)
    for n, lon, lat in PINS:
        px = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        py = my0 + (75 - lat) / 135 * (my1 - my0)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px, py), str(n), font=pf, fill=(255, 255, 255), anchor="mm")
    d.text((x0 + 6, y1 - 12), "3 = NOVEMBER +2.05\u00b0C \u2014 GLOBAL, NO SINGLE PIN",
           font=font(F_SANS, 8), fill=GREY)


SHORT_REGION = {"N. AMERICA": "US", "EAST ASIA": "E ASIA", "MIDDLE EAST": "M EAST",
                "AFRICA": "AFRICA", "SOUTH ASIA": "S ASIA", "OCEANIA": "OCEANIA",
                "WORLD": "WORLD", "LATIN AMERICA": "LAT AM", "SE ASIA": "SE ASIA",
                "EUROPE": "EUROPE"}


def build():
    img = grad2d((W, H), (250, 245, 233), (244, 238, 222),
                 (240, 232, 212), (230, 220, 196))
    d = ImageDraw.Draw(img)
    # ---- masthead 0..80
    img.paste(grad2d((W, 80), (16, 32, 54), (24, 44, 72), (22, 42, 70), (34, 60, 96)), (0, 0))
    d.rectangle([0, 78, W, 80], fill=GOLD)
    d.text((10, 8), "THE WORLD IN ONE DAY", font=font(F_SANS_B, 11), fill=GOLD)
    d.text((10, 22), "Thursday 3 December 2026", font=font(F_SERIF_B, 40), fill=(255, 255, 255))
    rf = font(F_SANS_B, 12)
    d.text((W - 10, 14), f"46 STORIES \u00b7 {len(REGIONS)} REGIONS \u00b7 {len(FIELDS)} FIELDS",
           font=rf, fill=(255, 255, 255), anchor="ra")
    d.text((W - 10, 32), "EVERY ONE DATED THU 3 DEC 2026",
           font=font(F_SANS_B, 11), fill=GOLD, anchor="ra")
    d.text((W - 10, 50), "SOURCES ON EVERY STORY \u00b7 TIMES UTC",
           font=font(F_SANS, 10), fill=(200, 210, 225), anchor="ra")
    # ---- strip 80..132: timeline row + region strip row
    d.rectangle([0, 80, W, 132], fill=PAPER2)
    d.rectangle([0, 130, W, 132], fill=NAVY)
    d.text((10, 85), "THE DAY IN UTC", font=font(F_SANS_B, 10), fill=RED)
    tx = 118
    tf = font(F_SANS, 10)
    tbf = font(F_SANS_B, 10)
    for t, label in TIMELINE:
        d.text((tx, 85), t, font=tbf, fill=RED)
        d.text((tx, 98), label, font=tf, fill=INK)
        tx += max(d.textlength(t, font=tbf), d.textlength(label, font=tf)) + 18
    assert tx <= W - 8, f"timeline overflow: {tx}"
    d.text((10, 114), "REGIONS", font=font(F_SANS_B, 10), fill=RED)
    reg = "  \u00b7  ".join(f"{r} {c}" for r, c in sorted(REGIONS.items()))
    d.text((82, 114), reg + f"  =  {sum(REGIONS.values())} STORIES",
           font=font(F_SANS_B, 10), fill=INK)
    # ---- big row 132..394
    for i, s in enumerate(PICTURED[:3]):
        x = 8 + i * 339
        draw_card(d, (x, 132, x + 330, 394), s, big=True)
    # ---- rows 2-3: 394..558, 558..722
    for row, stories in enumerate((PICTURED[3:8], PICTURED[8:13])):
        y = 394 + row * 164
        for i, s in enumerate(stories):
            x = 8 + i * 203
            draw_card(d, (x, y, x + 195, y + 164), s, big=False)
    # ---- numbers strip 722..774
    img.paste(grad2d((W, 52), (16, 32, 54), (24, 44, 72), (22, 42, 70), (34, 60, 96)), (0, 722))
    d.text((10, 734), "THURSDAY", font=font(F_SANS_B, 11), fill=GOLD)
    d.text((10, 750), "IN NUMBERS", font=font(F_SANS_B, 11), fill=GOLD)
    cw = (W - 130) / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 130 + i * cw + cw / 2
        d.text((cx, 736), num, font=font(F_SERIF_B, 22), fill=(255, 255, 255), anchor="ma")
        d.text((cx, 760), label, font=font(F_SANS, 9), fill=(200, 210, 225), anchor="ma")
        if i:
            d.line([(130 + i * cw, 728), (130 + i * cw, 770)], fill=(80, 100, 130), width=1)
    # ---- bottom 774..954: map + briefs
    draw_map(d, (8, 774, 308, 954))
    d.text((320, 778), "ALSO ON THURSDAY 3 DECEMBER \u2014 33 MORE STORIES",
           font=font(F_SANS_B, 11), fill=RED)
    d.line([(320, 794), (1016, 794)], fill=RED, width=1)
    colw = 226
    bf = font(F_SANS, 10)
    for col in range(3):
        cx = 320 + col * (colw + 10)
        for row in range(11):
            b = BRIEFS[col * 11 + row]
            n, region, _f, headline, src = b
            s = f"{n} {SHORT_REGION[region]} \u2014 {headline} ({src})"
            while d.textlength(s, font=bf) > colw and len(s) > 20:
                s = s[:s.rfind(" ", 0, len(s) - 1)] + "\u2026" if " " in s[:-1] else s[:-1]
            d.text((cx, 800 + row * 13.5), s, font=bf, fill=INK)
    # ---- date check 954..986
    d.rectangle([8, 954, 1016, 986], outline=RED, width=2)
    items = "  \u00b7  ".join(f"{t} \u2014 {dt}" for t, dt in DATECHECK)
    dc = "DATE CHECK \u2014 NOT 3 DECEMBER:  " + items
    df = font(F_SANS_B, 10)
    while d.textlength(dc, font=df) > 992:
        df = font(F_SANS_B, df.size - 1)
    d.text((14, 970), dc, font=df, fill=RED, anchor="lm")
    # ---- footer 986..1024
    d.text((10, 992), "Every story here happened, or was first reported, on Thursday 3 December 2026.",
           font=font(F_SANS_B, 10), fill=INK)
    d.text((1014, 992), "Original drawings, no photographs.",
           font=font(F_SANS, 10), fill=GREY, anchor="ra")
    d.text((10, 1008), "HOW SURE: OFFICIAL = an authority's word \u00b7 CONFIRMED = 2+ major outlets \u00b7 REPORTED = one outlet \u00b7 CLAIM = one side, unverified \u00b7 SCHEDULED = set for tonight",
           font=font(F_SANS, 8), fill=GREY)
    return img


def add_grain(img, amp=4, seed=SEED + 7):
    """Deterministic per-pixel grain: same seed -> same bytes, every run."""
    r = random.Random(seed)
    raw = r.randbytes(W * H)
    noise = Image.frombytes("L", (W, H), raw)
    lut = [int(v * (2 * amp + 1) / 256) - amp for v in range(256)]
    off = noise.point(lut)
    return ImageChops.add(img, Image.merge("RGB", (off, off, off)))


def grad2d(size, c00, c10, c01, c11):
    """Smooth bilinear 2D gradient (PIL resize, deterministic)."""
    g = Image.new("RGB", (2, 2))
    g.putpixel((0, 0), c00)
    g.putpixel((1, 0), c10)
    g.putpixel((0, 1), c01)
    g.putpixel((1, 1), c11)
    return g.resize(size, Image.BILINEAR)


def add_texture(img, amp=8, grid=24, seed=SEED + 11):
    """Low-frequency smooth tint variation, independent per channel: many unique
    colours, PNG stays small. A small seeded grid per channel is bicubic-upscaled,
    so neighbours differ by <1 while the canvas drifts by +/-amp. Deterministic.
    """
    chans = []
    for ci in range(3):
        r = random.Random(seed + ci * 101)
        small = Image.new("L", (grid, grid))
        px = small.load()
        for yy in range(grid):
            for xx in range(grid):
                px[xx, yy] = r.randint(0, 255)
        big = small.resize((W, H), Image.BICUBIC)
        pos = big.point(lambda v: max(0, int((v - 128) * amp / 128)))
        neg = big.point(lambda v: max(0, -int((v - 128) * amp / 128)))
        chans.append((pos, neg))
    pos3 = Image.merge("RGB", tuple(c[0] for c in chans))
    neg3 = Image.merge("RGB", tuple(c[1] for c in chans))
    return ImageChops.subtract(ImageChops.add(img, pos3), neg3)


def scene_mask():
    """White only over the 13 illustrated scenes: texture lives in the art,
    text areas stay flat and cheap to compress."""
    m = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(m)
    for i in range(3):
        x = 8 + i * 339
        md.rectangle([x, 132, x + 330, 272], fill=255)
    for row in range(2):
        y = 394 + row * 164
        for i in range(5):
            x = 8 + i * 203
            md.rectangle([x, y, x + 195, y + 84], fill=255)
    return m


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    amp = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    grid = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    base = build()
    textured = add_texture(base, amp=amp, grid=grid)
    poster = Image.composite(textured, base, scene_mask())
    poster.save(out, optimize=True)
    import os
    cols = poster.getcolors(maxcolors=1 << 24)
    print(f"saved {out}: {os.path.getsize(out)} bytes, "
          f"{len(cols)} unique colours, {poster.size[0]}x{poster.size[1]}")
    print("regions:", dict(sorted(REGIONS.items())), "sum:", sum(REGIONS.values()))
    print("fields:", len(FIELDS), FIELDS)
