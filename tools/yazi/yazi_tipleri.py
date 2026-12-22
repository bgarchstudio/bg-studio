"""Yazı tipi tanımlarını sayfaların içine yazar (Google'ın stil dosyasını beklemeden).

Neden: display=swap ile sayfa önce Arial/Times ile görünüp sonra değişiyordu. Tanımlar satır içi,
ilk ekranın yazı tipleri önden yüklenir ve font-display:block ile yedek yazı gösterilmez.
Kullanım: python -I tools/yazi/yazi_tipleri.py  (yeni sayfa eklenince ya da Google dosyaları yenileyince)
"""
import io, re, subprocess, urllib.request
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36'
ONDEN = [('Space Grotesk', 'normal'), ('Cormorant Garamond', 'normal'), ('Cormorant Garamond', 'italic'), ('Inter', 'normal')]
BAS, SON = '<!-- yazi-tipleri -->', '<!-- /yazi-tipleri -->'
onbellek = {}

def tanimlar(url):
    if url not in onbellek:
        css = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA})).read().decode()
        yuz, on = [], []
        for alt, govde in re.findall(r'/\* ([\w-]+) \*/\s*@font-face \{(.*?)\}', css, re.S):
            if alt not in ('latin', 'latin-ext'): continue
            al = lambda ad: re.search(ad + r':\s*(.*?);', govde).group(1)
            aile, stil, adres = al('font-family').strip("'"), al('font-style'), re.search(r'url\((.*?)\)', govde).group(1)
            yuz.append('@font-face{font-family:"%s";font-style:%s;font-weight:%s;font-display:block;src:url(%s) format("woff2");unicode-range:%s}'
                       % (aile, stil, al('font-weight'), adres, al('unicode-range').replace(', ', ',')))
            if (aile, stil) in ONDEN and adres not in on: on.append(adres)
        onbellek[url] = '\n'.join([BAS, '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>']
            + ['<link rel="preload" as="font" type="font/woff2" href="%s" crossorigin>' % a for a in on]
            + ['<style>' + ''.join(yuz) + '</style>', '<!-- kaynak: %s -->' % url, SON])
    return onbellek[url]

for p in subprocess.check_output(['git', 'ls-files', '-z', '*.html']).decode().split('\0'):
    if not p: continue
    s = io.open(p, encoding='utf-8', newline='').read()
    m = re.search(r'https://fonts\.googleapis\.com/css2\?[^"\s]+', s)
    if not m: continue
    url = m.group(0).replace('&amp;', '&')
    if BAS in s:
        s = s[:s.index(BAS)] + tanimlar(url) + s[s.index(SON) + len(SON):]
    else:
        s, n = re.subn(r'[ \t]*<noscript>\s*<link[^>]*fonts\.googleapis\.com/css2[^>]*>\s*</noscript>[ \t]*\r?\n?', '', s)
        s = re.sub(r'[ \t]*<link[^>]*(?:fonts\.gstatic\.com"|href="https://fonts\.googleapis\.com")[^>]*>[ \t]*\r?\n?', '', s)
        satir = r'[ \t]*<link[^>]*fonts\.googleapis\.com/css2[^>]*>'
        yeri = re.search(satir, s).start()
        s = re.sub(satir + r'[ \t]*\r?\n?', '', s)
        s = s[:yeri] + tanimlar(url) + '\n' + s[yeri:]
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print(p, s.count('fonts.googleapis.com'), s.count('@font-face'), s.count('as="font"'))
