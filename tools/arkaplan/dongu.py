"""Arka plan videosunu sicramasiz donguye cevirir: ileri gider, yumusakca durur, geri doner.
Kullanim: python -I dongu.py kaynak(.mp4 | png klasoru) cikti.mkv fps kare_sayisi rampa(cift) [kirpma w:h:x:y]
Duz bolum kaynak karelerin aynisidir; yalnizca yavaslama bolumu optik akisla ara kare uretir."""
import sys, os, subprocess, cv2, numpy as np
kaynak, cikti, fps, L, R = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
kirp = [int(v) for v in sys.argv[6].split(':')] if len(sys.argv) > 6 else None
def kareler():
    if os.path.isdir(kaynak):
        for f in sorted(os.listdir(kaynak))[:L]:
            yield cv2.imdecode(np.fromfile(os.path.join(kaynak, f), np.uint8), 1)
    else:
        c = cv2.VideoCapture(kaynak)
        for _ in range(L):
            ok, f = c.read()
            if not ok: return
            yield f
F = []
for f in kareler():
    if kirp: w, h, x, y = kirp; f = f[y:y+h, x:x+w]
    b, g, r = [f[..., i].astype(np.float32) for i in range(3)]
    F.append(np.clip(.2126*r + .7152*g + .0722*b + .5, 0, 255).astype(np.uint8))   # site zaten siyah beyaz gosteriyor
L = len(F); H, W = F[0].shape
# konum: R karede hizlan (R/2 yol), sabit hiz, R karede yavasla
s = lambda u: R*(u/2 - np.sin(np.pi*u)/(2*np.pi))
N = (L-1) + R
def konum(k):
    if k <= R: return s(k/R)
    if k >= N-R: return (L-1) - s((N-k)/R)
    return R/2 + (k-R)
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); akis = {}
def ara(p):
    i = min(int(np.floor(p+1e-6)), L-1); t = float(p-i)
    if t < 1e-3 or i >= L-1: return F[i]
    if i not in akis:
        akis.clear(); akis[i] = (dis.calc(F[i], F[i+1], None), dis.calc(F[i+1], F[i], None))
    a, b = akis[i]
    x = cv2.remap(F[i],   gx - t*a[..., 0],     gy - t*a[..., 1],     cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    y = cv2.remap(F[i+1], gx - (1-t)*b[..., 0], gy - (1-t)*b[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(x, 1-t, y, t, 0)
ileri = [ara(konum(k)) for k in range(N+1)]
o = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{W}x{H}', '-r', fps, '-i', '-', '-c:v', 'ffv1', cikti], stdin=subprocess.PIPE)
for f in ileri + ileri[-2:0:-1]: o.stdin.write(f.tobytes())
o.stdin.close(); o.wait(); print(cikti, W, H, 'kare', 2*N)
