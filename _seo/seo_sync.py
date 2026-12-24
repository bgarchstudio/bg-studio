"""bgstudio.com.tr SEO senkron aracı.

SITE_UPDATED sitenin son güncellendiği gündür: bütün sayfaların alt bilgisindeki
"Son güncelleme" ve "© yıl" ile llms.txt'e yazılır. Her sayfanın kendi tarihi _seo/tarihler.json'dadır: sayfanın
başlığı, açıklaması veya <main> metni değişince SITE_UPDATED'a ilerler, değişmezse
olduğu gibi kalır. Sayfa tarihi sitemap.xml <lastmod>, şemadaki dateModified ve
rehberlerdeki "Güncelleme" satırına yazılır. (Tasarım ya da kod değişikliği tarihi ilerletmez.)

Ayrıca /kusadasi-mimar/ sayfasındaki FAQPage şeması, sayfada görünen
<details> SSS listesinden yeniden üretilir (elle yazılmış ayrı kopya yok).

Kullanım (proje kökünden):
  python _seo/seo_sync.py          # dosyaları günceller
  python _seo/seo_sync.py --check  # yalnızca kontrol eder, fark varsa 1 ile çıkar
"""
import hashlib
import html
import io
import json
import re
import sys
from datetime import date
from pathlib import Path

SITE_UPDATED = "2026-12-24"

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://bgstudio.com.tr"
ORG = {"@id": BASE + "/#organization"}
PERSON = {"@id": BASE + "/#berkant-gokbel"}
SAME_AS = [
    "https://www.instagram.com/bgstudio.arch/",
    "https://www.facebook.com/bgstudio.archtr",
    "https://armut.com/hizmetveren/berkant-gokbel-aydin-kusadasi-mimar_86004669",
    "https://www.google.com/search?kgmid=/g/11zd0dlpkd",
    "https://maps.google.com/?cid=10141995129482116089",
]
PROJECT_IMAGES = [
    ("coastal-residence-01.webp", "Kuşadası deniz manzaralı lüks villa mimari tasarımı ve 3D görselleştirmesi"),
    ("marina-interior-01.webp", "Marina manzaralı konut iç mekân tasarımı"),
    ("modern-clinic-01.webp", "Modern klinik mimari tasarımı ve iç mekân görselleştirmesi"),
    ("alpine-stone-house-01.webp", "Taş ve ahşap dağ evi mimari konsepti"),
    ("marina-bistro-01.webp", "Marina restoran ve bistro ticari mekân tasarımı"),
    ("stone-courtyard-house-01.webp", "Avlulu taş villa mimari tasarımı"),
]
PAGES = {
    "index.html": BASE + "/",
    "kusadasi-mimar/index.html": BASE + "/kusadasi-mimar/",
}
# Hizmet ve rehber sayfaları: sayfa_uret.py üretir (şema, tarih ve SSS orada).
# Burada yalnızca site haritasına eklenirler.
GENERATED = [
    "hizmetler/kusadasi-villa-projesi/index.html",
    "hizmetler/kusadasi-ic-mimarlik/index.html",
    "hizmetler/uygulama-projesi-ve-ruhsat/index.html",
    "hizmetler/3d-mimari-gorsellestirme/index.html",
    "rehber/index.html",
    "rehber/arsa-almadan-once-imar-kontrolu/index.html",
    "rehber/mimari-proje-ucreti-nasil-belirlenir/index.html",
    "rehber/kusadasi-villa-yapim-sureci/index.html",
    "rehber/iskan-ve-yapi-denetimi/index.html",
    "rehber/deprem-yonetmeligi-ve-zemin-etudu/index.html",
    "hizmetler/kusadasi-ev-tadilati/index.html",
    "rehber/tadilat-ruhsati-gerekir-mi/index.html",
    "rehber/kusadasi-insaat-tadilat-yasagi/index.html",
    "rehber/ruhsat-projesi-nedir/index.html",
    "rehber/kusadasinda-mimar-nasil-secilir/index.html",
    "hizmet-bolgeleri/selcuk-mimar/index.html",
    "hizmet-bolgeleri/soke-mimar/index.html",
    "hizmet-bolgeleri/didim-mimar/index.html",
    "hizmet-bolgeleri/aydin-mimar/index.html",
    "hizmet-bolgeleri/izmir-mimar/index.html",
    "hizmetler/index.html",
    "hizmet-bolgeleri/index.html",
]
# Tarihi izlenir ama aranması gerekmediği için (noindex) site haritasına girmez.
UNLISTED = ["kvkk/index.html", "cerez-politikasi/index.html"]
DATES_FILE = ROOT / "_seo" / "tarihler.json"


