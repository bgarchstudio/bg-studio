# -*- coding: utf-8 -*-
"""Builds the service and guide pages from the /kusadasi-mimar/ page's design.

Run from the site root:  python -I _seo/sayfa_uret.py
Content lives in _seo/sayfa_icerik.py; shared CSS, widgets and scripts are
taken from kusadasi-mimar/index.html so every page stays in one visual system.
"""
import io, json, os, re, sys, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sayfa_icerik import SERVICES, GUIDES, GUIDE_HUB, UPDATED, UPDATED_TR  # noqa: E402

SITE = "https://bgstudio.com.tr"
ORG = SITE + "/#bg-studio-architecture"

src = io.open(os.path.join(ROOT, "kusadasi-mimar", "index.html"), encoding="utf-8").read()

def between(a, b):
    i = src.index(a); j = src.index(b, i)
    return src[i:j]

BASE_CSS = between("    <style>\n", "    </style>\n") + "    </style>\n"
COPY_GUARD = between('    <style id="copy-guard">', "</head>")
WIDGETS = between('    <div class="whatsapp-widget', "    <script>\n        // Scroll reveal")
BACK_TOP = between("    <script>\n        // Back-to-top", "    <script>\n        // Google Analytics")
ANALYTICS = between("    <script>\n        // Google Analytics", "</body>")

