# -*- coding: utf-8 -*-
"""Hukuki metinler, hizmet ve bölge listeleri, 404 sayfası. sayfa_uret.py üretir.

KVKK ve çerez metinleri gerçek işleyişi anlatır. Şunlardan biri değişirse metin de değişmeli:
form alanları (index.html #contactForm), Web3Forms ayarı, Analytics (assets/izin/izin.js), barındırma.
"""
TEL = '<a href="tel:+905302466903">0530 246 69 03</a>'
POSTA = '<a href="mailto:bgstudio.arch@gmail.com">bgstudio.arch@gmail.com</a>'

KVKK_BODY = f"""                <p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun (KVKK) 10. maddesi uyarınca, bgstudio.com.tr üzerinden bize ulaştığınızda hangi bilgilerinizi neden kullandığımızı açıklar.</p>

                <h2 id="sorumlu">Veri sorumlusu</h2>
                <p>Mimar Berkant Gökbel (BG Studio Architecture), Kuşadası / Aydın. E-posta: {POSTA}. Telefon: {TEL}.</p>

                <h2 id="veriler">Hangi bilgiler, ne için?</h2>
                <ul>
                    <li><strong>Proje formu:</strong> ad soyad, e-posta, yazdıysanız telefon, proje türü, yaklaşık alan, mesajınız, eklediğiniz dosya bağlantısı ve kullandıysanız Hizmet Bulucu cevaplarınız. Talebinizi değerlendirmek, size dönmek ve teklif hazırlamak için kullanılır.</li>
                    <li><strong>Formla birlikte oluşan teknik kayıt:</strong> IP adresi, tarayıcı bilgisi, gönderim zamanı ve formun bulunduğu sayfa. İletiyi ulaştırmak ve istenmeyen iletileri ayıklamak için form hizmeti tarafından tutulabilir.</li>
                    <li><strong>WhatsApp, telefon ve e-posta:</strong> bize kendiniz yazdığınız ya da söylediğiniz bilgiler. Yalnız görüşmenizi yürütmek için kullanılır.</li>
                    <li><strong>Ziyaret istatistiği:</strong> yalnız çerez kutusunda "Kabul et" derseniz tutulur. Ayrıntısı <a href="/cerez-politikasi/">Çerez Politikası</a> sayfasında.</li>
                </ul>
                <p>Formda kimlik numarası, sağlık bilgisi gibi özel bilgilere ihtiyacımız yok; lütfen yazmayın.</p>

                <h2 id="dayanak">Toplama yöntemi ve hukuki sebep</h2>
                <p>Bilgiler sitedeki form, WhatsApp, telefon ve e-posta yoluyla, elektronik ortamda ve doğrudan sizden alınır. Dayandığımız hukuki sebepler:</p>
                <ul>
                    <li>Teklif ve proje görüşmesi için: bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması (KVKK m. 5/2-c).</li>
                    <li>Güvenlik ve istenmeyen iletileri ayıklamak için: meşru menfaat (KVKK m. 5/2-f).</li>
                    <li>Ziyaret istatistiği için: açık rızanız (KVKK m. 5/1).</li>
                </ul>

                <h2 id="aktarim">Bilgiler kimlere gider?</h2>
                <p>Bilgilerinizi satmıyor, reklam için kimseyle paylaşmıyoruz. Siteyi ve iletişimi yürütmek için şu hizmetleri kullanıyoruz; verinin bir bölümü bu hizmetlerin yurt dışındaki sunucularında işlenir:</p>
                <ul>
                    <li><strong>Web3Forms (Web3Creative, Hindistan):</strong> proje formunu bize e-postayla iletir ve kaydını tutar. Amazon Web Services, Cloudflare ve Hetzner altyapısını kullanır. İstenmeyen iletileri ayıklamak için IP ve e-posta adresini CleanTalk ve Akismet hizmetlerine gönderebilir.</li>
                    <li><strong>Google:</strong> Gmail e-posta kutumuz; sitedeki yazı tipleri (Google Fonts, sayfayı açtığınızda IP adresinizi görür); izin verirseniz Google Analytics.</li>
                    <li><strong>GitHub:</strong> sitenin barındırıldığı yer; güvenlik için ziyaretçi IP adresini kaydeder.</li>
                    <li><strong>WhatsApp (Meta):</strong> yalnız bize WhatsApp'tan yazarsanız.</li>
                </ul>
                <p>Bilgilerinizin form hizmeti üzerinden yurt dışına gitmesini istemiyorsanız bizi {TEL} numarasından arayabilirsiniz. Yasal bir zorunluluk olursa bilgiler yetkili kamu kurumlarıyla paylaşılır.</p>

                <h2 id="sure">Ne kadar saklıyoruz?</h2>
                <ul>
                    <li>Form kaydı ve e-posta yazışması: en fazla 3 yıl. Daha önce silinmesini isteyebilirsiniz.</li>
                    <li>Görüşme projeye dönüşürse: sözleşme ve vergi mevzuatının öngördüğü süre boyunca.</li>
                </ul>

                <h2 id="haklar">Haklarınız</h2>
                <p>KVKK'nın 11. maddesine göre bize başvurarak;</p>
                <ul>
                    <li>bilgilerinizin işlenip işlenmediğini öğrenebilir, işlendiyse ayrıntısını isteyebilir,</li>
                    <li>neden işlendiğini ve amacına uygun kullanılıp kullanılmadığını sorabilir,</li>
                    <li>yurt içinde veya yurt dışında kimlere aktarıldığını öğrenebilir,</li>
                    <li>eksik ya da yanlışsa düzeltilmesini, şartları oluştuğunda silinmesini veya yok edilmesini isteyebilir,</li>
                    <li>düzeltme ve silmenin bilgilerin aktarıldığı kişilere bildirilmesini isteyebilir,</li>
                    <li>yalnız otomatik sistemlerle yapılan bir değerlendirmenin aleyhinize sonucuna itiraz edebilir,</li>
                    <li>kanuna aykırı işleme yüzünden zarara uğradıysanız giderilmesini talep edebilirsiniz.</li>
                </ul>

                <h2 id="basvuru">Nasıl başvurursunuz?</h2>
                <p>Talebinizi adınızla birlikte {POSTA} adresine, formda kullandığınız e-postadan yazmanız yeterlidir. En geç 30 gün içinde ücretsiz yanıtlarız. Yanıtımızı yeterli bulmazsanız Kişisel Verileri Koruma Kurulu'na şikâyette bulunabilirsiniz.</p>"""

