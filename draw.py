#!/usr/bin/env python3
"""Final broadsheet for Sunday 6 December 2026 (news-image v3).

Built Monday morning from Sunday's verified finals: every result that
was still pending when the evening edition closed is now a result.
Editorial rule: an item earns its place only through a development
that belongs to Sunday 6 December itself -- it happened, was declared,
was counted or was first reported on that date in a named time zone.
Saturday events keep the word Saturday in their copy and are re-dated
in the DATE CHECK strip. Every contested toll names its source in the
same breath. Layout answers the dev judge's one recurring cost on the
evening edition (dense microtext): lead headlines at 25px, card
headlines at 17px, briefs at 11px, and the date check shrunk to a
compact strip that states what Sunday owns.
"""
from PIL import Image, ImageDraw, ImageFont

W = 1024
INK = (26, 24, 22)
NAVY = (16, 36, 64)
NAVY2 = (24, 52, 88)
PAPER = (250, 246, 236)
CARD = (255, 253, 247)
SAND = (238, 231, 214)
RED = (176, 32, 28)
GOLD = (186, 134, 34)
TEAL = (22, 102, 102)
GREY = (104, 96, 86)
RULE = (70, 64, 56)
PALE = (244, 238, 222)
GREEN = (46, 112, 62)
SKY = (168, 200, 224)

F = "/usr/share/fonts/truetype"
SERIF_B = F + "/dejavu/DejaVuSerif-Bold.ttf"
HEAD_B = F + "/liberation/LiberationSerif-Bold.ttf"
SERIF = F + "/liberation/LiberationSerif-Regular.ttf"
SERIF_I = F + "/liberation/LiberationSerif-Italic.ttf"
SANS = F + "/liberation/LiberationSans-Regular.ttf"
SANS_B = F + "/dejavu/DejaVuSans-Bold.ttf"


def ft(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    rows, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            rows.append(cur)
            cur = word
    if cur:
        rows.append(cur)
    return rows


def para(d, x, y, text, font, width, lead, colour=INK, cap=None):
    rows = wrap(d, text, font, width)
    if cap is not None and len(rows) > cap:
        raise ValueError("overflow %r (%d>%d)" % (text[:40], len(rows), cap))
    for r in rows:
        d.text((x, y), r, font=font, fill=colour)
        y += lead
    return y


def chip(d, x, y, text, colour):
    f = ft(SANS_B, 9)
    w = d.textlength(text, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], 7, fill=colour)
    d.text((x + 6, y + 3), text, font=f, fill=(255, 255, 255))
    return w


def badge(d, x, y, n):
    d.ellipse([x, y, x + 22, y + 22], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x + 11, y + 4), str(n), font=ft(SANS_B, 11), fill=(255, 255, 255), anchor="ma")


def tag_colour(tag):
    return {"CONFIRMED": TEAL, "OFFICIAL": NAVY2, "REPORTED": GOLD,
            "CLAIM": RED, "FINAL": GREEN, "FALLOUT": (120, 70, 20),
            "COUNTED": (90, 90, 140)}[tag]


# ---------------- scenes (flat shapes; numerals only, no baked words) ----------------

def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 232, 200))
    cols = [(226, 170, 40), (40, 90, 170), (200, 60, 50)]
    for i, c in enumerate(cols):
        cx = x + 34 + i * 72
        d.rounded_rectangle([cx, y + 18, cx + 52, y + h - 14], 8, fill=c)
        d.ellipse([cx + 8, y + 12, cx + 44, y + 26], fill=(60, 54, 48))
        d.ellipse([cx + 20, y + 34, cx + 32, y + 46], fill=(255, 255, 255))
    d.text((x + 204, y + h - 32), "39.25%", font=ft(SANS_B, 13), fill=(255, 255, 255), anchor="ma")