EXTRA_CSS = """    <style>
        ::selection{background:var(--gold);color:#050505}
        /* Split hero: copy left, a project image right in its own 4:5 frame. */
        .lp-hero.split::before{display:none}
        .lp-hero.split .rail{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:56px;align-items:center}
        .lp-hero.split h1{font-size:clamp(2.3rem,5.2vw,4.2rem)}
        .lp-hero-figure{position:relative;margin:0;aspect-ratio:4/5;max-height:70vh;overflow:hidden;border:1px solid rgba(255,255,255,.08);background:#0c0c0c}
        .lp-hero-figure img{width:100%;height:100%;object-fit:cover}
        .lp-hero-figure figcaption{position:absolute;left:0;right:0;bottom:0;padding:40px 16px 14px;background:linear-gradient(to top,rgba(0,0,0,.8),transparent);color:var(--gold-soft);font-size:12px}
        .lp-hero.split .lp-crumbs{padding-bottom:40px}
        .lp-byline{margin-top:28px;color:var(--muted);font-size:13.5px}
        .lp-byline strong{color:var(--text);font-weight:500}

        /* Scope list: what the service delivers, two columns of ruled rows. */
        .lp-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:48px;margin-top:36px;border-top:1px solid var(--line);list-style:none}
        .lp-list li{padding:24px 0;border-bottom:1px solid var(--line)}
        .lp-list h3{font-family:"Cormorant Garamond",serif;font-size:1.55rem;font-weight:500;line-height:1.15}
        .lp-list p{margin-top:6px;color:var(--muted)}

        /* Related pages */
        .lp-related{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:0 40px;margin-top:30px;border-top:1px solid var(--line)}
        .lp-related a{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:20px 0;border-bottom:1px solid var(--line);text-decoration:none;font-family:"Cormorant Garamond",serif;font-size:1.4rem;line-height:1.2;transition:color .3s ease}
        .lp-related a small{display:block;margin-top:6px;color:var(--muted);font-family:"Inter",sans-serif;font-size:13px;line-height:1.5}
        .lp-related a::after{content:"\\2197";flex:0 0 auto;color:var(--gold);font-family:"Inter",sans-serif;font-size:15px;transition:transform .35s cubic-bezier(.22,1,.36,1)}
        @media (hover:hover) and (pointer:fine){
            .lp-related a:hover{color:var(--gold-soft)}
            .lp-related a:hover::after{transform:translate(3px,-3px)}
        }

        /* Long-form guide: sticky contents on wide screens, a 68ch reading column. */
        .lp-article{display:grid;grid-template-columns:230px minmax(0,1fr);gap:72px;padding:72px 0 88px;border-bottom:1px solid var(--line)}
        .lp-toc{position:sticky;top:96px;align-self:start}
        .lp-toc strong{display:block;margin-bottom:14px;font-family:"Space Grotesk",sans-serif;font-size:13px;font-weight:700}
        .lp-toc ol{list-style:none;border-left:1px solid var(--line)}
        .lp-toc a{display:block;padding:7px 0 7px 16px;margin-left:-1px;border-left:1px solid transparent;color:var(--muted);font-size:13.5px;line-height:1.45;text-decoration:none;transition:color .25s ease,border-color .25s ease}
        .lp-toc a:hover,.lp-toc a.is-current{color:var(--text);border-left-color:var(--gold)}
        .lp-prose{max-width:68ch;font-size:1.06rem;line-height:1.78;color:rgba(243,241,237,.84)}
        .lp-prose > p:first-child{font-family:"Cormorant Garamond",serif;font-size:1.45rem;line-height:1.5;color:var(--text)}
        .lp-prose h2{margin:64px 0 16px;font-family:"Cormorant Garamond",serif;font-weight:500;font-size:clamp(1.8rem,3.2vw,2.35rem);line-height:1.12;color:var(--text);scroll-margin-top:96px;text-wrap:balance}
        .lp-prose h2:first-of-type{margin-top:48px}
        .lp-prose h3{margin:32px 0 8px;font-family:"Space Grotesk",sans-serif;font-size:1.05rem;font-weight:700;color:var(--text)}
        .lp-prose p{margin:0 0 18px}
        .lp-prose ul,.lp-prose ol{margin:0 0 22px;padding-left:1.2em}
        .lp-prose li{margin:0 0 9px;padding-left:4px}
        .lp-prose li::marker{color:var(--gold)}
        .lp-prose strong{color:var(--text);font-weight:500}
        .lp-prose a{color:var(--gold-soft);text-underline-offset:3px;text-decoration-thickness:1px}
        .lp-prose a.lp-btn{text-decoration:none}
        .lp-prose a.lp-btn-primary{color:#050505}
        .lp-prose dl{margin:0 0 24px;border-top:1px solid var(--line)}
        .lp-prose dt{padding-top:16px;color:var(--text);font-family:"Space Grotesk",sans-serif;font-size:.98rem;font-weight:700}
        .lp-prose dd{padding:4px 0 16px;border-bottom:1px solid var(--line)}
        .lp-note-box{margin:30px 0;padding:22px 24px;border:1px solid rgba(198,168,124,.32);background:rgba(198,168,124,.05)}
        .lp-note-box p:last-child{margin-bottom:0}

        @media (max-width:900px){
            .lp-hero.split .rail{grid-template-columns:1fr;gap:36px}
            .lp-hero-figure{max-height:none;aspect-ratio:16/11}
            .lp-list{grid-template-columns:1fr}
            .lp-article{grid-template-columns:1fr;gap:28px;padding-top:48px}
            .lp-toc{position:static;padding:18px 20px;border:1px solid var(--line)}
            .lp-toc ol{border-left:0}
            .lp-toc a{padding:6px 0;border-left:0;margin-left:0}
        }
    </style>
"""

REVEAL = """    <script>
        // Scroll reveal for lists and cards; long-form text stays still while reading.
        (function () {
            var root = document.documentElement;
            try {
                if (!('IntersectionObserver' in window)) { root.classList.remove('js'); return; }
                var targets = document.querySelectorAll('.lp-section h2, .lp-section .rail > p, .lp-contact h2, .lp-list li, .lp-work a, .lp-steps li, .lp-faq details, .lp-related a, .lp-nap > div');
                targets.forEach(function (el) {
                    el.classList.add('rv');
                    var parent = el.parentNode, order = parent.__rvCount || 0;
                    parent.__rvCount = order + 1;
                    el.style.setProperty('--rv-delay', Math.min(order * 0.06, 0.3) + 's');
                });
                var io = new IntersectionObserver(function (entries) {
                    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
                }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
                targets.forEach(function (el) { io.observe(el); });

                // Contents list follows the heading being read.
                var links = document.querySelectorAll('.lp-toc a');
                if (links.length) {
                    var map = {};
                    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
                    var spy = new IntersectionObserver(function (entries) {
                        entries.forEach(function (e) {
                            if (!e.isIntersecting) return;
                            links.forEach(function (a) { a.classList.remove('is-current'); });
                            var a = map[e.target.id]; if (a) a.classList.add('is-current');
                        });
                    }, { rootMargin: '-20% 0px -70% 0px' });
                    document.querySelectorAll('.lp-prose h2[id]').forEach(function (h) { spy.observe(h); });
                }
            } catch (error) { root.classList.remove('js'); }
        })();
    </script>

"""

