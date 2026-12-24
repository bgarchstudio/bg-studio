# -*- coding: utf-8 -*-
"""23.12.2026 eklemeleri: tadilat hizmeti, dört rehber yazısı ve bölge sayfaları.

Bölge sayfalarında kural: ilçe adını değiştirince anlamını koruyan metin yazılmaz.
Her sayfa yalnız o yere ait koşulları anlatır (kapı sayfası riskine karşı).
"""
from sayfa_icerik import *  # noqa: F401,F403
from sayfa_icerik import SERVICES, GUIDES, VILLA, IC, UYG, GORSEL, IMAR, UCRET, SUREC, ISKAN, DEPREM

TADILAT = "/hizmetler/kusadasi-ev-tadilati/"
TRUHSAT = "/rehber/tadilat-ruhsati-gerekir-mi/"
YASAK = "/rehber/kusadasi-insaat-tadilat-yasagi/"
RPROJE = "/rehber/ruhsat-projesi-nedir/"
SECIM = "/rehber/kusadasinda-mimar-nasil-secilir/"
SELCUK = "/hizmet-bolgeleri/selcuk-mimar/"
SOKE = "/hizmet-bolgeleri/soke-mimar/"
DIDIM = "/hizmet-bolgeleri/didim-mimar/"
AYDIN = "/hizmet-bolgeleri/aydin-mimar/"
IZMIR = "/hizmet-bolgeleri/izmir-mimar/"

SERVICES.insert(2, {
    "path": TADILAT,
    "film_image": "marina-interior-02",
    "crumb": "Ev Tadilatı",
    "card": "Daire, villa ve yazlık yenilemede tasarım, çizim ve keşif listesi.",
    "title": "Kuşadası Ev Tadilatı ve Anahtar Teslim Tadilat Projesi",
    "description": "Kuşadası'nda ev, villa ve yazlık tadilatı için mimari proje: ölçü, yeni plan, 3D görsel, uygulama çizimi ve anahtar teslim teklif için keşif listesi.",
    "service_name": "Kuşadası ev tadilatı projesi",
    "service_type": "Tadilat ve yenileme projesi",
    "wa": "Merhaba, Kuşadası'nda ev tadilatı için bilgi almak istiyorum.",
    "h1": "Kuşadası'nda ev tadilatı",
    "h1_em": "önce proje, sonra usta",
    "lead": "Daire, villa ve yazlık yenilemede işe ölçüyle ve planla başlıyoruz. Neyin değişeceğini çizimde, nasıl görüneceğini 3D görselde, neye mal olacağını kalem kalem keşif listesinde görürsünüz; anahtar teslim teklifleri de aynı liste üzerinden karşılaştırırsınız.",
    "image": "marina-interior-03",
    "image_alt": "Sıcak ışıklı, yenilenmiş iç mekân tasarımı",
    "image_caption": "İç mekân yenileme · tasarım ve 3D görsel",
    "scope_h2": "Tadilat projesinde neler hazırlıyoruz?",
    "scope_intro": "Tek bir banyodan komple ev yenilemeye kadar kapsamı ihtiyaca göre kuruyoruz.",
    "scope": [
        ("Mevcut durumun ölçülmesi", "Evi yerinde ölçüp bugünkü planını çıkarıyoruz: duvarlar, kolonlar, tesisat şaftları, pencere ve kapı kotları."),
        ("Yeni plan", "Mutfağın salona açılması, banyo yerleşimi, depolama ve dolaşım için seçenekleri çizim üzerinde karşılaştırıyoruz."),
        ("Mutfak ve banyo tasarımı", "Dolap, tezgâh, vitrifiye, seramik ve aydınlatma kararlarını ölçülü çizimlerle netleştiriyoruz."),
        ("Malzeme seçimi", "Denize yakın evlerde nem ve tuza, yazlıklarda uzun süre kapalı kalmaya dayanan yüzeyler öneriyoruz."),
        ("3D görseller", "Kırım başlamadan önce yenilenmiş mekânı gerçeğe yakın görsellerle görürsünüz."),
        ("Keşif listesi", "Kırım, tesisat, zemin, boya, doğrama ve mobilyayı kalem kalem ve metrajıyla yazıyoruz; bütün firmalar aynı işe fiyat verir."),
    ],
    "approach_h2": "Anahtar teslim teklif neye göre verilir?",
    "approach": "Anahtar teslim tadilatta en çok anlaşmazlık, sözleşmede yazmayan işlerden çıkar. \"Banyo yenilenecek\" cümlesi bir teklifte su yalıtımını ve tesisatı içerir, diğerinde yalnız seramiği. Çizim ve keşif listesi bu boşluğu kapatır: hangi malzeme, kaç metrekare, hangi marka ya da sınıf, kim söküp kim taşıyacak baştan yazılıdır. Teklifleri böyle karşılaştırınca ucuz görünenin neyi dışarıda bıraktığı hemen anlaşılır.",
    "steps_h2": "Ev yenileme nasıl ilerliyor?",
    "steps": [
        ("Keşif ve ölçü", "Evi görüyor, ölçüyor; neyi sevdiğinizi, neyin sizi zorladığını ve bütçe aralığınızı konuşuyoruz."),
        ("Plan ve izin kontrolü", "Yeni planı çiziyor; taşıyıcıya, ıslak hacme veya ortak alana dokunan bir iş varsa ruhsat gerekip gerekmediğini belirliyoruz."),
        ("Görsel ve malzeme", "3D görseller üzerinde malzeme, renk ve ışığı seçip revizyonları işliyoruz."),
        ("Çizim, keşif ve teklif", "Uygulama çizimlerini ve keşif listesini teslim ediyoruz. Uygulama sırasındaki desteğin kapsamını ön görüşmede birlikte belirliyoruz."),
    ],
    "work": [
        ("marina-interior-01", "Sıcak tonlu iç mekân tasarımı", "Marina İç Mekân", "Malzeme ve ışık"),
        ("marina-interior-02", "Oturma alanı iç mekân tasarımı", "Marina İç Mekân", "Oturma alanı"),
        ("modern-clinic-02", "Bekleme alanı iç mekân tasarımı", "Modern Klinik", "Bekleme alanı"),
        ("coastal-residence-03", "Villada iç ve dış mekân geçişi", "Deniz Manzaralı Lüks Villa", "İç-dış mekân geçişi"),
    ],
    "faq": [
        ("Kuşadası'nda ev tadilatı ne kadar tutar?", "Metrekare, tesisatın yenilenip yenilenmeyeceği ve malzeme sınıfı sonucu belirler; bu yüzden evi görmeden verilen rakam yanıltıcı olur. Önce kapsamı keşif listesine döküyoruz, ardından aynı listeyle alınan teklifler gerçek bütçeyi gösteriyor."),
        ("Tadilatı anahtar teslim yaptırmak istiyorum, nereden başlamalıyım?", "Çizim ve keşif listesiyle. Bu ikisi hazır olunca firmalardan aynı kapsam için anahtar teslim fiyat isteyebilir, sözleşmeye de aynı listeyi ek olarak koyabilirsiniz."),
        ("Ev tadilatı için ruhsat gerekir mi?", "Boya, seramik, dolap, kapı ve tesisat tamiri gibi işler ruhsata tabi değildir. Taşıyıcıya dokunan, alanı büyüten veya kullanım amacını değiştiren işler ruhsat ister. Ayrıntılar: <a href=\"/rehber/tadilat-ruhsati-gerekir-mi/\">tadilat ruhsatı gerekir mi</a>."),
        ("Yazlıkta tadilat yazın yapılabilir mi?", "Kuşadası'nda 15 Mayıs ile 15 Ekim arasında inşaat yasağı uygulanıyor ve gürültülü işler sorun oluyor. Proje ve malzeme seçimini yazın bitirip işi sonbaharda başlatmak en rahat yoldur. Ayrıntılar: <a href=\"/rehber/kusadasi-insaat-tadilat-yasagi/\">Kuşadası inşaat ve tadilat yasağı</a>."),
        ("Şehir dışındayım, süreci uzaktan takip edebilir miyim?", "Evet. Ölçü için bir kez eve girmemiz yeterli. Plan, görsel ve malzeme kararlarını görüntülü görüşme ve WhatsApp üzerinden birlikte veriyoruz."),
    ],
    "related": [
        ("Tadilat ruhsatı gerekir mi?", TRUHSAT, "Rehber: hangi iş izinsiz yapılır, hangisi ruhsat ister?"),
        ("Kuşadası inşaat ve tadilat yasağı", YASAK, "Rehber: tarihler ve takvimi doğru kurmak."),
        ("Kuşadası iç mimarlık", IC, "İç mekân tasarımı ve uygulama çizimleri."),
    ],
})

