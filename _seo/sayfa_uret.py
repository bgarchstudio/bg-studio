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
from sayfa_icerik_2 import SERVICES, GUIDES, GUIDE_HUB, REGIONS, UPDATED, UPDATED_TR  # noqa: E402
from sayfa_diger import LEGAL, SERVICE_INDEX, REGION_INDEX, NOT_FOUND  # noqa: E402

SITE = "https://bgstudio.com.tr"
ORG = SITE + "/#bg-studio-architecture"

src = io.open(os.path.join(ROOT, "kusadasi-mimar", "index.html"), encoding="utf-8").read()

def between(a, b):
    i = src.index(a); j = src.index(b, i)
    return src[i:j]

BASE_CSS = between("    <style>\n", "    </style>\n") + "    </style>\n"
COPY_GUARD = between('    <style id="copy-guard">', "</head>")
WIDGETS = between('    <div class="whatsapp-widget', "    <script>\n        // Scroll reveal")
BACK_TOP = between("    <script>\n        // Back-to-top", "    <!-- Google Analytics")
MENU_JS = between("    <script>\n        // Mobile menu", "\n\n    <main>")
LANG_SWITCH = between('            <div class="lp-lang"', '            <nav class="lp-menu"')
CSP = between('    <meta http-equiv="Content-Security-Policy"', "\n    <title>")
ANALYTICS = between("    <!-- Google Analytics", "</body>")

# Footer: the home page's own markup, taken from index.html at build time, and
# its CSS as extracted from the running home page (see _seo/footer_ana.css).
home = io.open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
_fi = home.index('<footer class="site-footer footer-editorial">'); _fj = home.index("</footer>", _fi) + len("</footer>")
HOME_FOOTER = home[_fi:_fj]
FOOTER_CSS = io.open(os.path.join(ROOT, "_seo", "footer_ana.css"), encoding="utf-8").read()
# The shared back-to-top script looks for .lp-footer; these pages use the home footer.
BACK_TOP = BACK_TOP.replace("document.querySelector('.lp-footer')", "document.querySelector('.footer-editorial')")

def footer_html():
    f = HOME_FOOTER
    # Section links on the home page are in-page anchors; from here they go to the home page.
    for anchor in ("projects", "services", "process", "about", "contact"):
        f = f.replace(f'href="#{anchor}"', f'href="/#{anchor}"')
    f = re.sub(r'<time datetime="[^"]*">[^<]*</time>', f'<time datetime="{UPDATED}">{UPDATED_TR}</time>', f)
    return "    " + f + "\n\n"

