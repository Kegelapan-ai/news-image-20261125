"""Draw the front page for 25 November 2026 as a 1024x1024 PNG.

A newspaper front page: masthead, one lead story with a drawn scene,
four stories in two rows of two, a bottom strip story, and a footer
ticker. Everything is drawn with Pillow shapes and text; no outside
images, no network, no randomness, so the output is deterministic.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "image.png"

PAPER = (247, 243, 234)
INK = (22, 22, 22)
MUTED = (96, 92, 84)
RED = (163, 18, 18)
NAVY = (28, 47, 87)
GREEN = (27, 120, 70)
ORANGE = (198, 88, 20)
RULE = (180, 172, 156)
SKY = (214, 228, 240)
SEA = (36, 68, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width, word by word."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt_path, size, width):
    """Largest font size at or below `size` that fits `text` in width."""
    while size > 10:
        fnt = font(fnt_path, size)
        if draw.textlength(text, font=fnt) <= width:
            return fnt
        size -= 1
    return font(fnt_path, size)


def para(draw, text, fnt, x, y, width, leading):
    """Draw wrapped paragraph; return y just below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def kicker(draw, text, x, y, size=19):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=RED)
    return y + size + 8


def headline(draw, text, fnt_path, size, x, y, width, leading):
    """Draw a headline wrapped to width; return y below it."""
    fnt = font(fnt_path, size)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def rule(draw, x0, x1, y, width=1, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def vrule(draw, x, y0, y1, width=1, color=RULE):
    draw.line([(x, y0), (x, y1)], fill=color, width=width)


def draw_containers(draw, x, y, w, h):
    """Stacked shipping containers for the tariffs lead."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    cols = (RED, NAVY, GREEN, ORANGE)
    for i, col in enumerate(cols):
        cx = x + 14 + i * 72
        cy = y + h - 62 - (i % 2) * 44
        draw.rectangle([cx, cy, cx + 64, cy + 40], fill=col)
        for lx in range(cx + 10, cx + 60, 12):
            draw.line([(lx, cy + 4), (lx, cy + 36)], fill=(255, 255, 255), width=2)
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=SEA)
    d_text = "14 ECONOMIES"
    draw.text((x + 8, y + 6), d_text, font=font(SANS_B, 15), fill=NAVY)


def draw_rocket(draw, x, y, w, h):
    """Rocket rising to a station for Shenzhou-24."""
    draw.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
    for sx, sy in ((x + 40, y + 14), (x + 150, y + 30), (x + 260, y + 12),
                   (x + 90, y + 48), (x + 210, y + 52)):
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    cx = x + w // 2
    draw.polygon([(cx, y + 2), (cx - 20, y + 16), (cx + 20, y + 16)], fill=RED)
    draw.rectangle([cx - 20, y + 16, cx + 20, y + h - 14], fill=(240, 240, 240))
    draw.ellipse([cx - 9, y + 20, cx + 9, y + 34], fill=NAVY)
    draw.polygon([(cx - 20, y + h - 14), (cx - 38, y + h - 4),
                  (cx - 20, y + h - 8)], fill=ORANGE)
    draw.polygon([(cx + 20, y + h - 14), (cx + 38, y + h - 4),
                  (cx + 20, y + h - 8)], fill=ORANGE)
    draw.polygon([(cx - 10, y + h - 12), (cx + 10, y + h - 12),
                  (cx + 20, y + h), (cx - 20, y + h)], fill=(240, 190, 60))


def draw_scales(draw, x, y, w, h):
    """Court scales for the Netanyahu case."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    cx = x + w // 2
    draw.line([(cx, y + 8), (cx, y + h - 14)], fill=INK, width=4)
    draw.line([(cx - 52, y + 14), (cx + 52, y + 14)], fill=INK, width=4)
    for sx in (cx - 52, cx + 52):
        draw.line([(sx, y + 14), (sx, y + 34)], fill=INK, width=2)
        draw.arc([sx - 22, y + 30, sx + 22, y + 52], 0, 180, fill=INK, width=3)
    draw.rectangle([cx - 34, y + h - 14, cx + 34, y + h - 8], fill=INK)


def draw_flame(draw, x, y, w, h):
    """Flames over a road for the Cairo tanker fire."""
    draw.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(150, 140, 124))
    cx = x + w // 2
    draw.polygon([(cx - 52, y + int(h * 0.65)), (cx - 18, y + int(h * 0.08)),
                  (cx + 6, y + int(h * 0.48)), (cx + 26, y + int(h * 0.12)),
                  (cx + 52, y + int(h * 0.65))], fill=ORANGE)
    draw.polygon([(cx - 22, y + int(h * 0.65)), (cx - 4, y + int(h * 0.32)),
                  (cx + 20, y + int(h * 0.65))], fill=(240, 190, 60))
    for bx in (x + 18, x + w - 52):
        draw.rectangle([bx, y + int(h * 0.72), bx + 34, y + int(h * 0.88)],
                       fill=NAVY)