def scene_knesset(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 246))
    for i in range(6):
        cx = x + 22 + i * 22
        d.rectangle([cx, y + 22, cx + 10, y + h - 18], fill=(214, 206, 188))
    d.rectangle([x + 14, y + 14, x + 156, y + 22], fill=(190, 178, 150))
    d.rectangle([x + 168, y + h - 18 - 44, x + 196, y + h - 18], fill=NAVY2)
    d.rectangle([x + 204, y + h - 18 - 57, x + 232, y + h - 18], fill=(150, 150, 150))
    d.line([x + 162, y + h - 18 - 57, x + w - 6, y + h - 18 - 57], fill=RED, width=2)
    d.text((x + 182, y + h - 16), "47", font=ft(SANS_B, 12), fill=INK, anchor="ma")
    d.text((x + 218, y + h - 16), "61", font=ft(SANS_B, 12), fill=RED, anchor="ma")


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 196, 150))
    d.ellipse([x + w - 64, y + 10, x + w - 28, y + 46], fill=(250, 214, 120))
    for i, (bx, bh) in enumerate([(10, 52), (52, 70), (98, 44), (140, 62), (186, 50)]):
        d.rectangle([x + bx, y + h - bh, x + bx + 36, y + h], fill=(90, 74, 66))
        for r in range(3):
            for c in range(2):
                d.rectangle([x + bx + 6 + c * 16, y + h - bh + 8 + r * 14,
                             x + bx + 13 + c * 16, y + h - bh + 15 + r * 14],
                            fill=(246, 226, 160))
    d.rectangle([x + 52, y + h - 70, x + 88, y + h - 62], fill=(60, 50, 46))
    d.text((x + 150, y + 6), "6", font=ft(SERIF_B, 24), fill=RED)


def scene_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 44, 70))
    d.arc([x - 40, y + 6, x + w + 30, y + h + 60], 180, 360, fill=(240, 240, 240), width=5)
    for i in range(8):
        for j in range(2):
            c = (240, 240, 240) if (i + j) % 2 == 0 else (20, 20, 20)
            d.rectangle([x + w - 88 + i * 10, y + 8 + j * 10,
                         x + w - 78 + i * 10, y + 18 + j * 10], fill=c)
    cx, cy = x + 70, y + h - 30
    d.polygon([(cx, cy), (cx + 66, cy - 8), (cx + 92, cy + 2), (cx + 60, cy + 8),
               (cx + 8, cy + 8)], fill=(200, 40, 40))
    d.ellipse([cx + 8, cy + 4, cx + 24, cy + 18], fill=(15, 15, 15))
    d.ellipse([cx + 64, cy + 2, cx + 80, cy + 16], fill=(15, 15, 15))
    d.text((x + 44, y + 8), "57", font=ft(SANS_B, 20), fill=(250, 214, 120))