CEREZ_BODY = f"""                <p>Bu sitede reklam çerezi yok. Ziyaret istatistiği için kullanılan çerezler, siz "Kabul et" demeden yüklenmez.</p>

                <h2 id="gerekli">İzin gerektirmeyen kayıtlar</h2>
                <p>Bunlar çerez değildir; tarayıcınızın kendi belleğinde durur ve bize gönderilmez.</p>
                <ul>
                    <li><strong>bgstudio-language:</strong> seçtiğiniz dili hatırlar. Siz silene kadar kalır.</li>
                    <li><strong>bgstudio-izin:</strong> çerez tercihinizi ve tarihini hatırlar. 12 ay sonra yeniden sorarız.</li>
                </ul>

                <h2 id="istatistik">İzninize bağlı çerezler</h2>
                <p>"Kabul et" derseniz Google Analytics şu çerezleri yazar:</p>
                <ul>
                    <li><strong>_ga:</strong> ziyaretçileri birbirinden ayırır. 2 yıl.</li>
                    <li><strong>_ga_QMPP71M8CN:</strong> ziyaretin süresini ve sayfalarını tutar. 2 yıl.</li>
                </ul>
                <p>Böylece hangi sayfaların okunduğunu, yaklaşık konumu, cihaz ve tarayıcı türünü ve form, WhatsApp, telefon düğmelerinin kullanılıp kullanılmadığını görürüz. Adınız, numaranız ve mesajınız Analytics'e gönderilmez. Reklam ve kişiselleştirme özellikleri kapalıdır. Veriler Google'ın yurt dışındaki sunucularında işlenir.</p>

                <h2 id="degistir">Tercihinizi değiştirmek</h2>
                <p>Kararınızı dilediğiniz an değiştirebilirsiniz. Reddettiğinizde istatistik durur ve yukarıdaki çerezler silinir; site aynı şekilde çalışmaya devam eder.</p>
                <p><button type="button" class="lp-btn" data-izin-ac>Çerez tercihimi aç</button></p>

                <h2 id="daha">Diğer bilgiler</h2>
                <p>Formda ve yazışmalarda verdiğiniz bilgiler için <a href="/kvkk/">KVKK Aydınlatma Metni</a> sayfasına bakabilirsiniz. Sorularınız için: {POSTA}.</p>"""

