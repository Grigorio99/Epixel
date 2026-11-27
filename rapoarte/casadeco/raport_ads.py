"""Raport Ads CasaDeco.ro - o pagină, în identitatea epixel.ro.

Datele sunt extrase din Google Ads și Meta Ads pentru perioada de mai jos.
Brandingul din ../brand e luat de pe epixel.ro: logo oficial, fundalul din hero,
Bricolage Grotesque (titluri) + Inter (text), albastru #007AFF, griuri zinc.
Rulare: python3 raport_ads.py  ->  Raport-Ads-CasaDeco-30oct-26nov-2026.pdf
"""
import os

from reportlab.lib.colors import Color, HexColor, black, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(HERE, "..", "brand")
pdfmetrics.registerFont(TTFont("H", os.path.join(BRAND, "BricolageGrotesque-600.ttf")))
pdfmetrics.registerFont(TTFont("R", os.path.join(BRAND, "Inter-400.ttf")))
pdfmetrics.registerFont(TTFont("M", os.path.join(BRAND, "Inter-500.ttf")))
pdfmetrics.registerFont(TTFont("SB", os.path.join(BRAND, "Inter-600.ttf")))
LOGO = os.path.join(BRAND, "epixel-logo.png")
HERO = os.path.join(BRAND, "hero-bg.jpg")
LOGO_RATIO = 1000 / 300

# Paleta epixel.ro
BLUE = HexColor("#007AFF")
INDIGO = HexColor("#312ECB")
TEXT = HexColor("#52525B")   # gray-6, textul de pe site
MUTED = HexColor("#71717A")  # gray-5
G1 = HexColor("#F4F4F5")
G2 = HexColor("#E4E4E7")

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
TAG = {"Google": BLUE, "Meta": INDIGO}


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
R = 4 * mm
c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle(f"Raport Ads {CLIENT} – {PERIOD}")
c.setAuthor("Epixel")


def box(x, top, w, h, fill, stroke=None, r=R):
    c.setFillColor(fill)
    if stroke:
        c.setStrokeColor(stroke)
        c.setLineWidth(0.8)
    c.roundRect(x, top - h, w, h, r, stroke=1 if stroke else 0, fill=1)


def pill(x, base, text, fg, bg, font="SB", size=7.2, padx=2.6 * mm, h=4.6 * mm):
    w = c.stringWidth(text, font, size) + 2 * padx
    c.setFillColor(bg)
    c.roundRect(x, base - 1.45 * mm, w, h, h / 2, stroke=0, fill=1)
    c.setFillColor(fg)
    c.setFont(font, size)
    c.drawString(x + padx, base, text)
    return w


# ---------- antet ----------
LH = 8.5 * mm
c.drawImage(LOGO, M, H - 11 * mm - LH, height=LH, width=LH * LOGO_RATIO, mask="auto")
c.setFillColor(MUTED)
c.setFont("M", 8.5)
c.drawRightString(W - M, H - 16.6 * mm, "Raport de performanță  ·  Google Ads și Meta Ads")

# ---------- hero (fundalul de pe epixel.ro) ----------
top = H - 25 * mm
HH = 43 * mm
c.saveState()
p = c.beginPath()
p.roundRect(M, top - HH, TW, HH, 5 * mm)
c.clipPath(p, stroke=0, fill=0)
c.drawImage(HERO, M, top - HH, width=TW, height=TW * 560 / 2000 if TW * 560 / 2000 >= HH else HH)
c.restoreState()
pill(M + 9 * mm, top - 13 * mm, f"{CLIENT}   ·   {PERIOD}", white, Color(1, 1, 1, alpha=0.16),
     font="M", size=8.2, padx=3.4 * mm, h=6 * mm)
c.setFillColor(white)
c.setFont("H", 29)
c.drawString(M + 9 * mm, top - 29 * mm, "Raport reclame online")
c.setFillColor(Color(1, 1, 1, alpha=0.78))
c.setFont("R", 9.5)
c.drawString(M + 9 * mm, top - 36 * mm, "Cât s-a investit, cât s-a vândut și ce a mers cel mai bine.")
y = top - HH - 5 * mm

# ---------- KPI ----------
t_cost = sum(p[1] for p in PLATFORMS)
t_rev = sum(p[2] for p in PLATFORMS)
t_ord = sum(p[3] for p in PLATFORMS)
kpis = [
    ("Bani investiți în reclame", lei(t_cost), black),
    ("Vânzări generate", lei(t_rev), black),
    ("ROAS", roas(t_rev, t_cost), BLUE),
    ("Comenzi", num(t_ord), black),
]
gap = 3.5 * mm
kw = (TW - 3 * gap) / 4
kh = 23 * mm
for i, (label, value, col) in enumerate(kpis):
    x = M + i * (kw + gap)
    box(x, y, kw, kh, G1)
    c.setFillColor(TEXT)
    c.setFont("R", 8.2)
    c.drawString(x + 5 * mm, y - 8 * mm, label)
    c.setFillColor(col)
    c.setFont("H", 19)
    c.drawString(x + 5 * mm, y - 17.5 * mm, value)
y -= kh + gap