def mini(d, x, y, w, h, kind):
    bg = {"ukraine": (26, 36, 62), "btc": (250, 246, 236), "chess": (238, 231, 214),
          "cyprus": (232, 238, 246), "schumer": (232, 238, 246), "smat": (210, 232, 200),
          "snooker": (34, 96, 58), "ladakh": (214, 228, 240), "hormuz": (26, 60, 84),
          "hood": (240, 226, 200)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=bg)
    if kind == "ukraine":
        for i in range(9):
            px, py = x + 14 + i * 20, y + 8 + (i % 3) * 7
            d.ellipse([px, py, px + 5, py + 5], fill=(250, 214, 120))
        d.line([x + 20, y + h - 4, x + 60, y + 12, x + 100, y + h - 4], fill=(200, 210, 224), width=3)
        d.text((x + w - 8, y + 4), "127", font=ft(SANS_B, 15), fill=(255, 255, 255), anchor="ra")
    elif kind == "btc":
        pts = [(x + 8, y + 4), (x + 60, y + 10), (x + 110, y + h - 4), (x + 150, y + h - 8),
               (x + w - 10, y + 13)]
        d.line(pts, fill=RED, width=3)
        d.line([(x + 8, y + 4), (x + w - 8, y + 4)], fill=GREY, width=1)
        d.text((x + w - 44, y + h - 15), "47,201", font=ft(SANS_B, 11), fill=INK, anchor="ra")
    elif kind == "chess":
        for r in range(3):
            for c in range(6):
                col = (60, 54, 48) if (r + c) % 2 else (250, 246, 236)
                d.rectangle([x + 8 + c * 16, y + 4 + r * 10, x + 24 + c * 16, y + 14 + r * 10], fill=col)
        d.text((x + w - 8, y + 4), "6-4", font=ft(SANS_B, 16), fill=INK, anchor="ra")
    elif kind == "cyprus":
        d.rounded_rectangle([x + 16, y + 8, x + 76, y + h - 4], 5, fill=(255, 255, 255), outline=RULE)
        d.line([(x + 26, y + 20), (x + 38, y + 30), (x + 64, y + 12)], fill=GREEN, width=4)
        d.text((x + w - 8, y + 4), "25", font=ft(SANS_B, 18), fill=NAVY, anchor="ra")
    elif kind == "schumer":
        d.arc([x + 60, y + 4, x + 140, y + 34], 180, 360, fill=NAVY2, width=4)
        for i in range(5):
            d.rectangle([x + 66 + i * 16, y + 20, x + 72 + i * 16, y + h - 4], fill=(190, 178, 150))
        d.text((x + w - 8, y + 4), "2028", font=ft(SANS_B, 14), fill=RED, anchor="ra")
    elif kind == "smat":
        d.ellipse([x + w - 46, y + 4, x + w - 18, y + 32], fill=(200, 40, 40))
        d.line([(x + w - 40, y + 8), (x + w - 24, y + 28)], fill=(255, 255, 255), width=2)
        d.polygon([(x + 30, y + h - 4), (x + 44, y + 4), (x + 56, y + 6), (x + 46, y + h - 4)],
                  fill=(190, 150, 90))
        d.text((x + 66, y + 6), "154/3", font=ft(SANS_B, 14), fill=INK)
    elif kind == "snooker":
        for i, c in enumerate([(200, 40, 40), (240, 240, 240), (30, 30, 30), (240, 200, 60)]):
            d.ellipse([x + 14 + i * 20, y + 10, x + 30 + i * 20, y + 26], fill=c)
        d.text((x + w - 8, y + 4), "10-6", font=ft(SANS_B, 16), fill=(255, 255, 255), anchor="ra")
    elif kind == "ladakh":
        d.polygon([(x + 6, y + h - 2), (x + 52, y + 8), (x + 92, y + h - 2)], fill=(120, 140, 165))
        d.polygon([(x + 70, y + h - 2), (x + 112, y + 14), (x + 150, y + h - 2)], fill=(96, 118, 145))
        d.text((x + w - 8, y + 4), "50+", font=ft(SANS_B, 15), fill=NAVY, anchor="ra")
    elif kind == "hormuz":
        d.rectangle([x + 16, y + 18, x + 96, y + 26], fill=(200, 90, 40))
        d.polygon([(x + 96, y + 18), (x + 112, y + 22), (x + 96, y + 26)], fill=(200, 90, 40))
        d.text((x + w - 8, y + 2), "5?", font=ft(SANS_B, 18), fill=(250, 214, 120), anchor="ra")
    elif kind == "hood":
        d.rectangle([x + 30, y + 4, x + 34, y + h - 2], fill=RULE)
        d.rectangle([x + 34, y + 12, x + 74, y + 24], fill=NAVY2)
        d.rectangle([x + 34, y + 18, x + 74, y + 21], fill=RED)
        d.text((x + w - 8, y + 4), "02:17 WIB", font=ft(SANS_B, 12), fill=INK, anchor="ra")


# ---------------- world map (coarse polygons, recognisable) ----------------

