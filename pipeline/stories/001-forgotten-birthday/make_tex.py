"""Story-specific textures (the kid's drawing, front and back). Usage: python3 make_tex.py  (run from anywhere)"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(HERE, "tex"), exist_ok=True)
PEN = "/usr/share/fonts/truetype/nanum/NanumPen.ttf"
random.seed(3)
W, H = 900, 1200


def paper():
    im = Image.new("RGB", (W, H), (250, 248, 240)); d = ImageDraw.Draw(im)
    for y in range(120, H, 70):
        d.line([(0, y), (W, y)], fill=(205, 220, 240), width=3)
    d.line([(90, 0), (90, H)], fill=(240, 170, 170), width=4)
    return im, d


def crayon_line(d, pts, col, w=14):
    for i in range(len(pts) - 1):
        for k in range(3):
            j = lambda v: v + random.randint(-3, 3)
            d.line([(j(pts[i][0]), j(pts[i][1])), (j(pts[i + 1][0]), j(pts[i + 1][1]))], fill=col, width=w - 4 * k)


def blocky(d, x, y, s, body, head=(250, 210, 40), hair=None):
    d.rounded_rectangle([x - 40 * s, y - 200 * s, x + 40 * s, y - 120 * s], radius=18 * s, fill=head, outline=(40, 40, 40), width=5)
    if hair:
        d.rectangle([x - 44 * s, y - 212 * s, x + 44 * s, y - 180 * s], fill=hair)
    d.ellipse([x - 20 * s, y - 175 * s, x - 10 * s, y - 160 * s], fill=(30, 30, 30))
    d.ellipse([x + 10 * s, y - 175 * s, x + 20 * s, y - 160 * s], fill=(30, 30, 30))
    d.arc([x - 18 * s, y - 165 * s, x + 18 * s, y - 135 * s], 20, 160, fill=(30, 30, 30), width=5)
    d.rectangle([x - 50 * s, y - 118 * s, x + 50 * s, y - 40 * s], fill=body, outline=(40, 40, 40), width=5)
    d.rectangle([x - 45 * s, y - 40 * s, x - 5 * s, y + 30 * s], fill=(60, 90, 200), outline=(40, 40, 40), width=5)
    d.rectangle([x + 5 * s, y - 40 * s, x + 45 * s, y + 30 * s], fill=(60, 90, 200), outline=(40, 40, 40), width=5)


im, d = paper()
d.text((W // 2, 150), "MY FAMILY", font=ImageFont.truetype(PEN, 130), fill=(230, 60, 60), anchor="mm")
d.ellipse([680, 240, 820, 380], fill=(255, 200, 0))
for a in range(0, 360, 40):
    r = math.radians(a)
    crayon_line(d, [(750 + 80 * math.cos(r), 310 + 80 * math.sin(r)), (750 + 120 * math.cos(r), 310 + 120 * math.sin(r))], (255, 170, 0), 10)
crayon_line(d, [(60, 1050), (840, 1050)], (70, 170, 70), 22)
blocky(d, 190, 980, 1.25, (220, 50, 60), hair=(110, 60, 30))
blocky(d, 370, 980, 1.25, (220, 60, 140), hair=(120, 70, 40))
blocky(d, 530, 980, 0.9, (255, 120, 190), hair=(255, 110, 170))
blocky(d, 690, 980, 1.0, (255, 140, 30))
fs = ImageFont.truetype(PEN, 70)
for x, t in [(190, "Dad"), (370, "Mom"), (530, "Mia"), (690, "me")]:
    d.text((x, 1110), t, font=fs, fill=(50, 50, 50), anchor="mm")
im.filter(ImageFilter.SMOOTH).save(os.path.join(HERE, "tex/drawing_front.png"))

im, d = paper()
f = ImageFont.truetype(PEN, 118)
y = 260
for line in ["Today is", "my birthday too.", "", "I love you, Mom!", "- Benny"]:
    d.text((W // 2 + random.randint(-15, 15), y), line, font=f, fill=(30, 50, 140), anchor="mm"); y += 150
pts = [(450 + 16 * math.sin(t) ** 3 * 9, 1050 - (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * 9)
       for t in [i / 50 * 2 * math.pi for i in range(51)]]
d.polygon(pts, fill=(235, 40, 60))
im.filter(ImageFilter.SMOOTH).save(os.path.join(HERE, "tex/drawing_back.png"))
print("textures ok")
