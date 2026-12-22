"""BG STUDIO altin kontur yazisi: tek geometri, iki kullanim.
Dolu harf maskesinden (tarayicida Space Grotesk 700 ile cizilir) harf kenarlari cikarilir.
- videoya islenen katman: kenarlar 4x buyuk tuvalde cizilip kucultulur (yumusak kenar) + hafif altin isima
- sitedeki SVG: ayni kenarlar 2560x1440 koordinatinda yol olarak yazilir; kaydirmayla harf harf cizilir.
Ikisi ayni sayilardan geldigi icin SVG'den videoya geciste yazi kaymaz."""
import json, base64, io, numpy as np, cv2
from PIL import Image

W, H = 2560, 1440
GEN, ALT = 0.66, 0.40           # yazi genisligi (ekranin orani) ve alt kenarin yuksekligi
CIZGI = 5.0                     # kontur kalinligi (2560 genislikte piksel)
# Havuz kenarindaki LED serit tonu: ortasi acik seftali, etrafi kehribar isima (kullanicinin verdigi ornekten olculdu)
RENK = (244, 198, 150)          # cizginin kendisi
ISIMA = [                       # (renk, bulaniklik, guc): genisten dara; sitedeki SVG ayni uc katmani kullanir
    ((170, 100, 50), 14, 0.30),
    ((200, 118, 52), 4.5, 0.85),
]


def dolu_maske(json_yolu):
    d = json.loads(open(json_yolu, encoding='utf-8').read())
    if isinstance(d, str): d = json.loads(d)
    a = np.asarray(Image.open(io.BytesIO(base64.b64decode(d['p'].split(',')[1]))))[..., 3]
    ys, xs = np.where(a > 127)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def geometri(json_yolu):
    """Harf basina kenar listesi, 2560x1440 koordinatinda."""
    a = dolu_maske(json_yolu)
    pay = CIZGI / 2                                   # cizgi kenarin iki yanina tasar; kutu ona gore
    tw = W * GEN - 2 * pay
    s = tw / a.shape[1]
    th = a.shape[0] * s
    x0 = (W - tw) / 2
    y0 = H * ALT - pay - th
    ikili = (a > 127).astype(np.uint8)
    n, lab = cv2.connectedComponents(ikili, connectivity=8)
    sira = sorted(range(1, n), key=lambda i: np.where(lab == i)[1].min())   # soldan saga: harf sirasi
    harf_no = {b: k for k, b in enumerate(sira)}
    kenarlar, _ = cv2.findContours(ikili, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    harfler = [[] for _ in sira]
    for c in kenarlar:
        if len(c) < 8: continue
        px, py = c[0][0]
        b = lab[py, px]
        if b == 0: continue
        c = cv2.approxPolyDP(c, 0.6, True)[:, 0, :].astype(np.float64)
        c[:, 0] = x0 + (c[:, 0] + .5) * s
        c[:, 1] = y0 + (c[:, 1] + .5) * s
        harfler[harf_no[b]].append(c)
    return harfler


def kes(c, e):
    """Kapali kenarin basindan itibaren uzunlugunun e kadarini acik cizgi olarak verir (SVG stroke-dashoffset ile ayni)."""
    if e >= 1: return c, True
    k = np.vstack([c, c[:1]]); u = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]
    L = e * u[-1]; j = int(np.searchsorted(u, L, side='right'))
    if j <= 1 and L <= 0: return None, False
    j = min(j, len(k) - 1); t = (L - u[j - 1]) / max(u[j] - u[j - 1], 1e-9)
    return np.vstack([k[:j], k[j - 1] + (k[j] - k[j - 1]) * t]), False


def harf_ilerleme(p, n, gec=0.07):
    """Sitedeki cizimle ayni sira: harfler soldan saga, ust uste binerek (villa-tur.js yaziCiz)."""
    pay = 1 - gec * (n - 1)
    def ss(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
    return [ss((p - i * gec) / pay) for i in range(n)]


def katman(harfler, olcek=4, ilerleme=None):
    """Videoya islenecek renk ve saydamlik katmani. ilerleme: harf basina 0-1 cizim orani (yoksa tam)."""
    tuval = np.zeros((H * olcek, W * olcek), np.uint8)
    for i, h in enumerate(harfler):
        e = 1.0 if ilerleme is None else ilerleme[i]
        if e <= 0: continue
        for c in h:
            c, kapali = kes(c, e)
            if c is None: continue
            p = np.round(c * olcek * 16).astype(np.int32).reshape(-1, 1, 2)
            cv2.polylines(tuval, [p], kapali, 255, int(round(CIZGI * olcek)), cv2.LINE_AA, shift=4)
    cizgi = cv2.resize(tuval, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    on = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)      # on carpimli renk, ustuste bindirme
    katmanlar = [(np.array(c, np.float32), np.clip(cv2.GaussianBlur(cizgi, (0, 0), b) * g, 0, 1)) for c, b, g in ISIMA]
    katmanlar.append((np.array(RENK, np.float32), np.clip(cizgi * 1.1, 0, 1)))
    for c, k in katmanlar:
        on = c * k[..., None] + on * (1 - k[..., None]); a = k + a * (1 - k)
    return on / np.maximum(a, 1e-6)[..., None], a


def svg_yollari(harfler):
    """Harf basina bir 'd' dizgesi listesi (her kenar ayri alt yol)."""
    return [['M' + 'L'.join('%.1f %.1f' % (x, y) for x, y in c) + 'Z' for c in h] for h in harfler]


if __name__ == '__main__':
    import sys
    h = geometri(sys.argv[1])
    print('harf', len(h), 'kenar', [len(x) for x in h])
    json.dump(svg_yollari(h), open(sys.argv[2], 'w'), separators=(',', ':'))