def esc(t):
    return html.escape(t, quote=True)

def wa_link(msg):
    return "https://wa.me/905302466903?text=" + quote(msg)

def head(p, ld):
    url = SITE + p["path"]
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">

    <title>{esc(p['title'])}</title>
    <meta name="description" content="{esc(p['description'])}">
    <meta name="author" content="Mimar Berkant Gökbel">
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <link rel="canonical" href="{url}">
    <link rel="alternate" hreflang="tr-TR" href="{url}">

    <meta property="og:title" content="{esc(p['title'])}">
    <meta property="og:description" content="{esc(p['description'])}">
    <meta property="og:url" content="{url}">
    <meta property="og:type" content="{'article' if p.get('article') else 'website'}">
    <meta property="og:locale" content="tr_TR">
    <meta property="og:site_name" content="BG Studio Architecture">
    <meta property="og:image" content="{SITE}/{p['image']}.webp">
    <meta property="og:image:alt" content="{esc(p['image_alt'])}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="theme-color" content="#050505">
    <meta name="color-scheme" content="dark">

    <script>document.documentElement.classList.add('js');</script>
    <link rel="icon" href="/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png">
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
    <link rel="manifest" href="/site.webmanifest">

    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500&family=Space+Grotesk:wght@500;700&display=swap">

    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>

{BASE_CSS}{EXTRA_CSS}
{COPY_GUARD}</head>
"""

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def crumbs_html(items):
    parts = [f'<a href="{u}"{" lang=\"en\"" if u == "/" else ""}>{esc(n)}</a>' for n, u in items[:-1]] + [f"<span>{esc(items[-1][0])}</span>"]
    return '                <nav class="lp-crumbs" aria-label="Sayfa konumu">\n                    ' + " / ".join(parts) + "\n                </nav>\n"

def nav(msg):
    return f"""<body>
    <header class="lp-nav">
        <div class="rail">
            <a class="lp-logo" href="/" aria-label="BG Studio Architecture ana sayfa">BG STUDIO</a>
            <a class="lp-nav-cta" href="{esc(wa_link(msg))}" target="_blank" rel="noopener noreferrer">Teklif Al</a>
        </div>
    </header>

    <main>
"""

def hero(p, items, byline=""):
    return f"""        <section class="lp-hero split">
            <div class="rail">
                <div>
{crumbs_html(items)}                    <h1>{p['h1']} <em>{p['h1_em']}</em></h1>
                    <p class="lp-lead">{p['lead']}</p>
                    <div class="lp-actions">
                        <a class="lp-btn lp-btn-primary" href="{esc(wa_link(p['wa']))}" target="_blank" rel="noopener noreferrer">WhatsApp'tan yazın</a>
                        <a class="lp-btn" href="{p.get('second_href', '/#contact')}">{p.get('second_label', 'Proje formunu doldurun')}</a>
                    </div>{byline}
                </div>
                <figure class="lp-hero-figure">
                    <img src="/{p['image']}-900.webp" srcset="/{p['image']}-736.webp 736w, /{p['image']}-900.webp 900w, /{p['image']}.webp 1122w" sizes="(max-width: 900px) 100vw, 40vw" width="900" height="1125" alt="{esc(p['image_alt'])}" fetchpriority="high" decoding="async">
                    <figcaption>{esc(p['image_caption'])}</figcaption>
                </figure>
            </div>
        </section>

