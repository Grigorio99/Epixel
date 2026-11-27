"""Raport Ads CasaDeco.ro - o pagină, branding ePixel.

Datele sunt extrase din Google Ads și Meta Ads pentru perioada de mai jos.
Brandingul (logo, culori, font) e în ../brand și e același ca în brief-urile ePixel.
Rulare: python3 raport_ads.py  ->  Raport-Ads-CasaDeco-30oct-26nov-2026.pdf
"""
import os

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(HERE, "..", "brand")
for name, w in (("R", 400), ("SB", 600), ("XB", 800)):
    pdfmetrics.registerFont(TTFont(name, os.path.join(BRAND, f"BricolageGrotesque-{w}.ttf")))
LOGO = os.path.join(BRAND, "epixel-logo.png")
LOGO_ALB = os.path.join(BRAND, "epixel-logo-alb.png")
LOGO_RATIO = 400 / 120

# Paleta ePixel
BLUE = HexColor("#017AFF")
BLUE_DEEP = HexColor("#0057C2")
MAGENTA = HexColor("#E5007E")
INK = HexColor("#0D1B30")
SOFT = HexColor("#4A5A73")
PAPER = HexColor("#F4F7FB")
LINE = HexColor("#D9E3F0")
SEL = HexColor("#E8F2FF")

CLIENT = "CasaDeco.ro"
PERIOD = "30 octombrie – 26 noiembrie 2026"
OUT = os.path.join(HERE, "Raport-Ads-CasaDeco-30oct-26nov-2026.pdf")

# (nume, cheltuit, vânzări, comenzi, click-uri, afișări)
PLATFORMS = [
    ("Google Ads", 11194.06, 150664.98, 113, 10919, 402479),
    ("Meta Ads (Facebook + Instagram)", 6077.65, 88560.24, 47, 7380, 235582),
]
CAMPAIGNS = [
    ("Google", "Performance Max – Baie", 3349.26, 52589.54, 40),
    ("Google", "Performance Max – Uși", 3235.37, 50525.35, 36),
    ("Google", "Performance Max – Exclusiv CasaDeco", 2999.10, 35779.07, 31),
    ("Google", "Search – Categorii", 1338.03, 5801.90, 3),
    ("Google", "Search – Brand", 272.30, 5969.12, 3),
    ("Meta", "Catalog complet (public nou)", 4857.63, 68264.24, 35),
    ("Meta", "Retargeting (au văzut / au pus în coș)", 1113.91, 20296.00, 12),
    ("Meta", "Test mesaj Black Friday", 106.11, 0.0, 0),
]


def lei(v, dec=0):
    s = f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{s} lei"


def num(v):
    return f"{v:,.0f}".replace(",", ".")


def roas(rev, cost):
    return f"{rev / cost:.1f}x".replace(".", ",") if cost and rev else "–"


W, H = A4
M = 15 * mm
TW = W - 2 * M
c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle(f"Raport Ads {CLIENT} – {PERIOD}")
c.setAuthor("ePixel")


def diamond(x, y, s, fill, stroke=None):
    c.saveState()
    c.translate(x, y)
    c.rotate(45)
    c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke)
    c.roundRect(-s / 2, -s / 2, s, s, s * 0.14, stroke=1 if stroke else 0, fill=1)
    c.restoreState()


# ---------- fundal + hero ----------
c.setFillColor(PAPER)
c.rect(0, 0, W, H, stroke=0, fill=1)
HEAD = 57 * mm
c.setFillColor(BLUE)
c.rect(0, H - HEAD, W, HEAD, stroke=0, fill=1)
# motivul cu romburi din identitatea ePixel
c.saveState()
p = c.beginPath()
p.rect(0, H - HEAD, W, HEAD)
c.clipPath(p, stroke=0, fill=0)
step = 12 * mm
ghost = Color(1, 1, 1, alpha=0.13)
yy = H - HEAD - step
row = 0
while yy < H + step:
    xx = -step + (step / 2 if row % 2 else 0)
    while xx < W + step:
        diamond(xx, yy, 3.6 * mm, ghost)
        xx += step
    yy += step / 2
    row += 1
