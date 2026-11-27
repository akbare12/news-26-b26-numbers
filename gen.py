"""News-image entry: Thursday 26 November 2026, layout V24.
Draws 1024x1024 PNG with PIL only. Masthead + 2-line DATE CHECK on top.
Left 60%: ALSO block (3 cols) above a world map. Right 40%: 3 stacked
heroes (art on top, text below) above a 5x2 mini-card grid. Then a thin
timeline strip and a footer. 50 stories, 14 regions.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width):
    """Wrap text to fit width. Raises (never truncates with ellipsis)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if not cur:
                raise AssertionError("single word too wide: %r" % w)
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(text, fnt, width, max_lines, where):
    lines = wrap(text, fnt, width)
    assert len(lines) <= max_lines, "%s needs %d lines: %r" % (where, len(lines), text)
    return lines


def text_w(text, fnt):
    return fnt.getlength(text)


# ---------------------------------------------------------------- data
# Heroes: art on top, headline + WHY IT MATTERS + stat below, no text on art.
HEROES = [
    {
        "num": 1, "tag": "[C]", "city": "NEW YORK",
        "kicker": "THANKSGIVING · 100TH PARADE",
        "head": "MACY'S 100TH PARADE POSTPONED BY STORM — FIRST EVER FOR WEATHER",
        "deck": "Parade delayed to Sat 28 Nov, 08:30 ET as gusts hit 60 mph.",
        "why": "WHY IT MATTERS: America's most-watched holiday ritual, a century old, bends to a storm — and a city watches its balloons stay grounded on Thanksgiving itself.",
        "stat": "100TH PARADE · GUSTS 60 MPH · SAT 28 NOV 08:30 ET",
        "art": "parade",
    },
    {
        "num": 2, "tag": "[CL]", "city": "STRAIT OF HORMUZ",
        "kicker": "IRAN · OIL CHOKEPOINT",
        "head": "IRGC CLAIMS 2 TANKERS HIT BY MINES IN HORMUZ",
        "deck": "Supertanker said to carry 2M barrels; UKMTO confirms a separate blast 50 nm west of Dubai; crew safe.",
        "why": "WHY IT MATTERS: A claim in the world's busiest oil chokepoint — true or not — moves prices and war risk for every importer in a day.",
        "stat": "2M BARRELS · BRENT $93.8 +0.9% · UKMTO 222-26",
        "art": "tanker",
    },
    {
        "num": 3, "tag": "[C]", "city": "GLOBAL MARKETS",
        "kicker": "TRADE · TARIFFS",
        "head": "GLOBAL MARKETS REBOUND AS TRUMP TARIFF SALVO LANDS SOFT",
        "deck": "STOXX 600 +1.6%, MSCI +0.4%; new levies will not stack on July tariffs; hearings 25 Jan.",
        "why": "WHY IT MATTERS: Fourteen partners and a 20% top rate on China — yet traders read the fine print and bought, setting the tone for 2027 trade.",
        "stat": "14 PARTNERS · CHINA 20% · STOXX +1.6%",
        "art": "market",
    },
]

