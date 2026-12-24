# -*- coding: utf-8 -*-
"""Builds assets/dil/en.js (English for the subpages) and reports untranslated text.

Run from the site root:  python -I _seo/ceviri.py   (sayfa_uret.py also runs it)
Translations live in _seo/ceviri_en.json: Turkish text -> English text. Inline
tags are numbered in document order: <1>...</1>, a line break is <2/>. Dates are
and the © year are matched by shape, so a new update date needs no new translation.
"""
import io, json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INLINE = set("a b strong em i span small br sup sub abbr time mark".split())
SKIP = {"script", "style", "svg", "noscript", "video"}
VOID = {"br", "img", "meta", "link", "input", "wbr", "hr", "source", "col"}
norm = lambda s: re.sub(r"\s+", " ", s).strip()
shape = lambda s: re.sub(r"© \d{4}|\d\d\.\d\d\.\d{4}", "¤", norm(s))

def key(s):
    h = 2166136261
    raw = shape(s).encode("utf-16-le")
    for i in range(0, len(raw), 2):
        h = ((h ^ (raw[i] | raw[i + 1] << 8)) * 16777619) & 0xFFFFFFFF
    out = ""
    while h:
        h, r = divmod(h, 36); out = "0123456789abcdefghijklmnopqrstuvwxyz"[r] + out
    return out or "0"

class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = ["#", {}, []]; self.at = [self.root]
    def handle_starttag(self, t, a):
        n = [t, dict(a), []]; self.at[-1][2].append(n)
        if t not in VOID: self.at.append(n)
    def handle_startendtag(self, t, a):
        self.at[-1][2].append([t, dict(a), []])
    def handle_endtag(self, t):
        for i in range(len(self.at) - 1, 0, -1):
            if self.at[i][0] == t: del self.at[i:]; break
    def handle_data(self, s):
        self.at[-1][2].append(s)

kids = lambda n: [c for c in n[2] if not isinstance(c, str)]
simple = lambda n: all(c[0] in INLINE and simple(c) for c in kids(n))

def sign(n, count):
    s = ""
    for c in n[2]:
        if isinstance(c, str): s += c; continue
        count[0] += 1; k = count[0]
        s += f"<{k}/>" if c[0] == "br" else f"<{k}>{sign(c, count)}</{k}>"
    return s

def texts(n, out):
    if n[0] in SKIP: return
    for a in ("aria-label", "alt", "title", "placeholder"):
        if n[1].get(a): out.append(n[1][a])
    if n[0] == "a" and "wa.me" in (n[1].get("href") or "") and "text=" in n[1]["href"]:
        out.append(unquote(n[1]["href"].split("text=")[1]))
    own = [c for c in n[2] if isinstance(c, str) and norm(c)]
    if own and simple(n):
        out.append(sign(n, [0]))
        for c in kids(n): attrs(c, out)
        return
    out += own
    for c in kids(n): texts(c, out)

def attrs(n, out):
    # Inside a translated block only the attributes are left to collect.
    copy = [n[0], n[1], [attrs_only(c) for c in kids(n)]]
    texts(copy, out)

def attrs_only(n):
    return [n[0], n[1], [attrs_only(c) for c in kids(n)]]

def pages():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x in ("kusadasi-mimar", "hizmetler", "hizmet-bolgeleri", "rehber", "kvkk", "cerez-politikasi") or base != ROOT]
        if base == ROOT: yield os.path.join(base, "404.html")
        if base != ROOT and "index.html" in files: yield os.path.join(base, "index.html")

def find(n, tag):
    if n[0] == tag: return n
    for c in kids(n):
        r = find(c, tag)
        if r: return r

def build():
    words = json.load(io.open(os.path.join(ROOT, "_seo", "ceviri_en.json"), encoding="utf-8"))
    table = {}
    for tr, en in words.items():
        k = key(tr)
        if k in table and table[k] != shape(en): raise SystemExit("Çakışan çeviri: " + tr)
        if sorted(re.findall(r"</?\d+/?>", tr)) != sorted(re.findall(r"</?\d+/?>", en)): raise SystemExit("Etiketler uyuşmuyor: " + tr)
        table[k] = shape(en)
    engine = io.open(os.path.join(ROOT, "_seo", "dil_motor.js"), encoding="utf-8").read()
    os.makedirs(os.path.join(ROOT, "assets", "dil"), exist_ok=True)
    io.open(os.path.join(ROOT, "assets", "dil", "en.js"), "w", encoding="utf-8", newline="\n").write(
        engine.replace("/*SOZLUK*/{}", json.dumps(table, ensure_ascii=False, separators=(",", ":"))))
    same = {shape(x) for x in SAME}
    missing, seen, count = {}, set(), 0
    for path in pages():
        t = Tree(); t.feed(io.open(path, encoding="utf-8").read()); count += 1
        out = []; texts(find(t.root, "body"), out)
        out.append("".join(find(t.root, "title")[2]))
        for tr in out:
            k = key(tr); seen.add(k)
            if k not in table and shape(tr) not in same and re.search(r"[^\W\d_]{2,}", re.sub(r"<[^>]*>", "", tr)):
                missing.setdefault(norm(tr), os.path.relpath(path, ROOT))
    print(f"İngilizce: {len(table)} metin, {count} sayfa, eksik {len(missing)}, kullanılmayan {len(set(table) - seen)}")
    for tr, where in missing.items(): print("  EKSİK", where, "|", tr[:160])
    return missing

# Names that read the same in both languages.
SAME = ["TR", "EN", "BG STUDIO", "BG Studio Architecture", "WhatsApp", "Instagram", "Architecture", "Kuşadası", "Davutlar", "Güzelçamlı",
        "Söke", "Selçuk", "Didim", "Aydın", "İzmir", "Kuşadası · Aydın", "KUŞADASI · AYDIN", "© 2026 BG STUDIO", "Marina Bistro",
        "ZC", "ZD", "ZE", "ZF", "3d.bgstudio.com.tr", "bgstudio.arch@gmail.com", "Instagram <1>↗</1>", "Facebook <1>↗</1>", "WhatsApp <1>↗</1>"]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(1 if build() else 0)
