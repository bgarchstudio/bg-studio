"""Villa turu, altin kontur yazili surum. isle_ai.py ile ayni renk duzeltmesi; yazi kontur.py'den.
Ilk kare yazisiz: sitede yazi o karede SVG olarak kaydirmayla cizilir, 1-5. karelerde videodaki yazi belirerek devralir.
Turun sonunda (254-286) yazi yine SVG ile, video oynarken cizilir; o karelerde videoda yazi yoktur.
Kullanim: python isle_c.py <kaynak_png> <ai_png> <yazi-dolu.json> <cikti.mp4> <crf>"""
import sys, os, subprocess, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gok, kontur
kaynak, buyuk, dolu, out, crf = sys.argv[1:6]
W, H = 2560, 1440


def renk_duzelt(ai, orj, s=2.5):
    return np.clip(cv2.GaussianBlur(orj, (0, 0), s) + (ai - cv2.GaussianBlur(ai, (0, 0), s)), 0, 255)


def opaklik(i):   # 0. kare bos, 1-5 SVG'den devralir; bina yukselirken (34-50) cekilir. Sonda videoda yazi yok:
    return min(gok.ss(0, 5, i), 1 - gok.ss(34, 50, i))   # 254. kareden sonra sitede SVG olarak yeniden cizilir (o karelerde yazi tamamen gokte)


L = kontur.katman(kontur.geometri(dolu))
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-an',
                      '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-g', '1', '-keyint_min', '1', '-sc_threshold', '0', '-bf', '0',
                      '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
ad = sorted(os.listdir(buyuk))
for i, f in enumerate(ad):
    orj = cv2.resize(cv2.cvtColor(cv2.imread(os.path.join(kaynak, f)), cv2.COLOR_BGR2RGB), (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    ai = cv2.cvtColor(cv2.imread(os.path.join(buyuk, f)), cv2.COLOR_BGR2RGB).astype(np.float32)
    k = renk_duzelt(ai, orj).astype(np.uint8)
    w.stdin.write(gok.bindir(k, L, opaklik(i)).tobytes())
    if i % 24 == 0: print('kare', i, flush=True)
w.stdin.close(); w.wait(); print('bitti', len(ad))