EXTRA_CSS = """    <style>
        ::selection{background:var(--gold);color:#050505}
        /* ===== Same visual language as the main site: cinematic photo hero,
           caps + gold italic headings, numbered editorial rows, gold rules. ===== */

        /* Thin gold progress line. */
        .lp-progress{position:fixed;top:0;left:0;right:0;z-index:60;height:2px;background:linear-gradient(90deg,var(--gold),var(--gold-soft));transform:scaleX(0);transform-origin:left;pointer-events:none}

        /* Hero: the project photo fills the screen, the title sits low on the left. */
        .lp-hero.cine{min-height:min(100svh,1000px);padding-bottom:88px;border-bottom:0}
        .lp-hero.cine.short{min-height:min(86svh,860px)}
        @media (max-width:1024px){.lp-hero.cine,.lp-hero.cine.short{min-height:0}}
        .lp-hero.cine::before{display:none}
        .lp-hero.cine::after{background:linear-gradient(90deg,rgba(5,5,5,.92) 0%,rgba(5,5,5,.74) 62%,rgba(5,5,5,.2) 100%),linear-gradient(180deg,rgba(5,5,5,.62) 0%,transparent 24%,transparent 58%,#050505 100%)}
        @media (max-width:1024px){.lp-hero.cine::after{background:linear-gradient(180deg,rgba(5,5,5,.3) 0%,rgba(5,5,5,.6) 19%,rgba(5,5,5,.64) 46%,rgba(5,5,5,.84) 70%,#050505 100%)}}
        .lp-photo{position:absolute;inset:-6% 0 0;z-index:-2;overflow:hidden;background:#050505}
        .lp-photo img{width:100%;height:100%;object-fit:cover;object-position:center 45%;transform-origin:64% 42%}
        .js .lp-photo img{animation:lpKen 2.6s cubic-bezier(.22,1,.36,1) both}
        @keyframes lpKen{from{opacity:.25;transform:scale(1.14)}to{opacity:1;transform:scale(1)}}
        .lp-hero.cine .rail{position:relative}
        .lp-copy{position:relative;isolation:isolate;max-width:900px}
        /* Soft dark field behind the copy, so small type stays readable on bright photos. */
        .lp-copy::before{content:"";position:absolute;inset:-90px -40px -40px;z-index:-1;background:linear-gradient(180deg,transparent,rgba(5,5,5,.66) 84px,rgba(5,5,5,.66));-webkit-mask-image:linear-gradient(90deg,#000 70%,transparent);mask-image:linear-gradient(90deg,#000 70%,transparent);pointer-events:none}
        @media (max-width:900px){.lp-copy::before{inset:-90px -20px -60px;-webkit-mask-image:none;mask-image:none}}
        .lp-hero.cine .lp-crumbs{box-sizing:border-box;min-height:68px;padding-bottom:30px;line-height:19px}
        .lp-hero.cine h1{font-size:clamp(2.7rem,7.4vw,6.6rem);line-height:.92;letter-spacing:-.04em;text-wrap:balance}
        .lp-hero.cine h1 em{margin-top:12px;font-size:.74em;line-height:1.02}
        .lp-hero.cine .lp-lead{color:rgba(243,241,237,.78);text-shadow:0 2px 20px rgba(0,0,0,.5)}
        .lp-hero-meta{position:absolute;right:0;bottom:4px;display:grid;justify-items:end;gap:10px;text-align:right;color:rgba(255,255,255,.62);font-family:"Space Grotesk",sans-serif;font-size:11.5px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
        .lp-hero-meta b{color:var(--gold);font-weight:700}
        .lp-hero-meta b::after{content:"";display:block;width:56px;height:1px;margin:12px 0 4px auto;background:rgba(198,168,124,.6)}
        .js .lp-hero-meta,.js .lp-byline{animation:lpIn .8s ease .5s both;--in-y:0px}
        .lp-byline{margin-top:28px;color:rgba(255,255,255,.62);font-size:13.5px}
        .lp-byline strong{color:var(--text);font-weight:500}

        /* Section heads: meta line, then caps word over a gold italic line, intro on the right. */
        .lp-section{padding:112px 0;border-bottom:0}
        .lp-meta{display:flex;justify-content:space-between;gap:20px;margin-bottom:44px;padding-bottom:16px;border-bottom:1px solid var(--line);color:var(--gold);font-family:"Space Grotesk",sans-serif;font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
        .lp-meta span:last-child{color:rgba(255,255,255,.5)}
        .lp-section .rail > p.lp-meta{max-width:none;margin-top:0;font-size:12px}
        .lp-section .rail > p.lp-note{margin-top:0}
        .lp-head{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:56px;align-items:end}
        .lp-head.solo{grid-template-columns:1fr}
        .lp-section .lp-head h2{max-width:none;font-family:"Space Grotesk",sans-serif;font-weight:700;font-size:clamp(2.5rem,6vw,5rem);line-height:.92;letter-spacing:-.04em;text-transform:uppercase}
        .lp-head h2 em{display:block;margin-top:14px;color:var(--gold-soft);font-family:"Cormorant Garamond",serif;font-style:italic;font-weight:500;font-size:clamp(1.55rem,2.8vw,2.45rem);line-height:1.1;letter-spacing:-.01em;text-transform:none;text-wrap:balance}
        .lp-head-intro{padding-left:24px;border-left:1px solid rgba(198,168,124,.55);color:rgba(255,255,255,.72);font-family:"Cormorant Garamond",serif;font-size:clamp(1.2rem,1.6vw,1.45rem);font-weight:500;line-height:1.5}

        /* Scope: numbered rows; the stage beside them shows a project for the active row. */
        .lp-scope{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:64px;align-items:start;margin-top:64px}
        .lp-rows{list-style:none;counter-reset:row;border-top:1px solid var(--line)}
        .lp-rows li{position:relative;display:grid;grid-template-columns:58px minmax(0,1fr);gap:8px 18px;padding:26px 20px 26px 0;border-bottom:1px solid var(--line);transition:background-color .5s ease}
        .lp-rows li::before{counter-increment:row;content:counter(row,decimal-leading-zero);grid-row:span 2;padding:7px 0 0 6px;color:rgba(198,168,124,.62);font-family:"Space Grotesk",sans-serif;font-size:12px;font-weight:700;letter-spacing:2px;transition:color .35s ease}
        .lp-rows li::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;background:var(--gold);transform:scaleX(0);transform-origin:left;transition:transform .7s cubic-bezier(.22,1,.36,1)}
        .lp-rows h3{color:rgba(255,255,255,.72);font-family:"Space Grotesk",sans-serif;font-size:clamp(1.25rem,1.9vw,1.6rem);font-weight:700;line-height:1.15;letter-spacing:-.015em;transition:color .35s ease,translate .5s cubic-bezier(.22,1,.36,1)}
        .lp-rows p{max-width:58ch;color:var(--muted)}
        .lp-rows li.is-active{background:linear-gradient(90deg,rgba(198,168,124,.09),transparent 78%)}
        .lp-rows li.is-active::before{color:var(--gold-soft)}
        .lp-rows li.is-active::after{transform:scaleX(1)}
        .lp-rows li.is-active h3{color:var(--text);translate:6px 0}
        .lp-stage{position:sticky;top:104px;margin:0;aspect-ratio:4/5;max-height:calc(100svh - 140px);overflow:hidden;border:1px solid rgba(255,255,255,.08);background:#0a0a0a}
        .lp-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transform:scale(1.06);transition:opacity .8s ease,transform 1.4s cubic-bezier(.22,1,.36,1)}
        .lp-stage img.is-active{opacity:1;transform:none}
        .lp-stage-count{position:absolute;top:16px;right:16px;z-index:2;padding:7px 11px;background:rgba(5,5,5,.62);color:var(--text);font-family:"Space Grotesk",sans-serif;font-size:11.5px;font-weight:700;letter-spacing:2px}

        /* Film band: a second project photo, slow parallax, the approach as a quote. */
        .lp-film{min-height:clamp(540px,94vh,840px);border-bottom:0}
        .lp-film-media img{width:100%;height:100%;object-fit:cover;filter:brightness(.56) saturate(.92)}
        .lp-film .lp-film-quote{max-width:900px}
        .lp-film-text{max-width:640px;margin-top:26px;color:rgba(243,241,237,.84);font-family:"Cormorant Garamond",serif;font-size:clamp(1.15rem,1.6vw,1.4rem);font-weight:500;line-height:1.55;text-shadow:0 2px 18px rgba(0,0,0,.6)}

        /* Process: four columns, a gold rule draws across each in turn. */
        .lp-flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px;margin-top:64px;list-style:none}
        .lp-flow li{position:relative;padding-top:34px}
        .lp-flow li::before,.lp-flow li::after{content:"";position:absolute;top:0;left:0;right:0;height:1px}
        .lp-flow li::before{background:rgba(255,255,255,.14)}
        .lp-flow li::after{background:var(--gold);transform:scaleX(0);transform-origin:left;transition:transform 1s cubic-bezier(.65,0,.35,1) calc(var(--i,0) * .22s)}
        .lp-flow.is-drawn li::after{transform:scaleX(1)}
        .lp-flow-n{display:block;margin-bottom:26px;color:transparent;-webkit-text-stroke:1px rgba(198,168,124,.78);font-family:"Space Grotesk",sans-serif;font-size:clamp(2.8rem,4.6vw,4.2rem);font-weight:700;line-height:1;letter-spacing:-.04em;transition:color .8s ease calc(var(--i,0) * .22s + .5s)}
        .lp-flow.is-drawn .lp-flow-n{color:rgba(198,168,124,.12)}
        .lp-flow h3{margin-bottom:12px;font-family:"Cormorant Garamond",serif;font-size:1.75rem;font-weight:600;line-height:1.1}
        .lp-flow p{color:var(--muted);font-size:.98rem}

        /* Work: an offset editorial grid; photos rise in colour from grey. */
        .lp-gallery{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:26px;margin-top:64px}
        .lp-tile{position:relative;display:block;overflow:hidden;aspect-ratio:4/5;border:1px solid rgba(255,255,255,.06);background:#0a0a0a;text-decoration:none}
        .lp-tile:nth-child(4n+1){grid-column:1/span 7}
        .lp-tile:nth-child(4n+2){grid-column:8/span 5;margin-top:130px}
        .lp-tile:nth-child(4n+3){grid-column:1/span 5}
        .lp-tile:nth-child(4n+4){grid-column:6/span 7;margin-top:130px}
        .lp-tile img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) brightness(.84);transform:scale(1.08);transition:filter .9s ease,transform 1.5s cubic-bezier(.22,1,.36,1)}
        .lp-tile.in img{transform:scale(1)}
        .lp-tile::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.84) 0%,rgba(0,0,0,.2) 44%,transparent 70%);pointer-events:none}
        .lp-tile-n{position:absolute;top:18px;left:20px;z-index:2;color:var(--text);font-family:"Space Grotesk",sans-serif;font-size:12px;font-weight:700;letter-spacing:2px}
        .lp-tile-cap{position:absolute;left:22px;right:22px;bottom:22px;z-index:2;font-family:"Space Grotesk",sans-serif}
        .lp-tile-cap::before{content:"";display:block;width:42px;height:1px;margin-bottom:14px;background:rgba(198,168,124,.75);transform:scaleX(.7);transform-origin:left;transition:transform .55s ease}
        .lp-tile-cap strong{display:block;font-size:clamp(1.25rem,2vw,1.7rem);font-weight:700;line-height:1.1;letter-spacing:-.015em}
        .lp-tile-cap small{display:block;margin-top:6px;color:rgba(198,168,124,.9);font-size:11.5px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase}
        .lp-gallery-foot{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px;margin-top:40px}
        .lp-gallery-foot .lp-note{margin:0}
        .lp-gallery-foot .lp-link{margin:0}

        /* Two-up cards (guide index). */
        .lp-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;margin-top:64px}
        .lp-cards .lp-tile{grid-column:auto;margin:0;aspect-ratio:5/6}
        @media (min-width:1100px){.lp-cards{grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}.lp-cards .lp-tile{aspect-ratio:3/4}}
        .lp-tile-cap p{margin-top:12px;max-width:46ch;color:rgba(255,255,255,.72);font-family:"Inter",sans-serif;font-size:.95rem;font-weight:400;line-height:1.55}

        /* FAQ and related pages, in the same ruled-row language. */
        .lp-faq{margin-top:56px}
        .lp-faq summary{font-size:1.1rem}
        .lp-related{margin-top:56px;border-top:1px solid var(--line)}
        .lp-related a{position:relative;display:flex;justify-content:space-between;align-items:center;gap:24px;padding:30px 0;border-bottom:1px solid var(--line);color:var(--text);text-decoration:none;font-family:"Space Grotesk",sans-serif;font-size:clamp(1.4rem,2.6vw,2.1rem);font-weight:700;line-height:1.1;letter-spacing:-.02em;transition:color .3s ease}
        .lp-related a small{display:block;margin-top:10px;color:var(--muted);font-family:"Cormorant Garamond",serif;font-size:1.15rem;font-weight:500;letter-spacing:0;line-height:1.4}
        .lp-related a::after{content:"\\2197";flex:0 0 auto;display:grid;place-items:center;width:48px;height:48px;border:1px solid rgba(198,168,124,.55);border-radius:50%;color:var(--gold);font-family:"Inter",sans-serif;font-size:16px;font-weight:400;transition:background-color .35s ease,color .35s ease,transform .45s cubic-bezier(.22,1,.36,1)}
        .lp-related a::before{content:"";position:absolute;left:0;right:0;bottom:-1px;height:1px;background:var(--gold);transform:scaleX(0);transform-origin:left;transition:transform .7s cubic-bezier(.22,1,.36,1)}

        /* Contact: as large as the main site's closing call. */
        .lp-contact{padding:120px 0}
        .lp-contact h2{font-size:clamp(2.6rem,7.2vw,6.2rem);line-height:.92;letter-spacing:-.04em}

        @media (hover:hover) and (pointer:fine){
            .lp-tile:hover img{filter:none;transform:scale(1.035)}
            .lp-tile:hover .lp-tile-cap::before{transform:scaleX(1)}
            .lp-related a:hover{color:var(--gold-soft)}
            .lp-related a:hover::after{background:var(--gold);color:#050505;transform:rotate(45deg)}
            .lp-related a:hover::before{transform:scaleX(1)}
        }
        /* Touch screens have no hover: photos show in colour once they are on screen. */
        @media (hover:none){
            .lp-tile.in img{filter:none}
        }

        /* Long-form guide: sticky contents on wide screens, a 68ch reading column. */
        .lp-article{display:grid;grid-template-columns:230px minmax(0,1fr);gap:72px;padding:88px 0 96px}
        .lp-toc{position:sticky;top:96px;align-self:start}
        .lp-toc strong{display:block;margin-bottom:14px;color:var(--gold);font-family:"Space Grotesk",sans-serif;font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
        .lp-toc ol{list-style:none;border-left:1px solid var(--line)}
        .lp-toc a{display:block;padding:7px 0 7px 16px;margin-left:-1px;border-left:1px solid transparent;color:var(--muted);font-size:13.5px;line-height:1.45;text-decoration:none;transition:color .25s ease,border-color .25s ease}
        .lp-toc a:hover,.lp-toc a.is-current{color:var(--text);border-left-color:var(--gold)}
        .lp-prose{max-width:68ch;font-size:1.06rem;line-height:1.78;color:rgba(243,241,237,.84)}
        .lp-prose > p:first-child{font-family:"Cormorant Garamond",serif;font-size:1.5rem;line-height:1.5;color:var(--text)}
        .lp-prose h2{margin:72px 0 16px;font-family:"Cormorant Garamond",serif;font-weight:500;font-size:clamp(1.9rem,3.3vw,2.5rem);line-height:1.1;color:var(--text);scroll-margin-top:96px;text-wrap:balance}
        .lp-prose h2::before{content:"";display:block;width:42px;height:1px;margin-bottom:22px;background:var(--gold)}
        .lp-prose h3{margin:32px 0 8px;font-family:"Space Grotesk",sans-serif;font-size:1.05rem;font-weight:700;color:var(--text)}
        .lp-prose p{margin:0 0 18px}
        .lp-prose ul,.lp-prose ol{margin:0 0 22px;padding-left:1.2em}
        .lp-prose li{margin:0 0 9px;padding-left:4px}
        .lp-prose li::marker{color:var(--gold)}
        .lp-prose strong{color:var(--text);font-weight:500}
        .lp-prose a{color:var(--gold-soft);text-underline-offset:3px;text-decoration-thickness:1px}
        @media (hover:hover) and (pointer:fine){.lp-prose a:hover{color:var(--text)}}
        .lp-prose a.lp-btn{text-decoration:none}
        .lp-prose a.lp-btn-primary{color:#050505}
        .lp-prose dl{margin:0 0 24px;border-top:1px solid var(--line)}
        .lp-prose dt{padding-top:16px;color:var(--text);font-family:"Space Grotesk",sans-serif;font-size:.98rem;font-weight:700}
        .lp-prose dd{padding:4px 0 16px;border-bottom:1px solid var(--line)}
        .lp-note-box{margin:30px 0;padding:22px 24px;border-left:2px solid var(--gold);background:rgba(198,168,124,.06)}
        .lp-note-box p:last-child{margin-bottom:0}

        @media (max-width:1100px){
            .lp-hero-meta{display:none}
        }
        @media (max-width:900px){
            .lp-head{grid-template-columns:1fr;gap:28px}
            .lp-scope{grid-template-columns:1fr;margin-top:44px}
            .lp-stage{display:none}
            .lp-flow{grid-template-columns:1fr;gap:0;margin-top:44px}
            .lp-flow li{padding:0 0 34px 30px}
            .lp-flow li::before,.lp-flow li::after{top:0;bottom:0;right:auto;width:1px;height:auto}
            .lp-flow li::after{transform:scaleY(0);transform-origin:top}
            .lp-flow.is-drawn li::after{transform:scaleY(1)}
            .lp-flow-n{margin-bottom:14px;font-size:2.6rem}
            .lp-gallery,.lp-cards{grid-template-columns:1fr;gap:18px;margin-top:44px}
            .lp-gallery .lp-tile{grid-column:auto!important;margin-top:0!important}
            .lp-article{grid-template-columns:1fr;gap:28px;padding-top:56px}
            .lp-toc{position:static;padding:18px 20px;border:1px solid var(--line)}
            .lp-toc ol{border-left:0}
            .lp-toc a{padding:12px 0;border-left:0;margin-left:0}
        }
        @media (max-width:640px){
            .lp-section{padding:76px 0}
            .lp-hero.cine{padding-bottom:56px}
            /* Long words (görselleştirme) must fit at 320px and with text enlarged to 200%. */
            .lp-hero.cine h1{font-size:min(2.7rem,11.2vw)}
            .lp-contact h2{font-size:min(2.6rem,11.2vw)}
            .lp-section .lp-head h2{font-size:min(2.5rem,11.2vw)}
            .lp-rows li{grid-template-columns:40px minmax(0,1fr);gap:6px 12px}
            .lp-gallery-foot{display:block}
            .lp-meta span:last-child{display:none}
            .lp-gallery-foot .lp-link{margin-top:18px}
            .lp-contact{padding:88px 0}
        }
        @media (prefers-reduced-motion:reduce){
            .js .lp-photo img,.js .lp-hero-meta,.js .lp-byline{animation:none}
            .lp-tile img{transform:none}
        }
    </style>
"""

