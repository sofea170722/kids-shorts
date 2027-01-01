"""Cover picture: vertical 1080x1920, or 1280x720 for long videos with "wide": true in the thumb entry (then x positions too: a 5th value in a line). Vertical for TikTok and Instagram, from a clean 3D frame plus a big hook.
Usage: python3 tools/thumb.py episodes/<name> out.jpg     (meta.json: "thumb": {"t": 17.2, "zoom": 1.2, "cx": 0.5, "cy": 0.5, "y": 400, "lines": [["SPILL", 210, "#FFE14D"], ["or not?", 150, "#FFFFFF"]]})
cx, cy = the point of the frame that lands in the middle. Keep the words between y 260 and 1640: the Instagram grid cuts off the top and bottom 240 px."""
import sys, os, json, subprocess, tempfile
import cairocffi as cairo
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from kit import text
ep, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); T = json.load(open(ep + '/meta.json'))['thumb']; z = T.get('zoom', 1); W, H = (1280, 720) if T.get('wide') else (1080, 1920)
d = tempfile.mkdtemp(); subprocess.run(['node', here + '/render3d.js', ep, 'still', d + '/f', str(T['t'])], check=True, env={**os.environ, 'W3D': str(round(W * z)), 'H3D': str(round(H * z))})
im = Image.open(f"{d}/f_{T['t']}.jpg").convert('RGB').resize((round(W * z), round(H * z)), Image.LANCZOS)
x = min(max(round(T.get('cx', .5) * im.width - W / 2), 0), im.width - W); y = min(max(round(T.get('cy', .5) * im.height - H / 2), 0), im.height - H)
im = im.crop((x, y, x + W, y + H)).convert('RGBA'); r, g, b, a = im.split(); buf = bytearray(Image.merge('RGBA', (b, g, r, a)).tobytes())
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H, data=memoryview(buf)); c = cairo.Context(s); yy = T.get('y', 400)
for i, (w, size, col, *at) in enumerate(T['lines']):  # an optional 4th value puts the line at that height
    if at: yy = at[0]
    elif i: yy += (T['lines'][i - 1][1] + size) * 0.5
    text(c, w, at[1] if len(at) > 1 else W / 2, yy, size, fill=col, maxw=W - 80)
s.flush(); Image.frombuffer('RGBA', (W, H), bytes(buf), 'raw', 'BGRA', 0, 1).convert('RGB').save(out, quality=93)
