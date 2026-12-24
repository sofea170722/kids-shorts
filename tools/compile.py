"""Weekend long video: 1920x1080, 30 fps, storybook look, Ollie hosts (clips in assets/host/, made by tools/host3d).
Usage: python3 tools/compile.py plan.json out.mp4        (python3 tools/compile.py plan.json out.mp4 0-1 builds only items 0 to 1, as a test)
plan.json: {"title": "Ollie's Week of Fun Facts #1", "seed": 7, "min_minutes": 10,
  "intro": [{"text": "...", "mood": "excited"}, ...], "outro": [...],
  "items": [{"video": "videos/x.mp4", "card": "Three hearts!", "link": [lines spoken by Ollie before the Short],
     "quiz": [{"q": [lines], "show": "How many hearts?", "options": ["One", "Two", "Three"], "answer": 2, "a": [lines]}, ...]}, ...]}
Lines are the same as in lines.json but without "at". Each quiz gives 5 seconds to think. Prints the start time of every part (for the
description) and stops with an error if the full video is shorter than min_minutes: then add quiz rounds, never empty time."""
import sys, os, json, subprocess, tempfile, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import cairocffi as cairo, numpy as np, soundfile as sf
from kit import text, pill, ease_out_back, hexc
W, H, FPS = 1920, 1080, 30
plan = json.load(open(sys.argv[1])); OUT = os.path.abspath(sys.argv[2]); PART = sys.argv[3] if len(sys.argv) > 3 else None
items = plan['items']
if PART: a, b = map(int, PART.split('-')); items = items[a:b + 1]
work = tempfile.mkdtemp(); os.chdir(work)
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-ac', '2']
def run(*c): subprocess.run([str(x) for x in c], check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
X, CW = 1290, 1120  # centre and width of the free space to the right of Ollie
YEL = '#FFE14D'

def say(lines, name, at=0.4):
    """Narrate lines one after another; returns the end time."""
    L, est = [], at
    for l in lines: L.append({**l, 'at': round(est, 2)}); est += 0.35  # narrate.py pushes a line back when the one before is still speaking
    json.dump(L, open(name + '.lines.json', 'w')); total = 6 + sum(len(l['text']) for l in lines) * 0.12
    run(sys.executable, f'{HERE}/narrate.py', name + '.lines.json', name + '.wav', total, 'af_heart', 0.95)
    return max(l['end'] for l in json.load(open(name + '.json')))

def scene(name, clips, D, draw, sfx, voice):
    """clips: [(host clip, start, end)]; draw(ctx, t) paints the words; sound = music, effects and voice."""
    f = ''.join(f"[{i}:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=60,trim=0:{e - s:.3f},setpts=PTS-STARTPTS[c{i}];" for i, (_, s, e) in enumerate(clips))
    src = subprocess.Popen(['ffmpeg', '-loglevel', 'error'] + sum([['-i', f'{ROOT}/assets/host/{c}.mp4'] for c, _, _ in clips], []) + ['-filter_complex', f + ''.join(f'[c{i}]' for i in range(len(clips))) + f'concat=n={len(clips)}:v=1[o]', '-map', '[o]', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], stdout=subprocess.PIPE)
    dst = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', name + '_v.mp4'], stdin=subprocess.PIPE)
    n = 0
    while True:
        raw = src.stdout.read(W * H * 4)
        if len(raw) < W * H * 4: break
        buf = bytearray(raw); s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H, buf, W * 4); c = cairo.Context(s); draw(c, n / FPS)
        text(c, 'KidsStories4u', 160, 1035, 34, alpha=0.75); s.flush(); dst.stdin.write(bytes(buf)); n += 1
    dst.stdin.close(); dst.wait(); src.wait(); assert n > 0, name
    json.dump(sfx, open(name + '.sfx.json', 'w')); run(sys.executable, f'{HERE}/music.py', D, name + '.sfx.json', name + '_m.wav', plan.get('seed', 7) + len(parts))
    run('sh', f'{HERE}/mix.sh', name + '_v.mp4', name + '_m.wav', voice, name + '_x.mp4'); level(name + '_x.mp4', name + '.mp4')

parts, marks, clock = [], [], 0.0
def level(src, out, vf=None):  # same loudness everywhere
    global clock
    run('ffmpeg', '-y', '-loglevel', 'error', '-i', src, *(['-filter_complex', vf, '-map', '[o]', '-map', '0:a'] if vf else []), '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100', *ENC, out); parts.append(out); clock += dur(out)