SCRIPT = """    <script>
        // Motion for the service and guide pages: reveals, the scope stage, the process
        // rules, header state, a progress line and gentle parallax (transform only).
        (function () {
            var root = document.documentElement;
            try {
                if (!('IntersectionObserver' in window)) { root.classList.remove('js'); return; }
                var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
                var targets = document.querySelectorAll('.lp-meta, .lp-head h2, .lp-head-intro, .lp-rows li, .lp-tile, .lp-flow li, .lp-faq details, .lp-related a, .lp-nap > div, .lp-contact h2, .lp-film-quote, .lp-film-text');
                targets.forEach(function (el) {
                    el.classList.add('rv');
                    var parent = el.parentNode, order = parent.__rvCount || 0;
                    parent.__rvCount = order + 1;
                    el.style.setProperty('--rv-delay', Math.min(order * 0.07, 0.35) + 's');
                });
                var io = new IntersectionObserver(function (entries) {
                    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
                }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
                targets.forEach(function (el) { io.observe(el); });

                // Process: the gold rules draw once the steps are on screen.
                var flow = document.querySelector('.lp-flow');
                if (flow) {
                    flow.querySelectorAll('li').forEach(function (li, i) { li.style.setProperty('--i', i); });
                    var fio = new IntersectionObserver(function (entries) {
                        if (entries[0].isIntersecting) { flow.classList.add('is-drawn'); fio.disconnect(); }
                    }, { threshold: 0.3 });
                    fio.observe(flow);
                }

                // Scope: the row at mid-screen (or under the pointer) leads; the stage follows it.
                var rows = Array.prototype.slice.call(document.querySelectorAll('.lp-rows li'));
                var shots = document.querySelectorAll('.lp-stage img');
                var count = document.querySelector('.lp-stage-count');
                var pad = function (n) { return (n < 10 ? '0' : '') + n; };
                var current = -1;
                function setActive(i) {
                    if (i === current || i < 0) return;
                    current = i;
                    rows.forEach(function (r, k) { r.classList.toggle('is-active', k === i); });
                    shots.forEach(function (m, k) { m.classList.toggle('is-active', k === i % shots.length); });
                    if (count) count.textContent = pad(i + 1) + ' / ' + pad(rows.length);
                }
                if (rows.length) {
                    rows.forEach(function (r, i) { r.addEventListener('pointerenter', function () { setActive(i); }); });
                    var rio = new IntersectionObserver(function (entries) {
                        entries.forEach(function (e) { if (e.isIntersecting) setActive(rows.indexOf(e.target)); });
                    }, { rootMargin: '-46% 0px -46% 0px' });
                    rows.forEach(function (r) { rio.observe(r); });
                    setActive(0);
                }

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

                // One rAF per scroll: progress line, parallax.
                var bar = document.querySelector('.lp-progress');
                var photo = document.querySelector('.lp-photo'), film = document.querySelector('.lp-film-media');
                var ticking = false;
                function frame() {
                    ticking = false;
                    var y = window.scrollY, vh = window.innerHeight;
                    var max = Math.max(1, root.scrollHeight - vh);
                    if (bar) bar.style.transform = 'scaleX(' + Math.min(1, y / max).toFixed(4) + ')';
                    if (reduce) return;
                    if (photo && y < vh * 1.3) photo.style.transform = 'translate3d(0,' + (y * 0.2).toFixed(1) + 'px,0)';
                    if (film) {
                        var r = film.parentNode.getBoundingClientRect();
                        if (r.bottom > 0 && r.top < vh) {
                            var p = (r.top + r.height / 2 - vh / 2) / vh;
                            film.style.transform = 'translate3d(0,' + (p * -70).toFixed(1) + 'px,0)';
                        }
                    }
                }
                window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
                window.addEventListener('resize', frame);
                requestAnimationFrame(frame);
            } catch (error) { root.classList.remove('js'); }
        })();
    </script>

"""

