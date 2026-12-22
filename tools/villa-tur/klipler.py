"""Tur klipleri: her durak arası ayrı, ileri ve ters (gerçek) klip. Tarayıcı hep ileri oynatır, arama yapmaz.
master: isle_c.py ... crf 6. Kullanım: python klipler.py <master.mp4> <cikti_klasoru>"""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
m, out = sys.argv[1:3]
D = [0, 59, 126, 181, 287]
os.makedirs(out, exist_ok=True)


def klip(w, i, ad, fps):
    h, a, b, mb = w * 9 // 16, D[i], D[i + 1], (10 if w == 1920 else 16) * fps // 24
    f = f'{out}/{w}-{ad}{i + 1}.mp4'
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-threads', '4', '-i', m, '-an', '-vf',
        f'trim=start_frame={a}:end_frame={b + 1}{",reverse" if ad == "g" else ""},setpts=N/{fps}/TB,scale={w}:{h}:flags=lanczos', '-r', str(fps),
        '-c:v', 'libx264', '-preset', 'veryslow', '-profile:v', 'high', '-crf', '20', '-g', '24', '-bf', '2', '-refs', '4',
        '-maxrate', f'{mb}M', '-bufsize', f'{mb}M', '-pix_fmt', 'yuv420p', '-colorspace', 'smpte170m', '-color_primaries', 'bt709',
        '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', f])
    return f, os.path.getsize(f) // 1024


# i: ileri, gerçek hızda (24 kare/sn); g: geri, ~1,7x (40 kare/sn)
isler = [(w, i, ad, fps) for w in (2560, 1920) for i in range(4) for ad, fps in (('i', 24), ('g', 40))]
with ThreadPoolExecutor(3) as h:
    for f, kb in h.map(lambda x: klip(*x), isler): print(f, kb, 'KB', flush=True)
