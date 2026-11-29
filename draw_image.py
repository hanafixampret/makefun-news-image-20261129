"""Draw the news-image-20261129 entry: one 1024x1024 newspaper front page
summing up Sunday 29 November 2026. Pure Pillow, no network, deterministic."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 233)
INK = (20, 33, 61)
RED = (193, 39, 45)
BLUE = (29, 78, 137)
GOLD = (214, 148, 16)
TEAL = (15, 118, 110)
GREY = (90, 88, 80)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, fnt, fill, spacing=6):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def card(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD,
                        outline=(210, 205, 190), width=2)
    d.rounded_rectangle([x, y, x + w, y + 8], radius=4, fill=accent)
    d.rectangle([x, y + 4, x + w, y + 8], fill=accent)


# ---------- masthead ----------
d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=font(SERIF, 56),
       fill=INK, anchor="ma")
d.rectangle([28, 96, W - 28, 134], fill=RED)
d.text((W // 2, 102), "SUNDAY  •  29 NOVEMBER 2026", font=font(SANSB, 28),
       fill=WHITE, anchor="ma")
d.line([28, 142, W - 28, 142], fill=INK, width=2)

# ---------- hero: Spain election ----------
hx, hy, hw, hh = 28, 152, 968, 208
card(hx, hy, hw, hh, RED)
d.text((hx + 24, hy + 22), "SPAIN  •  POLITICS  •  TOP STORY",
       font=font(SANSB, 19), fill=RED)
d.text((hx + 24, hy + 52), "Spain votes in snap election",
       font=font(SANSB, 38), fill=INK)
body = ("38.7 million voters choose a new Congress as polls put the "
        "conservative People's Party ahead of PM Sanchez's Socialists "
        "- with far-right Vox poised to decide who governs.")
text_block(hx + 24, hy + 104, wrap(body, font(SANS, 21), 600),
           font(SANS, 21), (40, 40, 40))
# ballot box illustration, right side
bx, by = 742, 172
d.rectangle([bx, by + 78, bx + 170, by + 168], fill=INK)
d.rectangle([bx, by + 78, bx + 170, by + 92], fill=(30, 48, 88))
d.rectangle([bx + 55, by + 70, bx + 115, by + 80], fill=INK)
d.rectangle([bx + 18, by + 6, bx + 82, by + 72], fill=WHITE,
            outline=INK, width=2)
d.line([bx + 30, by + 44, bx + 42, by + 58, bx + 70, by + 22],
       fill=(34, 139, 34), width=6)
d.rectangle([bx + 128, by + 6, bx + 130, by + 78], fill=INK)
d.rectangle([bx + 130, by + 6, bx + 196, by + 52], fill=(170, 21, 27))
d.rectangle([bx + 130, by + 18, bx + 196, by + 40], fill=(255, 196, 0))

# ---------- story cards ----------
def story_card(x, y, w, h, accent, kicker, headline, body, draw_icon):
    card(x, y, w, h, accent)
    draw_icon(x + 22, y + 44)
    tx = x + 112
    d.text((tx, y + 18), kicker, font=font(SANSB, 16), fill=accent)
    text_block(tx, y + 42, wrap(headline, font(SANSB, 24), w - 136),
               font(SANSB, 24), INK, spacing=2)
    text_block(tx, y + 104, wrap(body, font(SANS, 18), w - 136),
               font(SANS, 18), (55, 55, 55), spacing=3)


def icon_star(cx, cy):
    d.polygon([(cx + 32, cy), (cx + 64, cy + 56), (cx, cy + 56)],
              outline=BLUE, width=4)
    d.polygon([(cx + 32, cy + 56), (cx + 64, cy), (cx, cy)],
              outline=BLUE, width=4)


def icon_rocket(cx, cy):
    d.polygon([(cx + 32, cy), (cx + 48, cy + 30), (cx + 32, cy + 52),
               (cx + 16, cy + 30)], fill=RED)
    d.polygon([(cx + 22, cy + 52), (cx + 32, cy + 64), (cx + 42, cy + 52)],
              fill=GOLD)
    d.line([cx, cy + 14, cx + 12, cy + 26], fill=RED, width=3)
    d.line([cx + 64, cy + 14, cx + 52, cy + 26], fill=RED, width=3)


def icon_quake(cx, cy):
    pts = [(cx, cy + 28), (cx + 10, cy + 28), (cx + 16, cy + 8),
           (cx + 24, cy + 48), (cx + 32, cy + 16), (cx + 40, cy + 44),
           (cx + 48, cy + 24), (cx + 56, cy + 28), (cx + 64, cy + 28)]
    d.line(pts, fill=RED, width=4, joint="curve")
    d.line([cx, cy + 56, cx + 64, cy + 56], fill=INK, width=3)


def icon_school(cx, cy):
    d.polygon([(cx, cy + 22), (cx + 32, cy), (cx + 64, cy + 22)],
              fill=(122, 72, 32))
    d.rectangle([cx + 6, cy + 22, cx + 58, cy + 60], fill=(176, 120, 60))
    d.rectangle([cx + 26, cy + 40, cx + 38, cy + 60], fill=INK)
    d.rectangle([cx + 12, cy + 30, cx + 20, cy + 38], fill=(190, 220, 240))
    d.rectangle([cx + 44, cy + 30, cx + 52, cy + 38], fill=(190, 220, 240))


cw, ch = 474, 184
story_card(28, 374, cw, ch, BLUE, "ISRAEL  •  POLITICS",
           "Netanyahu offers rival first turn as PM",
           "Unity offer puts ex-general Eisenkot ahead of "
           "Netanyahu in rotation; talks due Sunday.",
           icon_star)
story_card(522, 374, cw, ch, RED, "YEMEN  •  CONFLICT",
           "Houthis claim strikes on Riyadh",
           "Saudi air defences intercept missiles as Houthis say they "
           "hit the airport and energy sites.",
           icon_rocket)
story_card(28, 572, cw, ch, TEAL, "CALIFORNIA  •  DISASTER",
           "Magnitude 5.0 quake rattles Los Angeles",
           "Tremors felt across the LA area; smoke seen at Chevron's "
           "El Segundo refinery after the offshore jolt.",
           icon_quake)
story_card(522, 572, cw, ch, (122, 72, 32), "AFGHANISTAN  •  TRAGEDY",
           "School blast kills at least 10",
           "Explosion at a school in eastern Afghanistan leaves more "
           "than 100 injured, officials say.",
           icon_school)

# ---------- sport strip ----------
sx, sy, sw, sh = 28, 770, 968, 96
card(sx, sy, sw, sh, (34, 139, 34))
d.ellipse([sx + 22, sy + 24, sx + 74, sy + 76], fill=(190, 210, 40),
          outline=(120, 140, 20), width=2)
d.arc([sx + 30, sy + 24, sx + 66, sy + 76], start=300, end=60,
      fill=WHITE, width=4)
d.arc([sx + 30, sy + 24, sx + 66, sy + 76], start=120, end=240,
      fill=WHITE, width=4)
d.text((sx + 96, sy + 14), "SPORT  •  DAVIS CUP", font=font(SANSB, 16),
       fill=(34, 139, 34))
d.text((sx + 96, sy + 38), "Alcaraz powers Spain into the final",
       font=font(SANSB, 26), fill=INK)
d.text((sx + 96, sy + 70), "Spain beat Britain 2-0 in the semi-final.",
       font=font(SANS, 18), fill=(55, 55, 55))

# ---------- also today ----------
d.rectangle([28, 880, W - 28, 962], fill=INK)
d.text((48, 890), "ALSO TODAY", font=font(SANSB, 17), fill=(255, 196, 0))
briefs = ("UK net migration falls to its lowest since 1997  •  Chess: "
          "Gukesh-Sindarov drawn 2-2 in Game 4  •  Hackers breach the "
          "US Air Force cloud system")
text_block(48, 914, wrap(briefs, font(SANS, 17), 928), font(SANS, 17),
           WHITE, spacing=2)

# ---------- footer ----------
d.text((W // 2, 976), "Sources: Reuters, AP, BBC, NYT, The Hindu, USGS  •  "
       "All stories first reported 29 November 2026",
       font=font(SANS, 15), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261129-entry/entry.png",
         optimize=True)
print("saved entry.png", img.size)