def esc(t):
    return html.escape(t, quote=True)

def wa_link(msg):
    return "https://wa.me/905302466903?text=" + quote(msg)

ROBOTS_YES = "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
ROBOTS_NO = "noindex, follow"

def head(p, ld):
    url = SITE + p["path"]
    # The 404 page answers for every missing address, so it names none.
    canonical = "" if p.get("no_canonical") else f'    <link rel="canonical" href="{url}">\n    <link rel="alternate" hreflang="tr-TR" href="{url}">\n'
    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
{CSP}
    <title>{esc(p['title'])}</title>
    <meta name="description" content="{esc(p['description'])}">
    <meta name="author" content="Mimar Berkant Gökbel">
    <meta name="robots" content="{ROBOTS_NO if p.get('noindex') else ROBOTS_YES}">
{canonical}
    <meta property="og:title" content="{esc(p['title'])}">
    <meta property="og:description" content="{esc(p['description'])}">
    <meta property="og:url" content="{url}">
    <meta property="og:type" content="{'article' if p.get('article') else 'website'}">
    <meta property="og:locale" content="tr_TR">
    <meta property="og:site_name" content="BG Studio Architecture">
    <meta property="og:image" content="{SITE}/{p['image']}-og.jpg">
    <meta property="og:image:type" content="image/jpeg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{esc(p['image_alt'])}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:image" content="{SITE}/{p['image']}-og.jpg">
    <meta name="theme-color" content="#050505">
    <meta name="color-scheme" content="dark">

    <script>document.documentElement.classList.add('js');</script>
    <link rel="icon" href="/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png">
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
    <link rel="manifest" href="/site.webmanifest">

    <link rel="preload" as="image" href="/{p['image']}-900.webp" imagesrcset="/{p['image']}-560.webp 560w, /{p['image']}-736.webp 736w, /{p['image']}-900.webp 900w, /{p['image']}.webp 1122w" imagesizes="100vw" fetchpriority="high">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500&family=Space+Grotesk:wght@500;700&family=DM+Sans:wght@500;600;700&display=swap" onload="this.onload=null;this.rel='stylesheet'">
    <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500&family=Space+Grotesk:wght@500;700&family=DM+Sans:wght@500;600;700&display=swap"></noscript>

    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>