"""

def section(h2_id, h2, inner, intro=""):
    intro_html = f"\n                <p>{intro}</p>" if intro else ""
    return f"""        <section class="lp-section" aria-labelledby="{h2_id}">
            <div class="rail">
                <h2 id="{h2_id}">{h2}</h2>{intro_html}
{inner}            </div>
        </section>

"""

def scope_list(items):
    li = "".join(f"                    <li><h3>{esc(t)}</h3><p>{d}</p></li>\n" for t, d in items)
    return f'                <ul class="lp-list">\n{li}                </ul>\n'

def steps(items):
    li = "".join(f"                    <li><div><h3>{esc(t)}</h3><p>{d}</p></div></li>\n" for t, d in items)
    return f'                <ol class="lp-steps">\n{li}                </ol>\n'

def work(items):
    a = "".join(f"""                    <a href="/#projects">
                        <img src="/{img}-560.webp" width="560" height="700" alt="{esc(alt)}" loading="lazy" decoding="async">
                        <span>{esc(name)}<small>{esc(sub)}</small></span>
                    </a>
""" for img, alt, name, sub in items)
    return (f'                <div class="lp-work">\n{a}                </div>\n'
            '                <p class="lp-note">Görseller, proje ve görselleştirme çalışmalarımızdan seçilmiştir.</p>\n'
            '                <a class="lp-link" href="/#projects">Tüm projeleri görün <span aria-hidden="true">↗</span></a>\n')

def faq(items):
    d = "".join(f"                    <details>\n                        <summary>{esc(q)}</summary>\n                        <p>{a}</p>\n                    </details>\n" for q, a in items)
    return f'                <div class="lp-faq">\n{d}                </div>\n'

def related(items):
    a = "".join(f'                    <a href="{u}"><span>{esc(t)}<small>{esc(s)}</small></span></a>\n' for t, u, s in items)
    return f'                <div class="lp-related">\n{a}                </div>\n'

def contact(p):
    return f"""        <section class="lp-contact" aria-labelledby="iletisim-baslik">
            <div class="rail">
                <h2 id="iletisim-baslik">Projenizi konuşalım <em>Kuşadası'nda bir mimarla</em></h2>
                <address class="lp-nap">
                    <div><span>Ofis</span>BG Studio Architecture<br>Kuşadası, Aydın</div>
                    <div><span>Telefon · WhatsApp</span><a href="tel:+905302466903">0530 246 69 03</a></div>
                    <div><span>E-posta</span><a href="mailto:bgstudio.arch@gmail.com">bgstudio.arch@gmail.com</a></div>
                    <div><span>Çalışma saatleri</span>Pazartesi – Cumartesi, 10:00 – 19:00</div>
                </address>
                <div class="lp-actions">
                    <a class="lp-btn lp-btn-primary" href="{esc(wa_link(p['wa']))}" target="_blank" rel="noopener noreferrer">WhatsApp'tan yazın</a>
                    <a class="lp-btn" href="https://maps.google.com/?cid=10141995129482116089" target="_blank" rel="noopener noreferrer">Google Haritalar'da görün</a>
                </div>
            </div>
        </section>
    </main>

    <footer class="lp-footer">
        <div class="rail">
            <span>© 2026 BG Studio Architecture · Mimar Berkant Gökbel · <span class="site-updated">Son güncelleme: <time datetime="{UPDATED}">{UPDATED_TR}</time></span></span>
            <span><a href="/">Ana sayfa</a> · <a href="/kusadasi-mimar/">Kuşadası Mimar</a> · <a href="/rehber/">Rehber</a> · <a href="https://www.instagram.com/bgstudio.arch/" target="_blank" rel="noopener noreferrer">Instagram</a> · <a href="https://maps.google.com/?cid=10141995129482116089" target="_blank" rel="noopener noreferrer">Google Haritalar</a></span>
        </div>
    </footer>