LEGAL = [
    {"path": "/kvkk/", "crumb": "KVKK Aydınlatma Metni", "title": "KVKK Aydınlatma Metni | BG Studio Architecture",
     "description": "BG Studio Architecture sitesinde form, WhatsApp ve e-posta ile paylaştığınız bilgilerin nasıl kullanıldığı ve KVKK kapsamındaki haklarınız.",
     "h1": "KVKK", "h1_em": "aydınlatma metni", "lead": "Bize yazdığınızda hangi bilgileri aldığımız, neden aldığımız ve üzerlerindeki haklarınız.",
     "image": "stone-courtyard-house-03", "image_alt": "Avlulu taş ev", "actions": False, "noindex": True, "body": KVKK_BODY},
    {"path": "/cerez-politikasi/", "crumb": "Çerez Politikası", "title": "Çerez Politikası | BG Studio Architecture",
     "description": "BG Studio Architecture sitesinde hangi çerezlerin ne zaman kullanıldığı ve tercihinizi nasıl değiştireceğiniz.",
     "h1": "Çerez", "h1_em": "politikası", "lead": "Hangi kaydı neden tuttuğumuz ve tercihinizi nasıl değiştireceğiniz.",
     "image": "stone-courtyard-house-03", "image_alt": "Avlulu taş ev", "actions": False, "noindex": True, "body": CEREZ_BODY},
]