c.restoreState()

LH = 11 * mm
c.drawImage(LOGO_ALB, M, H - 9 * mm - LH, height=LH, width=LH * LOGO_RATIO, mask="auto")
c.setFillColor(white)
c.setFont("SB", 10.5)
c.drawRightString(W - M, H - 16 * mm, CLIENT)
c.setFont("XB", 34)
c.drawString(M, H - 37 * mm, "Raport reclame online")
# pastila cu perioada
c.setFont("SB", 10)
pw = c.stringWidth(PERIOD, "SB", 10) + 15 * mm
ph = 8.4 * mm
py = H - 50.5 * mm
c.setFillColor(white)
c.roundRect(M, py, pw, ph, ph / 2, stroke=0, fill=1)
diamond(M + 6 * mm, py + ph / 2, 2.9 * mm, MAGENTA)
c.setFillColor(INK)
c.drawString(M + 10.5 * mm, py + 2.9 * mm, PERIOD)

y = H - HEAD - 7 * mm


def card(x, top, w, h, fill=white):
    c.setFillColor(fill)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.9)
    c.roundRect(x, top - h, w, h, 3.2 * mm, stroke=1, fill=1)


# ---------- KPI ----------
t_cost = sum(p[1] for p in PLATFORMS)
t_rev = sum(p[2] for p in PLATFORMS)
t_ord = sum(p[3] for p in PLATFORMS)
kpis = [
    ("Bani investiți în reclame", lei(t_cost), INK),
    ("Vânzări generate", lei(t_rev), BLUE),
    ("ROAS", roas(t_rev, t_cost), BLUE),
    ("Comenzi", num(t_ord), INK),
]
gap = 3.5 * mm
kw = (TW - 3 * gap) / 4
kh = 24 * mm
for i, (label, value, col) in enumerate(kpis):
    x = M + i * (kw + gap)
    card(x, y, kw, kh)
    c.setFillColor(SOFT)
    c.setFont("R", 8.5)
    c.drawString(x + 4.5 * mm, y - 8 * mm, label)
    c.setFillColor(col)
    c.setFont("XB", 19)
    c.drawString(x + 4.5 * mm, y - 18 * mm, value)
y -= kh + gap

# fraza-cheie
ratio = f"{t_rev / t_cost:.1f}".replace(".", ",")
sh = 17 * mm
card(M, y, TW, sh, fill=SEL)
diamond(M + 7 * mm, y - sh / 2, 3.6 * mm, BLUE)
c.setFillColor(INK)
c.setFont("XB", 12.5)
c.drawString(M + 13 * mm, y - 7.2 * mm,
             f"Pentru fiecare 1 leu investit în reclame s-au întors {ratio} lei în vânzări.")
c.setFillColor(SOFT)
c.setFont("R", 9.2)
c.drawString(M + 13 * mm, y - 12.8 * mm,
             f"O comandă a costat în medie {lei(t_cost / t_ord)} în reclame, "
             f"la o valoare medie a comenzii de {lei(t_rev / t_ord)}.")
y -= sh + 8 * mm