# ---------- fraza-cheie (negru, ca butoanele de pe site) ----------
ratio = f"{t_rev / t_cost:.1f}".replace(".", ",")
sh = 16.5 * mm
box(M, y, TW, sh, black)
c.setFillColor(white)
c.setFont("H", 12.5)
c.drawString(M + 6 * mm, y - 7 * mm,
             f"Pentru fiecare 1 leu investit în reclame s-au întors {ratio} lei în vânzări.")
c.setFillColor(Color(1, 1, 1, alpha=0.7))
c.setFont("R", 8.8)
c.drawString(M + 6 * mm, y - 12.3 * mm,
             f"O comandă a costat în medie {lei(t_cost / t_ord)} în reclame, "
             f"la o valoare medie a comenzii de {lei(t_rev / t_ord)}.")
y -= sh + 9 * mm


def table(y, title, headers, rows, fracs, bold_last=False, tags=None):
    c.setFillColor(black)
    c.setFont("H", 13.5)
    c.drawString(M, y, title)
    y -= 4.2 * mm
    rh = 6.7 * mm
    h = rh * (len(rows) + 1)
    box(M, y, TW, h, white, stroke=G2)
    xs = [M]
    for f in fracs:
        xs.append(xs[-1] + TW * f)
    pad = 5 * mm
    c.setFillColor(MUTED)
    c.setFont("M", 7.6)
    c.drawString(xs[0] + pad, y - 4.4 * mm, headers[0])
    for i, hd in enumerate(headers[1:], 1):
        c.drawRightString(xs[i + 1] - pad, y - 4.4 * mm, hd)
    y -= rh
    for r, row in enumerate(rows):
        last = bold_last and r == len(rows) - 1
        c.setStrokeColor(G2)
        c.setLineWidth(0.6)
        c.line(M, y, M + TW, y)
        base = y - 4.4 * mm
        x0 = xs[0] + pad
        if tags:
            t = tags[r]
            col = TAG[t]
            pill(x0, base + 0.1 * mm, t, col, Color(col.red, col.green, col.blue, alpha=0.11))
            x0 += 15.5 * mm
        c.setFont("SB" if last else "R", 8.8)
        c.setFillColor(black if last else HexColor("#27272A"))
        c.drawString(x0, base, row[0])
        for i, cell in enumerate(row[1:], 1):
            c.drawRightString(xs[i + 1] - pad, base, cell)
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
y -= 9 * mm

# ---------- pe campanii ----------
rows = [
    (n, lei(co), lei(rv) if rv else "–", roas(rv, co), num(o) if o else "–")
    for _, n, co, rv, o in CAMPAIGNS
]
y = table(
    y, "Rezultate pe campanii",
    ["Campanie", "Cheltuit", "Vânzări", "ROAS", "Comenzi"],
    rows, (0.49, 0.14, 0.16, 0.10, 0.11), tags=[cp[0] for cp in CAMPAIGNS],
)
y -= 5 * mm

# ---------- pe scurt ----------
g, m = PLATFORMS
bullets = [
    f"Reclamele au pornit pe 30 octombrie și au adus {num(t_ord)} comenzi, adică {lei(t_rev)} vânzări.",
    f"Google Ads a generat {g[2] / t_rev * 100:.0f}% din vânzări; campaniile pe Baie și Uși aduc cele mai multe vânzări.",
    "Pe Meta, retargetingul (oameni care au văzut deja produsele) merge cel mai bine: ROAS 18,2x.",
    f"În total, reclamele au fost afișate de {num(g[5] + m[5])} ori și au adus {num(g[4] + m[4])} click-uri către site.",
]
bh = 5.5 * mm
ch = 14.5 * mm + bh * len(bullets)
box(M, y, TW, ch, G1)
c.setFillColor(black)
c.setFont("H", 13.5)
c.drawString(M + 6 * mm, y - 8.5 * mm, "Pe scurt")
by = y - 15.5 * mm
for b in bullets:
    c.setFillColor(BLUE)
    c.circle(M + 7.2 * mm, by + 1.05 * mm, 0.85 * mm, stroke=0, fill=1)
    c.setFillColor(HexColor("#27272A"))
    c.setFont("R", 9)
    c.drawString(M + 11 * mm, by, b)
    by -= bh

# ---------- subsol ----------
c.setFillColor(MUTED)
c.setFont("R", 6.6)
c.drawString(M, 19.4 * mm,
             "ROAS = vânzări generate / bani investiți. Cheltuieli fără TVA. Date raportate de Google Ads și Meta Ads. "
             "Aceeași comandă poate fi revendicată")
c.drawString(M, 16.6 * mm, "de ambele platforme, deci totalul poate fi ușor peste vânzările din magazin.")
c.setStrokeColor(G2)
c.setLineWidth(0.6)
c.line(M, 14.5 * mm, W - M, 14.5 * mm)
FH = 5.6 * mm
c.drawImage(LOGO, M, 6 * mm, height=FH, width=FH * LOGO_RATIO, mask="auto")
c.setFont("R", 7.6)
c.drawRightString(W - M, 7.9 * mm, "Epixel Design SRL  |  contact@epixel.ro  |  +40 747 487 699  |  epixel.ro")

c.save()
print(OUT)