SERVICE_INDEX = {
    "path": "/hizmetler/", "crumb": "Hizmetler", "title": "Mimarlık Hizmetleri: Proje, İç Mekân, Tadilat | BG Studio",
    "description": "Kuşadası merkezli BG Studio'nun beş hizmeti: villa projesi, iç mimarlık, ev tadilatı, uygulama ve ruhsat projesi, 3D görselleştirme.",
    "wa": "Merhaba, projem için hangi hizmete ihtiyacım olduğunu öğrenmek istiyorum.",
    "h1": "Hizmetler", "h1_em": "hangi aşamadaysanız oradan başlarız",
    "lead": "Boş arsa, eskiyen daire ya da yalnız görsele ihtiyaç duyan hazır bir proje: her biri için ayrı bir kapsam var.",
    "second_href": "/#service-finder", "second_label": "Hizmet Bulucu'yu açın",
    "image": "coastal-residence-01", "image_alt": "Deniz manzaralı villa tasarımı", "meta": "5 hizmet",
    "intro": "Hizmetler birbirinden bağımsız da alınabilir. Emin değilseniz dört kısa soruluk Hizmet Bulucu size uygun kapsamı önerir.",
    "related": [("Kuşadası mimar", "/kusadasi-mimar/", "Stüdyo, çalışma şekli ve sık sorulanlar."),
                ("Mimari proje ücreti nasıl belirlenir?", "/rehber/mimari-proje-ucreti-nasil-belirlenir/", "Rehber: teklifi okumak."),
                ("Hizmet bölgeleri", "/hizmet-bolgeleri/", "Selçuk, Söke, Didim, Aydın ve İzmir.")],
    "extra_h2": "Hangi hizmet", "extra_em": "sizin durumunuza uyar?",
    "extra_intro": "Elinizde ne olduğuna bakın. Başlangıç noktası çoğunlukla oradan belli olur.",
    "extra_rows": [
        ("Arsanız var, ev yapacaksınız", '<a href="/hizmetler/kusadasi-villa-projesi/">Villa projesiyle</a> başlanır. Önce tapu ve imar durumuna bakar, sonra yerleşimi ve planları çizeriz. Temel türünü zemin raporu belirler; <a href="/rehber/deprem-yonetmeligi-ve-zemin-etudu/">zemin etüdü yazımız</a> bu adımı anlatıyor.'),
        ("Evinizin planı artık yetmiyor", '<a href="/hizmetler/kusadasi-ev-tadilati/">Ev tadilatı projesi</a> ölçüyle başlar, yeni plan ve kalem kalem keşif listesiyle biter. Ustaya ya da firmaya bu liste gider. <a href="/rehber/tadilat-ruhsati-gerekir-mi/">Ruhsat gerekip gerekmediğini</a> de aynı aşamada kontrol ederiz.'),
        ("Plan iyi, mekân eksik", '<a href="/hizmetler/kusadasi-ic-mimarlik/">İç mimarlık</a> mobilya yerleşimini, malzemeyi, rengi ve aydınlatmayı kapsar. Ev ve yazlığın yanında restoran, mağaza ve klinik de tasarlıyoruz. Tek bir mutfak ya da banyo için de yazabilirsiniz.'),
        ("Tasarım hazır, çizim seti yok", '<a href="/hizmetler/uygulama-projesi-ve-ruhsat/">Uygulama projesi</a> onaylı tasarımı ölçülü plan, kesit, görünüş ve detaya çevirir. Tasarım başka bir mimara aitse onun onayıyla çalışırız. Bina bitince istenenler <a href="/rehber/iskan-ve-yapi-denetimi/">iskân ve yapı denetimi yazısında</a>.'),
        ("Yalnız görsel gerekiyor", '<a href="/hizmetler/3d-mimari-gorsellestirme/">3D görselleştirme</a> için kat planları, kesitler ve görünüşler yeterli. Hazır bir 3D model varsa iş hızlanır. Dosyalar çevrim içi geldiği için bulunduğunuz şehrin önemi yok.')],
    "faq": [
        ("Birden fazla hizmeti birlikte alabilir miyim?", "Evet. Tam bir villa projesi tasarımı, uygulama çizimlerini ve 3D görselleri birlikte içerir. Yalnız bir bölümüne ihtiyacınız varsa onu tek başına da alabilirsiniz. Kapsamı yazılı teklifte belirtiyoruz."),
        ("Hangi işleri siz yapmıyorsunuz?", "Statik, mekanik ve elektrik projelerini ilgili mühendisler hazırlar. İnşaatı ve tadilatı sizin seçtiğiniz uygulama ekibi yapar. Biz mimari projeyi bu ekiplerin işiyle uyumlu çiziyoruz."),
        ("İlk görüşmeye ne hazırlamalıyım?", "Arsa için tapu bilgisi ve varsa imar durum belgesi, ev için birkaç fotoğraf ve varsa mevcut plan, görselleştirme için DWG ya da PDF çizimler yeterli."),
        ("Birkaç mimardan teklif alıyorum, neye bakmalıyım?", 'Rakamdan önce kapsama bakın: hangi çizimler, kaç revizyon ve kaç görsel dahil? Görüşmede sorulacak soruları <a href="/rehber/kusadasinda-mimar-nasil-secilir/">Kuşadası\'nda mimar nasıl seçilir</a> yazısında topladık.')],
}