{BASE_CSS}{EXTRA_CSS}    <style id="home-footer">
{FOOTER_CSS}    </style>

{COPY_GUARD}</head>
"""

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def crumbs_html(items):
    parts = [f'<a href="{u}"{" lang=\"en\"" if u == "/" else ""}>{esc(n)}</a>' for n, u in items[:-1]] + [f"<span>{esc(items[-1][0])}</span>"]
    return '                <nav class="lp-crumbs" aria-label="Sayfa konumu">\n                    ' + " / ".join(parts) + "\n                </nav>\n"

def nav(current, exact=False):
    # Same order as the home page menu; the logo leads home.
    links = [("Projeler", "/#projects"), ("Hizmetler", "/#services"), ("Süreç", "/#process"), ("Stüdyo", "/#about"), ("Rehber", "/rehber/"), ("İletişim", "/#contact")]
    menu = "".join(f'<a href="{u}"{" aria-current=\"" + ("page" if exact else "true") + "\"" if n == current else ""}>{n}</a>' for n, u in links)
    return f"""<body>
    <div class="lp-progress" aria-hidden="true"></div>
    <header class="lp-nav">
        <div class="rail">
            <a class="lp-logo" href="/" aria-label="BG Studio Architecture ana sayfa">BG STUDIO</a>
{LANG_SWITCH}            <nav class="lp-menu" id="lpMenu" aria-label="Ana menü">{menu}</nav>
            <button type="button" class="lp-menu-toggle" aria-label="Menüyü aç veya kapat" aria-controls="lpMenu" aria-expanded="false"><span class="menu-bars" aria-hidden="true"></span></button>
        </div>
    </header>
{MENU_JS}

    <main>
