"""Raport Ads CasaDeco.ro - o pagină, branduit ePixel.

Datele sunt extrase din Google Ads și Meta Ads pentru perioada de mai jos.
Rulare: python3 raport_ads.py  ->  Raport-Ads-CasaDeco-30oct-26nov-2026.pdf
"""
import os

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DV", f"{FONT_DIR}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", f"{FONT_DIR}/DejaVuSans-Bold.ttf"))

# Branding ePixel - schimbă aici culorile / logo-ul
INK = HexColor("#0F172A")
ACCENT = HexColor("#2563EB")
MUTED = HexColor("#64748B")
LINE = HexColor("#E2E8F0")
SOFT = HexColor("#F1F5F9")
GOOD = HexColor("#15803D")
LOGO = os.path.join(os.path.dirname(__file__), "epixel-logo.png")  # opțional

CLIENT = "CasaDeco.ro"
PERIOD = "30 octombrie – 26 noiembrie 2026"
OUT = os.path.join(os.path.dirname(__file__), "Raport-Ads-CasaDeco-30oct-26nov-2026.pdf")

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
M = 16 * mm
c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle(f"Raport Ads {CLIENT} – {PERIOD}")
c.setAuthor("ePixel")

# ---------- header ----------
HEAD = 34 * mm
c.setFillColor(INK)
c.rect(0, H - HEAD, W, HEAD, stroke=0, fill=1)
if os.path.exists(LOGO):
    c.drawImage(LOGO, M, H - HEAD + 10 * mm, height=14 * mm, width=45 * mm,
                preserveAspectRatio=True, anchor="w", mask="auto")
else:
    c.setFillColor(white)
    c.setFont("DVB", 22)
    c.drawString(M, H - 19 * mm, "e")
    c.setFillColor(ACCENT)
    c.drawString(M + c.stringWidth("e", "DVB", 22), H - 19 * mm, "Pixel")
    c.setFillColor(HexColor("#94A3B8"))
    c.setFont("DV", 8)
    c.drawString(M, H - 25 * mm, "marketing digital & Shopify")
c.setFillColor(white)
c.setFont("DVB", 15)
c.drawRightString(W - M, H - 16 * mm, "Raport reclame online")
c.setFont("DV", 10)
c.setFillColor(HexColor("#CBD5E1"))
c.drawRightString(W - M, H - 22.5 * mm, f"{CLIENT}  ·  {PERIOD}")

y = H - HEAD - 12 * mm

# ---------- KPI ----------
t_cost = sum(p[1] for p in PLATFORMS)
t_rev = sum(p[2] for p in PLATFORMS)
t_ord = sum(p[3] for p in PLATFORMS)
kpis = [
    ("Bani investiți în reclame", lei(t_cost), INK),
    ("Vânzări generate", lei(t_rev), GOOD),
    ("ROAS", roas(t_rev, t_cost), ACCENT),
    ("Comenzi", num(t_ord), INK),
]
gap = 4 * mm
kw = (W - 2 * M - 3 * gap) / 4
kh = 25 * mm
for i, (label, value, col) in enumerate(kpis):
    x = M + i * (kw + gap)
    c.setFillColor(SOFT)
    c.roundRect(x, y - kh, kw, kh, 3 * mm, stroke=0, fill=1)
    c.setFillColor(MUTED)
    c.setFont("DV", 8)
    c.drawString(x + 4 * mm, y - 8 * mm, label)
    c.setFillColor(col)
    c.setFont("DVB", 16)
    c.drawString(x + 4 * mm, y - 18 * mm, value)
y -= kh + 7 * mm

# fraza-cheie
ratio = f"{t_rev / t_cost:.1f}".replace(".", ",")
c.setFillColor(ACCENT)
c.rect(M, y - 13 * mm, 1.2 * mm, 13 * mm, stroke=0, fill=1)
c.setFillColor(INK)
c.setFont("DVB", 11)
c.drawString(M + 5 * mm, y - 5 * mm,
             f"Pentru fiecare 1 leu investit în reclame s-au întors {ratio} lei în vânzări.")
c.setFillColor(MUTED)
c.setFont("DV", 9)
c.drawString(M + 5 * mm, y - 11 * mm,
             f"O comandă a costat în medie {lei(t_cost / t_ord)} în reclame, "
             f"la o valoare medie a comenzii de {lei(t_rev / t_ord)}.")
y -= 13 * mm + 10 * mm