"""

def tail():
    return WIDGETS + REVEAL + BACK_TOP + ANALYTICS + "</body>\n</html>\n"

def faq_ld(items):
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}

def write(path, text):
    out = os.path.join(ROOT, path.strip("/").replace("/", os.sep), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    io.open(out, "w", encoding="utf-8", newline="\n").write(text)
    print("yazıldı:", path)

def build_service(p):
    items = [("BG Studio Architecture", "/"), ("Kuşadası Mimar", "/kusadasi-mimar/"), (p["crumb"], p["path"])]
    url = SITE + p["path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": url + "#service"},
         "dateModified": UPDATED, "primaryImageOfPage": SITE + "/" + p["image"] + ".webp"},
        {"@type": "Service", "@id": url + "#service", "name": p["service_name"], "serviceType": p["service_type"],
         "description": p["description"], "provider": {"@id": ORG},
         "areaServed": [{"@type": "City", "name": n} for n in ("Kuşadası", "Davutlar", "Güzelçamlı", "Söke", "Selçuk", "Didim", "Aydın")],
         "url": url},
        crumbs_ld(items), faq_ld(p["faq"])]}
    body = hero(p, items)
    body += section("kapsam-baslik", p["scope_h2"], scope_list(p["scope"]), p["scope_intro"])
    body += section("yaklasim-baslik", p["approach_h2"], "", p["approach"])
    body += section("surec-baslik", p["steps_h2"], steps(p["steps"]))
    body += section("calismalar-baslik", "Seçili çalışmalar", work(p["work"]))
    body += section("sss-baslik", "Sık sorulan sorular", faq(p["faq"]))
    body += section("ilgili-baslik", "İlgili sayfalar", related(p["related"]))
    write(p["path"], head(p, ld) + nav(p["wa"]) + body + contact(p) + tail())

def build_guide(p):
    items = [("BG Studio Architecture", "/"), ("Rehber", "/rehber/"), (p["crumb"], p["path"])]
    url = SITE + p["path"]
    words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": p["headline"], "description": p["description"],
         "inLanguage": "tr-TR", "mainEntityOfPage": url, "image": SITE + "/" + p["image"] + ".webp",
         "datePublished": p["published"], "dateModified": UPDATED, "wordCount": words,
         "author": {"@type": "Person", "name": "Berkant Gökbel", "jobTitle": "Mimar", "url": SITE + "/"},
         "publisher": {"@id": ORG}},
        crumbs_ld(items)]}
    mins = max(3, round(words / 200))
    byline = f'\n                    <p class="lp-byline"><strong>Mimar Berkant Gökbel</strong> · {mins} dakikalık okuma · Güncelleme: <time datetime="{UPDATED}">{UPDATED_TR}</time></p>'
    toc = "".join(f'                    <li><a href="#{i}">{esc(t)}</a></li>\n' for i, t in re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', p["body"]))
    body = hero(p, items, byline)
    body += f"""        <div class="rail lp-article">
            <nav class="lp-toc" aria-label="İçindekiler">
                <strong>Bu yazıda</strong>
                <ol>
{toc}                </ol>
            </nav>
            <article class="lp-prose">
{p['body']}
            </article>
        </div>

"""
    body += section("ilgili-baslik", "İlgili sayfalar", related(p["related"]))
    write(p["path"], head(p, ld) + nav(p["wa"]) + body + contact(p) + tail())

def build_hub(p):
    items = [("BG Studio Architecture", "/"), ("Rehber", "/rehber/")]
    url = SITE + p["path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"},
         "hasPart": [{"@type": "Article", "headline": g["headline"], "url": SITE + g["path"]} for g in GUIDES]},
        crumbs_ld(items)]}
    body = hero(p, items)
    body += section("yazilar-baslik", "Yazılar", related([(g["headline"], g["path"], g["description"]) for g in GUIDES]), p["intro"])
    body += section("hizmet-baslik", "Hizmetler", related([(s["crumb"], s["path"], s["card"]) for s in SERVICES]))
    write(p["path"], head(p, ld) + nav(p["wa"]) + body + contact(p) + tail())

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in SERVICES: build_service(s)
    for g in GUIDES: build_guide(g)
    build_hub(GUIDE_HUB)