"""

def img_tag(name, alt, sizes, cls="", lazy=True, extra=""):
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="/{name}-900.webp" srcset="/{name}-560.webp 560w, /{name}-736.webp 736w, /{name}-900.webp 900w, /{name}.webp 1122w" '
            f'sizes="{sizes}" width="900" height="1125" alt="{esc(alt)}"{load} decoding="async"{extra}>')

def hero_actions(p):
    if p.get("actions") is False: return ""
    if p.get("actions"):
        links = "".join(f'\n                        <a class="lp-btn{" lp-btn-primary" if k == 0 else ""}" href="{u}">{esc(t)}</a>' for k, (t, u) in enumerate(p["actions"]))
        return f'\n                    <div class="lp-actions">{links}\n                    </div>'
    return f"""
                    <div class="lp-actions">
                        <a class="lp-btn lp-btn-primary" href="{esc(wa_link(p['wa']))}" target="_blank" rel="noopener noreferrer">WhatsApp'tan yazın</a>
                        <a class="lp-btn" href="{p.get('second_href', '/#contact')}">{p.get('second_label', 'Proje formunu doldurun')}</a>
                    </div>"""

def hero(p, items, meta_top, meta_lines, byline="", short=False):
    meta = "".join(f"<span>{esc(m)}</span>" for m in meta_lines)
    return f"""        <section class="lp-hero cine{' short' if short else ''}">
            <div class="lp-photo" aria-hidden="true">{img_tag(p['image'], '', '100vw', lazy=False)}</div>
            <div class="rail">
                <div class="lp-copy">
{crumbs_html(items)}                    <h1>{p['h1']} <em>{p['h1_em']}</em></h1>
                    <p class="lp-lead">{p['lead']}</p>{hero_actions(p)}{byline}
                </div>
                <p class="lp-hero-meta"><b>{esc(meta_top)}</b>{meta}</p>
            </div>
        </section>

"""

def section(h2_id, num, crumb, cap, em, inner, intro="", cls=""):
    intro_html = f'\n                    <p class="lp-head-intro">{intro}</p>' if intro else ""
    return f"""        <section class="lp-section{(' ' + cls) if cls else ''}" aria-labelledby="{h2_id}">
            <div class="rail">
                <p class="lp-meta"><span>{num} / {esc(crumb)}</span><span lang="en">BG Studio Architecture</span></p>
                <div class="lp-head{'' if intro else ' solo'}">
                    <h2 id="{h2_id}">{esc(cap)} <em>{em}</em></h2>{intro_html}
                </div>
{inner}            </div>
        </section>

"""

def scope_block(items, shots):
    li = "".join(f"                        <li><h3>{esc(t)}</h3><p>{d}</p></li>\n" for t, d in items)
    imgs = "".join("                        " + img_tag(n, a, "(max-width: 900px) 1px, 40vw") + "\n" for n, a in shots)
    return f"""                <div class="lp-scope">
                    <ol class="lp-rows">
{li}                    </ol>
                    <figure class="lp-stage" aria-hidden="true">
{imgs}                        <span class="lp-stage-count">01 / {len(items):02d}</span>
                    </figure>
                </div>
"""

def film(p):
    name = p.get("film_image") or p["work"][0][0]
    return f"""        <section class="lp-film" aria-labelledby="yaklasim-baslik">
            <div class="lp-film-media" aria-hidden="true">{img_tag(name, '', '100vw')}</div>
            <div class="rail">
                <h2 class="lp-film-quote" id="yaklasim-baslik">{esc(p['approach_h2'])}</h2>
                <p class="lp-film-text">{p['approach']}</p>
            </div>
        </section>

"""

def steps(items):
    li = "".join(f"""                    <li><span class="lp-flow-n" aria-hidden="true">{k:02d}</span><h3>{esc(t)}</h3><p>{d}</p></li>
""" for k, (t, d) in enumerate(items, 1))
    return f'                <ol class="lp-flow">\n{li}                </ol>\n'

def work(items):
    n = len(items)
    a = "".join(f"""                    <a class="lp-tile" href="/#projects">
                        {img_tag(img, alt, "(max-width: 900px) 100vw, 55vw")}
                        <span class="lp-tile-n">{k:02d} / {n:02d}</span>
                        <span class="lp-tile-cap"><strong>{esc(name)}</strong><small>{esc(sub)}</small></span>
                    </a>