def table(y, title, headers, rows, widths, bold_last=False):
    c.setFillColor(INK)
    c.setFont("DVB", 11)
    c.drawString(M, y, title)
    y -= 6 * mm
    xs = [M]
    for w in widths:
        xs.append(xs[-1] + w)
    rh = 7.2 * mm
    c.setFillColor(INK)
    c.rect(M, y - rh, W - 2 * M, rh, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("DVB", 8)
    for i, h in enumerate(headers):
        if i == 0:
            c.drawString(xs[0] + 3 * mm, y - 4.8 * mm, h)
        else:
            c.drawRightString(xs[i + 1] - 3 * mm, y - 4.8 * mm, h)
    y -= rh
    for r, row in enumerate(rows):
        last = bold_last and r == len(rows) - 1
        if last:
            c.setFillColor(SOFT)
            c.rect(M, y - rh, W - 2 * M, rh, stroke=0, fill=1)
        c.setFont("DVB" if last else "DV", 8.5)
        c.setFillColor(INK)
        for i, cell in enumerate(row):
            if i == 0:
                c.drawString(xs[0] + 3 * mm, y - 4.8 * mm, cell)
            else:
                c.drawRightString(xs[i + 1] - 3 * mm, y - 4.8 * mm, cell)
        c.setStrokeColor(LINE)
        c.setLineWidth(0.5)
        c.line(M, y - rh, W - M, y - rh)
        y -= rh
    return y


TW = W - 2 * M
# ---------- pe platforme ----------
rows = [
    (n, lei(co), lei(rv), roas(rv, co), num(o), lei(co / o))
    for n, co, rv, o, _, _ in PLATFORMS
]
rows.append(("Total", lei(t_cost), lei(t_rev), roas(t_rev, t_cost), num(t_ord), lei(t_cost / t_ord)))
y = table(
    y, "Rezultate pe platforme",
    ["Platformă", "Cheltuit", "Vânzări", "ROAS", "Comenzi", "Cost / comandă"],
    rows, [TW * f for f in (0.32, 0.14, 0.16, 0.10, 0.11, 0.17)], bold_last=True,
)
y -= 10 * mm

# ---------- pe campanii ----------
rows = [
    (f"{p}  ·  {n}", lei(co), lei(rv) if rv else "–", roas(rv, co), num(o) if o else "–")
    for p, n, co, rv, o in CAMPAIGNS
]
y = table(
    y, "Rezultate pe campanii",
    ["Campanie", "Cheltuit", "Vânzări", "ROAS", "Comenzi"],
    rows, [TW * f for f in (0.49, 0.14, 0.16, 0.10, 0.11)],
)
y -= 10 * mm

# ---------- pe scurt ----------
g, m = PLATFORMS
c.setFillColor(INK)
c.setFont("DVB", 11)
c.drawString(M, y, "Pe scurt")
y -= 7 * mm
bullets = [
    f"Reclamele au pornit pe 30 octombrie și au adus {num(t_ord)} comenzi, adică {lei(t_rev)} vânzări.",
    f"Google Ads a generat {g[2] / t_rev * 100:.0f}% din vânzări; campaniile pe Baie și Uși aduc cele mai multe vânzări.",
    "Pe Meta, retargetingul (oameni care au văzut deja produsele) merge cel mai bine: ROAS 18,2x.",
    f"În total, reclamele au fost afișate de {num(g[5] + m[5])} ori și au adus {num(g[4] + m[4])} click-uri către site.",
]
c.setFont("DV", 9.5)
for b in bullets:
    c.setFillColor(ACCENT)
    c.circle(M + 1.5 * mm, y + 1.1 * mm, 0.9 * mm, stroke=0, fill=1)
    c.setFillColor(INK)
    c.drawString(M + 5 * mm, y, b)
    y -= 6.2 * mm

# ---------- footer ----------
c.setStrokeColor(LINE)
c.line(M, 24 * mm, W - M, 24 * mm)
c.setFillColor(MUTED)
c.setFont("DV", 7)
c.drawString(M, 19.5 * mm,
             "ROAS = vânzări generate / bani investiți. Cheltuieli fără TVA. Date raportate de Google Ads și Meta Ads.")
c.drawString(M, 16 * mm,
             "Aceeași comandă poate fi revendicată de ambele platforme, deci totalul poate fi ușor peste vânzările din magazin.")
c.setFillColor(INK)
c.setFont("DVB", 8)
c.drawString(M, 10 * mm, "ePixel")
c.setFont("DV", 8)
c.setFillColor(MUTED)
c.drawString(M + c.stringWidth("ePixel ", "DVB", 8) + 1 * mm, 10 * mm, "·  epixel.ro")
c.drawRightString(W - M, 10 * mm, "Raport generat pe 27 noiembrie 2026")

c.save()
print(OUT)
