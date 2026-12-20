"""Weekly long-form compilation: 1920x1080, 30 fps.
Usage: python3 compile.py plan.json out.mp4
plan.json: {"title": "Ollie's Week of Fun Facts #1",
            "intro": "Hey friends! It's Ollie! This week we learned ... Let's watch them all!",
            "outro": "Wasn't that fun? See you next week, friends!",
            "items": [{"video": "videos/2026-12-20-octopus.mp4", "card": "Octopus has 3 hearts!",
                       "link": "First up... an animal with THREE hearts!"}, ...]}
Each item: a 4 s title card with Ollie (and a narrated link line), then the Short pillarboxed
on an ocean background. Intro and outro are Ollie scenes with narration."""
import sys, os, json, subprocess, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
import numpy as np, soundfile as sf
from kit import octopus, text, hexc, pill, ease_out_back, BUBBLES
from kokoro_onnx import Kokoro

W, H, FPS = 1920, 1080, 30
plan = json.load(open(sys.argv[1])); OUT = os.path.abspath(sys.argv[2])
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k = Kokoro(os.path.expanduser('~/.kokoro/kokoro-v1.0.int8.onnx'), os.path.expanduser('~/.kokoro/voices-v1.0.bin'))
VOICE_FX = ("highpass=f=70,bass=g=2.5:f=220,treble=g=-2:f=7000,"
            "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,aecho=0.85:0.6:28|47:0.12|0.08")

def say(txt, path):
    a, sr = k.create(txt, voice='af_heart', speed=0.95, lang='en-us')
    sf.write(path + '.raw.wav', a, sr)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path + '.raw.wav', '-af', VOICE_FX + ',loudnorm=I=-16:TP=-1.5',
                    '-ar', '44100', '-ac', '2', path], check=True)
    return len(a) / sr

def ocean(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *hexc('#6FD3FF')[:3]); g.add_color_stop_rgb(1, *hexc('#0B3D91')[:3])
    ctx.set_source(g); ctx.paint()
    for (bx, by, r, sp, ph) in BUBBLES:
        x = bx * W / 1080; y = (by * H / 1920 - sp * 0.6 * t) % (H + 60) - 30
        ctx.arc(x, y, r, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.fill_preserve()
        ctx.set_line_width(2.5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    ctx.move_to(0, 960)
    for x in range(0, W + 1, 40): ctx.line_to(x, 960 + 14 * math.sin(x / 150))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgb(*hexc('#F4D58D')[:3]); ctx.fill()

def card_scene(lines, dur, path, big=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)):
        t = f / FPS; ctx = cairo.Context(surf)
        ocean(ctx, t)
        octopus(ctx, 430, 560 + 12 * math.sin(t * 3), 0.95, t)
        pop = ease_out_back(t / 0.4)
        if big:
            pill(ctx, 1260, 330, 1080, 150, '#FF3B5C', pop=pop)
            text(ctx, big, 1260, 330, 80, stroke='#7A0019', pop=pop, maxw=1000)
        for i, ln in enumerate(lines):
            text(ctx, ln, 1260, 520 + i * 120, 74, fill='#FFE14D' if i == len(lines) - 1 else '#FFFFFF',
                 pop=ease_out_back((t - 0.3 - 0.25 * i) / 0.4) if t > 0.3 + 0.25 * i else 0, maxw=1080)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()

def wrap(s, n=26):
    out, cur = [], ''
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

work = tempfile.mkdtemp(); os.chdir(work)
bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ocean(cairo.Context(bg), 0); bg.write_to_png('bg.png')
parts = []

def segment(name, narration, lines, big=None, min_dur=4.0):
    d = say(narration, name + '.wav') if narration else 0
    dur = max(min_dur, d + 1.0)
    card_scene(lines, dur, name + '_v.mp4', big)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', name + '_v.mp4']
    if narration:
        cmd += ['-i', name + '.wav', '-filter_complex', '[1:a]adelay=400|400,apad[a]', '-map', '0:v', '-map', '[a]']
    else:
        cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-map', '0:v', '-map', '1:a']
    cmd += ['-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', '-shortest', name + '.mp4']
    subprocess.run(cmd, check=True); parts.append(name + '.mp4')

segment('intro', plan['intro'], wrap(plan['title'], 30), big='KidsStories4u', min_dur=5)
for i, it in enumerate(plan['items']):
    segment(f'card{i}', it.get('link'), wrap(it['card'], 28), big=f'Fun fact #{i + 1}')
    src = os.path.join(ROOT, it['video'])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', 'bg.png', '-i', src, '-filter_complex',
                    '[1:v]scale=-2:1000,setsar=1[v];[0:v][v]overlay=(W-w)/2:40:shortest=1,format=yuv420p,fps=30[o]',
                    '-map', '[o]', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2', f'short{i}.mp4'], check=True)
    parts.append(f'short{i}.mp4')
segment('outro', plan['outro'], wrap('New fun fact every day!', 22), big='See you next week!', min_dur=5)

with open('list.txt', 'w') as f:
    for p_ in parts: f.write(f"file '{p_}'\n")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', OUT], check=True)
print('built', OUT)