""" for k, (img, alt, name, sub) in enumerate(items, 1))
    return (f'                <div class="lp-gallery">\n{a}                </div>\n'
            '                <div class="lp-gallery-foot">\n'
            '                    <p class="lp-note">Görseller, proje ve görselleştirme çalışmalarımızdan seçilmiştir.</p>\n'
            '                    <a class="lp-link" href="/#projects">Tüm projeleri görün <span aria-hidden="true">↗</span></a>\n'
            '                </div>\n')

def cards(items):
    a = "".join(f"""                    <a class="lp-tile" href="{u}">
                        {img_tag(img, alt, "(max-width: 900px) 100vw, 50vw")}
                        <span class="lp-tile-n">{k:02d} / {len(items):02d}</span>
                        <span class="lp-tile-cap"><strong>{esc(t)}</strong><small>Okuyun ↗</small><p>{esc(d)}</p></span>
                    </a>
""" for k, (t, u, d, img, alt) in enumerate(items, 1))
    return f'                <div class="lp-cards">\n{a}                </div>\n'

def faq(items):
    d = "".join(f"                    <details>\n                        <summary>{esc(q)}</summary>\n                        <p>{a}</p>\n                    </details>\n" for q, a in items)
    return f'                <div class="lp-faq">\n{d}                </div>\n'

def related(items):
    a = "".join(f'                    <a href="{u}"><span>{esc(t)}<small>{esc(s)}</small></span></a>\n' for t, u, s in items)
    return f'                <div class="lp-related">\n{a}                </div>\n'

def contact(p):
    return f"""        <section class="lp-contact" aria-labelledby="iletisim-baslik">
            <div class="rail">
                <p class="lp-meta"><span>İletişim</span><span lang="en">BG Studio Architecture</span></p>
                <h2 id="iletisim-baslik">Projenizi konuşalım <em>Kuşadası'nda bir mimarla</em></h2>
                <address class="lp-nap">
                    <div><span>Merkez</span>BG Studio Architecture<br>Kuşadası, Aydın</div>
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

""" + footer_html()


def tail():
    return WIDGETS + SCRIPT + BACK_TOP + ANALYTICS + "</body>\n</html>\n"

def faq_ld(items):
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}

def write(path, text):
    name = path.strip("/").replace("/", os.sep)
    out = os.path.join(ROOT, name) if name.endswith(".html") else os.path.join(ROOT, name, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    io.open(out, "w", encoding="utf-8", newline="\n").write(text)
    print("yazıldı:", path)

def build_service(p, idx):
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
    c = p["crumb"]
    shots = [(p["image"], p["image_alt"])] + [(w[0], w[1]) for w in p["work"]] + [(p.get("film_image") or p["work"][0][0], p["image_alt"])]
    body = hero(p, items, f"Hizmet {idx:02d} / {len(SERVICES):02d}", ["Kuşadası · Aydın", p["image_caption"]])
    body += section("kapsam-baslik", "01", c, "Kapsam", esc(p["scope_h2"]), scope_block(p["scope"], shots[:len(p["scope"])]), p["scope_intro"])
    body += film(p)
    body += section("surec-baslik", "02", c, "Süreç", esc(p["steps_h2"]), steps(p["steps"]))
    body += section("calismalar-baslik", "03", c, "Seçili", "çalışmalar", work(p["work"]))
    body += section("sss-baslik", "04", c, "Sorular", "sık sorulanlar", faq(p["faq"]))
    body += section("ilgili-baslik", "05", c, "Devamı", "ilgili sayfalar", related(p["related"] + [("Tüm hizmetler", "/hizmetler/", "Beş hizmet, kapsamları ve teslimleri.")]))
    write(p["path"], head(p, ld) + nav("Hizmetler") + body + contact(p) + tail())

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
        crumbs_ld(items)] + ([faq_ld(p["faq"])] if p.get("faq") else [])}
    mins = max(3, round(words / 200))
    byline = f'\n                    <p class="lp-byline"><strong>Mimar Berkant Gökbel</strong> · {mins} dakikalık okuma · Güncelleme: <time datetime="{UPDATED}">{UPDATED_TR}</time></p>'
    toc = "".join(f'                    <li><a href="#{i}">{esc(t)}</a></li>\n' for i, t in re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', p["body"]))
    body = hero(p, items, "Rehber", ["Kuşadası · Aydın", f"{mins} dakikalık okuma"], byline, short=True)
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
    n = "01"
    if p.get("faq"):
        body += section("sss-baslik", "01", p["crumb"], "Sorular", "sık sorulanlar", faq(p["faq"]))
        n = "02"
    body += section("ilgili-baslik", n, p["crumb"], "Devamı", "ilgili sayfalar", related(p["related"]))
    write(p["path"], head(p, ld) + nav("Rehber", p["path"] == "/rehber/") + body + contact(p) + tail())

def build_region(p):
    """Bölge sayfası: rehber düzeni, hizmet ve bölge şeması."""
    items = [("BG Studio Architecture", "/"), ("Kuşadası Mimar", "/kusadasi-mimar/"), (p["crumb"], p["path"])]
    url = SITE + p["path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": url + "#service"},
         "dateModified": UPDATED, "primaryImageOfPage": SITE + "/" + p["image"] + ".webp"},
        {"@type": "Service", "@id": url + "#service", "name": p["ad"] + " mimarlık hizmeti", "serviceType": "Mimari tasarım",
         "description": p["description"], "provider": {"@id": ORG},
         "areaServed": [{"@type": t, "name": n} for t, n in p["area"]], "url": url},
        crumbs_ld(items), faq_ld(p["faq"])]}
    toc = "".join(f'                    <li><a href="#{i}">{esc(t)}</a></li>\n' for i, t in re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', p["body"].replace("&quot;", '"')))
    body = hero(p, items, "Hizmet bölgesi", [p["ad"], p["image_caption"]], short=True)
    body += f"""        <div class="rail lp-article">
            <nav class="lp-toc" aria-label="İçindekiler">
                <strong>Bu sayfada</strong>
                <ol>
{toc}                </ol>
            </nav>
            <article class="lp-prose">
{p['body']}
            </article>
        </div>