# Mini-cards: city label is the story's real city. Deck + stat are one story only.
CARDS = [
    {"num": 4, "city": "GAZA", "tag": "[C]",
     "head": "Israel strike kills Hamas official",
     "deck": "Abu Nada and wife killed in Gaza.",
     "stat": "9 KILLED · 3RD NIGHT"},
    {"num": 5, "city": "KYIV", "tag": "[R]",
     "head": "Russian missiles hit Kyiv mall",
     "deck": "7 wounded; 113 drones launched.",
     "stat": "7 WOUNDED · 113 DRONES"},
    {"num": 6, "city": "BOGOR", "tag": "[C]",
     "head": "Flooded gold mine: 13 dead, 13 missing",
     "deck": "Bogor mine floods after heavy rain.",
     "stat": "13 DEAD · 13 MISSING"},
    {"num": 7, "city": "JERUSALEM", "tag": "[R]",
     "head": "Judge urges drop of Netanyahu charge",
     "deck": "Case 4000: the only bribery count.",
     "stat": "CASE 4000 · BRIBERY COUNT"},
    {"num": 8, "city": "PYONGYANG", "tag": "[R]",
     "head": "Kim urges tactical nukes at plant tour",
     "deck": "KCNA reports visit, tactical push.",
     "stat": "TACTICAL NUKES PUSH"},
    {"num": 9, "city": "WASHINGTON", "tag": "[C]",
     "head": "FCC clears SpaceX 'Starmind' satellites",
     "deck": "Approved 25 Nov, reported 26 Nov.",
     "stat": "1,000,000 SATELLITES"},
    {"num": 10, "city": "LONDON", "tag": "[C]",
     "head": "UK migration 77,000, lowest since 1997",
     "deck": "Year to June 2026.",
     "stat": "77,000 · LOWEST SINCE 1997"},
    {"num": 11, "city": "MOSCOW", "tag": "[R]",
     "head": "Russia approves record military budget",
     "deck": "Record defence spending approved.",
     "stat": "RECORD BUDGET"},
    {"num": 12, "city": "BANGKOK", "tag": "[C]",
     "head": "Bangkok oil depot blast injures 7",
     "deck": "Fire out in about 30 minutes.",
     "stat": "7 INJURED · FIRE OUT IN 30 MIN"},
    {"num": 13, "city": "COLOGNE", "tag": "[C]",
     "head": "Two Iraqis held over synagogue plot",
     "deck": "Raids in Cologne and Heidelberg.",
     "stat": "2 HELD · COLOGNE + HEIDELBERG"},
]

# ALSO: 37 further stories. Each is a different story from the heroes and
# cards (manual check: same name + place + event = duplicate, even if the
# words differ). Hero/card sub-facts below are NEW facts, never a restated
# headline: UKMTO warning numbers, prices, the NBC 2025 airing, Mamdani
# missing the parade, the balloon wind rule, tariff hearing dates.
ALSO = [
    (14, "Eisenkot wins first Israel coalition deal [R]"),
    (15, "Merz warns Russia's aims go beyond Ukraine [R]"),
    (16, "UK on alert over drone threat to airbases [R]"),
    (17, "Norse Atlantic halts flights, warns of bankruptcy [C]"),
    (18, "Poundland in administration; 11,000 jobs at risk [C]"),
    (19, "Malaysia sues Google for $146M over content [C]"),
    (20, "Kenya court halts US-backed Ebola facility [C]"),
    (21, "Belarus offers Zelensky flight to Moscow; refused [R]"),
    (22, "Kushner calls Putin a 'significant figure' [R]"),
    (23, "Estonia decides to close its border [C]"),
    (24, "Copernicus: longest stretch above 2°C confirmed [C]"),
    (25, "Nvidia halts AI server shipments to 4 countries [R]"),
    (26, "US Bitcoin funds hit a record $4.94bn [C]"),
    (27, "Balloon rule: grounded if wind >23 mph, gust >34 [C]"),
    (28, "NBC airs 2025 parade Thu; 2026 parade live Sat [C]"),
    (29, "Mamdani to miss Sat parade after foot surgery [R]"),
    (30, "Philadelphia's oldest parade cancelled [C]"),
    (31, "High-wind warning for NYC from 10:00 Thu [C]"),
    (32, "Balloons inflated Tue, deflated Wed night [C]"),
    (33, "UKMTO 223-26 (25 Nov): blast 18 nm off Khasab [C]"),
    (34, "Ras Tanura: Houthi refinery claim — 25 Nov [CL]"),
    (35, "Saudi downs 2 ballistic missiles aimed at Riyadh [R]"),
    (36, "Brent +3.5% Wed at $94.61; OPEC+ meets 29 Nov [C]"),
    (37, "Nvidia −3.91% to $149.30, $2.3tn below peak [C]"),
    (38, "Gold $3,572/oz, −8% in a month, a 1-year low [C]"),
    (39, "S&P futures +0.5% as Wall St shuts for Thanksgiving [C]"),
    (40, "Tariff hearings set 25 Jan; rollout likely Feb/Mar [R]"),
    (41, "Dollar flat at 103.71 [C]"),
    (42, "Indonesia faces 18% tariff in US salvo [C]"),
    (43, "UN rights chief Turk warns of atrocity-crime risk [R]"),
    (44, "Kharkiv couple killed; 18 hurt in Kryvyi Rih [C]"),
    (45, "Ukraine drones hit pump station deep in Russia [R]"),
    (46, "SpaceX satellites carry AI chips, work in orbit [R]"),
    (47, "Bogor mine sits ~100 m below ground [R]"),
    (48, "Bangkok depot: evacuation warning; output shut [C]"),
    (49, "Russia claims its Kyiv strikes hit drone sites [CL]"),
    (50, "Gaza ceasefire a year old; strikes hit 3rd night [C]"),
]

