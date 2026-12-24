"""How much the picture moves. Usage: python3 tools/motion.py videos/a.mp4 [...]   Socks (the hit) = 12.4 in the first 3 s; aim for 8 or more."""
import re, subprocess, sys
for f in sys.argv[1:]:
    o = subprocess.run(['ffmpeg', '-i', f, '-vf', 'scale=160:-1,fps=6,signalstats,metadata=print:key=lavfi.signalstats.YDIF', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    v = [float(x) for x in re.findall(r'YDIF=([0-9.]+)', o)]; print(f'{f}: first 3 s {sum(v[:18]) / 18:.1f}, whole video {sum(v) / len(v):.1f}')
