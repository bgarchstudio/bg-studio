# SEO devir notu: bgstudio.com.tr

Son çalışma: 23 Aralık 2026. Bu klasör (`_seo/`) GitHub Pages'te yayınlanmaz; alt çizgiyle başlayan klasörleri Jekyll atlar.

## Barındırma

- GitHub Pages, depo `bgarchstudio/bg-studio`, dal `main`. Her push yayına alır.
- Özel yanıt başlığı (`X-Robots-Tag`) eklenemez. Sitede yönetim paneli, API veya müşteri sayfası olmadığı için gerek yok: her şey herkese açık tanıtım sayfası.
- Tek adres: `http://`, `www.` ve `bgarchstudio.github.io/bg-studio/` adresleri `https://bgstudio.com.tr/` adresine 301 ile gidiyor (GitHub Pages ayarı).

## Bu çalışmada yapılanlar

- Başlıklar: ana sayfa "Kuşadası Mimarlık Ofisi | BG Studio Architecture", `/kusadasi-mimar/` "Kuşadası Mimar: Villa, Konut ve İç Mekân | BG Studio". Açıklamalar 155 karakterin altında.
- Ana sayfadaki dil betiği (`const META=` satırı) başlığı ve açıklamayı yüklemede yeniden yazıyor. `seo_sync.py` TR değerlerini `<head>` ile eşitler; başlığı değiştirince aracı çalıştırın.
- `googlebot`, `keywords`, `application-name` meta etiketleri; `/kusadasi-mimar/` için `twitter:*`, `og:image` ölçüleri, `hreflang`.
- Simgeler: `favicon-48x48.png` eklendi (Google arama sonucu simgesi için 48'in katı gerekir). `site.webmanifest` koyu temaya ve Türkçeye göre düzeltildi.
- JSON-LD: `WebPage.dateModified`, `author`, `publisher`; `LocalBusiness.logo`, `image`, `sameAs`, `knowsLanguage`. `/kusadasi-mimar/` FAQPage şeması artık sayfadaki SSS'den otomatik üretiliyor.
- `/kusadasi-mimar/` SSS'ye 3 soru eklendi: Davutlar ve Güzelçamlı, uygulama projesi çizimleri, stüdyonun arkasındaki mimar.
- Ana sayfa sayaçları (4+ yıl, 30+ proje, %100) HTML'de gerçek sayıyla duruyor. JavaScript çalıştırmayan yapay zekâ botları artık "0" okumuyor; animasyon tarayıcıda aynı.
- Alt bilgi: ana sayfaya Google Haritalar ve tıklanınca arayan telefon bağlantısı, `/kusadasi-mimar/`'a Facebook ve Google Haritalar bağlantısı; iki sayfaya "Son güncelleme" tarihi.
- `sitemap.xml`: `lastmod` ve proje görselleri (`image:image`).
- `robots.txt`: arama motorları ve yapay zekâ arama botları (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot) açıkça izinli. Model eğitim botları (GPTBot, ClaudeBot, CCBot vb.) 22.12.2026'dan beri kapalı (kullanıcı kararı, `WEB-ORTAK-REHBER.md` 6. bölüm); `User-agent: *` grubunda `Content-Signal: search=yes,ai-train=no` var.
- `llms.txt`: yapay zekâ araçları için stüdyonun sade dille özeti.
- IndexNow anahtarı: kökteki `c2420a0219a87aaaf49dfdd98eae3498.txt` (gizli değildir).

## Bir şey değişince

| Değişen | Güncellenecek yer |
| --- | --- |
| Herhangi bir içerik | `_seo/seo_sync.py` içindeki `SITE_UPDATED` tarihini değiştirip `python _seo/seo_sync.py` çalıştırın. Bütün sayfaların alt bilgisi (© yılı dahil) ve `llms.txt` bu tarihi alır. Metin değişmiş ama tarih bugün değilse ya da tarih geçersizse araç durur ve hiçbir dosyaya yazmaz. Şema, site haritası ve rehberlerdeki "Güncelleme" yalnız metni gerçekten değişen sayfada ilerler (`_seo/tarihler.json`, elle düzenlenmez). |
| Proje formu, Analytics, form hizmeti veya barındırma | `_seo/sayfa_diger.py` içindeki KVKK ve çerez metinleri. Metin gerçekte olanı anlatmalı. |
| SSS (`/kusadasi-mimar/`) | Yalnızca sayfadaki `<details>` listesini düzenleyin, sonra `seo_sync.py`'yi çalıştırın. Şemaya elle dokunmayın. |
| Telefon, e-posta, saat, hizmet bölgesi | İki sayfanın JSON-LD'si, iki sayfanın görünen metni, `llms.txt`, Google İşletme Profili. Hepsi aynı olmalı. |
| Hizmetler veya deneyim sayıları | Ana sayfa metni ve sayaçlar, `/kusadasi-mimar/` SSS, `llms.txt`. |
| Başlık veya açıklama (ana sayfa) | `<head>` içindeki değerleri değiştirin, `seo_sync.py` dil betiğini eşitler. İngilizce başlık `seo_sync.py` içindeki `EN_META`'da. |
| Yeni sayfa | `seo_sync.py` içindeki `PAGES` listesine ekleyin, `llms.txt`'e bağlantısını yazın. |
| Hizmet veya rehber sayfası | Metni `sayfa_icerik.py`'de düzenleyin ya da yeni sözlük ekleyin, `python -I _seo/sayfa_uret.py`, ardından `python tools/yazi/yazi_tipleri.py` ve `python _seo/seo_sync.py` çalıştırın (yazı tipi adımı atlanırsa yazılar geç yüklenir). Yeni sayfayı `seo_sync.py` içindeki `GENERATED` listesine, `live_check.py`'deki `SERVICES`/`GUIDES` listesine ve `llms.txt`'e ekleyin. Üretilen HTML'i elle düzenlemeyin. |

Fiyat listesi yok; ücret projeye göre teklifle belirleniyor. Sitede, şemada veya `llms.txt`'te fiyat yazmayın.

## Yayından sonra

```
python tools/test/site_testleri.py
python _seo/seo_sync.py --check
git push
python _seo/live_check.py --indexnow
```

`live_check.py`: yönlendirmeleri, durum kodlarını, `X-Robots-Tag`'i, başlık ve açıklama uzunluğunu, JSON-LD türlerini ve `_seo/` klasörünün yayında olmadığını test eder; `--indexnow` ile Bing ve Yandex'e bildirim gönderir (202 beklenir).

Ardından Google Search Console'da (`https://bgstudio.com.tr/`) site haritasını yeniden gönderin ve değişen sayfalar için "Dizine eklenmesini iste"ye basın.

## 23.12.2026: arama, hız ve güvenlik turu

- Yeni içerik `sayfa_icerik_2.py` dosyasında: ev tadilatı hizmeti, dört rehber (tadilat ruhsatı, inşaat yasağı, ruhsat projesi, mimar seçimi) ve `/hizmet-bolgeleri/` altında beş bölge sayfası (Selçuk, Söke, Didim, Aydın, İzmir).
- Bölge sayfası kuralı: ilçe adını değiştirince anlamını koruyan metin yazılmaz. Yalnız ad değiştirerek yeni ilçe sayfası eklemeyin; Google bunu kapı sayfası sayar.
- `rehber/kusadasi-insaat-tadilat-yasagi` her nisanda o yılın duyurusuyla güncellenmeli.
- `Content-Security-Policy` meta etiketi `kusadasi-mimar/index.html` ve `index.html` içinde; diğer sayfalar ilkinden alır. Siteye yeni bir dış hizmet (harita gömme, video, sohbet) eklenirse adresi bu etikete de yazılmalı, yoksa tarayıcı engeller.
- Analytics bütün sayfalarda `assets/izin/izin.js` ile, yalnız ziyaretçi "Kabul et" derse yüklenir (24.12.2026). Ölçülen olaylar: `generate_lead`, `whatsapp_click`, `phone_click`, `email_click`, `finder_result`, `finder_to_form`; kişisel bilgi gönderilmez.
- `robots.txt`: `Google-Extended` kullanıcı kararıyla açıldı (Gemini'de kaynak gösterilmek için; Google eğitimde de kullanabilir).
- `_config.yml`: `tools/`, `pages-redeploy.txt`, `ESKİ PROJE VİTRİNİ/` ve `vizyon.*` yayınlanmaz. `.gitignore`: `STOK MEDYA/` ve geçici dosyalar depoya giremez.

## WEB-ORTAK-REHBER'den alınanlar (22.12.2026)

- `robots.txt`: model eğitim botları kapatıldı, `Content-Signal: search=yes,ai-train=no` eklendi. Arama ve yapay zekâ arama botları açık.
- Alt sayfalar (`sayfa_uret.py`): paylaşım görseli 1200×630 JPG (`<görsel>-og.jpg`, 83–169 KB) + `og:image:type/width/height` + `twitter:image`; hero görseline `preload` (`imagesrcset`, `fetchpriority="high"`); Google Fonts ilk çizimi engellemiyor (`preload` + `onload`, `<noscript>` yedeği). `kusadasi-mimar` de aynı font düzeninde.
- Alt sayfalar: kaydırma ipucu çizgisi `top` yerine `transform` ile canlanıyor; sekme gizliyken `html.page-hidden` bütün CSS animasyonlarını durduruyor; ☰ düğmesi 44×44 px.
- Ana sayfa: 13 `transition: all` kuralı açık özellik listesine çevrildi; ☰ düğmesinin dokunma alanı görünmeden 44 px'e büyütüldü.
- Ana sayfa hero videosu: zamanlayıcı dolduğunda sekme gizli ya da hero ekran dışındaysa video artık "istenmiş" olarak bekliyor ve görünür olunca başlıyor (önceden hiç başlamıyordu). Reddedilen oynatma, ilk etkileşimde (dokunma, tık, tekerlek, tuş) ve `canplay` anında yeniden deneniyor; 7 sn içinde başlamazsa en fazla 2 kez yeniden yükleniyor. Bekleme masaüstünde 1,8 → 0,6 sn, telefonda 6,5 → 2,5 sn (sayfa `load` olduktan sonra).
- Bilerek alınmayanlar: ana sayfanın tek HTML yapısı (çalışanı yeniden yazmamak için); proje galerisindeki 6 px noktalar (görsel göstergedir, galeri kaydırmayla geziliyor); sabitlenen Hizmetler/Süreç sahnelerindeki `100vh` (yalnız masaüstünde sabitleniyor).
- Açık kararlar (kullanıcıda): İngilizce içerik için `/en/` adresi; GitHub Pages önüne Cloudflare proxy.
