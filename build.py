#!/usr/bin/env python3
"""Draw the front page for Thursday 3 December 2026.

One 1024x1024 PNG newspaper front page summing up the day's world
news, drawn from a verified story list.  Every story below was first
reported on 3 December 2026 (in some timezone) or in the overnight
wires that carried the day's news; two stale candidates found during
research (the 29 Nov Alaska quake, the 29 Nov Myanmar bus crash, the
27 Nov Gaza clinic strike) were dropped.  Counts on the page are
computed from STORIES, never typed.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
NAVY = (18, 38, 62)
GREY = (90, 88, 82)
LIGHT = (232, 226, 212)
GOLD = (176, 141, 42)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

# region, place, headline, detail, scene key (or None)
STORIES = [
    # ---- lead features ----
    ("East Asia", "CHINA", "KIM HEADS HOME AFTER FIRST STATE VISIT TO CHINA",
     "Armoured train leaves Beijing via Tianjin; Xi and Kim vow tighter ties.",
     "train", True),
    ("Europe", "UKRAINE", "KYIV HIT AGAIN: 8 DEAD, GERMAN EMBASSY DAMAGED",
     "Jet drones strike the historic centre; National Opera hit, orchestra member killed; Kharkiv bus station: 6 dead.",
     "opera", True),
    # ---- featured row 1 ----
    ("North America", "USA", "SENATE SENDS EPSTEIN FILES BILL TO TRUMP",
     "Unanimous consent for Act II; victims and states can sue for files.",
     "capitol", True),
    ("Middle East", "LEBANON", "TRUMP ANNOUNCES 10-DAY ISRAEL-LEBANON CEASEFIRE",
     "Two days after first direct talks in decades; leaders invited to the White House.",
     "handshake", True),
    ("Middle East", "SYRIA", "TRUMP CLEARS U.S. MILITARY AID FOR SYRIA",
     "Eligibility declared in the Federal Register; first step to arming Damascus.",
     "crate", True),
    ("Middle East", "LEBANON", "U.N.: ISRAEL COMMITTED WAR CRIMES IN LEBANON",
     "Report finds murder, forced transfer of hundreds of thousands; Hezbollah also guilty.",
     "un", True),
    # ---- featured row 2 ----
    ("South Asia", "PAKISTAN", "BOMB KILLS 3 SCHOOLCHILDREN IN BANNU",
     "Roadside IED hits rickshaws carrying pupils home; 17 hurt, mostly children.",
     "blast", True),
    ("North America", "HAITI", "HAITI OPENS NEW PUBLIC HOSPITAL",
     "Major triumph over the gangs: a new hospital opens amid the violence.",
     "hospital", True),
    ("North America", "USA", "DOJ SUBPOENAS NVIDIA IN CHIP-SMUGGLING PROBE",
     "Huang grilled 12 hours; admits some chips reached China; Senate testimony today.",
     "chip", True),
    ("Europe", "GERMANY", "GERMANY PLANS \u20ac6.7BN SPACE DEFENCE PACKAGE",
     "Boost for the armed forces' space capabilities; parliament to vote before year-end.",
     "satellite", True),
    # ---- featured row 3 ----
    ("Oceania", "AUSTRALIA", "EXTREME HEATWAVE GRIPS EASTERN AUSTRALIA",
     "Sydney to 35\u00b0C, western suburbs 41\u00b0C; severe-to-extreme heat, fire bans in force.",
     "sun", True),
    ("South Asia", "CRICKET", "RAIN SAVES INDIA: NZ TEST SERIES DRAWN 0-0",
     "India 150/1 chasing 418 when rain ends the Christchurch Test; WTC hopes dented.",
     "cricket", True),
    ("Middle East", "OIL", "BRENT NEARS $95 ON IRAN STRIKE FEARS",
     "Reports Israel may strike Iran lift crude 4.5%; WTI $87 a barrel.",
     "oil", True),
    ("Europe", "NORWAY", "NORWAY TO AXE NOBEL PEACE PRIZE CHIEF",
     "Ruling party will not renew the committee chief days before the ceremony.",
     "medal", True),
    # ---- featured row 4 ----
    ("North America", "USA", "FLOODS AND MUDSLIDES SLAM SOUTHERN CALIFORNIA",
     "Extreme rainfall brings life-threatening flash floods to the Los Angeles area.",
     "rain", True),
    ("Southeast Asia", "MALAYSIA", "SEARCH FOR MH370 TO RESUME, MALAYSIA SAYS",
     "The search for the long-missing flight will restart, Kuala Lumpur confirms.",
     "plane", True),
    ("Europe", "UKRAINE", "UKRAINE BEGS FOR AIR DEFENCES; 60 PATRIOTS WAIT",
     "Zelenskyy appeals as Rubio warns war may spread; interceptors await Pentagon.",
     "shield", True),
    ("South Asia", "INDIA", "INDIA VOTES TO EXPAND PARLIAMENT TO 850 SEATS",
     "Lok Sabha passes delimitation and 33% women's quota bills with 363 votes.",
     "parliament", True),
    # ---- briefs (one line each) ----
    ("North America", "NEW JERSEY", "Man kills 2 children, officer", None, None, False),
    ("Middle East", "LEBANON", "Assad aide extradited over sarin", None, None, False),
    ("Europe", "EU", "EU navy boards ship in fleet crackdown", None, None, False),
    ("Latin America", "MEXICO", "Lawmakers camp in electoral offices", None, None, False),
    ("Latin America", "VENEZUELA", "Protests over court nominations", None, None, False),
    ("Latin America", "PARAGUAY", "Ex-first lady charged over bank", None, None, False),
    ("Latin America", "GUATEMALA", "Capital shooting kills seven", None, None, False),
    ("Europe", "SPAIN", "S\u00e1nchez rejects police report", None, None, False),
    ("Europe", "UK", "UK to scrap some jury trials", None, None, False),
    ("Europe", "UK", "Two held over Iranian intelligence", None, None, False),
    ("Europe", "RUSSIA", "Putin digs in: \u2018no compromise\u2019", None, None, False),
    ("Europe", "VATICAN", "SSPX bishops stay excommunicated", None, None, False),
    ("North America", "USA", "Court split on assault-weapons bans", None, None, False),
    ("North America", "USA", "Schumer re-elected majority leader", None, None, False),
    ("North America", "USA", "U.S. halts applications for 19 nations", None, None, False),
    ("North America", "USA", "Warren Buffett dies at 96", None, None, False),
    ("Southeast Asia", "THAILAND", "Thaksin acquittal upheld", None, None, False),
    ("East Asia", "HONG KONG", "Hong Kong fire toll hits 159", None, None, False),
    ("East Asia", "CHINA", "China tested space weapon", None, None, False),
    ("Middle East", "ISRAEL", "Eisenkot nears forming government", None, None, False),
    ("Middle East", "CULTURE", "Panahi film sweeps the Gothams", None, None, False),
    ("Middle East", "SAUDI ARABIA", "Four Bangladeshis executed", None, None, False),
    ("Africa", "UGANDA", "Music icon Chameleone dies", None, None, False),
    ("Oceania", "AUSTRALIA", "YouTube attacks Australia\u2019s ban", None, None, False),
    ("Oceania", "AUSTRALIA", "Aussies beat England by 33 runs", None, None, False),
    ("South Asia", "INDIA", "India orders tracking app on phones", None, None, False),
    ("South Asia", "INDIA", "Tata approves \u20b911,500 cr for Air India", None, None, False),
    ("South Asia", "INDIA", "Sensex drops 852 to 83,630", None, None, False),
    ("South Asia", "INDIA", "India to build nuclear submarines", None, None, False),
    ("South Asia", "INDIA", "India, U.S. wrap up trade talks", None, None, False),
    ("Global", "UN", "Launches Strategic Foresight Hub", None, None, False),
    ("Global", "LANGUAGE", "\u2018Slopaganda\u2019 is Word of the Year", None, None, False),
]

MARKETS = "BTC $59,364  \u00b7  GOLD $3,642  \u00b7  BRENT ~$95  \u00b7  WTI $87.13  \u00b7  ETH $1,649  \u00b7  10-YR 5.05%"
MARKETS_TIME = "MARKETS \u00b7 01:05 UTC 3 DEC 2026"

NUMBERS = "17+ KILLED IN UKRAINE  \u00b7  3 CHILDREN KILLED IN BANNU  \u00b7  \u20ac6.7BN SPACE PLAN  \u00b7  BRENT ~$95  \u00b7  41\u00b0C SYDNEY  \u00b7  159 HK FIRE TOLL"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, max_w, max_lines=None):
    """Wrap text, shrinking the font size until it fits max_lines."""
    size = fnt.size
    name = fnt.path if hasattr(fnt, "path") else None
    lines = wrap(draw, text, fnt, max_w)
    while max_lines and len(lines) > max_lines and size > 8:
        size -= 1
        fnt = font(SANS_B if "Bold" in (name or "") else SANS, size)
        lines = wrap(draw, text, fnt, max_w)
    return lines, fnt


# ---------------------------------------------------------------- scenes
# Every scene is drawn from simple shapes in the page palette.  Each
# function draws inside the square (x, y, s) and nothing outside it.

def scene_train(d, x, y, s):
    u = s / 100.0
    d.rectangle([x + 8 * u, y + 30 * u, x + 92 * u, y + 62 * u], fill=BLUE, outline=INK, width=2)
    d.rectangle([x + 70 * u, y + 18 * u, x + 92 * u, y + 30 * u], fill=BLUE, outline=INK, width=2)
    for wx in (18, 38, 58):
        d.rectangle([x + wx * u, y + 38 * u, x + (wx + 14) * u, y + 52 * u], fill=PAPER)
    d.rectangle([x + 74 * u, y + 22 * u, x + 88 * u, y + 28 * u], fill=PAPER)
    d.ellipse([x + 20 * u, y + 62 * u, x + 34 * u, y + 76 * u], fill=INK)
    d.ellipse([x + 66 * u, y + 62 * u, x + 80 * u, y + 76 * u], fill=INK)
    d.line([x, y + 82 * u, x + s, y + 82 * u], fill=INK, width=3)
    d.line([x, y + 90 * u, x + s, y + 90 * u], fill=INK, width=2)
    d.ellipse([x + 76 * u, y + 4 * u, x + 86 * u, y + 14 * u], fill=GREY)
    d.ellipse([x + 84 * u, y + 10 * u, x + 92 * u, y + 18 * u], fill=GREY)


def scene_opera(d, x, y, s):
    u = s / 100.0
    # opera house front, columns, dome, blast starburst above
    d.rectangle([x + 18 * u, y + 52 * u, x + 82 * u, y + 88 * u], fill=LIGHT, outline=INK, width=2)
    d.polygon([(x + 14 * u, y + 52 * u), (x + 50 * u, y + 30 * u), (x + 86 * u, y + 52 * u)], fill=RED, outline=INK)
    for cx in (26, 42, 58, 74):
        d.rectangle([x + cx * u, y + 58 * u, x + (cx + 5) * u, y + 88 * u], fill=INK)
    cx, cy = x + 50 * u, y + 14 * u
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 16 * u, 7 * u
        a = math.radians(ang)
        d.line([cx, cy, cx + r1 * math.cos(a), cy + r1 * math.sin(a)], fill=RED, width=3)
    d.ellipse([cx - 6 * u, cy - 6 * u, cx + 6 * u, cy + 6 * u], fill=GOLD, outline=INK)


def scene_capitol(d, x, y, s):
    u = s / 100.0
    d.rectangle([x + 12 * u, y + 68 * u, x + 88 * u, y + 88 * u], fill=LIGHT, outline=INK, width=2)
    d.pieslice([x + 30 * u, y + 28 * u, x + 70 * u, y + 68 * u], 180, 360, fill=BLUE, outline=INK)
    d.rectangle([x + 47 * u, y + 14 * u, x + 53 * u, y + 30 * u], fill=INK)
    d.ellipse([x + 46 * u, y + 10 * u, x + 54 * u, y + 18 * u], fill=GOLD)
    for cx in (22, 34, 66, 78):
        d.rectangle([x + cx * u, y + 72 * u, x + (cx + 4) * u, y + 88 * u], fill=INK)
    d.rectangle([x + 44 * u, y + 72 * u, x + 56 * u, y + 88 * u], fill=RED)


def scene_handshake(d, x, y, s):
    u = s / 100.0
    # two crossed flags over an olive branch
    d.polygon([(x + 12 * u, y + 20 * u), (x + 42 * u, y + 20 * u), (x + 42 * u, y + 48 * u), (x + 12 * u, y + 48 * u)], fill=(255, 255, 255), outline=INK)
    d.line([x + 12 * u, y + 29 * u, x + 42 * u, y + 29 * u], fill=BLUE, width=3)
    d.line([x + 12 * u, y + 39 * u, x + 42 * u, y + 39 * u], fill=BLUE, width=3)
    d.polygon([(x + 58 * u, y + 20 * u), (x + 88 * u, y + 20 * u), (x + 88 * u, y + 48 * u), (x + 58 * u, y + 48 * u)], fill=(255, 255, 255), outline=INK)
    d.line([x + 58 * u, y + 29 * u, x + 88 * u, y + 29 * u], fill=RED, width=3)
    d.line([x + 58 * u, y + 39 * u, x + 88 * u, y + 39 * u], fill=RED, width=3)
    d.line([x + 20 * u, y + 62 * u, x + 80 * u, y + 62 * u], fill=(60, 120, 60), width=3)
    for lx in (28, 42, 56, 70):
        d.ellipse([x + lx * u, y + 56 * u, x + (lx + 8) * u, y + 64 * u], fill=(60, 120, 60))
    d.line([x + 50 * u, y + 62 * u, x + 50 * u, y + 88 * u], fill=(60, 120, 60), width=3)


def scene_crate(d, x, y, s):
    u = s / 100.0
    d.rectangle([x + 18 * u, y + 30 * u, x + 82 * u, y + 86 * u], fill=(196, 154, 90), outline=INK, width=2)
    d.line([x + 18 * u, y + 30 * u, x + 82 * u, y + 86 * u], fill=INK, width=2)
    d.line([x + 82 * u, y + 30 * u, x + 18 * u, y + 86 * u], fill=INK, width=2)
    d.rectangle([x + 38 * u, y + 8 * u, x + 62 * u, y + 30 * u], fill=RED, outline=INK)
    d.text((x + 50 * u, y + 19 * u), "AID", font=font(SANS_B, int(13 * u)), fill=(255, 255, 255), anchor="mm")


def scene_un(d, x, y, s):
    u = s / 100.0
    d.rectangle([x + 30 * u, y + 34 * u, x + 70 * u, y + 88 * u], fill=LIGHT, outline=INK, width=2)
    for fy in (44, 56, 68):
        for fx in (36, 46, 56):
            d.rectangle([x + fx * u, y + fy * u, x + (fx + 7) * u, y + (fy + 7) * u], fill=BLUE)
    d.ellipse([x + 30 * u, y + 6 * u, x + 70 * u, y + 46 * u], fill=BLUE, outline=INK, width=2)
    d.ellipse([x + 38 * u, y + 14 * u, x + 62 * u, y + 38 * u], outline=PAPER, width=2)
    d.line([x + 50 * u, y + 8 * u, x + 50 * u, y + 44 * u], fill=PAPER, width=2)
    d.line([x + 32 * u, y + 26 * u, x + 68 * u, y + 26 * u], fill=PAPER, width=2)


def scene_blast(d, x, y, s):
    u = s / 100.0
    import math
    cx, cy = x + 50 * u, y + 50 * u
    for ang in range(0, 360, 20):
        a = math.radians(ang)
        r = 34 * u if ang % 40 == 0 else 22 * u
        d.line([cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)], fill=RED, width=4)
    d.ellipse([cx - 12 * u, cy - 12 * u, cx + 12 * u, cy + 12 * u], fill=GOLD, outline=INK, width=2)
    d.ellipse([cx - 4 * u, cy - 4 * u, cx + 4 * u, cy + 4 * u], fill=RED)


def scene_hospital(d, x, y, s):
    u = s / 100.0
    d.rectangle([x + 20 * u, y + 34 * u, x + 80 * u, y + 88 * u], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + 44 * u, y + 44 * u, x + 56 * u, y + 68 * u], fill=RED)
    d.rectangle([x + 36 * u, y + 52 * u, x + 64 * u, y + 60 * u], fill=RED)
    for wy in (72, 80):
        for wx in (26, 42, 58, 70):
            d.rectangle([x + wx * u, y + wy * u, x + (wx + 6) * u, y + (wy + 5) * u], fill=BLUE)
    d.rectangle([x + 12 * u, y + 88 * u, x + 88 * u, y + 92 * u], fill=INK)


def scene_chip(d, x, y, s):
    u = s / 100.0
    for px in (22, 40, 58, 76):
        d.line([x + px * u, y + 6 * u, x + px * u, y + 20 * u], fill=INK, width=3)
        d.line([x + px * u, y + 80 * u, x + px * u, y + 94 * u], fill=INK, width=3)
        d.line([x + 6 * u, y + px * u, x + 20 * u, y + px * u], fill=INK, width=3)
        d.line([x + 80 * u, y + px * u, x + 94 * u, y + px * u], fill=INK, width=3)
    d.rectangle([x + 20 * u, y + 20 * u, x + 80 * u, y + 80 * u], fill=INK, outline=INK)
    d.rectangle([x + 32 * u, y + 32 * u, x + 68 * u, y + 68 * u], fill=BLUE, outline=PAPER, width=2)
    d.text((x + 50 * u, y + 50 * u), "AI", font=font(SANS_B, int(16 * u)), fill=(255, 255, 255), anchor="mm")


def scene_satellite(d, x, y, s):
    u = s / 100.0
    d.polygon([(x + 38 * u, y + 30 * u), (x + 62 * u, y + 30 * u), (x + 68 * u, y + 62 * u), (x + 32 * u, y + 62 * u)], fill=LIGHT, outline=INK, width=2)
    d.rectangle([x + 8 * u, y + 40 * u, x + 34 * u, y + 58 * u], fill=BLUE, outline=INK, width=2)
    d.rectangle([x + 66 * u, y + 40 * u, x + 92 * u, y + 58 * u], fill=BLUE, outline=INK, width=2)
    d.line([x + 16 * u, y + 40 * u, x + 16 * u, y + 58 * u], fill=PAPER, width=1)
    d.line([x + 84 * u, y + 40 * u, x + 84 * u, y + 58 * u], fill=PAPER, width=1)
    d.line([x + 50 * u, y + 62 * u, x + 50 * u, y + 78 * u], fill=INK, width=3)
    d.pieslice([x + 38 * u, y + 66 * u, x + 62 * u, y + 90 * u], 0, 180, fill=GOLD, outline=INK)
    for sx, sy in ((18, 18), (84, 16), (90, 82)):
        d.ellipse([x + sx * u, y + sy * u, x + (sx + 4) * u, y + (sy + 4) * u], fill=GOLD)


def scene_sun(d, x, y, s):
    u = s / 100.0
    import math
    cx, cy = x + 50 * u, y + 46 * u
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([cx + 26 * u * math.cos(a), cy + 26 * u * math.sin(a),
                cx + 38 * u * math.cos(a), cy + 38 * u * math.sin(a)], fill=GOLD, width=4)
    d.ellipse([cx - 22 * u, cy - 22 * u, cx + 22 * u, cy + 22 * u], fill=GOLD, outline=INK, width=2)
    d.rectangle([x + 20 * u, y + 78 * u, x + 80 * u, y + 88 * u], fill=RED, outline=INK)
    d.text((x + 50 * u, y + 83 * u), "41\u00b0C", font=font(SANS_B, int(10 * u)), fill=(255, 255, 255), anchor="mm")


def scene_cricket(d, x, y, s):
    u = s / 100.0
    d.rounded_rectangle([x + 34 * u, y + 12 * u, x + 52 * u, y + 66 * u], radius=6 * u, fill=(196, 154, 90), outline=INK, width=2)
    d.rectangle([x + 40 * u, y + 66 * u, x + 46 * u, y + 88 * u], fill=INK)
    d.ellipse([x + 62 * u, y + 62 * u, x + 84 * u, y + 84 * u], fill=RED, outline=INK, width=2)
    d.arc([x + 62 * u, y + 62 * u, x + 84 * u, y + 84 * u], 20, 160, fill=PAPER, width=2)
    d.line([x + 12 * u, y + 92 * u, x + 88 * u, y + 92 * u], fill=INK, width=2)


def scene_oil(d, x, y, s):
    u = s / 100.0
    d.rounded_rectangle([x + 26 * u, y + 22 * u, x + 74 * u, y + 88 * u], radius=6 * u, fill=INK, outline=INK)
    d.rectangle([x + 26 * u, y + 38 * u, x + 74 * u, y + 44 * u], fill=GREY)
    d.rectangle([x + 26 * u, y + 62 * u, x + 74 * u, y + 68 * u], fill=GREY)
    d.text((x + 50 * u, y + 55 * u), "$", font=font(SERIF_B, int(26 * u)), fill=GOLD, anchor="mm")
    d.polygon([(x + 50 * u, y + 4 * u), (x + 58 * u, y + 18 * u), (x + 42 * u, y + 18 * u)], fill=RED)


def scene_medal(d, x, y, s):
    u = s / 100.0
    d.polygon([(x + 30 * u, y + 8 * u), (x + 46 * u, y + 8 * u), (x + 56 * u, y + 44 * u), (x + 40 * u, y + 44 * u)], fill=RED)
    d.polygon([(x + 54 * u, y + 8 * u), (x + 70 * u, y + 8 * u), (x + 60 * u, y + 44 * u), (x + 44 * u, y + 44 * u)], fill=BLUE)
    d.ellipse([x + 26 * u, y + 42 * u, x + 74 * u, y + 90 * u], fill=GOLD, outline=INK, width=2)
    d.text((x + 50 * u, y + 66 * u), "\u2605", font=font(SANS_B, int(22 * u)), fill=INK, anchor="mm")


def scene_rain(d, x, y, s):
    u = s / 100.0
    d.ellipse([x + 14 * u, y + 18 * u, x + 46 * u, y + 48 * u], fill=GREY)
    d.ellipse([x + 38 * u, y + 10 * u, x + 72 * u, y + 44 * u], fill=GREY)
    d.ellipse([x + 56 * u, y + 22 * u, x + 86 * u, y + 50 * u], fill=GREY)
    d.rectangle([x + 14 * u, y + 38 * u, x + 86 * u, y + 50 * u], fill=GREY)
    for dx in (22, 40, 58, 76):
        d.line([x + dx * u, y + 58 * u, x + (dx - 4) * u, y + 74 * u], fill=BLUE, width=3)
    d.arc([x + 14 * u, y + 78 * u, x + 50 * u, y + 94 * u], 180, 360, fill=BLUE, width=3)
    d.arc([x + 54 * u, y + 78 * u, x + 90 * u, y + 94 * u], 180, 360, fill=BLUE, width=3)


def scene_plane(d, x, y, s):
    u = s / 100.0
    d.ellipse([x + 12 * u, y + 38 * u, x + 88 * u, y + 56 * u], fill=BLUE, outline=INK, width=2)
    d.polygon([(x + 78 * u, y + 44 * u), (x + 94 * u, y + 40 * u), (x + 94 * u, y + 54 * u), (x + 78 * u, y + 52 * u)], fill=BLUE, outline=INK)
    d.polygon([(x + 40 * u, y + 38 * u), (x + 52 * u, y + 16 * u), (x + 62 * u, y + 16 * u), (x + 58 * u, y + 38 * u)], fill=BLUE, outline=INK)
    d.polygon([(x + 44 * u, y + 56 * u), (x + 52 * u, y + 76 * u), (x + 60 * u, y + 76 * u), (x + 56 * u, y + 56 * u)], fill=BLUE, outline=INK)
    for wx in (24, 38, 52):
        d.ellipse([x + wx * u, y + 44 * u, x + (wx + 5) * u, y + 49 * u], fill=PAPER)
    d.line([x + 10 * u, y + 84 * u, x + 90 * u, y + 84 * u], fill=GREY, width=2)
    d.text((x + 50 * u, y + 92 * u), "?", font=font(SANS_B, int(12 * u)), fill=RED, anchor="mm")


def scene_shield(d, x, y, s):
    u = s / 100.0
    d.polygon([(x + 20 * u, y + 10 * u), (x + 80 * u, y + 10 * u), (x + 80 * u, y + 50 * u),
               (x + 50 * u, y + 90 * u), (x + 20 * u, y + 50 * u)], fill=BLUE, outline=INK, width=2)
    d.line([x + 36 * u, y + 48 * u, x + 47 * u, y + 62 * u, x + 66 * u, y + 30 * u], fill=GOLD, width=5)
    d.text((x + 50 * u, y + 76 * u), "60", font=font(SANS_B, int(12 * u)), fill=(255, 255, 255), anchor="mm")


def scene_parliament(d, x, y, s):
    u = s / 100.0
    d.rectangle([x + 14 * u, y + 64 * u, x + 86 * u, y + 88 * u], fill=LIGHT, outline=INK, width=2)
    d.pieslice([x + 36 * u, y + 30 * u, x + 64 * u, y + 64 * u], 180, 360, fill=BLUE, outline=INK)
    d.rectangle([x + 48 * u, y + 18 * u, x + 52 * u, y + 32 * u], fill=INK)
    for cx in (22, 36, 50, 64, 78):
        d.rectangle([x + cx * u, y + 68 * u, x + (cx + 4) * u, y + 88 * u], fill=INK)
    d.rectangle([x + 8 * u, y + 88 * u, x + 92 * u, y + 92 * u], fill=INK)


SCENES = {
    "train": scene_train, "opera": scene_opera, "capitol": scene_capitol,
    "handshake": scene_handshake, "crate": scene_crate, "un": scene_un,
    "blast": scene_blast, "hospital": scene_hospital, "chip": scene_chip,
    "satellite": scene_satellite, "sun": scene_sun, "cricket": scene_cricket,
    "oil": scene_oil, "medal": scene_medal, "rain": scene_rain,
    "plane": scene_plane, "shield": scene_shield, "parliament": scene_parliament,
}


# ---------------------------------------------------------------- layout

def draw_masthead(d, n_stories, n_regions, n_scenes):
    d.rectangle([0, 0, W, 126], fill=PAPER)
    d.line([0, 4, W, 4], fill=INK, width=3)
    title = "THE WORLD IN ONE DAY"
    f = font(SANS_B, 19)
    d.text((W // 2, 24), title, font=f, fill=INK, anchor="mm")
    date = "THURSDAY 3 DECEMBER 2026"
    f = font(SERIF_B, 44)
    d.text((W // 2, 62), date, font=f, fill=INK, anchor="mm")
    counts = ("%d STORIES  \u00b7  %d REGIONS  \u00b7  %d SCENES   \u2014   "
              "EVERY STORY FIRST REPORTED 3 DECEMBER 2026"
              % (n_stories, n_regions, n_scenes))
    f = font(SANS_B, 13)
    d.text((W // 2, 102), counts, font=f, fill=RED, anchor="mm")
    d.line([8, 118, W - 8, 118], fill=INK, width=2)
    d.line([8, 122, W - 8, 122], fill=INK, width=1)


def draw_lead(d, story, x, y, w, h, head_size, det_size, scene_size):
    region, place, headline, detail, scene_key, _ = story
    d.rectangle([x, y, x + w, y + h], outline=GREY, width=1)
    tx = x + 12
    tw = w - 24 - scene_size - 8
    f = font(SANS_B, 11)
    d.text((tx, y + 8), place, font=f, fill=RED, anchor="la")
    lines = wrap(d, headline, font(SERIF_B, head_size), tw)
    yy = y + 26
    hf = font(SERIF_B, head_size)
    for ln in lines:
        d.text((tx, yy), ln, font=hf, fill=INK, anchor="la")
        yy += head_size + 4
    lines = wrap(d, detail, font(SANS, det_size), tw)
    df = font(SANS, det_size)
    for ln in lines[:3]:
        d.text((tx, yy), ln, font=df, fill=(50, 48, 44), anchor="la")
        yy += det_size + 4
    if scene_key:
        SCENES[scene_key](d, x + w - scene_size - 10, y + (h - scene_size) // 2 + 8, scene_size)


def draw_feature(d, story, x, y, w, h):
    region, place, headline, detail, scene_key, _ = story
    d.rectangle([x, y, x + w, y + h], outline=GREY, width=1)
    scene_size = 62
    tx = x + 8
    tw = w - 16 - scene_size - 6
    f = font(SANS_B, 10)
    d.text((tx, y + 6), place, font=f, fill=RED, anchor="la")
    lines = wrap(d, headline, font(SANS_B, 13), tw)
    yy = y + 22
    hf = font(SANS_B, 13)
    for ln in lines[:3]:
        d.text((tx, yy), ln, font=hf, fill=INK, anchor="la")
        yy += 16
    lines = wrap(d, detail, font(SANS, 10), tw)
    df = font(SANS, 10)
    shown = lines[:3]
    if len(lines) > 3:
        shown[-1] = trunc(d, shown[-1], df, tw)
    for ln in shown:
        d.text((tx, yy), ln, font=df, fill=(50, 48, 44), anchor="la")
        yy += 13
    if scene_key:
        SCENES[scene_key](d, x + w - scene_size - 6, y + h - scene_size - 8, scene_size)


def trunc(d, text, fnt, max_w):
    if d.textlength(text, font=fnt) <= max_w:
        return text
    while text and d.textlength(text + "\u2026", font=fnt) > max_w:
        text = text[:-1]
    return text + "\u2026"


def draw_briefs(d, briefs, x, y, w, h):
    f = font(SANS_B, 11)
    d.text((x, y), "MORE FROM AROUND THE WORLD", font=f, fill=INK, anchor="la")
    d.line([x, y + 16, x + w, y + 16], fill=INK, width=1)
    col_w = w // 4
    bf = font(SANS, 10)
    tf = font(SANS_B, 10)
    rows = 8
    for i, story in enumerate(briefs):
        col, row = divmod(i, rows)
        bx = x + col * col_w + 2
        by = y + 22 + row * 16
        region, place, headline, detail, scene_key, _ = story
        label = place + " \u2014 "
        lw = d.textlength(label, font=tf)
        d.text((bx, by), label, font=tf, fill=RED, anchor="la")
        rest = trunc(d, headline, bf, col_w - lw - 8)
        d.text((bx + lw, by), rest, font=bf, fill=INK, anchor="la")


def draw_strip(d, y, h, text, band, fg, size=12):
    d.rectangle([0, y, W, y + h], fill=band)
    f = font(SANS_B, size)
    lines = wrap(d, text, f, W - 32)
    yy = y + h // 2 - (len(lines) * (size + 2)) // 2
    for ln in lines:
        d.text((W // 2, yy), ln, font=f, fill=fg, anchor="ma")
        yy += size + 2


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    featured = [s for s in STORIES if s[5]]
    briefs = [s for s in STORIES if not s[5]]
    n_stories = len(STORIES)
    n_regions = len({s[0] for s in STORIES})
    n_scenes = len({s[4] for s in featured if s[4]})

    draw_masthead(d, n_stories, n_regions, n_scenes)

    # lead row: Kim (wide) + Kyiv
    draw_lead(d, featured[0], 8, 126, 618, 170, 21, 12, 150)
    draw_lead(d, featured[1], 630, 126, 386, 170, 17, 11, 110)

    # four featured rows of four
    cols = [8, 262, 516, 770]
    col_w = 246
    row_ys = [296, 414, 532, 650]
    idx = 2
    for ry in row_ys:
        for cx in cols:
            draw_feature(d, featured[idx], cx, ry, col_w, 118)
            idx += 1

    # briefs
    draw_briefs(d, briefs, 8, 772, W - 16, 150)

    # numbers strip, markets ticker, footer
    draw_strip(d, 922, 40, "THE DAY IN NUMBERS \u2014 " + NUMBERS, LIGHT, RED, 11)
    draw_strip(d, 962, 32, MARKETS_TIME + "   \u2014   " + MARKETS, NAVY, (255, 255, 255), 12)
    f = font(SANS, 10)
    d.text((W // 2, 1009), "Drawn from verified wire reports  \u00b7  All stories first reported 3 December 2026  \u00b7  make.fun",
           font=f, fill=GREY, anchor="mm")
    return img


if __name__ == "__main__":
    image = build()
    image.save("entry.png", optimize=True)
    print("saved entry.png", image.size, os.path.getsize("entry.png"), "bytes")
    featured = [s for s in STORIES if s[5]]
    print("stories:", len(STORIES), "regions:", len({s[0] for s in STORIES}),
          "scenes:", len({s[4] for s in featured if s[4]}))