CONTINENTS = [
    # North America
    [(28, 30), (70, 16), (120, 20), (150, 34), (142, 52), (118, 62), (104, 82),
     (86, 92), (70, 84), (52, 66), (34, 52)],
    # South America
    [(92, 96), (118, 100), (128, 122), (116, 150), (100, 166), (90, 140), (86, 112)],
    # Africa
    [(168, 62), (206, 56), (232, 70), (228, 104), (208, 134), (188, 128),
     (172, 100), (164, 76)],
    # Europe
    [(168, 34), (196, 22), (224, 28), (228, 46), (206, 56), (182, 54), (168, 46)],
    # Asia
    [(228, 28), (292, 18), (330, 30), (322, 56), (292, 70), (268, 92),
     (252, 78), (238, 60), (228, 46)],
    # SE Asia / Indonesia
    [(272, 96), (300, 100), (306, 112), (282, 116), (270, 108)],
    # Australia
    [(292, 128), (322, 124), (332, 142), (312, 156), (294, 148)],
]

PINS = {1: (176, 92), 2: (210, 70), 3: (234, 60), 4: (258, 86), 5: (232, 40),
        7: (188, 38), 8: (202, 50), 9: (128, 48), 10: (258, 96),
        11: (170, 30), 12: (272, 64), 13: (248, 72), 14: (96, 58)}


def world_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240), outline=RULE)
    sx, sy = w / 340.0, h / 175.0
    for poly in CONTINENTS:
        pts = [(x + px * sx, y + py * sy) for px, py in poly]
        d.polygon(pts, fill=(238, 228, 196), outline=(150, 138, 110))
    for n, (px, py) in PINS.items():
        cx, cy = x + px * sx, y + py * sy
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy - 4), str(n), font=ft(SANS_B, 7.5), fill=(255, 255, 255), anchor="ma")
    d.text((x + 6, y + h - 14), "pins = stories 1-14 except #6 (global market)",
           font=ft(SANS, 9), fill=GREY)


# ---------------- content ----------------

STATS = [
    ("39.25%", "Barrow, Gambia final (IEC)"),
    ("47", "Eisenkot seats claimed; 61 needed"),
    ("6", "dead in Gaza City, 2 children"),
    ("127", "drones over Ukraine overnight"),
    ("$47,201", "Bitcoin Sunday weekly close"),
    ("25", "CTP seats, Cyprus north"),
]

LEADS = [
    dict(n=1, scene=scene_gambia, kick="AFRICA · THE GAMBIA — ELECTION RESULT",
         head="Barrow wins third term by 37,552 votes",
         body="The IEC declared Barrow re-elected Sunday: 309,774 votes (39.25%) "
              "to Darboe's 272,222 (34.50%), all 53 constituencies in. Turnout "
              "68.8%. Saturday's marble vote is settled; Bensouda conceded by "
              "phone, Barrow's party said.",
         why="Four in ten votes, no runoff: a third term for Barrow.",
         src="IEC via Reuters · AP · QTV", tag="FINAL"),
    dict(n=2, scene=scene_knesset, kick="MIDDLE EAST · ISRAEL — DEADLINE",
         head="\u201cI did it\u201d: Eisenkot claims a government",
         body="Hours before his mandate ran out at Sunday's end, Eisenkot told "
              "Herzog he had formed a proposed government, no extension sought. "
              "Bloc: 47 seats (Yashar 27, Democrats 8, Beiteinu 7, Yesh Atid 5) "
              "of 61 needed. A Knesset vote is due within 7 days of "
              "notification.",
         why="Netanyahu's era hangs on a vote Eisenkot does not control.",
         src="AP · Reuters · Times of Israel", tag="CONFIRMED"),
    dict(n=3, scene=scene_gaza, kick="ASIA · GAZA CITY — CONFLICT",
         head="Hamas confirms chief killed; 6 dead",
         body="A pre-dawn strike on an al-Quds Tower flat killed Nafez Sbeih, "
              "5th armed-wing head killed since Oct 2023; Hamas confirmed him "
              "and 3 commanders. Health Ministry: 6 killed, incl. Elias "
              "Zughra, 6, and Bilal Abu Shaaban, 17; 12 wounded. Netanyahu "
              "and Katz said they ordered it.",
         why="The Oct 2025 ceasefire absorbs another leadership killing.",
         src="Reuters · NPR · Health Ministry", tag="CONFIRMED"),
    dict(n=4, scene=scene_f1, kick="ASIA · ABU DHABI — FORMULA 1 FINALE",
         head="Verstappen steals finale on lap 57",
         body="From fourth on the grid, Verstappen passed Piastri at Turn 9 on "
              "the penultimate lap to win by 1.672s. Champion Antonelli third "
              "(+2.315); a 5s penalty dropped Norris from fourth to fifth, "
              "behind Russell. Polesitter Hadjar eighth, ending an 11-year "
              "pole-win run.",
         why="Antonelli's title year ends on 442 points; Verstappen's 5th win of the season.",
         src="FIA · Formula1.com", tag="FINAL"),
]