def content_hash(src):
    """Ziyaretçinin okuduğu metnin özeti: başlık, açıklama, <main> metni ve görsel açıklamaları."""
    title = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)"', src).group(1)
    body = re.search(r"<main\b.*?</main>", src, re.S).group(0)
    alts = " ".join(re.findall(r'\balt="([^"]*)"', body))
    body = re.sub(r"<(script|style|svg)\b.*?</\1>|<!--.*?-->|<time\b.*?</time>", " ", body, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", " ".join([title, desc, body, alts])))
    return hashlib.sha1(re.sub(r"\s+", " ", text).strip().encode("utf-8")).hexdigest()[:12]


def check_date():
    """SITE_UPDATED elle yazılır: olmayan ya da gelecekteki bir gün hiçbir dosyaya yazılmaz."""
    try:
        ok = date.fromisoformat(SITE_UPDATED).isoformat() == SITE_UPDATED
    except ValueError:
        ok = False
    if not ok:
        raise SystemExit(f"SITE_UPDATED geçerli bir gün değil: {SITE_UPDATED} (örnek: 2027-01-31)")
    if SITE_UPDATED > date.today().isoformat():
        raise SystemExit(f"SITE_UPDATED gelecekte: {SITE_UPDATED}")


def page_dates():
    """tarihler.json'un güncel hali: metni değişen sayfanın tarihi SITE_UPDATED olur."""
    old = json.loads(DATES_FILE.read_text(encoding="utf-8")) if DATES_FILE.exists() else {}
    out, changed = {}, []
    for path in [*PAGES, *GENERATED, *UNLISTED]:
        h = content_hash(io.open(ROOT / path, encoding="utf-8").read())
        same = old.get(path, {}).get("ozet") == h
        out[path] = {"ozet": h, "tarih": old[path]["tarih"] if same else SITE_UPDATED}
        if not same:
            changed.append(path)
    today = date.today().isoformat()
    if changed and SITE_UPDATED != today:
        raise SystemExit(f"Metni değişen sayfa var ama SITE_UPDATED eski ({SITE_UPDATED}). "
                         f"_seo/seo_sync.py içinde {today} yapın. Sayfalar: " + ", ".join(changed))
    return out


DATES = {}
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
TIME_RE = re.compile(r'(<span class="site-updated">.*?<time datetime=")[^"]*(">)[^<]*(</time>)', re.S)


def footer_dates(src, path):
    """Alt bilgi her sayfada aynı: "© yıl" ve "Son güncelleme" SITE_UPDATED'dan gelir."""
    out, n = TIME_RE.subn(lambda m: m.group(1) + SITE_UPDATED + m.group(2) + tr_date(SITE_UPDATED) + m.group(3), src)
    if n != 1:
        raise SystemExit(f"{path}: 'site-updated' <time> bulunamadı ({n})")
    return re.sub(r"© \d{4}", "© " + SITE_UPDATED[:4], out)


def tr_date(iso):
    y, m, d = iso.split("-")
    return f"{d}.{m}.{y}"


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def faq_from_html(src):
    block = re.search(r'<div class="lp-faq">(.*?)</div>', src, re.S).group(1)
    items = re.findall(r"<details>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>", block, re.S)
    return [
        {"@type": "Question", "name": strip_tags(q),
         "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
        for q, a in items
    ]


def update_graph(path, graph, src):
    by_type = {}
    for node in graph:
        t = node.get("@type")
        for k in (t if isinstance(t, list) else [t]):
            by_type.setdefault(k, node)
    page = by_type["WebPage"]
    page["dateModified"] = DATES[path]["tarih"]
    page["name"] = strip_tags(re.search(r"<title>(.*?)</title>", src, re.S).group(1))
    # primaryImageOfPage yalnız WebPage özelliğidir
    by_type.get("Organization", {}).pop("primaryImageOfPage", None)
    for node in graph:
        for point in node.get("contactPoint", []) if isinstance(node.get("contactPoint"), list) else []:
            point["availableLanguage"] = ["tr", "en"]
    page["author"] = PERSON
    page["publisher"] = ORG
    page["inLanguage"] = "tr-TR"
    biz = by_type.get("LocalBusiness")
    if biz is not None:
        biz["sameAs"] = SAME_AS
        biz["logo"] = BASE + "/logo.webp"
        biz["image"] = [BASE + "/" + f for f, _ in PROJECT_IMAGES[:3]]
        biz["knowsLanguage"] = ["tr", "en"]
    if path.startswith("kusadasi-mimar"):
        faq = by_type["FAQPage"]
        faq["mainEntity"] = faq_from_html(src)
        faq["isPartOf"] = {"@id": page["@id"]}
        page["hasPart"] = {"@id": faq["@id"]}
        page["primaryImageOfPage"] = {"@type": "ImageObject", "url": BASE + "/whatsapp-preview.jpg",
                                      "width": 1200, "height": 630}
    return graph


META_RE = re.compile(r"(const META=)(\{.*?\}\});")
EN_META = {
    "title": "Architecture Office in Kuşadası | BG Studio Architecture",
    "description": "Architect in Kuşadası: architectural design, construction documentation, interiors and 3D visualization for villas, homes and commercial projects.",
}


def sync_i18n_meta(src):
    """Ana sayfadaki dil betiği <title> ve açıklamayı yüklemede yeniden yazar.
    TR değerlerini <head>'deki değerlerle eşitler, böylece ikisi ayrışmaz."""
    title = html.unescape(re.search(r"<title>(.*?)</title>", src, re.S).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', src).group(1))
    m = META_RE.search(src)
    meta = json.loads(m.group(2))
    meta["tr"].update(title=title, ogTitle=title, description=desc)
    meta["en"].update(title=EN_META["title"], ogTitle=EN_META["title"], description=EN_META["description"])
    return src[:m.start()] + m.group(1) + json.dumps(meta, ensure_ascii=False) + ";" + src[m.end():]


def sync_page(path):
    p = ROOT / path
    src = io.open(p, encoding="utf-8", newline="").read()
    compact = path == "index.html"

    def repl(m):
        data = json.loads(m.group(2))
        graph = data["@graph"] if "@graph" in data else [data]
        update_graph(path, graph, src)
        if compact:
            body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        else:
            body = "\n" + json.dumps(data, ensure_ascii=False, indent=2) + "\n    "
        return m.group(1) + body + m.group(3)

    out = LD_RE.sub(repl, src, count=1)
    if compact:
        out = sync_i18n_meta(out)
    return p, src, footer_dates(out, path)


def sync_generated(path):
    """sayfa_uret.py bütün sayfalara aynı günü yazar; burada sayfanın kendi tarihi konur."""
    p = ROOT / path
    src = io.open(p, encoding="utf-8", newline="").read()
    day = DATES[path]["tarih"]
    out = re.sub(r'("dateModified": ")[^"]*(")', r"\g<1>" + day + r"\g<2>", src)
    out = re.sub(r'(Güncelleme: <time datetime=")[^"]*(">)[^<]*(</time>)', r"\g<1>" + day + r"\g<2>" + tr_date(day) + r"\g<3>", out)
    return p, src, footer_dates(out, path)


def sync_404():
    p = ROOT / "404.html"
    src = io.open(p, encoding="utf-8", newline="").read()
    return p, src, footer_dates(src, "404.html")


def page_images(path):
    src = io.open(ROOT / path, encoding="utf-8").read()
    if path == "index.html":
        return [(BASE + "/" + f, cap) for f, cap in PROJECT_IMAGES]
    seen, out = set(), []
    for tag in re.findall(r"<img[^>]+>", src):
        s = re.search(r'src="([^"]+)"', tag)
        a = re.search(r'alt="([^"]*)"', tag)
        if not s or not a or not a.group(1):
            continue
        url = s.group(1)
        url = url if url.startswith("http") else BASE + "/" + url.lstrip("/")
        if url not in seen:
            seen.add(url)
            out.append((url, html.unescape(a.group(1))))
    return out


def build_sitemap():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
             '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    entries = list(PAGES.items()) + [(p, BASE + "/" + p[:-len("index.html")]) for p in GENERATED]
    for path, url in entries:
        lines += ["  <url>", f"    <loc>{url}</loc>", f"    <lastmod>{DATES[path]['tarih']}</lastmod>"]
        for img, cap in page_images(path):
            lines += ["    <image:image>", f"      <image:loc>{html.escape(img)}</image:loc>", "    </image:image>"]
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def sync_llms():
    p = ROOT / "llms.txt"
    src = io.open(p, encoding="utf-8", newline="").read()
    out, n = re.subn(r"(Son güncelleme: )\d{4}-\d{2}-\d{2}", r"\g<1>" + SITE_UPDATED, src)
    if n != 1:
        raise SystemExit("llms.txt: 'Son güncelleme: YYYY-AA-GG' satırı bulunamadı")
    return p, src, out


def main():
    check = "--check" in sys.argv
    check_date()
    DATES.update(page_dates())
    changes = [sync_page(p) for p in PAGES] + [sync_generated(p) for p in GENERATED + UNLISTED] + [sync_404(), sync_llms()]
    old_dates = io.open(DATES_FILE, encoding="utf-8", newline="").read() if DATES_FILE.exists() else ""
    changes.append((DATES_FILE, old_dates, json.dumps(DATES, ensure_ascii=False, indent=1) + "\n"))
    sm = ROOT / "sitemap.xml"
    changes.append((sm, io.open(sm, encoding="utf-8", newline="").read(), build_sitemap()))
    dirty = [str(p.relative_to(ROOT)) for p, old, new in changes if old != new]
    if check:
        if dirty:
            print("Senkron dışı:", ", ".join(dirty))
            sys.exit(1)
        print("Tamam: dosyalar senkron, site tarihi", SITE_UPDATED)
        return
    for p, old, new in changes:
        if old != new:
            io.open(p, "w", encoding="utf-8", newline="").write(new)
    print("Güncellendi:", ", ".join(dirty) or "değişiklik yok")


if __name__ == "__main__":
    main()
