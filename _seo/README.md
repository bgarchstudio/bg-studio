# SEO devir notu: bgstudio.com.tr

Son çalışma: 21 Aralık 2026. Bu klasör (`_seo/`) GitHub Pages'te yayınlanmaz; alt çizgiyle başlayan klasörleri Jekyll atlar.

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
- `robots.txt`: arama motorları ve yapay zekâ arama botları (OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot) açıkça izinli. Eğitim botları da açık bırakıldı: yerel bir hizmet işletmesinin modellerin bilgisinde yer alması öneri almasına yardım eder.
- `llms.txt`: yapay zekâ araçları için stüdyonun sade dille özeti.
- IndexNow anahtarı: kökteki `c2420a0219a87aaaf49dfdd98eae3498.txt` (gizli değildir).

## Bir şey değişince

| Değişen | Güncellenecek yer |
| --- | --- |
| Herhangi bir içerik | `_seo/seo_sync.py` içindeki `SITE_UPDATED` tarihini değiştirip `python _seo/seo_sync.py` çalıştırın. Tarih şemaya, alt bilgiye, site haritasına ve `llms.txt`'e yazılır. |
| SSS (`/kusadasi-mimar/`) | Yalnızca sayfadaki `<details>` listesini düzenleyin, sonra `seo_sync.py`'yi çalıştırın. Şemaya elle dokunmayın. |
| Telefon, e-posta, saat, hizmet bölgesi | İki sayfanın JSON-LD'si, iki sayfanın görünen metni, `llms.txt`, Google İşletme Profili. Hepsi aynı olmalı. |
| Hizmetler veya deneyim sayıları | Ana sayfa metni ve sayaçlar, `/kusadasi-mimar/` SSS, `llms.txt`. |
| Başlık veya açıklama (ana sayfa) | `<head>` içindeki değerleri değiştirin, `seo_sync.py` dil betiğini eşitler. İngilizce başlık `seo_sync.py` içindeki `EN_META`'da. |
| Yeni sayfa | `seo_sync.py` içindeki `PAGES` listesine ekleyin, `llms.txt`'e bağlantısını yazın. |
| Hizmet veya rehber sayfası | Metni `sayfa_icerik.py`'de düzenleyin ya da yeni sözlük ekleyin, `python -I _seo/sayfa_uret.py` çalıştırın. Yeni sayfayı `seo_sync.py` içindeki `GENERATED` listesine, `live_check.py`'deki `SERVICES`/`GUIDES` listesine ve `llms.txt`'e ekleyin. Üretilen HTML'i elle düzenlemeyin. |

Fiyat listesi yok; ücret projeye göre teklifle belirleniyor. Sitede, şemada veya `llms.txt`'te fiyat yazmayın.

## Yayından sonra

```
python _seo/seo_sync.py --check
git push
python _seo/live_check.py --indexnow
```

`live_check.py`: yönlendirmeleri, durum kodlarını, `X-Robots-Tag`'i, başlık ve açıklama uzunluğunu, JSON-LD türlerini ve `_seo/` klasörünün yayında olmadığını test eder; `--indexnow` ile Bing ve Yandex'e bildirim gönderir (202 beklenir).

Ardından Google Search Console'da (`https://bgstudio.com.tr/`) site haritasını yeniden gönderin ve değişen sayfalar için "Dizine eklenmesini iste"ye basın.