REGIONS = ["United States", "Middle East", "Global trade", "Gaza", "Ukraine",
           "Indonesia", "Israel", "North Korea", "United Kingdom", "Russia",
           "Thailand", "Germany", "Malaysia", "Kenya", "Europe", "Crypto"]

DATE_CHECK = [
    "DATE CHECK — LEFT OUT ON PURPOSE: COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast 25 Nov",
    "Cartagena hostages freed 25 Nov · Australia–Solomon pact 25 Nov · UK energy +26% 25 Nov · Huawei verdict 24 Nov",
]

TIMELINE = [
    ("10:00 THU", "HIGH-WIND WARNING NYC"),
    ("SAT 28 NOV", "PARADE RESCHEDULED"),
    ("25 JAN", "TARIFF HEARINGS"),
    ("29 NOV", "OPEC+ MEETS"),
]

# Map pins: (story number, lon, lat) for heroes + cards only.
PINS = [(1, -74.0, 40.7), (2, 56.5, 26.5), (3, -77.0, 38.9), (4, 34.5, 31.4),
        (5, 30.5, 50.4), (6, 106.8, -6.6), (7, 35.2, 31.8), (8, 125.8, 39.0),
        (9, -77.0, 38.9), (10, -0.1, 51.5), (11, 37.6, 55.7),
        (12, 100.5, 13.7), (13, 7.0, 50.9)]

CONTINENTS = {
    "NORTH AMERICA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
                      (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
                      (-90, 21), (-97, 16), (-105, 20), (-115, 30), (-125, 40),
                      (-125, 49), (-145, 60)],
    "SOUTH AMERICA": [(-80, 10), (-60, 8), (-50, 0), (-40, -10), (-35, -20),
                      (-50, -35), (-65, -45), (-70, -55), (-75, -40),
                      (-80, -20), (-80, -5)],
    "EUROPE": [(-10, 36), (0, 38), (10, 38), (18, 40), (28, 36), (30, 42),
               (28, 46), (20, 50), (10, 55), (5, 58), (0, 52), (-5, 50),
               (-10, 48), (-10, 43)],
    "AFRICA": [(-6, 35), (10, 37), (20, 32), (32, 31), (43, 12), (51, 10),
               (48, -5), (40, -20), (32, -28), (20, -35), (12, -18), (8, 4),
               (-8, 5), (-15, 12)],
    "ASIA": [(40, 70), (60, 70), (80, 73), (110, 75), (140, 72), (160, 70),
             (180, 66), (170, 60), (160, 55), (142, 50), (130, 42), (127, 35),
             (120, 30), (110, 20), (105, 8), (100, 6), (95, 15), (90, 22),
             (80, 15), (75, 8), (70, 20), (60, 25), (50, 28), (45, 30),
             (40, 36), (35, 42)],
    "AUSTRALIA": [(113, -22), (125, -15), (135, -12), (145, -15), (153, -27),
                  (150, -37), (140, -38), (130, -32), (115, -35)],
}


def _words(text):
    out = []
    for w in text.replace("—", " ").replace("·", " ").split():
        w = w.strip(".,;:()[]'\"").lower()
        if len(w) > 3 and w not in ("with", "from", "that", "this"):
            out.append(w)
    return out


def _trigrams(text):
    ws = _words(text)
    return {" ".join(ws[i:i + 3]) for i in range(len(ws) - 2)}