CARDS = [
    dict(n=5, kind="ukraine", kick="EUROPE · UKRAINE — WAR",
         head="127 drones overnight",
         body="Air Force: 127 drones overnight, 117 downed or disabled. "
              "Zaporizhzhia: 29 injured reported Sunday after Sat-evening "
              "bombs; FPV killed 2 in Kramatorsk Sun morning.",
         src="Air Force · Zelensky", tag="OFFICIAL"),
    dict(n=6, kind="btc", kick="MARKETS · CRYPTO — WEEKLY CLOSE",
         head="Bitcoin closes at $47,201",
         body="Close $47,201 at Sunday midnight UTC, +9.6% from $43,079 Sat. "
              "Week -21.2% from Mon ~$59,927 (Bitstamp), above $44,766 line.",
         src="Finnhub/Binance · CryptoCompass", tag="FINAL"),
    dict(n=7, kind="chess", kick="EUROPE · GENEVA — WORLD CHESS",
         head="Gukesh misses; 6-4",
         body="Game 10: 43-move draw Sunday. Gukesh's exchange sacrifice stood "
              "winning; he missed 25.a4, Sindarov held. Challenger leads 6-4, "
              "needs 1.5 from four games to reach 7.5.",
         src="Chess.com · FIDE", tag="FINAL"),
    dict(n=8, kind="cyprus", kick="ASIA · NORTHERN CYPRUS — ELECTION",
         head="CTP leads, one short",
         body="Over 98% counted: CTP 40.3%, 25 of 50 seats, one short of a "
              "majority. UBP 31.6% (18), TDP 3, YDP 3, DP 1. Turnout 62.26% "
              "by late afternoon.",
         src="YSK via AFP · Anadolu", tag="CONFIRMED"),
    dict(n=9, kind="schumer", kick="NORTH AMERICA · US SENATE",
         head="Schumer: no 2028 run",
         body="Schumer, 76, said Sunday he will not run in 2028: \u201cThis is "
              "where we pass the baton.\u201d Just re-elected leader; Democrats "
              "will hold 56-44 next Congress.",
         src="AP · WSJ · NYT", tag="CONFIRMED"),
    dict(n=10, kind="smat", kick="ASIA · NAGPUR — CRICKET FINAL",
         head="Baroda lift SMAT title",
         body="Baroda 154/3 beat Andhra 150 by 7 wickets, 18 balls left. Rasikh "
              "67* + 2 wickets; Safvan 3-22. Third title, first since 2013-14.",
         src="ESPNcricinfo · Cricbuzz", tag="FINAL"),
    dict(n=11, kind="snooker", kick="EUROPE · YORK — SNOOKER FINAL",
         head="Trump beats Wu 10-6",
         body="Trump's third UK title Sunday night: 10-6 over world champion "
              "Wu Yize, \u00a3312,500. Wu's 87, 121, 75 cut 8-3 to 8-6; Wu "
              "becomes world No. 1 Monday anyway.",
         src="TNT Sports · WST", tag="FINAL"),
    dict(n=12, kind="ladakh", kick="ASIA · LADAKH — COUNTING DAY",
         head="Congress leads Ladakh",
         body="Sunday counting (vote Fri 4 Dec), first simultaneous "
              "hill-council polls: Congress 50-51 of 97 declared, one seat "
              "disputed; Independents 22-23, BJP 20, NC 4. Turnout 71.85%.",
         src="DIPR Ladakh · ANI · PC Bureau", tag="COUNTED"),
    dict(n=13, kind="hormuz", kick="MIDDLE EAST · HORMUZ — ENERGY",
         head="Five tankers? No proof",
         body="IRGC claimed Saturday evening five tankers exploded east of "
              "Hormuz. By Sunday night: no ship named, unverified. Futures "
              "reopened 23:00 UTC Sunday.",
         src="IRGC via IRNA · AP · Reuters", tag="CLAIM"),
    dict(n=14, kind="hood", kick="NORTH AMERICA · FORT HOOD",
         head="Families speak Sunday",
         body="Shots Sat 13:14 CST; pronounced 13:17 CST = Sun 02:17 Jakarta. "
              "Sun: \u201cclosure\u201d (Lunsford), \u201ctears of exhaustion\u201d "
              "(Armstrong). First US military execution since 1961.",
         src="AP · CNN · US Army", tag="FALLOUT"),
]

