"""Poster texture: the old man's hand-drawn "find this boy" sheet. Usage: python3 make_tex.py"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "tex"), exist_ok=True)
F = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
random.seed(5)
K = (35, 30, 30)
SC, SKIN, COAT, LIGHT = (210, 25, 30), (250, 208, 40), (205, 140, 75), (250, 232, 200)

# poster: the puppy with the red scarf
W, H = 900, 1180
im = Image.new("RGB", (W, H), (246, 238, 214)); d = ImageDraw.Draw(im)
d.rectangle([22, 22, W - 22, H - 22], outline=K, width=9)
for i, ln in enumerate(["WHO IS", "HIS FAMILY?"]):
    d.text((W // 2, 120 + i * 115), ln, font=ImageFont.truetype(F, 118), fill=(200, 25, 30), anchor="mm")
px, py = 450, 560
d.rounded_rectangle([px - 170, py + 130, px + 170, py + 400], radius=60, fill=COAT, outline=K, width=9)
for lx in (-150, 60):
    d.rounded_rectangle([px + lx, py + 320, px + lx + 90, py + 430], radius=25, fill=LIGHT, outline=K, width=8)
for ex in (-245, 175):
    d.rounded_rectangle([px + ex, py - 150, px + ex + 70, py + 40], radius=28, fill=(150, 98, 50), outline=K, width=8)
d.rounded_rectangle([px - 195, py - 190, px + 195, py + 150], radius=95, fill=COAT, outline=K, width=9)
d.ellipse([px - 105, py - 5, px + 105, py + 130], fill=LIGHT, outline=K, width=7)
d.ellipse([px - 38, py, px + 38, py + 52], fill=K)
for ex in (-95, 95):
    d.ellipse([px + ex - 28, py - 100, px + ex + 28, py - 25], fill=K)
    d.ellipse([px + ex - 4, py - 90, px + ex + 14, py - 70], fill=(255, 255, 255))
d.rounded_rectangle([px - 185, py + 135, px + 185, py + 205], radius=30, fill=SC, outline=K, width=8)
d.rectangle([px + 60, py + 195, px + 125, py + 330], fill=SC, outline=K, width=8)
for k in range(2):
    d.rectangle([px + 64, py + 235 + 45 * k, px + 121, py + 250 + 45 * k], fill=(255, 245, 235))
d.text((W // 2, 1085), "HE WAITS FOR YOU", font=ImageFont.truetype(F, 78), fill=K, anchor="mm")
im.filter(ImageFilter.SMOOTH).save(os.path.join(HERE, "tex/poster.png"))

# photo on the mantel: a young woman with the same red scarf
W, H = 800, 800
im = Image.new("RGB", (W, H), (150, 195, 215)); d = ImageDraw.Draw(im)
d.rectangle([0, 560, W, H], fill=(120, 165, 110))
HAIR = (95, 55, 28)
d.rounded_rectangle([205, 120, 595, 640], radius=90, fill=HAIR, outline=K, width=9)
d.rectangle([255, 560, 545, 800], fill=(235, 225, 205), outline=K, width=9)
d.rounded_rectangle([255, 190, 545, 500], radius=75, fill=SKIN, outline=K, width=9)
d.rounded_rectangle([240, 150, 560, 265], radius=45, fill=HAIR)
for ex in (-62, 62):
    d.ellipse([400 + ex - 22, 310, 400 + ex + 22, 375], fill=K)
    d.ellipse([400 + ex + 1, 318, 400 + ex + 15, 334], fill=(255, 255, 255))
    d.ellipse([400 + ex * 1.6 - 25, 388, 400 + ex * 1.6 + 25, 415], fill=(255, 130, 130))
d.arc([345, 365, 455, 455], 15, 165, fill=K, width=11)
d.rounded_rectangle([225, 490, 575, 575], radius=36, fill=SC, outline=K, width=9)
d.rectangle([440, 560, 510, 740], fill=SC, outline=K, width=8)
for k in range(3):
    d.rectangle([445, 605 + 42 * k, 505, 620 + 42 * k], fill=(255, 245, 235))
im.filter(ImageFilter.SMOOTH).save(os.path.join(HERE, "tex/photo.png"))
print("textures ok")