REGION_INDEX = {
    "path": "/hizmet-bolgeleri/", "crumb": "Hizmet Bölgeleri", "title": "Hizmet Bölgeleri: Kuşadası ve Çevresi | BG Studio",
    "description": "BG Studio Kuşadası dışında Selçuk, Söke, Didim, Aydın ve İzmir'de de proje yapar. Her yerde zemin, sit durumu ve süreç farklıdır.",
    "wa": "Merhaba, Kuşadası dışındaki projem için bilgi almak istiyorum.",
    "h1": "Hizmet bölgeleri", "h1_em": "Kuşadası'ndan çevreye",
    "lead": "Merkezimiz Kuşadası. Çevredeki projelerde yerin kuralı değişir: Selçuk'ta koruma kurulu, Söke'de zemin, Didim'de sezon ve site yönetimi öne geçer.",
    "second_href": "#liste-baslik", "second_label": "Bölgelere gidin",
    "image": "alpine-stone-house-02", "image_alt": "Araziye oturan taş ev tasarımı", "meta": "5 bölge",
    "intro": "Her sayfa o yerde projeye başlamadan önce sorulması gerekenleri anlatır.",
    "related": [("Kuşadası mimar", "/kusadasi-mimar/", "Merkezimiz, hizmetlerimiz ve çalışma şeklimiz."),
                ("Hizmetler", "/hizmetler/", "Beş hizmet, kapsamları ve teslimleri."),
                ("Arsa almadan önce imar kontrolü", "/rehber/arsa-almadan-once-imar-kontrolu/", "Rehber: hangi belgeye bakılır?")],
    "extra_h2": "Kuşadası dışındaki proje", "extra_em": "nasıl yürür?",
    "extra_intro": "Sıra her yerde aynı. Değişen, üçüncü adımda sorulan sorular.",
    "extra_steps": [
        ("İlk görüşme", "Tapu bilgisini, fotoğrafları ve varsa mevcut planı gönderirsiniz. Görüntülü de görüşebiliriz."),
        ("Yerinde keşif", "Selçuk, Söke, Didim ve Aydın merkeze arsayı ya da evi görmeye geliyoruz. İzmir'deki ziyareti ön görüşmede planlıyoruz."),
        ("Yerin kuralı", "Çizimden önce sit durumuna, zemine ve geçerli imar yönetmeliğine bakıyoruz. Selçuk ve İzmir'de büyükşehrin kendi yönetmeliği de okunur."),
        ("Çizim ve teslim", "Plan, malzeme ve görsel kararlarını çevrim içi alabiliriz. Sonunda belediyeye ve ustaya gidecek mimari çizimleri teslim ediyoruz.")],
    "faq": [
        ("Hangi ilçede önce neye bakılır?", "Selçuk'ta sit derecesine ve tescil kaydına, Söke'de zemin raporuna ve tapu cinsine, Didim'de site yönetim planına bakılır. Aydın merkezde binanın yaşı ve taşıyıcısı, İzmir'de büyükşehir yönetmeliği öne geçer."),
        ("Davutlar ve Güzelçamlı için ayrı sayfa var mı?", 'Hayır, ikisi de Kuşadası\'na bağlı ve orada yüz yüze çalışıyoruz. Ayrıntılar <a href="/kusadasi-mimar/">Kuşadası mimar</a> sayfasında.'),
        ("Arsam ya da evim listedeki yerlerin dışında. Yine de yazabilir miyim?", 'Yazabilirsiniz. <a href="/hizmetler/3d-mimari-gorsellestirme/">3D görselleştirme</a> tamamen uzaktan yürüyor. Yerinde ölçü gereken işleri ön görüşmede değerlendiriyoruz.')],
}

NOT_FOUND = {
    "path": "/404.html", "crumb": "Sayfa bulunamadı", "title": "Sayfa bulunamadı | BG Studio Architecture",
    "description": "Aradığınız sayfa taşınmış ya da kaldırılmış olabilir.",
    "h1": "Bu adreste", "h1_em": "bir şey yok",
    "lead": "Sayfa taşınmış ya da adres eksik yazılmış olabilir. Projelere bakabilir ya da bize yazabilirsiniz.",
    "actions": [("Ana sayfaya dönün", "/"), ("Projeleri görün", "/#projects")],
    "image": "stone-courtyard-house-02", "image_alt": "Avlulu taş evin cephesi", "noindex": True, "no_canonical": True,
    "related": [("Hizmetler", "/hizmetler/", "Villa, iç mekân, tadilat, ruhsat ve 3D görselleştirme."),
                ("Rehber", "/rehber/", "Arsa, imar, ruhsat ve proje ücreti yazıları."),
                ("Kuşadası mimar", "/kusadasi-mimar/", "Stüdyo ve çalışma şeklimiz."),
                ("İletişim", "/#contact", "Proje formu, telefon ve WhatsApp.")],
}