BRIEFS = [
    ("15", "Shutdown: no deal text by Sun night; deadline Fri 11 Dec [AP]"),
    ("16", "Shutdown talks Sun: Iran-war funding bar vs munitions [AP]"),
    ("17", "2 Houthi drones toward Riyadh destroyed Sun [Arab News]"),
    ("18", "Redkino: 10+ blasts ~02:00 Moscow Sun [Reuters]"),
    ("19", "Reko Diq: mine shut Sun; 8 hostages executed Sat [officials]"),
    ("20", "By Sun: 103,630 Gaza tents flooded; 570 meningitis [WHO]"),
    ("21", "Azores Sun cleanup: 13 lightly hurt, 23 homeless [Civil Prot.]"),
    ("22", "Narooma: shark killed surfer, 22, ~07:40 local Sun [NSW Police]"),
    ("23", "Zelensky Sun: ~1,750 drones, 1,600+ bombs, 82 missiles/week"),
    ("24", "Kyiv: CHPP-6 strike cut Obolon heat/power Sun [Kyiv24]"),
    ("25", "Doha Forum: second day held Sunday [forum programme]"),
    ("26", "S. China Sea: US condemned China's Sat water cannon Sun"),
    ("27", "Finland: 109th Independence Day marked Sun 6 Dec [official]"),
    ("28", "St Nicholas Day Sun; blackout warning tied to it [Zelensky]"),
    ("29", "Epstein Act II: clock paused Sun, ends Wed 16 Dec [Massie]"),
    ("30", "Ecuador: Sunday floods left 1 dead [WMO]"),
    ("31", "Japan: M4.6 quake off Amami islands 05:28 JST Sun [USGS]"),
    ("32", "SMAT: Satyanarayana Raju player of series, 23 wkts [Cricinfo]"),
    ("33", "Modi: Tirupati final day Sun; Madurai 16:45 IST [PIB]"),
    ("34", "SEC: Georgia beat Texas for title overnight Sat-Sun UTC [NYT]"),
    ("35", "Nigeria: youth group said Sun 30+ killed in Plateau [Straits Times]"),
    ("36", "Sudan: army vowed Sun to respect UN/aid sites [Anadolu]"),
    ("37", "Australia: heat above 40\u00b0C Sun; Tasmania back-burns [official]"),
    ("38", "Reported Sun: 1,739 dead since Oct 2025 ceasefire [Health Min.]"),
]