def table(y, title, headers, rows, fracs, bold_last=False):
    c.setFillColor(INK)
    c.setFont("XB", 13)
    c.drawString(M, y, title)
    y -= 4.5 * mm
    rh = 7.1 * mm
    h = rh * (len(rows) + 1)
    card(M, y, TW, h)
    xs = [M]
    for f in fracs:
        xs.append(xs[-1] + TW * f)
    pad = 4.5 * mm

    def cells(row, yy):
        for i, cell in enumerate(row):
            if i == 0:
                c.drawString(xs[0] + pad, yy, cell)
            else:
                c.drawRightString(xs[i + 1] - pad, yy, cell)

    c.setFillColor(SOFT)
    c.setFont("SB", 8)
    cells(headers, y - 4.7 * mm)
    y -= rh
    for r, row in enumerate(rows):
        last = bold_last and r == len(rows) - 1
        c.setStrokeColor(LINE)
        c.setLineWidth(0.6)
        c.line(M, y, M + TW, y)
        if last:
            c.saveState()
            p = c.beginPath()
            p.roundRect(M, y - rh, TW, rh + 3.2 * mm, 3.2 * mm)
            c.clipPath(p, stroke=0, fill=0)
            c.setFillColor(SEL)
            c.rect(M + 0.4, y - rh + 0.4, TW - 0.8, rh - 0.4, stroke=0, fill=1)
            c.restoreState()
        c.setFont("XB" if last else "R", 9)
        c.setFillColor(INK)
        cells(row, y - 4.7 * mm)
        y -= rh
    return y


# ---------- pe platforme ----------
rows = [
    (n, lei(co), lei(rv), roas(rv, co), num(o), lei(co / o))
    for n, co, rv, o, _, _ in PLATFORMS
]
rows.append(("Total", lei(t_cost), lei(t_rev), roas(t_rev, t_cost), num(t_ord), lei(t_cost / t_ord)))
y = table(
    y, "Rezultate pe platforme",
    ["Platformă", "Cheltuit", "Vânzări", "ROAS", "Comenzi", "Cost / comandă"],
    rows, (0.32, 0.14, 0.16, 0.10, 0.11, 0.17), bold_last=True,
)
y -= 8 * mm

# ---------- pe campanii ----------
rows = [
    (f"{p}  ·  {n}", lei(co), lei(rv) if rv else "–", roas(rv, co), num(o) if o else "–")
    for p, n, co, rv, o in CAMPAIGNS
]
y = table(
    y, "Rezultate pe campanii",
    ["Campanie", "Cheltuit", "Vânzări", "ROAS", "Comenzi"],
    rows, (0.49, 0.14, 0.16, 0.10, 0.11),
)
y -= 8 * mm

# ---------- pe scurt ----------
g, m = PLATFORMS
c.setFillColor(INK)
c.setFont("XB", 13)
c.drawString(M, y, "Pe scurt")
y -= 7 * mm
bullets = [
    f"Reclamele au pornit pe 30 octombrie și au adus {num(t_ord)} comenzi, adică {lei(t_rev)} vânzări.",
    f"Google Ads a generat {g[2] / t_rev * 100:.0f}% din vânzări; campaniile pe Baie și Uși aduc cele mai multe vânzări.",
    "Pe Meta, retargetingul (oameni care au văzut deja produsele) merge cel mai bine: ROAS 18,2x.",
    f"În total, reclamele au fost afișate de {num(g[5] + m[5])} ori și au adus {num(g[4] + m[4])} click-uri către site.",
]
c.setFont("R", 9.8)
for b in bullets:
    diamond(M + 1.6 * mm, y + 1.2 * mm, 1.9 * mm, BLUE)
    c.setFillColor(INK)
    c.drawString(M + 5.5 * mm, y, b)
    y -= 5.9 * mm

# ---------- footer ----------
c.setStrokeColor(LINE)
c.setLineWidth(0.8)
c.line(M, 25.5 * mm, W - M, 25.5 * mm)
c.setFillColor(SOFT)
c.setFont("R", 7.2)
c.drawString(M, 21.3 * mm,
             "ROAS = vânzări generate / bani investiți. Cheltuieli fără TVA. Date raportate de Google Ads și Meta Ads.")
c.drawString(M, 17.8 * mm,
             "Aceeași comandă poate fi revendicată de ambele platforme, deci totalul poate fi ușor peste vânzările din magazin.")
FH = 7 * mm
c.drawImage(LOGO, M, 7.5 * mm, height=FH, width=FH * LOGO_RATIO, mask="auto")
c.setFont("R", 8)
c.drawRightString(W - M, 10 * mm, "Epixel Design SRL  ·  contact@epixel.ro  ·  epixel.ro")

c.save()
print(OUT)