u = next(s for s in SERVICES if s["path"] == UYG)
u.update({
    "crumb": "Ruhsat ve Uygulama Projesi",
    "title": "Ruhsat Projesi ve Uygulama Projesi | Kuşadası | BG Studio",
    "description": "Kuşadası ve Aydın'da ruhsat projesi ve uygulama projesi: vaziyet planı, kat planları, kesit, görünüş, detaylar ve belediye sürecinde gereken belgeler.",
    "service_name": "Ruhsat projesi ve uygulama projesi",
    "service_type": "Mimari ruhsat ve uygulama projesi",
    "h1": "Ruhsat projesi ve uygulama projesi",
    "related": [
        ("Ruhsat projesi nedir?", RPROJE, "Rehber: içinde neler olur, süreç nasıl işler?"),
        ("Kuşadası villa projesi", VILLA, "Arsadan uygulama çizimine villa tasarımı."),
        ("Mimari proje ücreti nasıl belirlenir?", UCRET, "Rehber: ücreti belirleyen etkenler."),
    ],
})
u["faq"].insert(0, ("Ruhsat projesi ile uygulama projesi aynı şey mi?", "Tam olarak değil. Ruhsat projesi belediyenin onayına sunulan, imar kurallarına uygunluğu gösteren settir. Uygulama projesi ise ustanın binayı yapmak için kullandığı daha ayrıntılı çizimlerdir. İkisini aynı model üzerinden hazırlıyoruz. Ayrıntılar: <a href=\"/rehber/ruhsat-projesi-nedir/\">ruhsat projesi nedir</a>."))
i = next(s for s in SERVICES if s["path"] == IC)
i["related"][1] = ("Kuşadası ev tadilatı", TADILAT, "Daire, villa ve yazlık yenileme projesi.")

REG = '<a href="https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=23722&amp;MevzuatTur=7&amp;MevzuatTertip=5" target="_blank" rel="noopener">Planlı Alanlar İmar Yönetmeliği</a>'

TRUHSAT_BODY = f"""                <p><strong>Kısa cevap:</strong> Boya, seramik, dolap, zemin kaplaması, doğrama ve tesisat tamiri ruhsat istemez. Kolon, kiriş, perde veya döşemeye dokunan, alanı büyüten, bağımsız bölüm sayısını veya kullanım amacını değiştiren işler ruhsata tabidir. İkisinin arasında kalan işlerde belirleyici olan, onaylı projenin değişip değişmediğidir.</p>

                <h2 id="gerekmez">Ruhsat gerektirmeyen işler</h2>
                <p>{REG} bu işleri "basit tamir ve tadil" olarak tanımlar ve 59. maddede ruhsattan muaf tutar:</p>
                <ul>
                    <li>iç ve dış sıva, boya, badana,</li>
                    <li>zemin, duvar ve tavan kaplamaları,</li>
                    <li>kapı ve pencere değişimi,</li>
                    <li>elektrik ve sıhhi tesisat tamirleri,</li>
                    <li>çatı onarımı ve kiremit aktarılması,</li>
                    <li>balkonda açılır kapanır katlanır cam panel,</li>
                    <li>korkuluk, pergola, çardak ve kameriye,</li>
                    <li>bölme duvar ve bahçe duvarı gibi elemanların tamiri.</li>
                </ul>
                <p>Muafiyetin sınırı da aynı tanımda yazar: iş taşıyıcı sistemi, dairenin dış cephesini ve ıslak hacimlerin yerini ya da sayısını değiştirmemelidir.</p>

                <h2 id="gerekir">Ruhsat gerektiren işler: esaslı tadilat</h2>
                <p>Yönetmeliğe göre aşağıdakilerden birini yapan iş esaslı tadilattır ve ruhsata tabidir:</p>
                <ul>
                    <li>taşıyıcı unsuru etkilemek (kolon, kiriş, perde, döşeme kesmek veya delmek),</li>
                    <li>inşaat alanını, emsale konu alanı veya taban alanını değiştirmek,</li>
                    <li>bağımsız bölüm sayısını değiştirmek (bir daireyi ikiye bölmek, iki daireyi birleştirmek),</li>
                    <li>ortak alanların veya dairelerin alanını değiştirmek,</li>
                    <li>kullanım amacını değiştirmek (konutu iş yerine çevirmek gibi),</li>
                    <li>ruhsat eki projeleri değiştirmek.</li>
                </ul>

                <h2 id="ornek">En çok sorulan örnekler</h2>
                <p><strong>Mutfağı salona açmak:</strong> Aradaki duvar taşıyıcı değilse ve mutfağın yeri değişmiyorsa çoğu zaman basit bir iştir. Duvarın taşıyıcı olup olmadığı göz kararıyla değil, statik projeye bakılarak anlaşılır.</p>
                <p><strong>Banyonun yerini değiştirmek:</strong> Islak hacmin yeri değiştiği için basit tadilat sayılmaz. Alt kattaki komşunun yatak odasının üzerine banyo gelmesi de ayrı bir sorundur.</p>
                <p><strong>Balkonu odaya katmak:</strong> Alanı ve cepheyi değiştirir, ruhsat ister. Katlanır cam panel ise muaftır.</p>
                <p><strong>Çatı katı veya teras kapatmak:</strong> Yeni kapalı alan demektir. Emsal hakkı kalmadıysa ruhsat da verilmez.</p>
                <p><strong>Bahçeye pergola:</strong> Etrafı açık ve hafif malzemeden ise ruhsat gerekmez. Yanları kapatılırsa kapalı mekâna dönüşür.</p>

                <h2 id="komsu">Apartmanda komşuların izni</h2>
                <p>Ruhsat ile kat maliklerinin izni iki ayrı konudur. Yönetmeliğin 55. maddesine göre ıslak hacim yerlerini, ortak alanları, ortak duvar ve döşemeleri değiştirmeyen, taşıyıcı ve yangın güvenliğini olumsuz etkilemeyen daire içi tadilatlarda yalnız o dairenin sahibinin başvurusu yeterlidir. Ortak yerlerde yapılacak inşaat ve onarım ile farklı renkte dış boya için Kat Mülkiyeti Kanunu kat maliklerinin beşte dördünün yazılı rızasını arar.</p>

                <h2 id="surec">Tadilat ruhsatı nasıl alınır?</h2>
                <ol>
                    <li>Onaylı mimari ve statik proje belediye arşivinden çıkarılır, evin bugünkü hâliyle karşılaştırılır.</li>
                    <li>Mimar tadilat projesini hazırlar; taşıyıcı veya tesisat etkileniyorsa mühendisler kendi projelerini günceller.</li>
                    <li>Proje, tapu ve gerekiyorsa muvafakatlerle belediyeye başvurulur.</li>
                    <li>Onaylanan proje mühürlenir, ruhsat düzenlenir ve işe başlanır.</li>
                </ol>
                <p>İmar Kanunu'na göre dairenin brüt alanı artmıyor ve niteliği değişmiyorsa bu ruhsat vergi, resim ve harca tabi olmaz.</p>

                <h2 id="ruhsatsiz">Ruhsatsız yapılırsa ne olur?</h2>
                <p>Belediye işi mühürleyip durdurur; sahibine aykırılığı gidermesi veya ruhsat alması için süre verilir. Süre içinde düzeltilmezse yıkım kararı ve para cezası gündeme gelir. Satışta da projeye uymayan ev, alıcının ve bankanın karşısına sorun olarak çıkar.</p>

                <h2 id="kusadasi">Kuşadası'nda bir de takvim var</h2>
                <p>Kuşadası'nda turizm sezonunda inşaat yasağı uygulanır. Ruhsat gerektirmeyen bir iş de gürültü çıkarıyorsa bu dönemde sorun olabilir. Tarihler için <a href="{YASAK}">Kuşadası inşaat ve tadilat yasağı</a> yazımıza bakın.</p>
"""