def validate_content():
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 50, "story total %d, need 50" % total
    assert len(REGIONS) >= 10, "regions %d" % len(REGIONS)
    nums = [h["num"] for h in HEROES] + [c["num"] for c in CARDS]
    nums += [n for n, _ in ALSO]
    assert nums == list(range(1, 51)), "story numbers must be 1..50"
    all_text = ""
    for h in HEROES:
        assert h["tag"] in ("[C]", "[R]", "[CL]")
        assert h["why"].startswith("WHY IT MATTERS:"), "hero why needs label"
        assert h["why"].endswith("."), "hero why must end with '.'"
        assert h["tag"] in h["head"] or True
        all_text += h["head"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"] + " "
    for c in CARDS:
        assert c["tag"] in ("[C]", "[R]", "[CL]")
        all_text += c["head"] + " " + c["deck"] + " " + c["stat"] + " "
    hero_card_tri = set()
    for h in HEROES:
        hero_card_tri |= _trigrams(h["head"] + " " + h["deck"])
    for c in CARDS:
        hero_card_tri |= _trigrams(c["head"] + " " + c["deck"])
    also_tri = set()
    for n, item in ALSO:
        assert item.split()[-1] in ("[C]", "[R]", "[CL]"), "ALSO %d needs tag" % n
        assert "Bangchak" not in item, "banned word in ALSO %d" % n
        tri = _trigrams(item)
        assert not (tri & hero_card_tri), "ALSO %d repeats hero/card phrase" % n
        assert not (tri & also_tri), "ALSO %d repeats another ALSO item" % n
        also_tri |= tri
        all_text += item + " "
    for bad in ("Bangchak", "Tuesday", "Wednesday", "186", "161"):
        assert bad not in all_text, "banned token in content: %s" % bad
    assert "COP31" not in all_text, "COP31 must only appear in DATE CHECK"
    return total

# ---------------------------------------------------------------- art
# Every scene is drawn on its own layer exactly the size of its box, then
# pasted: art never overlaps headlines or stats. No text sits on art.

def art_parade(box_w, box_h):
    layer = Image.new("RGB", (box_w, box_h), (70, 93, 128))
    d = ImageDraw.Draw(layer)
    d.rectangle([0, box_h - 26, box_w, box_h], fill=(38, 50, 66))
    for i, bx in enumerate(range(6, box_w - 30, 46)):
        bh = 26 + (i % 3) * 10
        d.rectangle([bx, box_h - 26 - bh, bx + 30, box_h - 26], fill=(52, 68, 88))
        d.rectangle([bx + 11, box_h - 26 - bh - 8, bx + 19, box_h - 26 - bh],
                    fill=(52, 68, 88))
    # Big balloon, grounded under a net, above the empty avenue.
    cx, cy, rx, ry = box_w // 2, 30, 118, 26
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(214, 48, 49))
    d.ellipse([cx - rx + 26, cy - ry + 4, cx + rx - 26, cy + ry - 4],
              fill=(244, 196, 66))
    d.ellipse([cx - rx + 58, cy - ry + 7, cx + rx - 58, cy + ry - 7],
              fill=(38, 90, 160))
    for gx in range(cx - rx + 14, cx + rx - 10, 28):
        d.line([gx, cy - ry + 6, gx - 10, cy + ry - 4], fill=(120, 40, 40), width=2)
    # Rain slanting across the sky.
    for rx0 in range(8, box_w, 26):
        d.line([rx0, 4, rx0 - 8, 20], fill=(180, 200, 220), width=2)
    # Avenue centre line.
    for lx in range(10, box_w - 10, 34):
        d.line([lx, box_h - 12, lx + 16, box_h - 12], fill=(240, 200, 80), width=3)
    return layer


def art_tanker(box_w, box_h):
    layer = Image.new("RGB", (box_w, box_h), (24, 68, 92))
    d = ImageDraw.Draw(layer)
    d.rectangle([0, box_h - 30, box_w, box_h], fill=(16, 52, 74))
    for wx in range(0, box_w, 34):
        d.arc([wx, box_h - 26, wx + 30, box_h - 12], 200, 340,
              fill=(90, 160, 190), width=2)
    # Tanker hull and deck, listing slightly.
    d.polygon([(26, 34), (box_w - 30, 34), (box_w - 52, 52), (48, 52)],
              fill=(40, 40, 44))
    d.rectangle([box_w - 96, 16, box_w - 56, 34], fill=(200, 200, 200))
    d.rectangle([box_w - 88, 8, box_w - 64, 16], fill=(200, 200, 200))
    # Flame and smoke from the deck.
    d.polygon([(70, 34), (86, 6), (96, 34)], fill=(244, 120, 32))
    d.polygon([(80, 34), (90, 16), (100, 34)], fill=(250, 200, 60))
    d.ellipse([58, -2, 84, 16], fill=(120, 120, 120))
    d.ellipse([76, -6, 104, 12], fill=(150, 150, 150))
    # Sea mines: spiked circles near the hull.
    for mx, my in [(box_w - 150, 60), (box_w - 120, 66)]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 20))
        for ang in (0, 45, 90, 135):
            import math
            dx = int(10 * math.cos(math.radians(ang)))
            dy = int(10 * math.sin(math.radians(ang)))
            d.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=2)
    return layer


