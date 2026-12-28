"""Cover picture (1080x1920) from a finished vertical video.
python3 thumb.py video.mp4 out.jpg --t 53.2 --top "HOW TO BUILD A" --main "ROBOT VACUUM" --badge "FROM A FAN ON WHEELS"
Optional: --size 240 (main word size) --zoom 1.0 --cx .5 --cy .45 (point of the frame to centre on) --at 1000 (height it lands at)"""
import argparse, os, subprocess, tempfile, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
p = argparse.ArgumentParser(); p.add_argument('video'); p.add_argument('out')
for n, d in dict(t=0., zoom=1., cx=.5, cy=.45).items(): p.add_argument('--' + n, type=float, default=d)
p.add_argument('--at', type=int, default=1000); p.add_argument('--size', type=int, default=240)
for n in ('top', 'main', 'badge'): p.add_argument('--' + n, default='')
a = p.parse_args()
FONT = os.path.join(tempfile.gettempdir(), 'BarlowCondensed-ExtraBold.ttf')
if not os.path.exists(FONT):
    urllib.request.urlretrieve('https://raw.githubusercontent.com/google/fonts/main/ofl/barlowcondensed/BarlowCondensed-ExtraBold.ttf', FONT)
frame = os.path.join(tempfile.mkdtemp(), 'f.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.t), '-i', a.video, '-frames:v', '1', frame], check=True)
INK, GOLD = '#0A1220', '#FFB81C'
W, H = round(1080 * a.zoom), round(1920 * a.zoom)
im = Image.open(frame).convert('RGB').resize((W, H), Image.LANCZOS)
x = min(max(round(a.cx * W - 540), 0), W - 1080); y = min(max(round(a.cy * H - a.at), 0), H - 1920)
im = im.crop((x, y, x + 1080, y + 1920)).filter(ImageFilter.UnsharpMask(3, 70, 2))
im = ImageEnhance.Color(im).enhance(1.15)
g = Image.new('L', (1, 1920)); g.putdata([int(max(0, 170 * (1 - j / 900))) for j in range(1920)])
im.paste((10, 18, 32), (0, 0), g.resize((1080, 1920)))
d = ImageDraw.Draw(im)
def fit(s, size, w=960):
    f = ImageFont.truetype(FONT, size)
    while d.textlength(s, font=f) > w: size -= 4; f = ImageFont.truetype(FONT, size)
    return f, size
yy = 270
for s, size, c in ((a.top, 150, '#FFFFFF'), (a.main, a.size, GOLD)):
    if not s: continue
    f, size = fit(s, size)
    d.text((540, yy + 8), s, font=f, fill=INK, anchor='mt', stroke_width=16, stroke_fill=INK)
    d.text((540, yy), s, font=f, fill=c, anchor='mt', stroke_width=12, stroke_fill=INK); yy += int(size * .86)
if a.badge:
    f, _ = fit(a.badge, 84, 900); w = d.textlength(a.badge, font=f)
    d.rounded_rectangle((540 - w / 2 - 44, 1340, 540 + w / 2 + 44, 1470), 30, fill=GOLD, outline=INK, width=8)
    d.text((540, 1405), a.badge, font=f, fill=INK, anchor='mm')
im.save(a.out, quality=92)
