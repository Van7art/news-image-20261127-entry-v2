#!/usr/bin/env python3
"""Render three 1024x1024 variants summing up the world news of
Friday 27 November 2026. Deterministic: no network, no clock, no
randomness, no timestamps in the output.

Usage:
    python3 gen.py [vA|vB|vC|all] [outdir]

Every block of text is measured before it is drawn; if any line would
run past its box the script stops with an error instead of writing a
clipped image.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
DATE = "Friday 27 November 2026"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; every returned line fits inside max_w."""
    out = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if d.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = word
        if cur:
            out.append(cur)
    return out


def fit_check(d, lines, fnt, x, max_w, label):
    """Fail loudly if a line is wider than its box."""
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        if w > max_w:
            raise SystemExit("OVERFLOW in %s: %r is %.0fpx > %.0fpx"
                             % (label, ln, w, max_w))


def text_block(d, x, y, lines, fnt, fill, leading=None):
    """Draw lines top-left anchored; return the y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hrule(d, x0, y, x1, colour, width=2):
    d.line([(x0, y), (x1, y)], fill=colour, width=width)


# ------------------------------------------------------------------ the news
# Fifteen stories from the 27 November 2026 news cycle (see NOTES.md).
LEAD_HEAD = "EU LEADERS DEADLOCKED OVER BUDGET AND UKRAINE CASH"
LEAD_SUM = ("As their Brussels summit ends on Friday, EU leaders are split "
            "over a near \u20ac1.6 trillion budget for 2028-2034 and a "
            "\u20ac45bn loan for Ukraine in 2027, repaid only when Russia "
            "pays reparations. No deal is expected before 17-18 December.")

# (headline, summary) — the first twelve fill the broadsheet grid.
STORIES = [
    ("TARIFF FALLOUT SPREADS",
     "China reserves the right to retaliate; India warns 500,000 jobs at risk."),
    ("BANGKOK REFINERY BLAST HURTS NINE",
     "Explosion at Bangchak plant injures nine, three critical; all output halted."),
    ("KIM VOWS MORE NUCLEAR WEAPONS",
     "Kim orders wider tactical nuclear deployment; denial of status 'is war'."),
    ("TWO ITALIANS KILLED IN KUWAIT DRONE ATTACK",
     "Technicians die in a drone strike Kuwait blames on Iran; Tehran denies it."),
    ("GAZA STRIKES KILL HAMAS OFFICIALS",
     "Israeli strikes kill a Hamas security official, his wife and six others."),
    ("THANKSGIVING STORMS SNARL US TRAVEL",
     "1,000+ flights cancelled or delayed; 800,000 left in the dark."),
    ("BLACK FRIDAY OPENS SHOPPING SEASON",
     "The biggest shopping day of the year; US markets close early at 1pm."),
    ("NEW ZEALAND FINAL ELECTION COUNT DUE",
     "Final results decide if the coalition keeps its slim 67-of-131 majority."),
    ("UK NET MIGRATION LOWEST SINCE 1997",
     "Net migration falls to 77,000 in the year to June, the lowest this century."),
    ("CANADA COURT RULES ON QUEBEC BILL 21",
     "Supreme Court decides on Quebec's secularism law on Friday morning."),
    ("DEPARDIEU TO STAND TRIAL OVER RAPE CLAIM",
     "French court orders the actor to stand trial over an alleged 2018 rape."),
    ("SPACEX GETS NOD FOR A MILLION SATELLITES",
     "US regulators approve Musk's Starmind plan for AI data satellites."),
]

FOOTER_ITEMS = [
    "Chess title: rest day after three draws, level 1.5-1.5",
    "Cairo tanker blaze kills 31 on a busy highway",
]


# ---------------------------------------------------------------- variant A
def variant_a(path):
    """Broadsheet front page: masthead, lead story, 3x4 grid, footer."""
    img = Image.new("RGB", (W, H), (250, 248, 240))
    d = ImageDraw.Draw(img)
    ink = (18, 18, 18)
    red = (178, 34, 34)
    grey = (90, 88, 82)
    hair = (200, 196, 186)

    # Masthead.
    d.text((512, 16), "THE WORLD", font=F(SERIF_B, 96), fill=ink, anchor="ma")
    hrule(d, 40, 138, 984, ink, 4)
    d.text((40, 150), DATE, font=F(SANS_B, 30), fill=red)
    d.text((984, 150), "No. 331  |  $100 PRIZE EDITION",
           font=F(SANS_B, 22), fill=grey, anchor="ra")
    hrule(d, 40, 196, 984, ink, 2)

    # Lead story.
    y = 212
    d.text((40, y), "LEAD STORY", font=F(SANS_B, 22), fill=red)
    y += 34
    head_f = F(SERIF_B, 46)
    lead_lines = wrap(d, LEAD_HEAD, head_f, 944)
    fit_check(d, lead_lines, head_f, 40, 944, "vA lead headline")
    y = text_block(d, 40, y, lead_lines, head_f, ink, 58)
    sum_f = F(SANS, 26)
    sum_lines = wrap(d, LEAD_SUM, sum_f, 944)
    fit_check(d, sum_lines, sum_f, 40, 944, "vA lead summary")
    y = text_block(d, 40, y, sum_lines, sum_f, ink, 34)
    hrule(d, 40, y + 14, 984, ink, 2)

    # Story grid: 3 columns x 4 rows.
    top = y + 32
    col_w, gap, row_h = 300, 22, 104
    head_f = F(SANS_B, 20)
    body_f = F(SANS, 16)
    for i, (head, summ) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = 40 + col * (col_w + gap)
        yy = top + row * row_h
        head_lines = wrap(d, head, head_f, col_w)[:3]
        fit_check(d, head_lines, head_f, x, col_w, "vA grid headline %d" % i)
        text_block(d, x, yy, head_lines, head_f, ink, 24)
        body_y = yy + 24 * len(head_lines) + 4
        body_lines = wrap(d, summ, body_f, col_w)[:2]
        fit_check(d, body_lines, body_f, x, col_w, "vA grid body %d" % i)
        text_block(d, x, body_y, body_lines, body_f, grey, 19)
        if col < 2:
            d.line([(x + col_w + 10, yy), (x + col_w + 10, yy + row_h - 18)],
                   fill=hair, width=1)

    # Footer: the two stories that did not fit the grid.
    fy = top + 4 * row_h + 12
    foot_f = F(SANS_B, 19)
    footer = "ALSO:  " + "  |  ".join(FOOTER_ITEMS)
    foot_lines = wrap(d, footer, foot_f, 944)
    fit_check(d, foot_lines, foot_f, 40, 944, "vA footer")
    text_block(d, 40, fy, foot_lines, foot_f, red, 24)
    if fy + 24 * len(foot_lines) > H - 8:
        raise SystemExit("OVERFLOW in vA footer: runs past the page")
    img.save(path)
    return path


# ---------------------------------------------------------------- variant B
def variant_b(path):
    """Poster grid: six colour-coded panels on navy, plus an ALSO strip."""
    navy = (13, 27, 62)
    img = Image.new("RGB", (W, H), navy)
    d = ImageDraw.Draw(img)
    white = (245, 245, 240)
    gold = (255, 193, 60)
    sky = (120, 180, 255)
    red = (255, 99, 71)
    teal = (64, 224, 180)
    purple = (196, 141, 255)
    orange = (255, 150, 60)
    muted = (205, 212, 228)

    d.rectangle([0, 0, W, 190], fill=(9, 18, 44))
    d.text((512, 22), "THE WORLD IN ONE DAY", font=F(SANS_B, 44),
           fill=gold, anchor="ma")
    d.text((512, 84), DATE, font=F(SERIF, 56), fill=white, anchor="ma")
    d.text((512, 152), "12 STORIES  |  ONE IMAGE", font=F(SANS_B, 24),
           fill=sky, anchor="ma")

    panels = [
        ("EU", "EU deadlocked: budget, Ukraine",
         "Summit ends Friday\nwith no deal on the\n\u20ac45bn loan, \u20ac1.6tn budget.", gold),
        ("TRADE", "Tariff fallout spreads",
         "China reserves the right to\nretaliate; India warns\n500,000 jobs are at risk.", red),
        ("FIRE", "Bangkok refinery blast hurts nine",
         "Explosion at Bangchak\nplant; three in critical\ncondition; output halted.", orange),
        ("NUKES", "Kim vows more nuclear weapons",
         "Wider tactical deployment\nordered; denial of status\n'is a declaration of war'.", sky),
        ("STRIKE", "Two Italians killed in Kuwait",
         "Kuwait blames Iran for the\nstrike; Tehran denies\nany role.", teal),
        ("TRAVEL", "Thanksgiving storms hit US",
         "1,000+ flights cancelled or\ndelayed; Macy's parade\nmoves to Saturday.", purple),
    ]
    pw, ph = 300, 252
    gx, gy = 40, 216
    gapx, gapy = 22, 22
    for i, (tag, head, body, col) in enumerate(panels):
        col_i, row = i % 3, i // 3
        x = gx + col_i * (pw + gapx)
        y = gy + row * (ph + gapy)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=18,
                            fill=(24, 42, 84), outline=col, width=4)
        d.rectangle([x + 18, y + 18, x + 66, y + 66], fill=col)
        d.text((x + 42, y + 42), tag[0], font=F(SANS_B, 30),
               fill=navy, anchor="mm")
        d.text((x + 82, y + 20), tag, font=F(SANS_B, 22), fill=col)
        yy = y + 78
        head_f = F(SANS_B, 25)
        head_lines = wrap(d, head, head_f, pw - 36)
        if len(head_lines) > 2:
            raise SystemExit("OVERFLOW in vB panel %d headline: %r needs %d lines"
                             % (i, head, len(head_lines)))
        fit_check(d, head_lines, head_f, x + 18, pw - 36,
                  "vB panel %d headline" % i)
        for ln in head_lines:
            d.text((x + 18, yy), ln, font=head_f, fill=white)
            yy += 31
        yy += 6
        body_f = F(SANS, 19)
        for ln in body.split("\n"):
            if d.textlength(ln, font=body_f) > pw - 36:
                raise SystemExit("OVERFLOW in vB panel %d body" % i)
            d.text((x + 18, yy), ln, font=body_f, fill=muted)
            yy += 24
        if yy > y + ph - 8:
            raise SystemExit("OVERFLOW in vB panel %d: body runs past panel"
                             % i)

    y = gy + 2 * (ph + gapy) + 8
    d.text((40, y), "ALSO TODAY", font=F(SANS_B, 22), fill=gold)
    y += 34
    extra = [
        "Gaza strikes kill Hamas officials",
        "Black Friday opens shopping season",
        "NZ final election count due Friday",
        "UK net migration lowest since 1997",
        "Canada court rules on Quebec Bill 21",
        "Depardieu to stand trial  |  SpaceX nod for a million satellites",
    ]
    for e in extra:
        line = "\u2022  " + e
        if d.textlength(line, font=F(SANS, 20)) > 944:
            raise SystemExit("OVERFLOW in vB ALSO strip: %r" % line)
        d.text((56, y), line, font=F(SANS, 20), fill=white)
        y += 28
    img.save(path)
    return path


# ---------------------------------------------------------------- variant C
def variant_c(path):
    """Globe poster: illustrated globe, lead banner, 8-item ticker."""
    img = Image.new("RGB", (W, H), (16, 24, 40))
    d = ImageDraw.Draw(img)
    white = (245, 245, 240)
    gold = (255, 193, 60)
    sky = (120, 180, 255)
    red = (255, 99, 71)

    cx, cy, r = 512, 330, 210
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 90, 160),
              outline=(140, 200, 255), width=5)
    # Stylised continents (fixed blobs, no randomness).
    for (x0, y0, x1, y1, g) in [
            (-150, -120, -30, -10, (74, 160, 90)),
            (-90, -40, 10, 60, (74, 160, 90)),
            (40, -90, 150, 10, (96, 190, 110)),
            (20, 60, 120, 140, (74, 160, 90)),
            (-170, 40, -90, 120, (96, 190, 110))]:
        d.ellipse([cx + x0, cy + y0, cx + x1, cy + y1], fill=g)
    # Summit stars circling the globe.
    for (ax, ay, bx, by) in [(140, 130, 330, 220), (884, 130, 694, 220),
                             (120, 480, 320, 400), (904, 480, 704, 400)]:
        d.line([(ax, ay), (bx, by)], fill=gold, width=7)
        d.polygon([(bx, by), (bx - 22, by - 4), (bx - 6, by + 20)],
                  fill=gold)
    # Orbiting satellite and stars.
    d.ellipse([cx + 235, cy - 235, cx + 285, cy - 185], fill=gold)
    d.rectangle([cx + 245, cy - 225, cx + 275, cy - 195], fill=white)
    for (sx, sy) in [(90, 90), (930, 80), (60, 300), (960, 300),
                     (200, 560), (830, 560), (512, 60)]:
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=white)

    d.rectangle([0, 560, W, 700], fill=(9, 18, 44))
    d.text((512, 574), "EU DEADLOCKED ON BUDGET", font=F(SANS_B, 52),
           fill=gold, anchor="ma")
    d.text((512, 640), DATE, font=F(SERIF, 34), fill=white, anchor="ma")

    vc_sum = ("EU leaders end their Brussels summit split over a \u20ac1.6 "
              "trillion budget and a \u20ac45bn loan for Ukraine in 2027.")
    y = 716
    sum_f = F(SANS, 24)
    sum_lines = wrap(d, vc_sum, sum_f, 944)
    fit_check(d, sum_lines, sum_f, 40, 944, "vC summary")
    y = text_block(d, 40, y, sum_lines, sum_f, white, 32)

    y = 806
    hrule(d, 40, y, 984, gold, 3)
    y += 12
    tickers = [
        "Tariff fallout spreads; India warns 500,000 jobs at risk",
        "Bangkok refinery blast hurts nine; output halted",
        "Kim vows more nuclear weapons",
        "Two Italians killed in Kuwait drone attack",
        "Thanksgiving storms snarl US travel",
        "Black Friday opens shopping season",
        "UK net migration lowest since 1997",
        "Chess title: rest day after three draws",
    ]
    tick_f = F(SANS, 21)
    for t in tickers:
        line = "\u25b6  " + t
        if d.textlength(line, font=tick_f) > 944:
            raise SystemExit("OVERFLOW in vC ticker: %r" % line)
        d.text((56, y), line, font=tick_f, fill=white)
        y += 25
    img.save(path)
    return path


VARIANTS = {"vA": variant_a, "vB": variant_b, "vC": variant_c}


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    outdir = sys.argv[2] if len(sys.argv) > 2 else "."
    os.makedirs(outdir, exist_ok=True)
    if which == "all":
        for name, fn in VARIANTS.items():
            sub = os.path.join(outdir, name)
            os.makedirs(sub, exist_ok=True)
            fn(os.path.join(sub, "entry.png"))
            print("wrote", os.path.join(sub, "entry.png"))
    else:
        VARIANTS[which](os.path.join(outdir, "entry.png"))
        print("wrote", os.path.join(outdir, "entry.png"))


if __name__ == "__main__":
    main()