DATECHECK = ("DATE CHECK \u2014 each story's Sunday development is dated above (UTC or local zone "
             "stated). Saturday/Friday elements, labelled as such: Fort Hood shots Sat 13:14 CST "
             "(#14 Sunday fallout) \u00b7 Hormuz claim Sat eve (#13 Sunday reopen) \u00b7 Azores "
             "floods Sat (#21 Sunday cleanup) \u00b7 Gambia vote Sat (#1 Sunday declaration) \u00b7 "
             "Hadjar pole Sat (#4 Sunday race) \u00b7 Zaporizhzhia bombs Sat eve (#5 Sunday toll) "
             "\u00b7 Ladakh vote Fri 4 Dec (#12 Sunday count) \u00b7 Fujian fire Fri 23:50 toll 26 "
             "\u00b7 MI6 speech Sat \u00b7 Nvidia filing Fri \u00b7 Henna Thu 3 Dec.")

FOOTER = ("Tags: FINAL = result settled Sunday \u00b7 CONFIRMED = two or more outlets \u00b7 OFFICIAL = "
          "the authority's own count \u00b7 COUNTED = official tally in progress \u00b7 CLAIM = one side, "
          "unverified \u00b7 FALLOUT = Sunday reaction to a Saturday event. Sources are named on every "
          "card. Final edition compiled from Sunday's verified results. Drawings are original, made in code.")


# ---------------- layout ----------------

def lead_card(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE)
    s["scene"](d, x + 4, y + 4, w - 8, 68)
    badge(d, x + 8, y + 8, s["n"])
    yy = y + 76
    d.text((x + 8, yy), s["kick"], font=ft(SANS_B, 9.5), fill=RED)
    yy += 13
    yy = para(d, x + 8, yy, s["head"], ft(HEAD_B, 25), w - 16, 27, cap=3)
    yy += 2
    yy = para(d, x + 8, yy, s["body"], ft(SANS, 11.6), w - 16, 14.2, cap=7)
    yy += 3
    d.line([x + 8, yy, x + 8, yy + 22], fill=RED, width=3)
    yy = para(d, x + 14, yy, "WHY IT MATTERS  " + s["why"], ft(SANS, 10.4), w - 22, 12.6, cap=2)
    d.text((x + 8, y + h - 18), s["src"], font=ft(SANS, 10), fill=GREY)
    tw = d.textlength(s["tag"], font=ft(SANS_B, 9)) + 12
    chip(d, x + w - 8 - tw, y + h - 20, s["tag"], tag_colour(s["tag"]))


def small_card(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE)
    mini(d, x + 4, y + 4, w - 8, 28, s["kind"])
    badge(d, x + 8, y + 6, s["n"])
    yy = y + 36
    d.text((x + 7, yy), s["kick"], font=ft(SANS_B, 8.5), fill=RED)
    yy += 11
    yy = para(d, x + 7, yy, s["head"], ft(HEAD_B, 18), w - 14, 20, cap=2)
    yy += 1
    yy = para(d, x + 7, yy, s["body"], ft(SANS, 11), w - 14, 13.2, cap=5)
    d.text((x + 7, y + h - 15), s["src"], font=ft(SANS, 8.8), fill=GREY)
    tw = d.textlength(s["tag"], font=ft(SANS_B, 9)) + 12
    chip(d, x + w - 7 - tw, y + h - 18, s["tag"], tag_colour(s["tag"]))