YASAK_BODY = f"""                <p><strong>Kısa cevap:</strong> Kuşadası'nda inşaat yasağı her yıl turizm sezonunda, 15 Mayıs ile 15 Ekim arasında uygulanıyor. 2026'da da yasak 15 Mayıs'ta başladı ve 15 Ekim'de bitti. İzin başvuruları belediyeye değil, Aydın İl Kültür ve Turizm Müdürlüğü'ne yapılıyor.</p>

                <h2 id="tarih">Yasak ne zaman başlıyor, ne zaman bitiyor?</h2>
                <p>Uygulama Kültür ve Turizm Bakanlığı'nın genelgesine dayanıyor ve turistik bölgelerde sezon boyunca gürültü, toz ve görüntü kirliliğini azaltmayı amaçlıyor. Son yıllarda ilan edilen tarih aralığı 15 Mayıs - 15 Ekim. Yeni sezonun duyurusu bahar aylarında yapılır; işe başlamadan önce o yılın duyurusunu kontrol edin.</p>

                <h2 id="kapsam">Hangi işler durur?</h2>
                <p>Aydın Valiliği'nin açıklamasında yasak; ağır nakliyat, hafriyat ve harçlı inşaat gibi gürültü, kirlilik ve çirkin görünüm oluşturan işler olarak tarif ediliyor. Kapsam bölgeye göre değişiyor: bazı bölgelerde bütün inşaat faaliyeti dururken bazılarında gürültü çıkarmayan işler sürebiliyor.</p>
                <p>Bu yüzden iki soruyu işe başlamadan önce yazılı olarak netleştirmek gerekir: Eviniz hangi bölgede ve yapacağınız iş o bölgede izinli mi?</p>

                <h2 id="tadilat">Ev içi tadilat da yasak mı?</h2>
                <p>Boya, mobilya montajı ve aydınlatma gibi sessiz işler genellikle sorun olmaz. Kırım, hilti, beton ve moloz taşıma ise yasağın hedef aldığı işlerdir. Sitelerde ayrıca yönetim planı ve site kararları vardır; birçok yazlık sitede sezon içinde tadilat tamamen yasaktır. Belediye izin verse bile site kararı sizi bağlar.</p>

                <h2 id="izin">İzin nereden alınır?</h2>
                <p>Kuşadası Belediyesi, yasakla ilgili izin ve talepleri değerlendirme yetkisinin kendisinde olmadığını açıkladı. Başvurular Aydın Valiliği'ne bağlı İl Kültür ve Turizm Müdürlüğü'ne yapılıyor. Denetimi ise belediyenin zabıta ekipleri yürütüyor.</p>

                <h2 id="ceza">Uymayanlara ne oluyor?</h2>
                <p>2026 sezonunda zabıta 843 işlem yaptı ve toplam 4 milyon 45 bin 828 lira para cezası uyguladı. Cezanın yanında durdurulan iş, yarım kalmış bir banyo ya da açıkta kalmış bir çatı demektir; asıl kayıp çoğu zaman budur.</p>

                <h2 id="takvim">Takvimi nasıl kurmalı?</h2>
                <ul>
                    <li><strong>Haziran - Ağustos:</strong> Evi kullanırken nelerin eksik olduğunu not edin, ölçü ve tasarımı yaptırın.</li>
                    <li><strong>Eylül:</strong> Malzemeyi seçin, keşif listesiyle teklifleri toplayın, özel üretim mobilya ve doğramayı sipariş edin.</li>
                    <li><strong>15 Ekim sonrası:</strong> Kırım, tesisat ve ıslak hacimlerle başlayın.</li>
                    <li><strong>Mart - Nisan:</strong> Boya, mobilya ve son kontrolleri tamamlayın. 15 Mayıs'a en az iki hafta boşluk bırakın.</li>
                </ul>
                <p>Ruhsat gereken işlerde belediye süresini de ekleyin; tasarıma yazın başlamanın en büyük faydası budur. Yeni villa yapacaksanız hafriyat ve kaba inşaatı tek kış sezonuna sığdırmak takvimin ana kararıdır. Bkz. <a href="{SUREC}">Kuşadası'nda villa yapım süreci</a>.</p>

                <h2 id="kaynak">Kaynaklar</h2>
                <ul>
                    <li><a href="https://www.aydintimes.com/kusadasinda-insaat-yasagi-sona-erdi" target="_blank" rel="noopener">Aydın Times, 20.10.2026: 2026 yasağının bitişi ve cezalar</a></li>
                    <li><a href="https://aydinparagraf.com/kent/kusadasi-belediyesinden-insaat-yasagi-duyurusu/" target="_blank" rel="noopener">Aydın Paragraf: Kuşadası Belediyesi'nin izin yetkisi açıklaması</a></li>
                    <li><a href="https://www.aydingundem.net/aydin-da-insaat-yasagi-uygulamasi-h2764.htm" target="_blank" rel="noopener">Aydın Gündem: Valilik açıklamasında yasağın kapsamı</a></li>
                </ul>
"""

RPROJE_BODY = f"""                <p><strong>Kısa cevap:</strong> Ruhsat projesi, bir binanın yapılabilmesi veya esaslı biçimde değiştirilebilmesi için belediyeye sunulan ve onaylanan proje setidir. Mimari projenin yanında statik, mekanik ve elektrik projeleri bulunur. Onaylanıp mühürlenince yapı ruhsatının eki olur; bina buna göre yapılır ve iskân buna göre verilir.</p>

                <h2 id="icerik">Mimari ruhsat projesinde neler bulunur?</h2>
                <p>{REG} 57. maddesi mimari projenin içeriğini tek tek sayar:</p>
                <ul>
                    <li>vaziyet planı (binanın parseldeki yeri, çekme mesafeleri),</li>
                    <li>bodrum dahil bütün kat planları ve çatı planı,</li>
                    <li>en az iki kesit (biri merdivenden geçer) ve yeterli sayıda görünüş,</li>
                    <li>bağımsız bölümlerin ve ortak alanların metrekare cetveli,</li>
                    <li>kat irtifakına esas paylaşım tablosu,</li>
                    <li>toprak kazı hesabı,</li>
                    <li>otopark, sığınak ve ağaç hesapları,</li>
                    <li>gerektiğinde sistem kesitleri ve nokta detayları.</li>
                </ul>
                <p>Isı ve su yalıtımı, asansör, gürültü ve peyzaj ile ilgili proje veya raporlar da yapının özelliğine göre eklenir.</p>

                <h2 id="kim">Hangi projeyi kim çizer?</h2>
                <p>Mimari projeyi mimar, statik projeyi inşaat mühendisi, mekanik tesisatı makine mühendisi, elektrik tesisatını elektrik mühendisi hazırlar. Zemin etüdü ayrı bir çalışmadır ve statik projenin girdisidir. BG Studio mimari projeyi hazırlar ve diğer disiplinlerle çakışmaları kontrol eder; mühendislik projeleri ilgili mühendislerin imzasını taşır.</p>

                <h2 id="asama">Adım adım süreç</h2>
                <ol>
                    <li><strong>İmar durumu:</strong> Belediyeden imar durum belgesi, yol kotu ve kanal kotu tutanakları alınır. Yönetmelik, imar durum belgesi için en geç iki iş günü öngörür.</li>
                    <li><strong>Ön tasarım:</strong> Emsal, taban alanı, yükseklik ve çekme mesafeleri içinde bina tasarlanır. Değişiklik yapmanın en ucuz olduğu aşama budur.</li>
                    <li><strong>Ruhsat seti:</strong> Mimari proje kesinleşir, mühendislik projeleri onun üzerine kurulur.</li>
                    <li><strong>Başvuru:</strong> Projeler, tapu ve istenen belgelerle belediyeye sunulur. İmar Kanunu'na göre eksik veya yanlış yoksa ruhsat en geç otuz gün içinde verilir.</li>
                    <li><strong>Ruhsat:</strong> Tarihinden itibaren iki yıl içinde inşaata başlanmalı, bina beş yıllık ruhsat süresinde bitirilmelidir.</li>
                </ol>

                <h2 id="uygulama">Ruhsat projesi ile inşaat yapılır mı?</h2>
                <p>Yasal olarak binanın bu projeye uyması gerekir, ama şantiye için yeterli ayrıntıyı çoğu zaman içermez. Pencere denizliği nasıl bitecek, teras kapısının eşiği kaç santim olacak, banyo seramiği nereden başlayacak? Bu soruların cevabı uygulama projesindedir. Uygulama projesi olmadan başlayan inşaatta kararları usta verir.</p>

                <h2 id="fiyat">Ruhsat projesi fiyatı neye göre değişir?</h2>
                <p>Yapı sınıfı, toplam metrekare, bağımsız bölüm sayısı ve hangi projelerin kapsama girdiği fiyatı belirler. Teklif alırken "mimari proje mi, tüm projeler mi, belediye takibi dahil mi" diye sorun. Hesabın ayrıntısı: <a href="{UCRET}">mimari proje ücreti nasıl belirlenir</a>.</p>

                <h2 id="hata">Belediyeden geri dönen projelerdeki sık hatalar</h2>
                <ul>
                    <li>Emsal dışı sayılan alanların yanlış hesaplanması,</li>
                    <li>yol kotu ile bina giriş kotunun uyuşmaması,</li>
                    <li>otopark ihtiyacının parselde çözülmemesi,</li>
                    <li>mimari plan ile statik kalıp planının birbirini tutmaması.</li>
                </ul>
                <p>Bunların hepsi ön tasarımda kontrol edilebilir. Arsayı henüz almadıysanız <a href="{IMAR}">imar kontrolü</a> yazımızla başlayın.</p>
"""