def draw_plane(draw, x, y, w, h):
    """Plane crossed out for Poland's no-fly zone."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    cx, cy = x + w // 2, y + h // 2
    draw.polygon([(cx - 44, cy), (cx + 44, cy + 5), (cx + 44, cy - 5)],
                 fill=NAVY)
    draw.polygon([(cx - 6, cy - 20), (cx + 10, cy - 20), (cx + 4, cy)],
                 fill=NAVY)
    draw.polygon([(cx - 18, cy + 3), (cx - 4, cy + 18), (cx + 2, cy + 3)],
                 fill=NAVY)
    draw.ellipse([cx - 48, cy - 24, cx + 48, cy + 24], outline=RED, width=4)
    draw.line([(cx - 34, cy + 17), (cx + 34, cy - 17)], fill=RED, width=4)


def draw_burst(draw, cx, cy, r):
    """Small blast starburst for the bottom strip."""
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=ORANGE)


def story(draw, x, y, w, kick, head, body, art=None, art_h=52):
    """One story: kicker, headline, body, art below; return bottom y."""
    y = kicker(draw, kick, x, y)
    y = headline(draw, head, SERIF_B, 27, x, y, w, 32) + 6
    y = para(draw, body, font(SANS, 18), x, y, w, 22)
    if art is not None:
        art(draw, x, y + 4, w, art_h)
        return y + 4 + art_h
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 36
    RX = W - MX
    col_w = (RX - MX - 28) // 2
    mid_x = MX + col_w + 14

    # ---- masthead ----
    rule(d, MX, RX, 26, 2, INK)
    title_f = fit(d, "THE DAY IN THE WORLD", SERIF_B, 62, RX - MX)
    tw = d.textlength("THE DAY IN THE WORLD", font=title_f)
    d.text(((W - tw) / 2, 38), "THE DAY IN THE WORLD", font=title_f,
           fill=INK)
    date_f = font(SANS_B, 21)
    dateline = "WEDNESDAY, 25 NOVEMBER 2026  ·  THE WORLD IN ONE PAGE"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 116), dateline, font=date_f, fill=RED)
    rule(d, MX, RX, 146, 3, INK)
    rule(d, MX, RX, 152, 1, INK)

    # ---- lead story: US tariffs ----
    y = 168
    y = kicker(d, "LEAD  ·  TRADE / WASHINGTON", MX, y, 19)
    y = headline(d, "US PROPOSES NEW TARIFFS ON 14 ECONOMIES",
                 SERIF_B, 36, MX, y, 600, 44) + 6
    lead_body = ("The Trump administration proposes new tariffs on 14 "
                 "major trading partners to fight excess factory "
                 "capacity. China faces the highest rates — 20% more, "
                 "on top of earlier duties.")
    y = para(d, lead_body, font(SANS, 20), MX, y, 600, 26)
    draw_containers(d, 668, 168, 320, 208)
    d.text((668, 382), "SHIPPING CONTAINERS: THE NEW TRADE WAR",
           font=font(SANS, 15), fill=MUTED)
    rule(d, MX, RX, 408, 1)

    # ---- row 2: space + Israel ----
    y2 = 424
    end_l = story(d, MX, y2, col_w, "SPACE  ·  CHINA",
                  "FIRST FOREIGN ASTRONAUT REACHES TIANGONG",
                  "Shenzhou-24 docks at China's Tiangong station, "
                  "carrying Pakistan's Muhammad Zeeshan Ali — the first "
                  "foreigner ever to board it.",
                  art=draw_rocket)
    end_r = story(d, MX + col_w + 28, y2, col_w, "ISRAEL",
                  "JUDGES URGE DROPPING KEY NETANYAHU CASE",
                  "Judges in Jerusalem recommend prosecutors drop the "
                  "most serious of three corruption cases against the "
                  "caretaker prime minister.",
                  art=draw_scales)
    vrule(d, mid_x, y2, max(end_l, end_r))
    rule(d, MX, RX, 652, 1)

    # ---- row 3: Egypt + Poland ----
    y3 = 668
    end_l = story(d, MX, y3, col_w, "EGYPT",
                  "AT LEAST 30 KILLED IN CAIRO TANKER FIRE",
                  "A fuel vehicle overturns and catches fire on the "
                  "Cairo ring road. At least 30 are killed, 25 injured; "
                  "27 vehicles burn.",
                  art=draw_flame)
    end_r = story(d, MX + col_w + 28, y3, col_w, "POLAND / UKRAINE",
                  "POLAND TO SET UP NO-FLY ZONE AT BORDER",
                  "Poland says it will soon create a no-fly zone near "
                  "its Ukrainian border after airspace incursions it "
                  "blames on Russia.",
                  art=draw_plane)
    vrule(d, mid_x, y3, max(end_l, end_r))
    rule(d, MX, RX, 896, 1)

    # ---- bottom strip: Middle East ----
    y4 = 910
    draw_burst(d, MX + 18, y4 + 12, 18)
    strip_head = "MIDDLE EAST  ·  US TELLS CITIZENS TO LEAVE IRAN"
    d.text((MX + 46, y4), strip_head, font=font(SERIF_B, 23), fill=INK)
    d.text((MX + 46, y4 + 30),
           "After attacks in Bahrain and Kuwait, and a Houthi strike on "
           "a Riyadh tower that wounded 11.",
           font=font(SANS, 17), fill=INK)
    rule(d, MX, RX, 962, 1)

    # ---- footer ticker ----
    tick_f = font(SANS_B, 15)
    d.text((MX, 970),
           "ALSO TODAY:  Bangladesh raises garment wage 36% to 17,000 "
           "takas  ·  Dozens trapped in flooded",
           font=tick_f, fill=NAVY)
    d.text((MX, 989),
           "Indonesian gold mine  ·  Leaked data: at least 490,334 "
           "Russian soldiers dead in Ukraine",
           font=tick_f, fill=NAVY)
    d.text((MX, 1007), "Sources: Reuters · Xinhua · Daily Summary · BBC",
           font=font(SANS, 12), fill=MUTED)

    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