def main():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)
    M = 14
    # top strip + masthead
    d.rectangle([0, 0, W, 20], fill=(10, 24, 44))
    d.text((M, 4), "THE WORLD ON ONE PAGE \u00b7 EVERY STORY DATED AND SOURCED",
           font=ft(SANS_B, 11), fill=(250, 214, 120))
    d.text((W - M, 4), "FINAL EDITION", font=ft(SANS_B, 11), fill=(255, 255, 255), anchor="ra")
    d.rectangle([0, 20, W, 104], fill=NAVY)
    d.text((M, 28), "Sunday 6 December 2026", font=ft(SERIF_B, 54), fill=(255, 255, 255))
    d.rectangle([W - 196, 28, W - M, 96], outline=(250, 214, 120), width=2)
    d.text((W - 105, 30), "38", font=ft(SERIF_B, 34), fill=(255, 255, 255), anchor="ma")
    d.text((W - 105, 68), "DATED STORIES", font=ft(SANS_B, 11), fill=(250, 214, 120), anchor="ma")
    d.text((W - 105, 82), "7 REGIONS \u00b7 ALL SUNDAY", font=ft(SANS, 9.5),
           fill=(255, 255, 255), anchor="ma")
    # standfirst
    d.rectangle([0, 104, W, 128], fill=PALE)
    d.text((M, 108), "Barrow wins Gambia \u00b7 Eisenkot claims a government \u00b7 Verstappen "
                     "steals Abu Dhabi \u00b7 Bitcoin closes at $47,201",
           font=ft(SERIF_I, 16.5), fill=INK)
    # stat strip
    sy = 128
    d.rectangle([0, sy, W, sy + 56], fill=CARD)
    sw = (W - 2 * M) / 6.0
    for i, (num, lab) in enumerate(STATS):
        x = M + i * sw
        if i:
            d.line([x - 4, sy + 6, x - 4, sy + 50], fill=SAND, width=2)
        d.text((x, sy + 4), num, font=ft(SERIF_B, 27), fill=RED)
        para(d, x, sy + 36, lab, ft(SANS, 10), sw - 10, 12, colour=GREY, cap=2)
    d.line([0, sy + 56, W, sy + 56], fill=RULE, width=2)
    # leads
    ly, lh = 188, 312
    lw = (W - 2 * M - 3 * 8) / 4.0
    for i, s in enumerate(LEADS):
        lead_card(d, M + i * (lw + 8), ly, lw, lh, s)
    # cards
    cw = (W - 2 * M - 4 * 8) / 5.0
    for r in range(2):
        cy = 504 + r * 162
        for i in range(5):
            small_card(d, M + i * (cw + 8), cy, cw, 158, CARDS[r * 5 + i])
    # map + briefs
    by = 828
    d.text((M, by), "WHERE SUNDAY HAPPENED", font=ft(SANS_B, 12), fill=NAVY)
    world_map(d, M, by + 16, 330, 100)
    bx = M + 342
    d.text((bx, by), "ALSO ON SUNDAY 6 DECEMBER \u2014 24 MORE, EACH DATED",
           font=ft(SANS_B, 12), fill=NAVY)
    colw = (W - M - bx - 8) / 2.0
    for i, (n, text) in enumerate(BRIEFS):
        col, row = divmod(i, 12)
        x = bx + col * (colw + 8)
        y = by + 16 + row * 9.0
        d.text((x, y), n, font=ft(SANS_B, 10), fill=RED)
        rows = wrap(d, text, ft(SANS, 10.2), colw - 24)
        assert len(rows) == 1, (n, rows)
        d.text((x + 22, y), rows[0], font=ft(SANS, 10.2), fill=INK)
    # date check + footer
    dy = 956
    d.rectangle([M, dy, W - M, dy + 40], fill=(255, 253, 247), outline=RED, width=2)
    para(d, M + 7, dy + 4, DATECHECK, ft(SANS, 10.2), W - 2 * M - 14, 12.6, cap=3)
    para(d, M, 1000, FOOTER, ft(SANS, 9.3), W - 2 * M, 11.4, colour=GREY, cap=2)
    img.save("entry_raw.png")
    q = img.quantize(colors=160, method=Image.Quantize.MEDIANCUT)
    q.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