SECIM_BODY = f"""                <p><strong>Kısa cevap:</strong> Önce işinizin türünü belirleyin (yeni villa, tadilat, iç mekân, ruhsat), sonra iki ya da üç mimarla görüşün. Her birinden oda kaydını, benzer bir işini, teklifin kapsamını ve projeyi kimin çizeceğini sorun. Fiyatı en sona bırakın.</p>

                <h2 id="nerede">Kuşadası'nda mimar nereden bulunur?</h2>
                <ul>
                    <li><strong><a href="https://kusadasi.izmimod.org.tr/" target="_blank" rel="noopener">Mimarlar Odası Kuşadası Temsilciliği</a>:</strong> Bölgede kayıtlı mimarları ve büroları sormanın en güvenilir yolu.</li>
                    <li><strong>Google Haritalar:</strong> "Kuşadası mimar" veya "Kuşadası mimarlık ofisi" araması ofisleri yorumlarıyla gösterir. Yorumların tarihine ve içeriğine bakın.</li>
                    <li><strong>Armut gibi platformlar:</strong> Hızlı teklif almak için kullanışlıdır; "mimar" kategorisinde mimar olmayan hizmet verenler de çıkabildiği için diploma ve oda kaydını sorun.</li>
                    <li><strong>Beğendiğiniz bir bina:</strong> Sahibine mimarını sormak hâlâ en iyi yöntemlerden biridir.</li>
                </ul>

                <h2 id="kim">Mimar mı, iç mimar mı, tadilat firması mı?</h2>
                <p><strong>Mimar:</strong> Yeni bina, ek yapı, ruhsat veya esaslı tadilat varsa gerekir. Ruhsata sunulan mimari projeyi yalnız mimar imzalar.</p>
                <p><strong>İç mimar:</strong> Bina değişmeden mekânın kurgusu, mobilyası, malzemesi ve ışığı değişecekse uygundur.</p>
                <p><strong>Tadilat firması:</strong> Ne yapılacağı belliyse uygulamayı yapar. Proje yoksa kararları da firma verir; bu yüzden önce çizim yaptırmak kontrolü sizde tutar.</p>

                <h2 id="soru">Görüşmede sorulacak sekiz soru</h2>
                <ol>
                    <li>Mimarlar Odası'na kayıtlı mısınız, projeyi kim imzalayacak?</li>
                    <li>Çizimleri siz mi yapacaksınız, ekibinizden biri mi?</li>
                    <li>Benzer büyüklükte bir işinizi baştan sona anlatır mısınız?</li>
                    <li>Teklife hangi çizimler, kaç revizyon ve kaç görsel dahil?</li>
                    <li>Statik, mekanik ve elektrik projeleri fiyatın içinde mi?</li>
                    <li>Belediye sürecini kim takip edecek?</li>
                    <li>İnşaat sırasında sahaya gelecek misiniz, bunun ücreti nedir?</li>
                    <li>Takvim ne, gecikirse ne olur?</li>
                </ol>

                <h2 id="teklif">Teklifleri karşılaştırmak</h2>
                <p>İki teklif arasındaki büyük fark genellikle kapsam farkıdır. Birinde yalnız ruhsat seti, diğerinde uygulama projesi, detaylar ve 3D görseller vardır. Teklifleri yan yana koymadan önce her kalemi aynı satıra yazın. Ayrıntılar: <a href="{UCRET}">mimari proje ücreti nasıl belirlenir</a>.</p>

                <h2 id="uyari">Dikkat edilmesi gereken işaretler</h2>
                <ul>
                    <li>Arsayı ve imar durumunu görmeden kesin metrekare sözü vermek,</li>
                    <li>yazılı teklif ve kapsam vermekten kaçınmak,</li>
                    <li>başkasına ait görselleri kendi işi gibi göstermek (görseli ters aramayla kontrol edebilirsiniz),</li>
                    <li>"ruhsat gerekmez, sonra hallederiz" demek.</li>
                </ul>

                <h2 id="yerel">Yerel mimarın farkı</h2>
                <p>Kuşadası'nda batı güneşi, kuzey rüzgârı, tuzlu hava, eğimli arsalar ve sezonluk <a href="{YASAK}">inşaat yasağı</a> tasarımı ve takvimi doğrudan etkiler. Arsayı günün farklı saatlerinde görebilen, belediyeye kolay ulaşabilen bir mimar bu koşulları baştan hesaba katar.</p>

                <h2 id="biz">BG Studio kimler için uygun?</h2>
                <p>Bu yazıyı seçeneklerden biri olarak yazdık, bu yüzden kendimizi de açıkça anlatalım. BG Studio'yu, Mimarlar Odası İzmir Şubesi'ne kayıtlı Mimar Berkant Gökbel kurdu; stüdyo Kuşadası merkezli çalışır. Villa, konut, iç mekân ve ticari mekân projelerinde tasarım, ruhsat ve uygulama projesi ile 3D görselleştirme yapar. Projeyi doğrudan mimarla konuşmak isteyenler için uygundur. Mühendislik projeleri ilgili mühendisler tarafından hazırlanır. Diğer bilgiler: <a href="/kusadasi-mimar/">Kuşadası mimar</a>.</p>
"""

def rehber(path, crumb, headline, title, desc, wa, h1, em, lead, href, image, alt, cap, body, rel, faq):
    return {"path": path, "crumb": crumb, "article": True, "published": "2026-12-23", "headline": headline, "title": title,
            "description": desc, "wa": wa, "h1": h1, "h1_em": em, "lead": lead, "second_href": href, "second_label": "Yazıyı okuyun",
            "image": image, "image_alt": alt, "image_caption": cap, "body": body, "related": rel, "faq": faq}