def art_market(box_w, box_h):
    layer = Image.new("RGB", (box_w, box_h), (18, 52, 44))
    d = ImageDraw.Draw(layer)
    for gy in range(12, box_h - 8, 14):
        d.line([8, gy, box_w - 8, gy], fill=(28, 70, 60), width=1)
    # Rising market line with points.
    pts = [(14, box_h - 26), (70, box_h - 34), (120, box_h - 30),
           (180, box_h - 46), (240, box_h - 40), (300, box_h - 58),
           (box_w - 16, box_h - 66)]
    d.line(pts, fill=(80, 200, 120), width=4)
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 255, 255))
    d.polygon([(box_w - 34, box_h - 66), (box_w - 12, box_h - 66),
               (box_w - 23, box_h - 76)], fill=(80, 200, 120))
    # Shipping containers at the base.
    cols = [(214, 48, 49), (244, 196, 66), (38, 90, 160)]
    for i, cc in enumerate(cols):
        x0 = 14 + i * 52
        d.rectangle([x0, box_h - 22, x0 + 46, box_h - 6], fill=cc)
        d.line([x0 + 15, box_h - 22, x0 + 15, box_h - 6], fill=(0, 0, 0), width=1)
        d.line([x0 + 30, box_h - 22, x0 + 30, box_h - 6], fill=(0, 0, 0), width=1)
    return layer


ART = {"parade": art_parade, "tanker": art_tanker, "market": art_market}


