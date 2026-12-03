#!/usr/bin/env python3
"""Draw the news-image entry: a 1024x1024 newspaper front page summing up
Thursday 3 December 2026. All artwork is drawn in code (rectangles, circles,
triangles, polygons) with PIL; no photos, no copied artwork. Text is set in
DejaVu / Liberation Sans so every word stays crisp and legible."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 24, 39)
NAVY = (30, 58, 95)
RED = (185, 28, 28)
GOLD = (201, 162, 39)
GREY = (75, 85, 99)
LIGHT = (255, 255, 255)
PANEL = (255, 255, 255)
DARKPANEL = (23, 37, 63)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, xy, lines, fnt, fill, leading):
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 18), "THE WORLD IN ONE DAY", font=font(SANS_B, 30), fill=GOLD)
d.text((32, 56), "THURSDAY 3 DECEMBER 2026", font=font(SERIF_B, 52), fill=LIGHT)
d.text((32, 116), "Seven stories that defined the day  •  Kyiv  •  Beijing  •  Riyadh  •  Kathmandu  •  Khartoum",
       font=font(SANS, 21), fill=(203, 213, 225))

# ---- lead panel: Kyiv ----
lx, ly, lw, lh = 24, 168, 976, 268
d.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL, outline=(203, 203, 203), width=2)
d.rectangle([lx, ly, lx + 10, ly + lh], fill=RED)
# skyline icon on the right
ix, iy = lx + 700, ly + 28
d.rectangle([ix, iy + 90, ix + 240, iy + 200], fill=(226, 232, 240))
for bx, bw, bh in [(0, 52, 130), (62, 44, 170), (116, 56, 110), (182, 48, 150)]:
    d.rectangle([ix + bx, iy + 200 - bh, ix + bx + bw, iy + 200], fill=NAVY)
d.polygon([(ix + 150, iy + 18), (ix + 168, iy + 52), (ix + 186, iy + 18)], fill=RED)  # flame
d.ellipse([ix + 30, iy + 6, ix + 78, iy + 54], fill=(148, 163, 184))  # smoke
d.ellipse([ix + 66, iy - 2, ix + 104, iy + 36], fill=(100, 116, 139))
d.text((lx + 28, ly + 16), "KYIV  •  LEAD STORY", font=font(SANS_B, 22), fill=RED)
d.text((lx + 28, ly + 48), "KYIV UNDER FIRE", font=font(SERIF_B, 54), fill=INK)
body = ("Russian strikes hit Kyiv and Kharkiv; at least 17 people "
        "were killed across Ukraine. The German embassy in Kyiv "
        "was damaged.")
y = text_block(d, (lx + 28, ly + 118), wrap(d, body, font(SANS, 24), 640), font(SANS, 24), INK, 32)
d.text((lx + 28, ly + 228), "NATO ministers split over shooting down Russian missiles  •  War in Europe", font=font(SANS, 19), fill=GREY)

# ---- 2x2 grid ----
gx, gy, gw, gh, gap = 24, 456, 480, 208, 12
panels = [
    ("BEIJING", "KIM'S VISIT ENDS",
     "Kim Jong Un ends his first state visit to China after talks with Xi Jinping in Beijing.",
     "red_flag"),
    ("RIYADH", "MISSILE DEBRIS HITS TOWER",
     "Debris from an intercepted Houthi cruise missile hits an office tower; four people injured.",
     "tower"),
    ("NEPAL", "FLOOD TOLL NOW 5,366",
     "Nepal declares 3,915 missing flood victims dead, three months after the August glacial flood.",
     "mountain"),
    ("SUDAN", "UAE QUITS PEACE GROUP",
     "The UAE pulls out of the group working to end Sudan's war, as efforts to stop the fighting falter.",
     "flags"),
]
for i, (kicker, head, body, icon) in enumerate(panels):
    px = gx + (i % 2) * (gw + gap)
    py = gy + (i // 2) * (gh + gap)
    d.rectangle([px, py, px + gw, py + gh], fill=PANEL, outline=(203, 203, 203), width=2)
    d.rectangle([px, py, px + gw, py + 6], fill=NAVY)
    # icon strip on the left
    ix, iy = px + 18, py + 46
    if icon == "red_flag":
        d.rectangle([ix, iy, ix + 92, iy + 58], fill=(222, 41, 16))
        for sx, sy in [(18, 14), (38, 10), (58, 18), (28, 34), (52, 36)]:
            d.ellipse([ix + sx, iy + sy, ix + sx + 7, iy + sy + 7], fill=(255, 222, 0))
        d.rectangle([ix, iy + 58, ix + 6, iy + 96], fill=(120, 113, 108))
    elif icon == "tower":
        d.rectangle([ix + 26, iy + 20, ix + 66, iy + 96], fill=NAVY)
        d.rectangle([ix + 42, iy, ix + 50, iy + 22], fill=NAVY)
        d.polygon([(ix + 10, iy + 20), (ix + 46, iy + 44), (ix + 82, iy + 20)], fill=RED)
        d.ellipse([ix + 60, iy + 2, ix + 92, iy + 30], fill=(148, 163, 184))
    elif icon == "mountain":
        d.polygon([(ix, iy + 96), (ix + 46, iy + 10), (ix + 92, iy + 96)], fill=NAVY)
        d.polygon([(ix + 34, iy + 10), (ix + 46, iy + 34), (ix + 58, iy + 10)], fill=LIGHT)
        d.rectangle([ix, iy + 96, ix + 92, iy + 104], fill=(59, 130, 246))
    else:  # flags: UAE and Sudan bands
        d.rectangle([ix, iy, ix + 92, iy + 26], fill=(0, 122, 61))
        d.rectangle([ix, iy + 26, ix + 92, iy + 52], fill=(255, 255, 255))
        d.rectangle([ix, iy + 52, ix + 92, iy + 78], fill=(0, 0, 0))
        d.rectangle([ix, iy, ix + 24, iy + 78], fill=RED)
        d.rectangle([ix, iy + 84, ix + 92, iy + 96], fill=(148, 163, 184))
    tx = px + 128
    d.text((tx, py + 18), kicker, font=font(SANS_B, 20), fill=RED)
    hl = wrap(d, head, font(SERIF_B, 27), gw - 146)
    y = text_block(d, (tx, py + 46), hl, font(SERIF_B, 27), INK, 32)
    y = text_block(d, (tx, y + 6), wrap(d, body, font(SANS, 19), gw - 146), font(SANS, 19), INK, 25)

# ---- footer: also today ----
fx, fy, fw, fh = 24, 884, 976, 84
d.rectangle([fx, fy, fx + fw, fy + fh], fill=DARKPANEL)
d.text((fx + 18, fy + 8), "ALSO TODAY", font=font(SANS_B, 20), fill=GOLD)
also = ("LNG carrier hit by a projectile in the Strait of Hormuz — crew safe  •  "
        "Oxford names 'slopaganda' Word of the Year  •  US Supreme Court weighs AR-15 rifle bans")
y = text_block(d, (fx + 18, fy + 32), wrap(d, also, font(SANS, 18), fw - 36), font(SANS, 18), LIGHT, 22)
d.text((24, 978), "Sources: Reuters, AFP, BBC, Al Jazeera, CNN — reported 3 December 2026.  All artwork drawn for this image; no photographs used.",
       font=font(SANS, 15), fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image/entry/entry.png", optimize=True)
print("saved", img.size)
import os
print("bytes:", os.path.getsize("/home/hatch/workspace/makefun/news-image/entry/entry.png"))