GUIDES += [
    rehber(TRUHSAT, "Tadilat Ruhsatı", "Tadilat ruhsatı gerekir mi? Hangi iş izinsiz yapılır?",
        "Tadilat Ruhsatı Gerekir mi? Hangi İş İzinsiz? | BG Studio",
        "Boya, mutfak, banyo, balkon, duvar yıkma: hangi ev tadilatı ruhsat ister, hangisi istemez? Yönetmeliğe göre örnekler, komşu izni ve başvuru adımları.",
        "Merhaba, tadilatım için ruhsat gerekip gerekmediğini öğrenmek istiyorum.",
        "Tadilat ruhsatı", "gerekir mi?", "Hangi ev tadilatı izinsiz yapılır, hangisi ruhsat ister? Yönetmelikteki sınır, gündelik örneklerle.",
        "#gerekmez", "modern-clinic-01", "Yenilenmiş aydınlık iç mekân", "Modern Klinik · iç mekân", TRUHSAT_BODY,
        [("Kuşadası ev tadilatı", TADILAT, "Tadilat projesi, 3D görsel ve keşif listesi."),
         ("Kuşadası inşaat ve tadilat yasağı", YASAK, "Rehber: tarihler, izin ve takvim."),
         ("Ruhsat projesi nedir?", RPROJE, "Rehber: içinde neler olur?")],
        [("Duvar yıkmak için ruhsat gerekir mi?", "Duvar taşıyıcıysa evet. Taşıyıcı olmayan bölme duvarda alan, ıslak hacim yeri ve kullanım amacı değişmiyorsa çoğu iş basit tadilat kapsamında kalır. Karar için onaylı statik ve mimari projeye bakılmalıdır."),
         ("Mutfak ve banyo yenilemek için izin gerekir mi?", "Aynı yerde kalan mutfak ve banyoda seramik, dolap, vitrifiye ve tesisat yenilemek ruhsata tabi değildir. Yerleri değişiyorsa durum değişir."),
         ("Tadilat ruhsatı harcı ne kadar?", "Dairenin brüt alanı artmıyor ve niteliği değişmiyorsa İmar Kanunu'nun 21. maddesine göre ruhsat harca tabi değildir. Proje ücreti ayrıdır.")]),
    rehber(YASAK, "İnşaat ve Tadilat Yasağı", "Kuşadası inşaat ve tadilat yasağı: tarihler, izin ve cezalar",
        "Kuşadası İnşaat ve Tadilat Yasağı: Tarih, İzin, Ceza",
        "Kuşadası'nda inşaat ve tadilat yasağı ne zaman başlar, ne zaman biter? Yasaklı işler, izin başvurusu, 2026 cezaları ve tadilat takvimi önerisi.",
        "Merhaba, Kuşadası'nda tadilat takvimi hakkında bilgi almak istiyorum.",
        "Kuşadası inşaat ve", "tadilat yasağı", "Yasak hangi tarihlerde, hangi işleri kapsıyor, izin nereden alınıyor ve tadilat takvimi buna göre nasıl kurulur?",
        "#tarih", "coastal-residence-02", "Deniz manzaralı villada teras ve havuz", "Deniz Manzaralı Lüks Villa · teras", YASAK_BODY,
        [("Kuşadası ev tadilatı", TADILAT, "Yazın proje, sonbaharda uygulama."),
         ("Tadilat ruhsatı gerekir mi?", TRUHSAT, "Rehber: hangi iş izin ister?"),
         ("Kuşadası'nda villa yapım süreci", SUREC, "Rehber: arsadan iskâna adımlar.")],
        [("Kuşadası'nda inşaat yasağı ne zaman bitiyor?", "Son yıllarda 15 Mayıs'ta başlayıp 15 Ekim'de bitiyor. 2026'da da aynı tarihler uygulandı. Yeni sezon için o yılın resmî duyurusunu kontrol edin."),
         ("Yasak döneminde boya yaptırabilir miyim?", "Sessiz ve kirlilik oluşturmayan iç mekân işleri genellikle sorun olmaz, ama bölgeye ve site kurallarına göre değişir. Site yönetiminden yazılı onay almak güvenlidir."),
         ("İnşaat yasağı izni için nereye başvurulur?", "Aydın Valiliği İl Kültür ve Turizm Müdürlüğü'ne. Kuşadası Belediyesi izin değerlendirme yetkisinin kendisinde olmadığını duyurdu.")]),
    rehber(RPROJE, "Ruhsat Projesi", "Ruhsat projesi nedir, içinde neler olur?",
        "Ruhsat Projesi Nedir? İçeriği ve Aşamaları | BG Studio",
        "Ruhsat projesi nedir, hangi çizimlerden oluşur, kim hazırlar, belediyede ne kadar sürer? Yönetmeliğe göre içerik, aşamalar ve fiyatı belirleyenler.",
        "Merhaba, ruhsat projesi için bilgi almak istiyorum.",
        "Ruhsat projesi", "nedir, içinde neler olur?", "Belediyeye sunulan proje setinin içeriği, kimin neyi çizdiği ve arsadan ruhsata giden adımlar.",
        "#icerik", "stone-courtyard-house-01", "Avlulu taş villa mimari tasarımı", "Avlulu Taş Villa · mimari tasarım", RPROJE_BODY,
        [("Ruhsat ve uygulama projesi", UYG, "Hazırladığımız çizim seti ve süreç."),
         ("İskân ve yapı denetimi", ISKAN, "Rehber: ruhsattan sonraki adımlar."),
         ("Arsa almadan önce imar kontrolü", IMAR, "Rehber: imar durumu nasıl okunur?")],
        [("Ruhsat projesini kim çizer?", "Mimari projeyi mimar; statik, mekanik ve elektrik projelerini ilgili mühendisler hazırlar ve imzalar."),
         ("Yapı ruhsatı ne kadar sürede çıkar?", "İmar Kanunu eksiksiz başvuruda en geç otuz gün öngörür. Uygulamada süreyi eksik belge ve düzeltmeler belirler."),
         ("Ruhsat kaç yıl geçerli?", "İki yıl içinde inşaata başlanmalı, bina beş yıllık ruhsat süresi içinde tamamlanmalıdır. Süre dolmadan yenileme başvurusu yapılabilir.")]),
    rehber(SECIM, "Mimar Seçimi", "Kuşadası'nda mimar nasıl seçilir? Nereden bulunur, ne sorulur?",
        "Kuşadası'nda Mimar Nasıl Seçilir? Sorulacak 8 Soru",
        "Kuşadası'nda mimar arayanlar için: nereden bulunur, mimar mı iç mimar mı gerekir, görüşmede ne sorulur, teklifler nasıl karşılaştırılır?",
        "Merhaba, Kuşadası'nda mimar arıyorum, projem hakkında görüşmek istiyorum.",
        "Kuşadası'nda mimar", "nasıl seçilir?", "Mimar mı iç mimar mı gerekir, nereden bulunur, görüşmede ne sorulur ve teklifler nasıl karşılaştırılır?",
        "#nerede", "alpine-stone-house-01", "Taş ve ahşap ev mimari tasarımı", "Taş Dağ Evi · mimari tasarım", SECIM_BODY,
        [("Kuşadası mimar", "/kusadasi-mimar/", "BG Studio'nun hizmetleri ve çalışma şekli."),
         ("Mimari proje ücreti nasıl belirlenir?", UCRET, "Rehber: teklifi okumak."),
         ("Ruhsat projesi nedir?", RPROJE, "Rehber: hangi çizimler gerekir?")],
        [("Bir mimarın kayıtlı olduğunu nasıl anlarım?", "Oda sicil numarasını isteyin ve Mimarlar Odası'na sorun. Kuşadası'nda odanın temsilciliği bulunur."),
         ("Küçük bir tadilat için mimar tutmaya değer mi?", "Yalnız boya ve seramikse gerekmez. Plan değişecek, mutfak açılacak veya birkaç firmadan fiyat alınacaksa çizim ve keşif listesi çoğu zaman hatadan ve ek ücretten korur."),
         ("Mimarla ilk görüşmeye ne götürmeliyim?", "Yeni yapı için ada ve parsel numarası, varsa imar durum belgesi. Tadilat için evin planı, fotoğrafları, istek listesi ve bütçe aralığı.")]),
]

def bolge(path, ad, title, desc, h1, em, lead, image, alt, cap, body, rel, faq, alan):
    return {"path": path, "crumb": ad + " Mimar", "title": title, "description": desc,
            "wa": f"Merhaba, {ad} bölgesindeki projem için bilgi almak istiyorum.", "h1": h1, "h1_em": em, "lead": lead,
            "second_href": "#ilk", "second_label": "Okumaya başlayın", "image": image, "image_alt": alt, "image_caption": cap,
            "body": body, "related": rel, "faq": faq, "area": alan, "ad": ad}

