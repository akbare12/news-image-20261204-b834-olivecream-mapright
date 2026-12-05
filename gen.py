#!/usr/bin/env python3
"""Render the 4 Dec 2026 news-image entry (olive/cream, map right)."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

W = H = 1024
CREAM = (243, 238, 221); PAPER = (250, 247, 236); OLIVE = (62, 74, 42)
OLIVE2 = (122, 138, 84); SAGE = (220, 227, 200); INK = (38, 40, 30)
RUST = (181, 80, 42); GOLD = (198, 154, 62); MUTED = (96, 100, 84)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def B(s): return F("DejaVuSans-Bold.ttf", s)
def R(s): return F("DejaVuSans.ttf", s)
def S(s): return F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill=INK, lh=None, max_lines=9):
    lh = lh or int(font.size * 1.28)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def card(x, y, w, h, fill=PAPER, outline=OLIVE2):
    d.rounded_rectangle([x, y, x + w, y + h], 10, fill=fill, outline=outline, width=2)

def kicker(x, y, text, fill=RUST, size=13):
    d.text((x, y), text, font=B(size), fill=fill)
    return y + size + 5

# ---- header ----
d.rectangle([0, 0, W, 84], fill=OLIVE)
d.text((22, 12), "THE DAILY LEDGER", font=S(36), fill=CREAM)
d.text((24, 56), "29 verified stories  ·  two sources each  ·  all text in English", font=R(14), fill=SAGE)
dt = "Friday 4 December 2026"
d.text((W - 22 - d.textlength(dt, font=B(20)), 16), dt, font=B(20), fill=(240, 214, 150))
sub = "DATE CHECKED EDITION"
d.text((W - 22 - d.textlength(sub, font=B(13)), 46), sub, font=B(13), fill=SAGE)
# ticker
d.rectangle([0, 84, W, 112], fill=(226, 219, 190))
tick = "TICKER  BTC near $51,100 Fri  •  Brent ~$93  •  Gold ~$3,735/oz  •  Sensex +0.52%  •  STOXX -0.25%"
d.text((22, 90), tick, font=B(14), fill=OLIVE)

# ---- hero 1: Papua (left) ----
card(20, 122, 540, 292)
# scene: highland mountains, sun, village roofs
d.rounded_rectangle([20, 122, 560, 252], 10, fill=(214, 226, 196))
d.ellipse([468, 136, 524, 192], fill=GOLD)
for pts, col in [([(20,252),(120,158),(220,252)], (104,124,70)),
                 ([(150,252),(270,140),(390,252)], (84,104,58)),
                 ([(330,252),(450,168),(560,252)], (122,138,84))]:
    d.polygon(pts, fill=col)
for hx in (70, 150, 250, 360, 455):
    d.polygon([(hx,238),(hx+22,222),(hx+44,238)], fill=RUST)
    d.rectangle([hx+6,238,hx+38,252], fill=(240,230,205))
d.rectangle([20, 244, 560, 252], fill=OLIVE2)
y = kicker(36, 260, "1 · INDONESIA · PAPUA — OFFICIAL")
y = para(36, y, "62 dead in Papua, 2 more in Kendari", S(29), 508, lh=33)
y = para(36, y + 2, "Police said Friday: 69 injured and 11,111 displaced; Wamena recorded 39 deaths. "
                    "The main riots were on 1–2 Dec, not Friday.", R(15), 508)
d.text((36, 392), "Reuters · AP", font=B(12), fill=MUTED)

# ---- hero 2: Hormuz CLAIM ----
card(20, 422, 264, 188)
d.rounded_rectangle([20, 422, 284, 478], 10, fill=(196, 216, 208))
for i in range(5):
    yy = 452 + i * 6
    d.arc([30 + i * 48, yy - 8, 74 + i * 48, yy + 8], 0, 180, fill=(70, 110, 120), width=3)
d.polygon([(96,452),(196,452),(182,466),(110,466)], fill=(70,70,66))
d.rectangle([128,436,164,452], fill=RUST)
d.polygon([(146,408),(158,434),(134,434)], fill=(224,122,40))
y = kicker(34, 484, "5 · IRAN · HORMUZ — CLAIM", size=12)
y = para(34, y, "IRGC claims 3 tankers hit mines, burned", B(18), 236, lh=22)
y = para(34, y + 1, "Claimed Fri: 2 north of Khasab, 1 near Musandam overnight. "
                    "Not independently verified.", R(13), 236)
d.text((34, 590), "AP · Arab News", font=B(11), fill=MUTED)

# ---- hero 3: US jobs ----
card(296, 422, 264, 188)
d.rounded_rectangle([296, 422, 560, 478], 10, fill=(232, 224, 198))
for i, bh in enumerate((34, 42, 26, 48, 8)):
    x0 = 330 + i * 42
    col = RUST if i == 4 else OLIVE2
    d.rectangle([x0, 470 - bh, x0 + 26, 470], fill=col)
d.line([318, 470, 548, 470], fill=OLIVE, width=2)
d.text((500, 428), "-6k", font=B(16), fill=RUST)
y = kicker(310, 484, "7 · UNITED STATES · JOBS — OFFICIAL", size=12)
y = para(310, y, "Payrolls fall 6,000 in November", B(18), 236, lh=22)
y = para(310, y + 1, "Vs Reuters forecast +90,000. Jobless 4.1% to 4.0%; Oct +144,000.", R(13), 236)
d.text((310, 590), "Reuters · BLS", font=B(11), fill=MUTED)

# ---- map right ----
card(572, 122, 432, 262, fill=SAGE)
d.text((588, 130), "WORLD MAP — 13 MAIN STORIES PINNED", font=B(14), fill=OLIVE)
# rough continents (olive silhouettes)
lands = [
 [(596,176),(660,160),(700,182),(686,222),(650,238),(640,268),(616,252),(600,214)],          # N America
 [(648,272),(678,268),(690,300),(672,344),(656,330),(646,300)],                                 # S America
 [(742,168),(790,156),(824,168),(812,196),(776,200),(748,190)],                                 # Europe
 [(752,210),(800,204),(822,238),(800,300),(772,318),(754,262)],                                 # Africa
 [(820,162),(920,150),(972,176),(950,214),(896,224),(850,206),(824,190)],                       # Asia
 [(884,236),(922,232),(936,262),(908,282),(888,264)],                                           # SE Asia
 [(928,300),(976,296),(988,330),(946,344),(928,326)],                                           # Oceania
]
for pts in lands: d.polygon(pts, fill=(138,154,96), outline=OLIVE2)
pins = {1:(962,318),2:(858,176),3:(812,182),4:(838,222),5:(862,232),6:(764,176),7:(648,206),
        8:(884,248),9:(626,224),10:(612,196),11:(934,214),12:(922,200),13:(850,252)}
for n,(px,py) in pins.items():
    d.ellipse([px-10,py-10,px+10,py+10], fill=RUST, outline=PAPER, width=2)
    t=str(n); d.text((px-d.textlength(t,font=B(11))/2, py-7), t, font=B(11), fill=PAPER)
d.text((588, 356), "Pins = story numbers 1–13. Hormuz (5) is a CLAIM, unverified.", font=R(12), fill=OLIVE)

# ---- 10 scene cards (right, under map) ----
scenes = [
 (2,"RUSSIA · NUCLEAR","5 dead at Sarov weapons centre","Thu blast, disclosed Fri; radiation normal. Reuters·AP"),
 (3,"UKRAINE · WAR","Kyiv says it hit Sverdlov explosives plant","Overnight to Fri; 2 sites damaged. Reuters·UA Staff"),
 (4,"GAZA · AID","Displacement sites called 'disaster zones'","Committee Fri urged higher ground. Anadolu·ANTARA"),
 (6,"RUSSIA · UK/FRANCE","Burnham–Macron transcript row deepens","UK envoy Fri called transcript fake. Reuters·AP"),
 (8,"INDIA · RATES","RBI hikes repo rate 50bp to 6.00%","MPC 5–1; Oct inflation 6.09%. RBI·Reuters"),
 (9,"MARKETS · CRYPTO","Bitcoin tests $50,000, near $51,100","Fri snapshot; Thu ETF outflow $715.6m. CoinDesk·Reuters"),
 (10,"TECH · OPENAI","OpenAI revenue ~$50bn, flat 2 months","Year to Nov, ~20% below target. WSJ·Investopedia"),
 (11,"SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years","Seoul court Fri, drone case. Reuters·Yonhap"),
 (12,"NORTH KOREA · SUBMARINE","8,700-ton nuclear sub nearing completion","Intel disclosed Fri; reactor unclear. Reuters·Yonhap"),
 (13,"SAUDI · HOUTHI","Saudi intercepts Houthi cruise missile","Toward Riyadh Fri, 2nd night running. Al Jazeera·SPA"),
]
y = 390
for n, kick, head, det in scenes:
    card(572, y, 432, 38)
    d.ellipse([580, y+7, 604, y+31], fill=OLIVE)
    t=str(n); d.text((592-d.textlength(t,font=B(12))/2, y+11), t, font=B(12), fill=CREAM)
    d.text((612, y+3), head, font=B(14), fill=INK)
    d.text((612, y+21), kick + " — " + det, font=R(10), fill=MUTED)
    y += 40

# ---- DATE CHECK (left, under heroes) ----
card(20, 618, 540, 172, fill=(238, 230, 204), outline=RUST)
d.text((36, 626), "DATE CHECK — NOT Friday news (quarantined)", font=B(16), fill=RUST)
checks = [
 "Thu 3 Dec: Hormuz 1-tanker claim — Fri 3-tanker claim is separate.",
 "Thu 3 Dec: 22,500 Gaza tents announced; child drowned Wed.",
 "Thu 3 Dec: Houthi debris injured 4 in Riyadh — Fri interception is separate.",
 "Thu 3 Dec: Sarov blast happened Thu night, only disclosed Fri (story 2).",
 "1–2 Dec: main Papua riots — Friday brought the official toll (story 1).",
 "16 Oct: alleged Burnham–Macron call; Fri = diplomatic row.",
]
y = 650
for c in checks:
    d.text((36, y), "✕", font=B(13), fill=RUST)
    para(56, y, c, R(13), 488, lh=16, max_lines=2)
    y += 22

# ---- ALSO strip 14-29 ----
d.rounded_rectangle([20, 798, 1004, 1006], 10, fill=OLIVE)
d.text((36, 804), "ALSO TODAY — stories 14–29", font=B(16), fill=(240, 214, 150))
d.text((700, 806), "Friday 4 December 2026", font=B(13), fill=SAGE)
also = [
 "14 OECD lifts 2026 global growth to 3.2% — OECD·Reuters",
 "15 EU duties: China tyres 23.89–24.01% for 5 yrs — Reuters·MLex",
 "16 Mercosur meets in Montevideo, Milei–Lula tension — Reuters·CNA",
 "17 Abby Choi ex-husband + 2 ex-in-laws jailed for life, HK — AP·BBC",
 "18 Ethiopia amended constitution effective 8 Dec — Abay Times·Fana",
 "19 Paris 'shadow fleet' talks, ~40 nations — Reuters·Le Monde",
 "20 Estonia: would close Baltic Sea if attacked — RND·DW",
 "21 Kyiv mourning; 700MW of 1,600MW needed — Reuters·SRN",
 "22 Bodies of 4 Syrian officers reach Damascus Fri — SANA·MEE",
 "23 Trump: Putin unlikely at Florida G20 14–15 Dec — AP·NY Post",
 "24 John Bolton sentencing Fri 09:30 EST; 5 yrs sought — Reuters·AP",
 "25 Japan weighs ¥70tn / $439bn 5-yr defence budget — Reuters·TU",
 "26 France to back Tesla assisted-driving approval in EU — Reuters·CB",
 "27 Six EU banks plan €500m+ defence funds — Reuters·Euronext",
 "28 Tesla assisted-driving upgrade, some China cars — Reuters·CNC",
 "29 Kioxia US listing, ¥2.2tn buyback — Reuters·Morningstar",
]
for i, line in enumerate(also):
    cx = 36 if i < 8 else 528
    cy = 830 + (i % 8) * 21
    d.text((cx, cy), line, font=R(12.5), fill=CREAM)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
