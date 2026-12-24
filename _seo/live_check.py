"""bgstudio.com.tr canlı SEO testleri ve IndexNow bildirimi.

Yayından (git push) birkaç dakika sonra çalıştırın:
  python _seo/live_check.py             # canlı testler
  python _seo/live_check.py --indexnow  # testler + Bing/Yandex'e IndexNow bildirimi
"""
import html
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://bgstudio.com.tr"
ROOT = Path(__file__).resolve().parent.parent
SERVICES = ["kusadasi-villa-projesi", "kusadasi-ic-mimarlik", "kusadasi-ev-tadilati", "uygulama-projesi-ve-ruhsat", "3d-mimari-gorsellestirme"]
GUIDES = ["arsa-almadan-once-imar-kontrolu", "mimari-proje-ucreti-nasil-belirlenir",
          "kusadasi-villa-yapim-sureci", "iskan-ve-yapi-denetimi", "deprem-yonetmeligi-ve-zemin-etudu",
          "tadilat-ruhsati-gerekir-mi", "kusadasi-insaat-tadilat-yasagi", "ruhsat-projesi-nedir", "kusadasinda-mimar-nasil-secilir"]
REGIONS = ["selcuk", "soke", "didim", "aydin", "izmir"]
PAGES = ([BASE + "/", BASE + "/kusadasi-mimar/", BASE + "/rehber/", BASE + "/hizmetler/", BASE + "/hizmet-bolgeleri/"]
         + [f"{BASE}/hizmetler/{s}/" for s in SERVICES] + [f"{BASE}/rehber/{g}/" for g in GUIDES]
         + [f"{BASE}/hizmet-bolgeleri/{r}-mimar/" for r in REGIONS])
UA = {"User-Agent": "bgstudio-seo-check/1.0"}

# (adres, beklenen durum, beklenen yönlendirme hedefi)
REDIRECTS = [
    ("http://bgstudio.com.tr/", 301, BASE + "/"),
    ("https://www.bgstudio.com.tr/", 301, BASE + "/"),
    ("http://www.bgstudio.com.tr/", 301, BASE + "/"),
    ("https://bgarchstudio.github.io/bg-studio/", 301, BASE + "/"),
    (BASE + "/kusadasi-mimar", 301, BASE + "/kusadasi-mimar/"),
]
LEGAL = [BASE + "/kvkk/", BASE + "/cerez-politikasi/"]
OPEN = PAGES + LEGAL + [BASE + "/assets/izin/izin.js", BASE + "/robots.txt", BASE + "/sitemap.xml", BASE + "/llms.txt",
                BASE + "/favicon-48x48.png", BASE + "/site.webmanifest"]
HIDDEN_404 = [BASE + "/_seo/seo_sync.py", BASE + "/_seo/live_check.py", BASE + "/tools/villa-tur/kontur.py", BASE + "/pages-redeploy.txt",
              BASE + "/ESK%C4%B0%20PROJE%20V%C4%B0TR%C4%B0N%C4%B0/eski-proje-metinleri.txt", BASE + "/ESK%C4%B0%20PROJE%20V%C4%B0TR%C4%B0N%C4%B0/proje1.mp4",
              BASE + "/vizyon.mp4", BASE + "/vizyon-poster.webp", BASE + "/boyle-bir-sayfa-yok/"]
EXPECTED_TYPES = {
    BASE + "/": {"WebSite", "WebPage", "Organization", "LocalBusiness", "ProfessionalService", "Person"},
    BASE + "/kusadasi-mimar/": {"WebPage", "BreadcrumbList", "LocalBusiness", "FAQPage"},
    **{f"{BASE}/{x}/": {"CollectionPage", "BreadcrumbList"} for x in ("rehber", "hizmetler", "hizmet-bolgeleri")},
    **{f"{BASE}/hizmetler/{s}/": {"WebPage", "Service", "BreadcrumbList", "FAQPage"} for s in SERVICES},
    **{f"{BASE}/rehber/{g}/": {"Article", "BreadcrumbList"} for g in GUIDES},
    **{f"{BASE}/hizmet-bolgeleri/{r}-mimar/": {"WebPage", "Service", "BreadcrumbList", "FAQPage"} for r in REGIONS},
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, follow=True):
    opener = urllib.request.build_opener() if follow else urllib.request.build_opener(NoRedirect)
    try:
        r = opener.open(urllib.request.Request(url, headers=UA), timeout=20)
        return r.status, r.headers, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.headers, ""


fails = []


def check(ok, msg):
    print(("OK   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


for url, code, target in REDIRECTS:
    st, h, _ = fetch(url, follow=False)
    check(st == code and h.get("Location") == target, f"{url} -> {st} {h.get('Location')}")

for url in OPEN:
    st, h, _ = fetch(url)
    xr = h.get("X-Robots-Tag", "")
    check(st == 200 and "noindex" not in xr.lower(), f"{url} {st}, X-Robots-Tag='{xr}'")

for url in HIDDEN_404:
    st, _, _ = fetch(url)
    check(st == 404, f"{url} yayında değil ({st})")

for url in PAGES:
    _, _, body = fetch(url)
    title = html.unescape(re.search(r"<title>(.*?)</title>", body, re.S).group(1).strip())
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', body).group(1))
    check(len(title) <= 60, f"{url} başlık {len(title)} karakter: {title}")
    check(len(desc) <= 155, f"{url} açıklama {len(desc)} karakter")
    types = set()
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S):
        data = json.loads(block)
        for node in data.get("@graph", [data]):
            t = node.get("@type")
            types.update(t if isinstance(t, list) else [t])
    check("googletagmanager.com/gtag/js" not in body, f"{url} Analytics izinsiz yüklenmiyor")
    missing = EXPECTED_TYPES[url] - types
    check(not missing, f"{url} JSON-LD türleri {sorted(types)}" + (f" eksik: {sorted(missing)}" if missing else ""))
    check('class="site-updated"' in body, f"{url} 'Son güncelleme' alt bilgide")

if "--indexnow" in sys.argv:
    key_file = next(p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}\.txt", p.name))
    key = key_file.stem
    payload = json.dumps({"host": "bgstudio.com.tr", "key": key,
                          "keyLocation": f"{BASE}/{key}.txt", "urlList": PAGES}).encode()
    for ep in ["https://api.indexnow.org/IndexNow", "https://yandex.com/indexnow"]:
        req = urllib.request.Request(ep, data=payload, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8", **UA})
        try:
            st = urllib.request.urlopen(req, timeout=20).status
        except urllib.error.HTTPError as e:
            st = e.code
        check(st in (200, 202), f"IndexNow {ep} -> {st}")

print()
print("Sonuç:", "hepsi geçti" if not fails else f"{len(fails)} hata")
sys.exit(1 if fails else 0)