"""
    body += section("sss-baslik", "01", p["crumb"], "Sorular", "sık sorulanlar", faq(p["faq"]))
    others = [(r["crumb"], r["path"], r["h1_em"][:1].upper() + r["h1_em"][1:]) for r in REGIONS if r is not p]
    others.append(("Tüm hizmet bölgeleri", "/hizmet-bolgeleri/", "Kuşadası çevresinde nasıl çalışıyoruz?"))
    body += section("ilgili-baslik", "02", p["crumb"], "Devamı", "ilgili sayfalar", related(p["related"]))
    body += section("bolge-baslik", "03", p["crumb"], "Bölgeler", "çevredeki diğer yerler", related(others))
    write(p["path"], head(p, ld) + nav("Hizmetler") + body + contact(p) + tail())

def build_hub(p):
    items = [("BG Studio Architecture", "/"), ("Rehber", "/rehber/")]
    url = SITE + p["path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"},
         "hasPart": [{"@type": "Article", "headline": g["headline"], "url": SITE + g["path"]} for g in GUIDES]},
        crumbs_ld(items)]}
    body = hero(p, items, "Rehber", ["Kuşadası · Aydın", f"{len(GUIDES)} yazı"], short=True)
    body += section("yazilar-baslik", "01", "Rehber", "Yazılar", "mimar gözüyle",
                    cards([(g["headline"], g["path"], g["description"], g["image"], g["image_alt"]) for g in GUIDES]), p["intro"])
    body += section("hizmet-baslik", "02", "Rehber", "Hizmetler", "Kuşadası'nda neler yapıyoruz",
                    related([(s["crumb"], s["path"], s["card"]) for s in SERVICES]))
    write(p["path"], head(p, ld) + nav("Rehber", p["path"] == "/rehber/") + body + contact(p) + tail())

def build_index(p, name, entries, section_id, section_em):
    """/hizmetler/ and /hizmet-bolgeleri/: the list pages above their folders."""
    items = [("BG Studio Architecture", "/"), (p["crumb"], p["path"])]
    url = SITE + p["path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": ORG}, "dateModified": UPDATED,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": k, "name": e[0], "url": SITE + e[1]} for k, e in enumerate(entries, 1)]}},
        crumbs_ld(items), faq_ld(p["faq"])]}
    body = hero(p, items, p["crumb"], ["Kuşadası · Aydın", p["meta"]], short=True)
    body += section(section_id, "01", p["crumb"], name, section_em, cards(entries), p["intro"])
    extra = scope_block(p["extra_rows"], [(e[3], e[4]) for e in (entries[0], entries[2], entries[1], entries[3], entries[4])]) if "extra_rows" in p else steps(p["extra_steps"])
    body += section("secim-baslik", "02", p["crumb"], p["extra_h2"], esc(p["extra_em"]), extra, p["extra_intro"])
    body += section("sss-baslik", "03", p["crumb"], "Sorular", "sık sorulanlar", faq(p["faq"]))
    body += section("ilgili-baslik", "04", p["crumb"], "Devamı", "ilgili sayfalar", related(p["related"]))
    write(p["path"], head(p, ld) + nav("Hizmetler") + body + contact(p) + tail())

def build_legal(p):
    items = [("BG Studio Architecture", "/"), (p["crumb"], p["path"])]
    url = SITE + p["path"]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}, "dateModified": UPDATED, "publisher": {"@id": ORG}},
        crumbs_ld(items)]}
    toc = "".join(f'                    <li><a href="#{i}">{esc(t)}</a></li>\n' for i, t in re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', p["body"]))
    byline = f'\n                    <p class="lp-byline">Güncelleme: <time datetime="{UPDATED}">{UPDATED_TR}</time></p>'
    body = hero(p, items, "Gizlilik", ["BG Studio Architecture"], byline, short=True)
    body += f"""        <div class="rail lp-article">
            <nav class="lp-toc" aria-label="İçindekiler">
                <strong>Bu sayfada</strong>
                <ol>
{toc}                </ol>
            </nav>
            <article class="lp-prose">
{p['body']}
            </article>
        </div>
    </main>

"""
    write(p["path"], head(p, ld) + nav("") + body + footer_html() + tail())

def build_404(p):
    items = [("BG Studio Architecture", "/"), (p["crumb"], p["path"])]
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": p["title"], "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}}
    body = hero(p, items, "404", ["Kuşadası · Aydın"], short=True)
    body += section("ilgili-baslik", "01", p["crumb"], "Belki", "bunlardan birini arıyordunuz", related(p["related"]))
    write(p["path"], head(p, ld) + nav("") + body + "    </main>\n\n" + footer_html() + tail())

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for k, s in enumerate(SERVICES, 1): build_service(s, k)
    for g in GUIDES: build_guide(g)
    for r in REGIONS: build_region(r)
    build_hub(GUIDE_HUB)
    build_index(SERVICE_INDEX, "Beş hizmet", [(s["crumb"], s["path"], s["card"], s["image"], s["image_alt"]) for s in SERVICES], "liste-baslik", "tek stüdyo")
    build_index(REGION_INDEX, "Bölgeler", [(r["crumb"], r["path"], r["lead"], r["image"], r["image_alt"]) for r in REGIONS], "liste-baslik", "her yerin sorusu ayrı")
    for l in LEGAL: build_legal(l)
    build_404(NOT_FOUND)
    # English for these pages; stops the build when a new sentence has no translation yet.
    import ceviri
    if ceviri.build(): sys.exit("Çevirisi eksik metin var: _seo/ceviri_en.json dosyasına ekleyin.")