REGIONS = [
    bolge(SELCUK, "Selçuk", "Selçuk Mimar | Şirince ve Sit Alanı Projeleri | BG Studio",
        "Selçuk'ta mimar arayanlar için: sit alanı ve Şirince'de koruma kurulu izni, taş ev onarımı, İzmir imar yönetmeliği ve yüz yüze proje süreci.",
        "Selçuk'ta mimar", "sit alanı, taş ev ve yeni yapı", "Efes'in ilçesinde bir yapıya dokunmadan önce ilk soru imar değil, koruma durumudur. Selçuk'taki projelere yerinde keşifle başlıyoruz.",
        "stone-courtyard-house-02", "Avlulu taş evin cephe tasarımı", "Avlulu Taş Villa · konsept görselleştirme",
        f"""                <h2 id="ilk">Önce koruma durumu</h2>
                <p>Efes 2015'ten beri UNESCO Dünya Mirası Listesi'nde ve ilçede geniş koruma alanları var. Parseliniz arkeolojik, doğal veya kentsel sit içindeyse ya da bina tescilliyse, belediyeden önce koruma mevzuatı devreye girer. 2863 sayılı Kanun'a göre bu alanlarda koruma bölge kurulunun kararına aykırı inşai müdahale yapılamaz. Basit bir çatı onarımı bile izinsiz yapıldığında soruşturma konusu olabilir.</p>
                <p>Bu nedenle Selçuk'ta çizime başlamadan önce tapudaki şerhlere, sit derecesine ve bina tesciline bakıyoruz. Bu üç bilgi, neyin mümkün olduğunu metrekareden daha çok belirler.</p>

                <h2 id="sirince">Şirince'de ev almak veya onarmak</h2>
                <p>Şirince sit statüsündedir ve köyde geçmişte izinsiz yapılan yeni ev ve tadilatlar için yıkım kararları alındı. Köyde ev alacaksanız satıştan önce şunları isteyin: tescil kaydı, varsa onaylı rölöve ve restorasyon projesi, önceki onarımların izin yazıları. "Zaten hep böyleydi" cümlesi izin yerine geçmez.</p>
                <p>Tescilli bir taş evde süreç genellikle üç çizimle yürür: evin bugünkü hâlini gösteren rölöve, özgün hâlini araştıran restitüsyon ve ne yapılacağını anlatan restorasyon projesi. Bu işlerde kurulun istediği uzmanlık ve belgeler yapıya göre değişir; kapsamı baştan netleştiriyoruz.</p>

                <h2 id="yonetmelik">Kuşadası'na komşu, kuralı farklı</h2>
                <p>Selçuk İzmir'e bağlıdır. Kuşadası'nda Planlı Alanlar İmar Yönetmeliği okunurken Selçuk'ta İzmir Büyükşehir Belediyesi'nin 3 Haziran 2021 tarihli Resmî Gazete'de yayımlanan kendi imar yönetmeliğine de bakılır. İki ilçe arasındaki yol kısa ama çıkma, bahçe mesafesi veya çatı kuralı aynı olmayabilir. Kuşadası'nda gördüğünüz bir evin aynısını Selçuk'taki arsaya koymadan önce bu farkı kontrol ediyoruz.</p>

                <h2 id="tur">Selçuk'ta sık karşılaşılan işler</h2>
                <ul>
                    <li><strong>Butik konaklama ve pansiyon:</strong> Ziyaretçi yoğunluğu yüksek; mevcut evin konaklamaya dönüşmesi kullanım amacı değişikliğidir ve ruhsat ister.</li>
                    <li><strong>Bahçeli konut:</strong> Merkezde yıl boyu yaşanan evler. Yaz sıcağına karşı avlu ve gölge öne çıkar.</li>
                    <li><strong>Zeytinlik ve tarla:</strong> Tapuda tarla görünen yerde konut imarı yoktur. Almadan önce <a href="{IMAR}">imar kontrolü</a> yapın.</li>
                </ul>

                <h2 id="calisma">Nasıl çalışıyoruz?</h2>
                <p>Komşu ilçe Kuşadası merkezli çalışıyoruz. Keşif ve ölçü için Selçuk'a geliyoruz, sunumları isterseniz yüz yüze isterseniz görüntülü yapıyoruz.</p>
""",
        [("Ruhsat projesi nedir?", RPROJE, "Rehber: belediyeye sunulan proje seti."), ("Kuşadası mimar", "/kusadasi-mimar/", "Hizmetlerimiz ve çalışma şeklimiz."), ("Arsa almadan önce imar kontrolü", IMAR, "Rehber: sit, imar ve tapu kontrolü.")],
        [("Şirince'de tadilat için izin gerekir mi?", "Evet, sit statüsü nedeniyle dış görünüşe ve yapıya dokunan işlerde önce koruma kurulu müdürlüğüne ve belediyeye sorulmalıdır. Tescilli yapılarda basit onarım da izne bağlıdır."),
         ("Keşif için Selçuk'a geliyor musunuz?", "Evet. Kuşadası merkezli çalışıyoruz; Selçuk'taki işlerde keşif ve ölçü için yerine geliyoruz."),
         ("Selçuk'taki evi pansiyona çevirebilir miyim?", "Kullanım amacı değiştiği için tadilat ruhsatı gerekir; plan kararı ve sit durumu buna izin vermelidir. Önce imar durumu ve koruma kaydı kontrol edilir.")],
        [("City", "Selçuk")]),

    bolge(SOKE, "Söke", "Söke Mimar | Konut, Tarla ve Ova Zemini | BG Studio",
        "Söke'de mimar arayanlar için: ova zemininde bina yapmak, tarla ile imarlı arsa farkı, aile evi ve apartman projeleri, yüz yüze çalışma.",
        "Söke'de mimar", "ovada ve yamaçta ev yapmak", "Söke'de bir evin temeli, cephesinden önce konuşulur. Ova ile yamaç arasındaki zemin farkı tasarımı baştan belirler.",
        "alpine-stone-house-02", "Araziye oturan taş ev tasarımı", "Taş Dağ Evi · konsept görselleştirme",
        f"""                <h2 id="ilk">Zemin: ova mı, yamaç mı?</h2>
                <p>Söke, Büyük Menderes'in taşıdığı malzemeyle oluşmuş geniş bir ovanın kenarında kurulu. Ova tabanındaki alüvyon zeminle yamaçtaki zemin aynı davranmaz. Suya doygun, gevşek zeminde oturma ve sıvılaşma riski araştırılır; yamaçta ise kazı, istinat ve su yönü öne çıkar.</p>
                <p>16 Temmuz 1955'teki Söke-Balat depreminin büyüklüğü Kandilli Rasathanesi kayıtlarında 6,8'dir. Bu nedenle Söke'de zemin etüdünü ruhsat için istenen bir kâğıt gibi değil, tasarımın ilk verisi olarak ele alıyoruz. Bodrum yapılıp yapılmayacağı ve temel türü bu rapora bakılarak kararlaştırılır. Ayrıntılar: <a href="{DEPREM}">deprem yönetmeliği ve zemin etüdü</a>.</p>

                <h2 id="tarla">"Tarlama ev yapabilir miyim?"</h2>
                <p>Söke'de en sık duyulan soru bu. Tarım arazisinde konut yapmak imarlı arsada ev yapmaktan tamamen farklıdır: tarım dışı kullanım izne bağlıdır, tarımsal amaçlı yapıların da kendi sınırları vardır ve kurallar değişebilir. Sulu tarım arazisinde ihtimal daha da daralır.</p>
                <p>Satıcının "herkes yapıyor" demesi sizi korumaz; ruhsatsız yapıya elektrik ve su bağlanması da sorun olur. Tarla almadan önce tapu cinsini, plan durumunu ve İl Tarım Müdürlüğü'nün görüşünü öğrenin.</p>

                <h2 id="aile">Yıl boyu yaşanan evler</h2>
                <p>Söke yazlık değil, yaşanan bir ilçe. Bu yüzden projelerde deniz manzarasının yerini başka ihtiyaçlar alır:</p>
                <ul>
                    <li>iki kuşağın aynı parselde ama ayrı girişlerle yaşaması,</li>
                    <li>zeytin, zeytinyağı ve kışlık için serin bir depo,</li>
                    <li>araç, alet ve kapalı otopark,</li>
                    <li>yazın 40 dereceye yaklaşan ova sıcağına karşı gölge, kalın yalıtım ve gece havalandırması.</li>
                </ul>

                <h2 id="merkez">Merkezde eski apartman ve iş yeri</h2>
                <p>Merkezdeki eski binalarda iki yol konuşulur: daireyi yenilemek ya da binayı kentsel dönüşümle yeniden yapmak. Binanın durumu belirsizse güzel bir mutfak yapmadan önce taşıyıcı sistemin değerlendirilmesini öneriyoruz. Zemin kattaki dükkânın kafe veya klinik olması gibi değişiklikler de <a href="{TRUHSAT}">tadilat ruhsatı</a> gerektirebilir.</p>

                <h2 id="calisma">Söke'de çalışma düzenimiz</h2>
                <p>Söke'ye arsa veya ev görmek için geliyoruz. İlk görüşmeye tapu bilgisiyle gelirseniz imar durumunu önceden inceleyip konuşmaya somut bir yerden başlıyoruz.</p>
""",
        [("Deprem yönetmeliği ve zemin etüdü", DEPREM, "Rehber: zemin sınıfları ve sıvılaşma."), ("Arsa almadan önce imar kontrolü", IMAR, "Rehber: tarla ve arsa farkı."), ("Kuşadası mimar", "/kusadasi-mimar/", "Hizmetlerimiz ve çalışma şeklimiz.")],
        [("Söke Ovası'nda bodrumlu ev yapılır mı?", "Zemin etüdüne ve yeraltı suyu seviyesine bağlıdır. Su yüzeye yakınsa bodrum hem yalıtım hem maliyet açısından ağırlaşır; çoğu zaman depo ihtiyacını zeminde çözmek daha doğrudur."),
         ("Söke'deki tarlama prefabrik ev koyabilir miyim?", "Prefabrik olması ruhsat ihtiyacını kaldırmaz. Tarım arazisinde konut amaçlı kullanım izne bağlıdır; önce belediyeye ve İl Tarım Müdürlüğü'ne sorulmalıdır."),
         ("Söke'ye keşif için geliyor musunuz?", "Evet. Söke'deki arsa ve ev ziyaretlerini ön görüşmede planlıyoruz.")],
        [("City", "Söke")]),

    bolge(DIDIM, "Didim", "Didim Mimar | Yazlık, Villa ve Tadilat Projesi | BG Studio",
        "Didim, Altınkum ve Akbük'te mimar arayanlar için: yazlık yenileme, site içi tadilat, Didyma çevresinde sit kuralları ve uzaktan proje takibi.",
        "Didim'de mimar", "yazlığı yenilemek, villayı doğru kurmak", "Altınkum'daki yazlık daireyle Akbük yamacındaki villanın ihtiyacı aynı değil. Didim'de önce yapının türünü, sonra takvimi konuşuyoruz.",
        "coastal-residence-03", "Villada iç ve dış mekân geçişi", "Deniz Manzaralı Lüks Villa · konsept görselleştirme",
        f"""                <h2 id="ilk">Yazlık daire ve ikiz villa yenileme</h2>
                <p>Didim'de yazlıkların çoğu site içindeki daire ve ikiz villalardır. Eski yazlıklarda sorunlar birbirine benzer: küçük kapalı mutfak, rutubetli banyo, gölgesiz teras, yetersiz elektrik hattı. Metrekare artmadan da çok şey değişir. Mutfağı oturma alanına bağlamak, terasta kalıcı gölge kurmak ve klima yerine önce gölge ile çapraz havalandırmayı çözmek yazlığı gerçekten rahatlatır.</p>
                <p>Site içinde cephe, pergola, balkon camı ve klima yeri çoğu zaman ortak karara bağlıdır. Tasarıma yönetim planını okuyarak başlamak, bitmiş bir terasın sökülmesini önler.</p>

                <h2 id="didyma">Apollon Tapınağı çevresinde</h2>
                <p>Didyma 1976'da birinci derece arkeolojik sit olarak belirlendi; sınırları sonraki yıllarda koruma kurulu kararlarıyla güncellendi ve üçüncü derece alanlar da var. Hisar Mahallesi ve tapınak çevresindeki parsellerde yapı büyüklüğü ve yükseklik, ilçenin geri kalanından çok daha sınırlı olabilir. Kurul kararlarında kazı sırasında buluntu çıkması ihtimaline karşı müze denetimi de istenebilir.</p>
                <p>Bu bölgede arsa alacaksanız "imarlı" kelimesiyle yetinmeyin; sit derecesini ve parsele ait kurul kararını isteyin.</p>

                <h2 id="akbuk">Akbük ve yamaç arsaları</h2>
                <p>Akbük tarafında manzaralı arsalar çoğunlukla eğimlidir. Eğim iyi kullanılırsa her kata bahçe ve manzara verir; kötü kullanılırsa bütçenin önemli kısmı istinat duvarına gider. Kütleyi araziye bölerek oturtmak, havuzu eğimin kırıldığı yere koymak ve yolu en az kazıyla çözmek ilk eskizin konusudur.</p>

                <h2 id="uzak">Sahibi başka şehirde olan evler</h2>
                <p>Didim'deki yazlıkların birçoğunun sahibi yılın çoğunu başka bir şehirde veya yurt dışında geçiriyor. Süreci buna göre kuruyoruz: tek ziyarette ayrıntılı ölçü ve fotoğraf, ardından görüntülü görüşmelerle plan ve malzeme kararı. Türkçe ve İngilizce çalışıyoruz.</p>
                <p>Kıyı bölgesinde sezon içinde inşaat kısıtlaması uygulanabilir. İşi sonbahara yerleştirmek için tasarıma yazın başlamak iyi olur. O yılın tarihlerini Aydın İl Kültür ve Turizm Müdürlüğü'nden teyit edin.</p>
""",
        [("Kuşadası ev tadilatı", TADILAT, "Tadilat projesinin kapsamı ve aşamaları."), ("Kuşadası inşaat ve tadilat yasağı", YASAK, "Rehber: sezon içi kısıtlamanın mantığı."), ("3D mimari görselleştirme", GORSEL, "Yazlığı yenilenmeden önce görmek.")],
        [("Didim'de site içindeki evime pergola yapabilir miyim?", "İmar yönetmeliği etrafı açık, hafif pergolayı ruhsattan muaf tutar. Yine de yönetim planı veya site kararı yasaklıyorsa yapılamaz; önce site yönetiminden yazılı onay alın."),
         ("Didim'e gelmeden projeyi yürütebilir miyiz?", "Evet. Evin veya arsanın bir kez ölçülmesi yeterli, sonraki kararları çevrim içi alıyoruz."),
         ("Didim'de tarihi alana yakın arsam var, ev yapabilir miyim?", "Sit derecesine bağlıdır. Birinci derece arkeolojik sitte yeni yapıya izin verilmez, üçüncü derecede kurul izni ve özel koşullarla mümkün olabilir. Önce parselin kurul kararına bakılır.")],
        [("City", "Didim"), ("Place", "Altınkum, Didim"), ("Place", "Akbük, Didim")]),

    bolge(AYDIN, "Aydın", "Aydın Mimar | Efeler'de Konut ve İş Yeri | BG Studio",
        "Aydın merkezde (Efeler) mimar arayanlar için: kent zemini ve fay, eski binayı yenileme ya da yeniden yapma, muayenehane ve dükkân tasarımı.",
        "Aydın'da mimar", "Efeler'de konut ve iş yeri", "Aydın merkezde proje, kıyıdaki villadan farklı sorularla başlar: binanın yaşı, zemini, yaz sıcağı ve iş yerinin ruhsatı.",
        "modern-clinic-03", "Modern klinik iç mekân tasarımı", "Modern Klinik · konsept görselleştirme",
        f"""                <h2 id="ilk">Yenilemek mi, yeniden yapmak mı?</h2>
                <p>Jeoloji Mühendisleri Odası'nın raporuna göre Aydın kent merkezinin neredeyse tamamı alüvyon zemin üzerinde ve bazı mahalleler aktif fay hatlarına çok yakın. 1899 depremi Büyük Menderes vadisinde büyük yıkıma yol açtı. Bu yüzden eski bir apartmanda tadilat konuşurken ilk soru parke rengi değil, binanın kendisidir.</p>
                <p>Karar için sırayla şunlara bakmayı öneriyoruz:</p>
                <ol>
                    <li>yapım yılı ve onaylı statik projenin bulunup bulunmadığı,</li>
                    <li>zemin kattaki dükkânlarda kolon veya duvar kaldırılıp kaldırılmadığı,</li>
                    <li>lisanslı bir kuruluşun riskli yapı değerlendirmesi,</li>
                    <li>arsanın bugünkü imar hakkı ile mevcut daire sayısının karşılaştırılması.</li>
                </ol>
                <p>Son madde çoğu zaman belirleyicidir: yeni planda metrekare azalıyorsa kat maliklerinin anlaşması zorlaşır. Bunu ön tasarımla erkenden görmek mümkündür.</p>

                <h2 id="isyeri">Muayenehane, ofis, dükkân</h2>
                <p>İl merkezi olduğu için Efeler'de iş yeri projeleri öne çıkar. Muayenehane ve klinikte bekleme, muayene ve personel dolaşımını ayırmak; ses yalıtımını ve hijyenik yüzeyi doğru yerde kullanmak gerekir. Kafe ve restoranda ise baca, havalandırma ve ıslak hacim belirler. Bir yeri kiralamadan önce tapudaki niteliğini kontrol edin: mesken olarak kayıtlı bir dairede her iş yapılamaz ve kullanım amacı değişikliği ruhsat gerektirir.</p>

                <h2 id="sicak">Ova sıcağına göre plan</h2>
                <p>Aydın yazın Türkiye'nin en sıcak illerindendir ve merkezde kıyının serin rüzgârı yoktur. Batı cephesinde büyük cam yerine derin balkon, dışarıdan gölgeleme, çatıda kalın yalıtım ve geceleri açılabilen karşılıklı pencereler klima ihtiyacını azaltır. Kıyı evi fotoğrafındaki boydan boya cam cepheyi Efeler'de aynen uygulamak yazın pahalıya mal olur.</p>

                <h2 id="tralleis">Kuzey yamaçlar ve Tralleis</h2>
                <p>Kentin kuzeyindeki Tralleis antik kenti ve çevresinde arkeolojik koruma kuralları geçerlidir. Yamaçtan arsa bakıyorsanız sit sınırını, eğimi ve zemin etüdünü birlikte değerlendirin.</p>

                <h2 id="calisma">Aydın ile çalışma şeklimiz</h2>
                <p>BG Studio Kuşadası merkezli çalışır. Aydın merkezdeki işler için keşfe geliyor, belediyeye sunulacak mimari projeyi hazırlıyor ve ara sunumları çevrim içi yapıyoruz.</p>
""",
        [("Deprem yönetmeliği ve zemin etüdü", DEPREM, "Rehber: zemin sınıfları ve riskler."), ("Tadilat ruhsatı gerekir mi?", TRUHSAT, "Rehber: iş yerine dönüşüm dahil."), ("Kuşadası mimar", "/kusadasi-mimar/", "Hizmetlerimiz ve çalışma şeklimiz.")],
        [("Daireyi muayenehaneye çevirmek için ne gerekir?", "Tapudaki nitelik, yönetim planı ve kat maliklerinin durumu kontrol edilir; kullanım amacı değişiyorsa tadilat ruhsatı gerekir. Sağlık mevzuatının mekân koşulları da projeye baştan işlenir."),
         ("Eski binamız riskli mi, siz söyleyebilir misiniz?", "Riskli yapı tespitini Bakanlıkça lisanslı kuruluşlar yapar. Biz sonuca göre yenileme veya yeniden yapım için mimari seçenekleri hazırlıyoruz."),
         ("Nazilli, İncirliova ve Germencik'te de çalışıyor musunuz?", "Aydın'ın diğer ilçelerindeki işleri ön görüşmede değerlendiriyoruz; keşif gereken projelerde ziyareti birlikte planlıyoruz.")],
        [("City", "Aydın"), ("AdministrativeArea", "Efeler")]),

    bolge(IZMIR, "İzmir", "İzmir Mimar | Villa ve İç Mekân, Uzaktan Proje | BG Studio",
        "İzmir'de villa, daire yenileme ve iç mekân için mimar arayanlara: Kuşadası'ndan İzmir projeleri nasıl yürür, ne zaman yerel ofis gerekir?",
        "İzmir'de mimar", "stüdyo Kuşadası'nda, proje İzmir'de", "İzmir'de yüzlerce mimarlık ofisi var. Bu sayfa, Kuşadası'ndaki bir stüdyoyla çalışmanın ne zaman mantıklı olduğunu, ne zaman olmadığını açıkça anlatır.",
        "marina-bistro-02", "Bistro ticari mekân tasarımı", "Marina Bistro · konsept görselleştirme",
        f"""                <h2 id="ilk">Bizimle çalışmak ne zaman mantıklı?</h2>
                <ul>
                    <li><strong>İzmir'de yaşıyor, Kuşadası çevresinde yapıyorsanız:</strong> En uygun durum bu. Arsa veya yazlık bizim bölgemizde, sizinle İzmir'den görüntülü görüşerek ilerliyoruz.</li>
                    <li><strong>İzmir'deki dairenizi veya villanızı yeniliyorsanız:</strong> Plan, iç mekân tasarımı, 3D görsel ve uygulama çizimleri uzaktan yürür; ölçü ziyaretini ön görüşmede planlarız.</li>
                    <li><strong>Tasarımınız hazır, görsele ihtiyacınız varsa:</strong> <a href="{GORSEL}">3D görselleştirme</a> için bulunduğunuz şehrin önemi yok.</li>
                </ul>

                <h2 id="degil">Ne zaman İzmir'de bir ofis daha doğru?</h2>
                <p>Her hafta şantiyede bulunması gereken bir mimar arıyorsanız ya da ilçe belediyesinde yoğun takip gerektiren büyük bir apartman projeniz varsa, aynı ilçede çalışan bir ofis size daha hızlı hizmet verir. Bunu ilk görüşmede söylemek, projenin ortasında fark etmekten iyidir.</p>

                <h2 id="kural">İzmir'e özgü üç kontrol</h2>
                <p><strong>Kendi yönetmeliği:</strong> İzmir Büyükşehir Belediyesi'nin kendi imar yönetmeliği var ve 3 Haziran 2021'de Resmî Gazete'de yayımlandı. Balkon, çatı ve bahçe kullanımı gibi konularda önce bu metne bakılır.</p>
                <p><strong>Zemin çalışmaları:</strong> 2020 depreminden sonra Bayraklı, Bornova ve Konak'ta mikrobölgeleme etütleri yürütüldü. Körfez çevresindeki dolgu ve alüvyon zeminde ev veya arsa alırken bu çalışmaların sonucunu sorun.</p>
                <p><strong>İlçe ilçe değişen karakter:</strong> Karşıyaka'da eski bir apartman dairesi, Urla'da taş duvarlı bağ evi, Çeşme'de rüzgâra açık yazlık ve Buca'da müstakil ev aynı tasarımla çözülmez. Urla ve Çeşme'de tarım arazisi, sit ve kıyı kuralları arsa fiyatından önce sorulmalıdır.</p>

                <h2 id="uzaktan">Uzaktan proje nasıl yürüyor?</h2>
                <ol>
                    <li>Görüntülü ilk görüşme: ihtiyaç, bütçe aralığı, fotoğraf ve varsa mevcut plan.</li>
                    <li>Ölçü: yerinde keşif ya da mevcut projenin kontrolü.</li>
                    <li>Konsept: plan seçenekleri ve 3D görseller; yorumlarınızı çizim üzerinde işaretlersiniz.</li>
                    <li>Uygulama çizimleri ve keşif listesi: İzmir'de seçtiğiniz uygulama ekibinin doğrudan kullanacağı set.</li>
                </ol>
                <p>Karar ve revizyonları yazılı tutuyoruz; böylece uzaklık, unutulan bir ayrıntıya dönüşmüyor.</p>
""",
        [("Kuşadası iç mimarlık", IC, "İç mekân tasarımının kapsamı."), ("3D mimari görselleştirme", GORSEL, "Uzaktan verilen görselleştirme hizmeti."), ("Selçuk mimar", SELCUK, "İzmir'in Kuşadası'na komşu ilçesi.")],
        [("İzmir'de ofisiniz var mı?", "Hayır, Kuşadası merkezli çalışıyoruz. İzmir'deki projeleri çevrim içi yürütüyor, keşif gerekiyorsa ön görüşmede planlıyoruz."),
         ("İzmir'de yaşıyorum, Kuşadası'nda yazlığım var. Nasıl ilerleriz?", "Yazlığı biz yerinde ölçeriz. Plan, görsel ve malzeme kararlarını görüntülü görüşmelerde verirsiniz; Kuşadası'na her aşamada gelmeniz gerekmez."),
         ("İzmir'deki dairem için yalnız iç mekân projesi alabilir miyim?", "Evet. Plan, malzeme, aydınlatma, 3D görsel ve uygulama çizimleriyle teslim ediyoruz; uygulamayı kendi seçtiğiniz ekip yapabilir.")],
        [("City", "İzmir")]),
]