def mark(label): marks.append((clock, label))
def P(t, t0): return ease_out_back((t - t0) / 0.35) if t > t0 else 0
def wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if cur and len(cur) + len(w) + 1 > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

def talk(name, lines, head, big, at=0.0):
    e = say(lines, name); D = round(max(3.5, e + 0.7), 2); L = wrap(big, 18); size = 140 if len(L) < 3 else 116
    def draw(c, t):
        pill(c, X, 230, 640, 110, '#FF3B5C', pop=P(t, at)); text(c, head, X, 230, 62, stroke='#7A0019', pop=P(t, at), maxw=580)
        for i, l in enumerate(L): text(c, l, X, 450 + i * size * 1.2, size, fill=YEL if i == len(L) - 1 else '#FFFFFF', pop=P(t, 0.25 + 0.15 * i), maxw=CW)
    scene(name, [('talk', 0, D)], D, draw, [['whoosh', 0.05], ['pop', 0.3]], name + '.wav')

def quiz(name, q, k):
    THINK = 5; e = say(q['q'], name + 'q'); t1 = e + 0.4; t2 = t1 + THINK; ea = say(q['a'], name + 'a', at=0.3); D = round(t2 + ea + 0.9, 2)
    a, sr = sf.read(name + 'q.wav'); b, _ = sf.read(name + 'a.wav'); v = np.zeros(int(D * sr) + sr); m = min(len(a), int(t1 * sr)); v[:m] = a[:m]; i = int(t2 * sr); m = min(len(b), len(v) - i); v[i:i + m] += b[:m]; sf.write(name + '.wav', v, sr)
    opts, show = q['options'], wrap(q['show'], 24)
    def draw(c, t):
        pill(c, X, 130, 700, 100, '#7B3FE4', pop=P(t, 0)); text(c, 'Who remembers?', X, 130, 60, stroke='#2A0F66', pop=P(t, 0), maxw=640)
        for j, l in enumerate(show): text(c, l, X, 265 + j * 92, 84, pop=P(t, 0.2), maxw=CW)
        y0 = 265 + len(show) * 92 + 70
        for j, o in enumerate(opts):
            y = y0 + j * 145; right = j == q['answer']; done = t > t2; col = '#1FA85B' if done and right else '#2F6BFF'; al = 0.3 if done and not right else 1
            pop = P(t, 0.6 + 0.25 * j) * (1.08 if done and right else 1); pill(c, X, y, 760, 118, col, alpha=al, pop=pop); text(c, o, X, y, 70, pop=pop, alpha=al, maxw=700)
        if t1 <= t < t2:
            r = (t - t1) / THINK; cx, cy = 1790, 150; c.arc(cx, cy, 78, 0, 6.2832); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(cx, cy, 78, -1.5708, -1.5708 + 6.2832 * (1 - r)); c.set_line_width(16); c.set_source_rgb(*hexc('#FF8A1E')[:3]); c.stroke(); text(c, str(THINK - int(t - t1)), cx, cy, 84, fill='#1A1446', stroke='#FFFFFF')
    scene(name, [('talk', 0, t1), ('think', 0, THINK), ('cheer', 0, D - t2)], D, draw, [['pop', 0.6 + 0.25 * j] for j in range(len(opts))] + [['tick', t1 + j] for j in range(THINK)] + [['ding', t2]], name + '.wav')

if not PART: mark('Intro'); talk('intro', plan['intro'], 'KidsStories4u', plan['title'])
FRAME = f"[0:v]split[a][b];[a]scale={W}:-2,crop={W}:{H},gblur=sigma=28,eq=brightness=-0.06[bg];[b]scale=-2:{H},setsar=1[v];[bg][v]overlay=(W-w)/2:0,format=yuv420p[o]"
for i, it in enumerate(items):
    mark(it['card']); talk(f'link{i}', it['link'], f'Fun fact {i + 1}', it['card']); level(os.path.join(ROOT, it['video']), f'short{i}.mp4', FRAME)
    for k, q in enumerate(it.get('quiz', [])): quiz(f'quiz{i}_{k}', q, k)
if not PART: mark('Goodbye'); talk('outro', plan['outro'], 'See you next week!', 'Which fact will you tell someone?')
open('list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT)
D = dur(OUT); print('\n'.join(f'{int(t // 60):02d}:{int(t % 60):02d} {l}' for t, l in marks)); print(f'built {OUT}: {int(D // 60)}:{int(D % 60):02d}')
if not PART and D < plan.get('min_minutes', 10) * 60: sys.exit(f"TOO SHORT: {D:.0f} s, needs {plan.get('min_minutes', 10) * 60}. Add quiz rounds or a new checked fact.")