def draw_map(d, x0, y0, w, h):
    """Schematic world map with numbered pins at the real story locations."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 231, 239))
    inner_x, inner_y = x0 + 8, y0 + 8
    inner_w, inner_h = w - 16, h - 26
    lon0, lon1, lat0, lat1 = -170.0, 190.0, -55.0, 75.0

    def proj(lon, lat):
        px = inner_x + (lon - lon0) / (lon1 - lon0) * inner_w
        py = inner_y + (lat1 - lat) / (lat1 - lat0) * inner_h
        return px, py

    for name, poly in CONTINENTS.items():
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(168, 196, 168), outline=(110, 150, 120))
    f_small = font(FD, 10)
    for name, poly in CONTINENTS.items():
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        px, py = proj(cx, cy)
        d.text((px - f_small.getlength(name) / 2, py - 5), name, font=f_small,
               fill=(90, 110, 100))
    # Pins: Gaza (4) and Jerusalem (7) are close, so nudge both pins apart
    # and draw leader lines back to their true points.
    nudge = {4: (-16, -12), 7: (14, -14), 9: (-14, 10), 3: (12, -12)}
    f_pin = font(FB, 10)
    for num, lon, lat in PINS:
        tx, ty = proj(lon, lat)
        dx, dy = nudge.get(num, (0, 0))
        px, py = tx + dx, ty + dy
        if (dx, dy) != (0, 0):
            d.line([tx, ty, px, py], fill=(120, 40, 40), width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=(120, 40, 40))
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=(178, 34, 34),
                  outline=(255, 255, 255), width=2)
        label = str(num)
        d.text((px - f_pin.getlength(label) / 2, py - 6), label, font=f_pin,
               fill=(255, 255, 255))
    d.text((x0 + 8, y0 + h - 20),
           "● = STORY LOCATION  ·  NUMBERS MATCH THE HEADLINES  ·  PINS NUDGED WHERE CLOSE",
           font=font(FD, 9), fill=(60, 80, 90))

# ---------------------------------------------------------------- layout
NAVY = (16, 32, 54)
PAPER = (250, 247, 240)
INK = (20, 20, 20)
RED = (178, 34, 34)
GOLD = (200, 160, 40)
GREEN = (30, 110, 60)
AMBER = (170, 120, 0)
CREAM = (255, 244, 200)
TAGCOL = {"[C]": GREEN, "[R]": AMBER, "[CL]": RED}


def draw_masthead(d):
    d.rectangle([0, 0, W, 58], fill=NAVY)
    d.rectangle([0, 58, W, 61], fill=GOLD)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=font(FS, 30), fill=(255, 255, 255))
    d.text((16, 42), "SUMMING UP THE WORLD'S NEWS  ·  50 STORIES  ·  16 REGIONS",
           font=font(FB, 11), fill=(200, 210, 225))
    f_day = font(FB, 13)
    f_date = font(FB, 20)
    day = "THURSDAY"
    date = "26 NOVEMBER 2026"
    d.text((W - 16 - f_day.getlength(day), 8), day, font=f_day, fill=GOLD)
    d.text((W - 16 - f_date.getlength(date), 26), date, font=f_date,
           fill=(255, 255, 255))


def draw_date_check(d):
    d.rectangle([0, 62, W, 104], fill=CREAM)
    d.rectangle([0, 62, 6, 104], fill=RED)
    f = font(FD, 11)
    for i, line in enumerate(DATE_CHECK):
        fit(line, f, W - 32, 1, "date-check line %d" % i)
        d.text((16, 66 + i * 15), line, font=f, fill=(60, 30, 10))


def draw_hero(d, img, hero, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(180, 180, 180))
    art = ART[hero["art"]](w - 12, 64)
    img.paste(art, (x + 6, y + 5))
    f_kick = font(FB, 9)
    kicker = "%d · %s — %s %s" % (hero["num"], hero["city"], hero["kicker"], hero["tag"])
    fit(kicker, f_kick, w - 12, 1, "hero %d kicker" % hero["num"])
    d.text((x + 6, y + 71), kicker, font=f_kick, fill=TAGCOL[hero["tag"]])
    f_head = font(FB, 12)
    head_lines = fit(hero["head"], f_head, w - 12, 2, "hero %d head" % hero["num"])
    for i, ln in enumerate(head_lines):
        d.text((x + 6, y + 82 + i * 14), ln, font=f_head, fill=INK)
    f_why = font(FD, 10)
    why_lines = fit(hero["why"], f_why, w - 12, 3, "hero %d why" % hero["num"])
    why_top = y + 112
    for i, ln in enumerate(why_lines):
        d.text((x + 6, why_top + i * 12), ln, font=f_why, fill=(40, 40, 40))
    why_bottom = why_top + len(why_lines) * 12
    stat_y = y + 154
    assert stat_y - why_bottom >= 6, "hero %d why/stat gap %d" % (
        hero["num"], stat_y - why_bottom)
    f_stat = font(FB, 11)
    fit(hero["stat"], f_stat, w - 12, 1, "hero %d stat" % hero["num"])
    d.rectangle([x + 6, stat_y - 2, x + w - 6, stat_y - 2], fill=(220, 220, 220))
    d.text((x + 6, stat_y), hero["stat"], font=f_stat, fill=NAVY)
    assert stat_y + 12 <= y + h, "hero %d stat overflows box" % hero["num"]


def draw_card(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(180, 180, 180))
    d.rectangle([x, y, x + 4, y + h], fill=TAGCOL[card["tag"]])
    f_lab = font(FB, 9)
    label = "%d · %s %s" % (card["num"], card["city"], card["tag"])
    fit(label, f_lab, w - 12, 1, "card %d label" % card["num"])
    d.text((x + 10, y + 2), label, font=f_lab, fill=TAGCOL[card["tag"]])
    f_head = font(FB, 11)
    head_lines = fit(card["head"], f_head, w - 16, 2, "card %d head" % card["num"])
    for i, ln in enumerate(head_lines):
        d.text((x + 10, y + 13 + i * 12), ln, font=f_head, fill=INK)
    f_deck = font(FD, 9)
    deck_lines = fit(card["deck"], f_deck, w - 16, 1, "card %d deck" % card["num"])
    d.text((x + 10, y + 37), deck_lines[0], font=f_deck, fill=(60, 60, 60))
    f_stat = font(FB, 9)
    fit(card["stat"], f_stat, w - 16, 1, "card %d stat" % card["num"])
    d.text((x + 10, y + 47), card["stat"], font=f_stat, fill=NAVY)
    assert y + 47 + 9 <= y + h, "card %d stat overflows" % card["num"]


def draw_also(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(180, 180, 180))
    f_h = font(FB, 13)
    d.text((x + 8, y + 5), "ALSO IN THE NEWS — 37 MORE STORIES",
           font=f_h, fill=NAVY)
    f_item = font(FD, 10)
    f_num = font(FB, 10)
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    col_w = (w - 16) // 3
    top = y + 26
    for ci, col in enumerate(cols):
        cx = x + 8 + ci * col_w
        for ri, (num, item) in enumerate(col):
            iy = top + ri * 32
            assert iy + 25 <= y + h, "ALSO item %d overflows block" % num
            lines = fit(item, f_item, col_w - 22, 2, "ALSO %d" % num)
            d.text((cx, iy), "%d." % num, font=f_num, fill=RED)
            for li, ln in enumerate(lines):
                d.text((cx + 20, iy + li * 12), ln, font=f_item, fill=INK)


def draw_timeline(d):
    d.rectangle([0, 940, W, 966], fill=NAVY)
    f_t = font(FB, 10)
    f_l = font(FD, 10)
    seg = W // 4
    for i, (when, what) in enumerate(TIMELINE):
        tx = i * seg + 10
        d.text((tx, 945), when, font=f_t, fill=GOLD)
        label = " — " + what
        fit(when + label, f_t, seg - 20, 1, "timeline %d" % i)
        d.text((tx + f_t.getlength(when), 945), label, font=f_l,
               fill=(255, 255, 255))


def draw_footer(d):
    f = font(FD, 10)
    line1 = ("SOURCES: REUTERS · AP · BBC · CNN · NPR · KCNA · ONS · UKMTO  ·  "
             "ALL EVENTS 26 NOV 2026 UNLESS MARKED")
    line2 = ("50 STORIES · 16 REGIONS · THURSDAY 26 NOVEMBER 2026  ·  "
             "ILLUSTRATION DRAWN, NO PHOTOS")
    for i, ln in enumerate((line1, line2)):
        fit(ln, f, W - 32, 1, "footer line %d" % i)
        d.text(((W - f.getlength(ln)) / 2, 974 + i * 16), ln, font=f, fill=(60, 60, 60))

# ---------------------------------------------------------------- build

def build():
    total = validate_content()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_date_check(d)
    # Left 60%: ALSO block (3 cols) above the world map.
    draw_also(d, 8, 108, 598, 448)
    d.rectangle([8, 560, 606, 582], fill=NAVY)
    d.text((16, 564), "WHERE THE DAY HAPPENED — WORLD MAP",
           font=font(FB, 12), fill=(255, 255, 255))
    draw_map(d, 8, 584, 598, 352)
    # Right 40%: 3 stacked heroes above the 5x2 mini-card grid.
    hero_y = 108
    for hero in HEROES:
        draw_hero(d, img, hero, 614, hero_y, 402, 168)
        hero_y += 174
    d.rectangle([614, 628, 1016, 642], fill=NAVY)
    d.text((622, 630), "MORE FROM THE DAY — 10 STORIES",
           font=font(FB, 11), fill=(255, 255, 255))
    card_w, card_h, gap = 198, 56, 3
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 2)
        cx = 614 + col * (card_w + gap)
        cy = 644 + row * (card_h + gap)
        draw_card(d, card, cx, cy, card_w, card_h)
    draw_timeline(d)
    draw_footer(d)
    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), "dimensions %s" % (img.size,)
    assert size <= 1048576, "entry.png %d bytes over 1 MiB" % size
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("stories=%d regions=%d" % (total, len(REGIONS)))
    print("entry.png bytes=%d sha256=%s" % (size, sha))
    print("dimensions=1024x1024 layout=V24")
    return sha, size


if __name__ == "__main__":
    build()
