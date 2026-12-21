# -*- coding: utf-8 -*-
"""Content for the service and guide pages built by sayfa_uret.py."""

UPDATED = "2026-12-22"
UPDATED_TR = "22.12.2026"

VILLA = "/hizmetler/kusadasi-villa-projesi/"
IC = "/hizmetler/kusadasi-ic-mimarlik/"
UYG = "/hizmetler/uygulama-projesi-ve-ruhsat/"
GORSEL = "/hizmetler/3d-mimari-gorsellestirme/"
IMAR = "/rehber/arsa-almadan-once-imar-kontrolu/"
UCRET = "/rehber/mimari-proje-ucreti-nasil-belirlenir/"

SERVICES = [
    {
        "path": VILLA,
        "film_image": "stone-courtyard-house-03",
        "crumb": "Villa Projesi",
        "card": "Manzara, güneş ve rüzgârla birlikte kurgulanan villa ve yazlık tasarımı.",
        "title": "Kuşadası Villa Projesi | Mimari Tasarım | BG Studio",
        "description": "Kuşadası, Davutlar ve Güzelçamlı'da villa ve yazlık projesi: arsa analizi, konsept, avan proje, uygulama projesi ve 3D görselleştirme.",
        "service_name": "Kuşadası villa projesi",
        "service_type": "Villa mimari projesi",
        "wa": "Merhaba, Kuşadası'nda villa projesi için bilgi almak istiyorum.",
        "h1": "Kuşadası'nda villa projesi",
        "h1_em": "arsadan uygulama çizimine",
        "lead": "Villayı arsanın eğimi, manzarası, güneşi ve rüzgârıyla birlikte tasarlıyoruz. Havuz, teras ve bahçeyi binanın parçası olarak ele alıyor; fikri ruhsata ve uygulamaya hazır bir proje setine dönüştürüyoruz.",
        "image": "coastal-residence-01",
        "image_alt": "Deniz manzaralı modern villa mimari tasarımı, alacakaranlıkta 3D görselleştirme",
        "image_caption": "Deniz Manzaralı Lüks Villa · mimari tasarım ve 3D görsel",
        "scope_h2": "Villa projesinde neler hazırlıyoruz?",
        "scope_intro": "Kapsamı projenize göre birlikte belirliyoruz. Tam bir villa projesi genellikle şu aşamalardan oluşur:",
        "scope": [
            ("Arsa ve imar analizi", "İmar durumu, çekme mesafeleri, emsal ve kat yüksekliği sınırları içinde arsanın gerçekte neye izin verdiğini ortaya koyuyoruz."),
            ("Konsept ve kütle", "Manzara açıları, güneş yönü ve rüzgâra göre binanın arsaya nasıl yerleşeceğini, kütlesini ve ana mekân kurgusunu belirliyoruz."),
            ("Avan proje", "Ölçekli planlar, kesitler ve görünüşlerle tasarımı netleştiriyor; ihtiyaç programını odalara ve metrekarelere dökerek onayınıza sunuyoruz."),
            ("Uygulama projesi", "Sahada okunabilen plan, kesit, görünüş ve detay çizimleriyle tasarımı uygulanabilir bir proje setine çeviriyoruz."),
            ("Peyzaj, havuz ve teras", "Dış mekânı binayla birlikte düşünüyor; havuz, teras, pergola ve bahçe düzenini aynı tasarım dilinde çözüyoruz."),
            ("3D görselleştirme", "Karar vermeden önce villanın gündüz ve akşam ışığında nasıl görüneceğini fotogerçekçi görsellerle gösteriyoruz."),
        ],
        "approach_h2": "Ege kıyısında iyi bir villa",
        "approach": "Kuşadası'nda bir villanın konforu büyük ölçüde güneşi ve rüzgârı nasıl yönettiğine bağlıdır. Batı cephesindeki yaz güneşine karşı derin saçak ve gölgelik, kuzeyden esen rüzgâra göre konumlanan teraslar, karşılıklı açıklıklarla sağlanan doğal havalandırma ilk çizimden itibaren tasarımın parçasıdır. Yazlık olarak kullanılacak evlerde uzun süre kapalı kalan mekânları, bakım kolaylığını ve tuzlu havaya dayanıklı malzemeyi de hesaba katıyoruz.",
        "steps_h2": "Villa projesi nasıl ilerliyor?",
        "steps": [
            ("Ön görüşme ve arsa ziyareti", "İhtiyaçlarınızı, bütçe aralığınızı ve takviminizi konuşuyor; arsayı yerinde görüp tapu ve imar bilgilerini birlikte inceliyoruz."),
            ("Konsept", "Yerleşim, kütle ve mekân kurgusu için alternatifleri eskiz ve 3D modelle sunuyoruz."),
            ("Avan proje ve görseller", "Seçtiğiniz yönü ölçekli çizimlere ve gerçeğe yakın görsellere dönüştürüp revizyonları işliyoruz."),
            ("Uygulama projesi ve teslim", "Ruhsat ve uygulama için gereken mimari çizimleri tamamlayıp teslim ediyoruz."),
        ],
        "work": [
            ("coastal-residence-02", "Deniz manzaralı villanın teras ve havuz tasarımı", "Deniz Manzaralı Lüks Villa", "Teras ve havuz"),
            ("coastal-residence-03", "Deniz manzaralı villanın iç-dış mekân geçişi", "Deniz Manzaralı Lüks Villa", "İç-dış mekân geçişi"),
            ("stone-courtyard-house-01", "Avlulu taş villa mimari tasarımı", "Avlulu Taş Villa", "Mimari tasarım"),
            ("stone-courtyard-house-02", "Avlulu taş villanın avlu ve cephe tasarımı", "Avlulu Taş Villa", "Avlu ve cephe"),
        ],
        "faq": [
            ("Villa projesine başlamak için neye ihtiyacım var?", "Arsanın tapu bilgisi (ada ve parsel numarası) ve mümkünse belediyeden alınmış imar durum belgesi yeterli bir başlangıçtır. İhtiyaçlarınızı ve bütçe aralığınızı ön görüşmede birlikte netleştiriyoruz."),
            ("Arsamı henüz almadım, satın almadan önce bakabilir misiniz?", "Evet. Arsanın imar durumuna, eğimine ve manzarasına bakarak üzerine ne kadar ve nasıl bir yapı yapılabileceğini satın almadan önce değerlendirebiliriz. Ayrıntılar için <a href=\"/rehber/arsa-almadan-once-imar-kontrolu/\">arsa almadan önce imar kontrolü</a> yazımıza bakabilirsiniz."),
            ("Davutlar ve Güzelçamlı'daki arsalarda da çalışıyor musunuz?", "Evet. Davutlar ve Güzelçamlı dahil Kuşadası'nın tamamında, ayrıca Söke, Selçuk, Didim ve Aydın'da yüz yüze çalışıyoruz."),
            ("Villa projesinin ücreti nasıl belirleniyor?", "Ücret; villanın yaklaşık metrekaresine, yapı sınıfına ve istenen hizmet kapsamına göre belirlenir. Kapsamı netleştirdikten sonra yazılı teklif veriyoruz. Ayrıntılar: <a href=\"/rehber/mimari-proje-ucreti-nasil-belirlenir/\">mimari proje ücreti nasıl belirlenir</a>."),
            ("Projeyi görmeden önce villanın nasıl görüneceğini görebilir miyim?", "Evet. Avan proje aşamasında villayı fotogerçekçi 3D görsellerle gösteriyoruz; malzeme ve renk kararlarını bu görseller üzerinde birlikte veriyoruz."),
        ],
        "related": [
            ("Uygulama projesi ve ruhsat", UYG, "Tasarımın sahada uygulanacak çizimlere dönüşmesi."),
            ("3D mimari görselleştirme", GORSEL, "Villayı inşa edilmeden önce görmek için."),
            ("Arsa almadan önce imar kontrolü", IMAR, "Rehber: imar durumu, emsal ve çekme mesafeleri."),
        ],
    },
    {
        "path": IC,
        "film_image": "marina-bistro-03",
        "crumb": "İç Mimarlık",
        "card": "Daire, villa, yazlık ve ticari mekânlarda iç mekân tasarımı.",
        "title": "Kuşadası İç Mimar | İç Mekân Tasarımı | BG Studio",
        "description": "Kuşadası'nda iç mimarlık: daire, villa, yazlık, restoran, kafe ve klinik için mekân kurgusu, malzeme, aydınlatma ve uygulama çizimleri.",
        "service_name": "Kuşadası iç mimarlık",
        "service_type": "İç mekân tasarımı",
        "wa": "Merhaba, Kuşadası'nda iç mimarlık projesi için bilgi almak istiyorum.",
        "h1": "Kuşadası'nda iç mimarlık",
        "h1_em": "mekânı yaşayana göre kurmak",
        "lead": "Daire, villa ve yazlıklarda; restoran, kafe, mağaza ve kliniklerde mekânın kurgusunu, malzemesini ve ışığını birlikte tasarlıyoruz. Kararları 3D görsellerle gösteriyor, uygulamaya esas çizimlerle teslim ediyoruz.",
        "image": "marina-interior-01",
        "image_alt": "Marina restoranının sıcak tonlu iç mekân tasarımı",
        "image_caption": "Marina Restoran · iç mekân tasarımı",
        "scope_h2": "İç mimari projede neler var?",
        "scope_intro": "Tek bir odanın yenilenmesinden tüm bir evin ya da işletmenin tasarımına kadar kapsamı ihtiyaca göre kuruyoruz.",
        "scope": [
            ("Mekân kurgusu", "Kullanım alışkanlıklarınıza göre plan düzeni, dolaşım ve depolama; gerekiyorsa duvar ve açıklık değişiklikleri."),
            ("Mobilya yerleşimi", "Ölçülü mobilya planı ve sabit mobilyalar (mutfak, dolap, banyo) için tasarım ve çizimler."),
            ("Malzeme ve renk", "Zemin, duvar, tavan ve yüzey malzemelerinin seçimi; sıcak ve nemli iklime dayanıklı, bakımı kolay çözümler."),
            ("Aydınlatma", "Gün ışığını kullanan, akşam atmosferini kuran aydınlatma planı ve armatür önerileri."),
            ("3D iç mekân görselleri", "Uygulamadan önce mekânı fotogerçekçi görsellerle görmeniz ve kararları rahat vermeniz için."),
            ("Uygulama çizimleri", "Usta ve üreticinin doğrudan kullanabileceği ölçülü plan, kesit ve detay çizimleri."),
        ],
        "approach_h2": "Yazlık mı, yıl boyu ev mi, işletme mi?",
        "approach": "Kuşadası'nda aynı metrekareli iki mekânın ihtiyaçları çok farklı olabilir. Yazlıkta kolay temizlenen yüzeyler, yoğun misafir ve uzun süre kapalı kalan ev; yıl boyu kullanılan evde depolama ve kış konforu öne çıkar. Restoran, kafe ve konaklama mekânlarında ise yoğun kullanım, işletme akışı ve markanın kimliği belirleyicidir. Tasarıma bu farkı netleştirerek başlıyoruz.",
        "steps_h2": "İç mimari süreç",
        "steps": [
            ("Keşif ve ölçü", "Mekânı yerinde görüp ölçüyor, ihtiyaçlarınızı ve bütçe aralığınızı konuşuyoruz."),
            ("Konsept ve plan", "Plan düzeni ve atmosfer için öneriyi, malzeme ve renk yönüyle birlikte sunuyoruz."),
            ("3D görseller ve revizyon", "Mekânı görsellerle gösteriyor, kararları birlikte netleştiriyoruz."),
            ("Uygulama çizimleri", "Usta ve üreticiler için ölçülü çizim ve detayları teslim ediyoruz."),
        ],
        "work": [
            ("marina-interior-02", "Marina restoranının oturma alanı tasarımı", "Marina Restoran", "Oturma alanı"),
            ("marina-interior-03", "Marina restoranının bar ve aydınlatma tasarımı", "Marina Restoran", "Bar ve aydınlatma"),
            ("modern-clinic-02", "Modern kliniğin bekleme alanı iç mekân tasarımı", "Modern Klinik", "Bekleme alanı"),
            ("marina-bistro-02", "Marina bistro ticari mekân tasarımı", "Marina Bistro", "Ticari mekân"),
        ],
        "faq": [
            ("Sadece bir odayı ya da mutfağı yeniletmek için de çalışıyor musunuz?", "Evet. Mutfak, banyo, salon gibi tek bir alanın tasarımını da üstleniyoruz. Kapsam küçüldükçe süre ve ücret de buna göre belirleniyor."),
            ("Uygulamayı da siz mi yapıyorsunuz?", "Tasarımı ve uygulamaya esas çizimleri biz hazırlıyoruz. Uygulama sırasında çizimlerin doğru okunması için ustalar ve üreticilerle iletişimde kalabiliyoruz; kapsamı ön görüşmede birlikte belirliyoruz."),
            ("Restoran ve kafe tasarımı yapıyor musunuz?", "Evet. Restoran, kafe, mağaza, konaklama ve klinik gibi ticari mekânlarda işletme akışını, müşteri deneyimini ve marka kimliğini birlikte ele alıyoruz."),
            ("Mekânı uygulamadan önce görebilir miyim?", "Evet. Tasarımı fotogerçekçi 3D görsellerle gösteriyoruz; malzeme, renk ve aydınlatma kararlarını bu görseller üzerinden birlikte veriyoruz."),
        ],
        "related": [
            ("3D mimari görselleştirme", GORSEL, "İç ve dış mekânı inşa edilmeden önce görmek."),
            ("Kuşadası villa projesi", VILLA, "Mimari tasarım ve iç mekânı birlikte kurmak için."),
            ("Mimari proje ücreti nasıl belirlenir?", UCRET, "Rehber: ücreti belirleyen etkenler."),
        ],
    },
    {
        "path": UYG,
        "film_image": "alpine-stone-house-03",
        "crumb": "Uygulama Projesi ve Ruhsat",
        "card": "Tasarımı sahada uygulanacak ve ruhsata sunulacak çizimlere dönüştürmek.",
        "title": "Uygulama Projesi ve Ruhsat Süreci | Kuşadası | BG Studio",
        "description": "Kuşadası'nda uygulama projesi: kat planları, kesitler, görünüşler ve detay çizimleri; ruhsat sürecinde mimari projenin yeri ve gereken belgeler.",
        "service_name": "Uygulama projesi",
        "service_type": "Mimari uygulama projesi",
        "wa": "Merhaba, uygulama projesi ve ruhsat süreci için bilgi almak istiyorum.",
        "h1": "Uygulama projesi",
        "h1_em": "tasarımı sahaya taşıyan çizimler",
        "lead": "İyi bir tasarım ancak doğru çizildiğinde iyi bir binaya dönüşür. Kat planları, kesitler, görünüşler ve detaylarla tasarımı ustanın okuyabileceği, ruhsat sürecinde kullanılabilecek bir proje setine çeviriyoruz.",
        "image": "stone-courtyard-house-03",
        "image_alt": "Avlulu taş villanın cephe ve detay tasarımı",
        "image_caption": "Avlulu Taş Villa · mimari tasarım",
        "scope_h2": "Uygulama projesinde hangi çizimler var?",
        "scope_intro": "Proje setinin içeriği yapının türüne ve büyüklüğüne göre değişir. Bir konut veya villa için temel çizimler şunlardır:",
        "scope": [
            ("Vaziyet planı", "Binanın parsel içindeki yeri, çekme mesafeleri, kotlar ve çevre düzeni."),
            ("Kat planları", "Ölçülendirilmiş planlar; duvar, kapı, pencere, merdiven ve ıslak hacimlerin yerleri."),
            ("Kesitler", "Kat yükseklikleri, döşeme ve çatı katmanları, merdiven ve kot ilişkileri."),
            ("Görünüşler", "Tüm cepheler; malzeme, doğrama ve kotlarla birlikte."),
            ("Sistem ve nokta detayları", "Duvar, çatı, parapet, merdiven, ıslak hacim gibi kritik noktaların büyük ölçekli çizimleri."),
            ("Doğrama ve malzeme listeleri", "Pencere ve kapı tabloları, malzeme açıklamaları; teklif almayı kolaylaştıran listeler."),
        ],
        "approach_h2": "Ruhsat sürecinde mimari proje",
        "approach": "Yapı ruhsatı belediyeden alınır ve başvuruda mimari projenin yanında statik, mekanik ve elektrik projeleri, zemin etüdü ve tapu, imar durumu gibi belgeler istenir. Gereken belgelerin tam listesi yapıya ve belediyeye göre değişir. Biz mimari projeyi imar koşullarına ve diğer disiplinlerin projeleriyle uyumlu olacak şekilde hazırlıyoruz; mühendislik projeleri ilgili mühendisler tarafından hazırlanır.",
        "steps_h2": "Uygulama projesi nasıl hazırlanıyor?",
        "steps": [
            ("Avan projenin kontrolü", "Onaylanmış tasarımı imar koşulları, ölçüler ve diğer disiplinlerle tutarlılık açısından gözden geçiriyoruz."),
            ("Çizim setinin hazırlanması", "Planlar, kesitler, görünüşler ve detayları ölçekli ve ölçülü olarak çiziyoruz."),
            ("Koordinasyon", "Statik, mekanik ve elektrik projeleriyle çakışmaları kontrol edip çizimlere işliyoruz."),
            ("Teslim", "Proje setini ruhsat ve uygulama için gereken formatta teslim ediyoruz."),
        ],
        "work": [
            ("stone-courtyard-house-01", "Avlulu taş villa mimari tasarımı", "Avlulu Taş Villa", "Mimari tasarım"),
            ("alpine-stone-house-01", "Taş ve ahşap dağ evi mimari tasarımı", "Taş Dağ Evi", "Mimari tasarım"),
            ("alpine-stone-house-02", "Taş dağ evinin cephe ve malzeme tasarımı", "Taş Dağ Evi", "Cephe ve malzeme"),
            ("coastal-residence-01", "Deniz manzaralı modern villa mimari tasarımı", "Deniz Manzaralı Lüks Villa", "Mimari tasarım"),
        ],
        "faq": [
            ("Avan proje ile uygulama projesi arasındaki fark ne?", "Avan proje tasarımın ana kararlarını gösteren ön projedir. Uygulama projesi ise bu kararları ölçülendirilmiş planlar, kesitler, görünüşler ve detaylarla sahada uygulanabilir hâle getirir."),
            ("Başka bir mimarın tasarımının uygulama projesini çiziyor musunuz?", "Tasarım sahibinin onayıyla mevcut bir avan projenin uygulama çizimlerini hazırlayabiliriz. Önce mevcut dosyaları inceleyip kapsamı belirliyoruz."),
            ("Ruhsat için hangi projeler gerekiyor?", "Genellikle mimari, statik, mekanik ve elektrik projeleri ile zemin etüdü istenir. Tam liste yapının türüne ve belediyeye göre değişir; başvurudan önce belediyenin imar birimiyle teyit etmek gerekir."),
            ("Statik ve tesisat projelerini de hazırlıyor musunuz?", "Hayır. Mühendislik projeleri ilgili mühendisler tarafından hazırlanır. Biz mimari projeyi bu projelerle uyumlu olacak şekilde hazırlıyoruz."),
        ],
        "related": [
            ("Kuşadası villa projesi", VILLA, "Arsadan uygulama çizimine villa tasarımı."),
            ("Arsa almadan önce imar kontrolü", IMAR, "Rehber: imar durumu nasıl okunur?"),
            ("Mimari proje ücreti nasıl belirlenir?", UCRET, "Rehber: ücreti belirleyen etkenler."),
        ],
    },
    {
        "path": GORSEL,
        "film_image": "marina-interior-02",
        "crumb": "3D Görselleştirme",
        "card": "Satış, sunum ve onay için fotogerçekçi iç ve dış mekân görselleri.",
        "title": "Kuşadası 3D Mimari Görselleştirme ve Render | BG Studio",
        "description": "Kuşadası'nda 3D mimari görselleştirme: villa, konut ve ticari projeler için fotogerçekçi iç ve dış mekân, satış ve sunum görselleri.",
        "service_name": "3D mimari görselleştirme",
        "service_type": "Mimari görselleştirme",
        "wa": "Merhaba, 3D mimari görselleştirme için bilgi almak istiyorum.",
        "h1": "3D mimari görselleştirme",
        "h1_em": "henüz inşa edilmemiş mekânı görmek",
        "lead": "Projenizi inşaattan önce gerçeğe yakın görsellerle gösteriyoruz. Doğru ışık, malzeme ve atmosferle; karar vermek, onay almak ve satış yapmak için kullanılacak iç ve dış mekân görselleri hazırlıyoruz.",
        "image": "coastal-residence-02",
        "image_alt": "Deniz manzaralı villanın fotogerçekçi 3D görselleştirmesi",
        "image_caption": "Deniz Manzaralı Lüks Villa · 3D görselleştirme",
        "scope_h2": "Hangi görselleri hazırlıyoruz?",
        "scope_intro": "Kendi tasarımlarımızın yanında, tasarımı hazır olan projeler için yalnızca görselleştirme hizmeti de veriyoruz.",
        "scope": [
            ("Dış mekân görselleri", "Binayı çevresi, peyzajı ve ışığıyla gösteren gündüz, gün batımı ve gece görselleri."),
            ("İç mekân görselleri", "Malzeme, mobilya ve aydınlatma kararlarını gösteren fotogerçekçi iç mekân görselleri."),
            ("Satış ve pazarlama görselleri", "Konut ve villa projelerinin satış broşürü, ilan ve sosyal medya için görselleri."),
            ("Kat planı görselleri", "Mobilyalı, renkli kat planlarıyla mekânların kolay okunmasını sağlayan sunumlar."),
            ("Sunum dosyaları", "Görselleri, planları ve proje anlatımını bir araya getiren sunum dosyası."),
            ("Hızlı karar görselleri", "Tasarım sürecinde iki seçeneği karşılaştırmak için hızlı malzeme ve renk denemeleri."),
        ],
        "approach_h2": "İyi bir mimari görselin ölçüsü",
        "approach": "Görsel güzel olduğu kadar dürüst de olmalı. Gerçek ölçüleri, uygulanabilir malzemeleri ve arsanın gerçek ışığını kullanıyoruz; böylece görseldeki mekân inşa edildiğinde aynı mekân oluyor. Satış görsellerinde de abartılı manzara veya ölçek yerine projenin gerçek değerini öne çıkarıyoruz.",
        "steps_h2": "Görselleştirme süreci",
        "steps": [
            ("Dosyalar ve beklenti", "Proje çizimlerini veya modelini alıyor, görsellerin nerede kullanılacağını ve kaç kare gerektiğini konuşuyoruz."),
            ("Model ve kamera açıları", "Modeli hazırlayıp kamera açılarını önizlemelerle onayınıza sunuyoruz."),
            ("Malzeme ve ışık", "Malzeme, mobilya, peyzaj ve ışık ayarlarını yapıp ara görselleri paylaşıyoruz."),
            ("Final görseller", "Revizyonların ardından yüksek çözünürlüklü final görselleri teslim ediyoruz."),
        ],
        "work": [
            ("coastal-residence-03", "Deniz manzaralı villanın akşam ışığında 3D görseli", "Deniz Manzaralı Lüks Villa", "Dış mekân görseli"),
            ("marina-bistro-01", "Marina bistro restoranının fotogerçekçi görseli", "Marina Bistro", "Ticari mekân görseli"),
            ("modern-clinic-01", "Modern kliniğin iç mekân 3D görseli", "Modern Klinik", "İç mekân görseli"),
            ("alpine-stone-house-03", "Taş dağ evinin atmosfer görseli", "Taş Dağ Evi", "Atmosfer görseli"),
        ],
        "faq": [
            ("Tasarımı başka bir mimara ait projeyi görselleştiriyor musunuz?", "Evet. Tasarımı hazır olan projeler için yalnızca 3D görselleştirme hizmeti veriyoruz. Çizimleri veya 3D modeli bizimle paylaşmanız yeterli."),
            ("Görseller için hangi dosyalar gerekiyor?", "Kat planları, kesitler ve görünüşler (DWG veya PDF) yeterlidir. Varsa 3D model, malzeme tercihleri ve referans görseller süreci hızlandırır."),
            ("Kaç görsele ihtiyacım var?", "Kullanım amacına göre değişir. Bir villa satışı için genellikle birkaç dış mekân ve önemli iç mekânların görselleri yeterli olur; ihtiyacı birlikte belirliyoruz."),
            ("Görseller ne kadar sürede hazırlanıyor?", "Süre görsel sayısına, modelin hazır olup olmamasına ve revizyonlara bağlıdır. Takvimi teklifle birlikte yazılı olarak paylaşıyoruz."),
        ],
        "related": [
            ("Kuşadası iç mimarlık", IC, "İç mekân tasarımı ve uygulama çizimleri."),
            ("Kuşadası villa projesi", VILLA, "Tasarımdan görselleştirmeye villa projesi."),
            ("Mimari proje ücreti nasıl belirlenir?", UCRET, "Rehber: ücreti belirleyen etkenler."),
        ],
    },
]

IMAR_BODY = """                <p>Kuşadası'nda arsa alırken asıl soru "bu arsaya ne yapabilirim?" sorusudur. Cevap fiyatta değil, imar durumundadır. Aynı büyüklükteki iki arsadan biri iki katlı bir villaya izin verirken diğerine hiç yapı yapılamayabilir. Bu yazıda satın almadan önce neleri kontrol etmeniz gerektiğini sırasıyla anlatıyoruz.</p>

                <h2 id="tapu">Önce tapu ve parsel bilgisi</h2>
                <p>Her şey arsanın kimliğiyle başlar. Satıcıdan ada ve parsel numarasını isteyin. Bu numarayla Tapu ve Kadastro Genel Müdürlüğü'nün <a href="https://parselsorgu.tkgm.gov.tr/" target="_blank" rel="noopener">Parsel Sorgu</a> ekranından parselin konumunu, sınırlarını ve yüzölçümünü görebilirsiniz. Ardından şunlara bakın:</p>
                <ul>
                    <li><strong>Nitelik:</strong> Tapuda "arsa" mı, "tarla" mı, "zeytinlik" mi yazıyor? Tarla veya zeytinlik nitelikli taşınmazlarda yapılaşma çok sınırlı olabilir.</li>
                    <li><strong>Hisse durumu:</strong> Arsa tek malikli mi, hisseli mi? Hisseli arsalarda bütün hissedarların onayı gerekebilir.</li>
                    <li><strong>Şerh ve ipotek:</strong> Tapu kaydında haciz, ipotek veya başka şerhler olup olmadığını kontrol edin.</li>
                </ul>

                <h2 id="imar-durumu">İmar durum belgesi nasıl alınır?</h2>
                <p>Arsanın üzerine ne yapılabileceğini gösteren resmî belge imar durum belgesidir. Kuşadası Belediyesi'nin imar biriminden ada ve parsel numarasıyla alınır. Belediyenin çevrim içi imar sorgulama ekranı da ön fikir verir, ancak satın alma kararı için güncel, resmî belgeye dayanmak gerekir. Arsa belediye sınırları dışındaysa başvuru yeri değişebilir.</p>
                <div class="lp-note-box">
                    <p><strong>İpucu:</strong> Belgeyi satıcıdan almak yerine kendiniz isteyin ya da tarihine bakın. İmar planları değişebilir; eski bir belge bugünkü durumu göstermeyebilir.</p>
                </div>

                <h2 id="terimler">Belgedeki terimler ne anlama geliyor?</h2>
                <p>İmar durum belgesinde göreceğiniz temel kavramlar şunlardır:</p>
                <dl>
                    <dt>TAKS (taban alanı katsayısı)</dt>
                    <dd>Binanın zemine oturan alanının arsa alanına oranı. 500 m² bir arsada TAKS 0,20 ise binanın tabanı en fazla 100 m² olabilir.</dd>
                    <dt>KAKS veya emsal</dt>
                    <dd>Bütün katların toplam alanının arsa alanına oranı. 500 m² bir arsada emsal 0,40 ise toplam inşaat alanı yaklaşık 200 m² olur. Bodrum, açık çıkma ve bazı alanların emsale nasıl sayılacağı yönetmeliğe göre değişir.</dd>
                    <dt>Hmax ve kat adedi</dt>
                    <dd>Binanın çıkabileceği en yüksek yükseklik ve kat sayısı.</dd>
                    <dt>Çekme mesafeleri</dt>
                    <dd>Binanın yola ve komşu parsellere en az ne kadar uzak olması gerektiği. Dar veya köşe parsellerde bu mesafeler yapılabilecek binayı ciddi biçimde küçültebilir.</dd>
                    <dt>Yapı nizamı</dt>
                    <dd>Binanın ayrık, bitişik veya blok düzende yapılıp yapılamayacağı.</dd>
                </dl>

                <h2 id="kiyi-ve-koruma">Kıyı, sit ve koruma alanları</h2>
                <p>Kuşadası'nda özellikle dikkat edilmesi gereken iki konu vardır:</p>
                <ul>
                    <li><strong>Kıyı kenar çizgisi:</strong> Kıyı Kanunu'na göre kıyı kenar çizgisinden itibaren en az 100 metrelik sahil şeridinin ilk 50 metresinde yapı yapılamaz; kalan bölümde de yalnızca belirli kullanımlara izin verilir. Denize yakın arsalarda bu çizginin nereden geçtiğini mutlaka öğrenin.</li>
                    <li><strong>Sit ve koruma alanları:</strong> Bölgede arkeolojik ve doğal sit alanları, Dilek Yarımadası çevresinde de koruma alanları bulunur. Sit alanındaki bir parselde yapılaşma için koruma kurulunun izni gerekebilir ve koşullar çok daha sınırlıdır.</li>
                </ul>

                <h2 id="arazide">Arazide neye bakmalı?</h2>
                <p>Kâğıt üzerindeki hakkı, arazinin kendisi de sınırlar. Arsayı yerinde görürken şunları not edin:</p>
                <ul>
                    <li><strong>Eğim:</strong> Dik bir arazi manzara sunar ama istinat duvarı, kazı ve erişim maliyetini artırır.</li>
                    <li><strong>Yol ve altyapı:</strong> İmar yolundan cephesi var mı? Elektrik, su ve kanalizasyon bağlantısı mümkün mü?</li>
                    <li><strong>Manzara ve yön:</strong> Manzara hangi yönde, güneş ve hâkim rüzgâr nereden geliyor? Önündeki parsellere ileride yapılabilecek binalar manzarayı kapatabilir mi?</li>
                    <li><strong>Zemin:</strong> Kesin bilgi zemin etüdüyle alınır, ancak kaya, dolgu veya su birikintisi gibi işaretler ön fikir verir.</li>
                </ul>

                <h2 id="mimar">Satın almadan önce bir mimara gösterin</h2>
                <p>İmar durum belgesi ve arazi bilgileriyle bir mimar, arsaya yaklaşık ne büyüklükte ve nasıl bir yapı yapılabileceğini hızlıca çıkarabilir. Bu küçük ön çalışma, yanlış bir arsaya ödeme yapmanın önüne geçer. Kuşadası, Davutlar ve Güzelçamlı'daki arsalar için bu değerlendirmeyi yapıyoruz.</p>
                <div class="lp-actions">
                    <a class="lp-btn lp-btn-primary" href="https://wa.me/905302466903?text=Merhaba%2C%20arsa%20almadan%20%C3%B6nce%20imar%20durumu%20i%C3%A7in%20g%C3%B6r%C3%BC%C5%9F%20almak%20istiyorum." target="_blank" rel="noopener noreferrer">Arsamı değerlendirin</a>
                </div>
                <p style="margin-top:28px;font-size:.9rem;color:var(--muted)">Bu yazı genel bilgi amaçlıdır. Mevzuat ve imar planları değişebilir; satın alma kararından önce güncel resmî belgeleri ilgili kurumlardan teyit edin.</p>"""

UCRET_BODY = """                <p>"Mimari proje ne kadar?" sorusunun tek bir cevabı yok, ama ücreti belirleyen etkenler belli. Bu yazıda ücretin nasıl oluştuğunu, teklifleri karşılaştırırken nelere bakmanız gerektiğini ve bütçenizi nasıl doğru planlayabileceğinizi anlatıyoruz.</p>

                <h2 id="etkenler">Ücreti belirleyen etkenler</h2>
                <ul>
                    <li><strong>Yapının büyüklüğü:</strong> Toplam inşaat alanı arttıkça çizim, koordinasyon ve detay miktarı da artar.</li>
                    <li><strong>Yapı sınıfı:</strong> Basit bir depo ile lüks bir villa aynı metrekarede çok farklı tasarım emeği ister. Yapılar karmaşıklıklarına göre sınıflara ayrılır ve bu sınıf ücreti doğrudan etkiler.</li>
                    <li><strong>Hizmet kapsamı:</strong> Yalnızca avan proje mi, uygulama projesi mi, iç mimari ve 3D görseller de dahil mi? Kapsam genişledikçe ücret artar.</li>
                    <li><strong>Arazinin zorluğu:</strong> Eğimli, dar veya kısıtlı parseller daha fazla çalışma gerektirir.</li>
                    <li><strong>Revizyon sayısı ve takvim:</strong> Sözleşmede tanımlanan revizyon hakları ve sıkışık teslim takvimleri ücrete yansır.</li>
                </ul>

                <h2 id="en-az-ucret">Mimarlar Odası en az ücret hesabı</h2>
                <p>Türkiye'de mimarlık hizmetleri için Mimarlar Odası her yıl bir <strong>en az ücret</strong> hesabı yayımlar. Bu hesap; yapının alanını, yapı sınıfını ve Çevre, Şehircilik ve İklim Değişikliği Bakanlığı'nın o yıl için açıkladığı yapı yaklaşık birim maliyetlerini esas alır. Böylece bir projenin tasarım hizmeti için alt sınır olarak kabul edilen bir tutar ortaya çıkar.</p>
                <p>Bu hesap bir başlangıç noktasıdır; mimarlık ofisleri teklifi hizmet kapsamına, projenin özelliklerine ve kendi çalışma biçimlerine göre verir. Güncel hesaplama araçlarına Mimarlar Odası'nın internet sitesinden ulaşabilirsiniz.</p>

                <h2 id="kapsam">Hizmet kapsamı: neye para ödüyorsunuz?</h2>
                <p>Teklifleri karşılaştırırken asıl bakılması gereken şey kapsamdır. Tipik bir konut projesinin aşamaları şunlardır:</p>
                <dl>
                    <dt>Ön proje ve konsept</dt>
                    <dd>İhtiyaç programı, arsa analizi ve tasarımın ana fikri.</dd>
                    <dt>Avan proje</dt>
                    <dd>Ölçekli planlar, kesitler ve görünüşlerle netleşen tasarım.</dd>
                    <dt>Uygulama projesi</dt>
                    <dd>Ruhsat ve şantiye için ölçülendirilmiş çizimler ve detaylar. Ayrıntılar için <a href="/hizmetler/uygulama-projesi-ve-ruhsat/">uygulama projesi</a> sayfamıza bakabilirsiniz.</dd>
                    <dt>İç mimari proje</dt>
                    <dd>Mekân kurgusu, mobilya, malzeme ve aydınlatma tasarımı.</dd>
                    <dt>3D görselleştirme</dt>
                    <dd>Karar ve satış için fotogerçekçi görseller.</dd>
                </dl>
                <p>Statik, mekanik ve elektrik projeleri, zemin etüdü ve harita çalışmaları ayrı mühendislik hizmetleridir ve genellikle mimari proje ücretine dahil değildir.</p>

                <h2 id="teklif">Teklifleri karşılaştırırken sorulacak sorular</h2>
                <ul>
                    <li>Teklif hangi aşamaları ve hangi çizimleri kapsıyor?</li>
                    <li>Kaç revizyon hakkı var, fazlası nasıl ücretlendiriliyor?</li>
                    <li>3D görseller dahil mi, dahilse kaç adet?</li>
                    <li>Ruhsat sürecinde belediye düzeltmeleri kapsamda mı?</li>
                    <li>Ödeme planı hangi aşamalara bağlı?</li>
                    <li>Teslim takvimi yazılı olarak belirtilmiş mi?</li>
                </ul>
                <div class="lp-note-box">
                    <p><strong>Not:</strong> En düşük teklif çoğu zaman en dar kapsamdır. Eksik çizilmiş bir proje, şantiyede verilen kararlar ve yapılan düzeltmelerle sonunda daha pahalıya gelebilir.</p>
                </div>

                <h2 id="butce">Bütçeyi doğru planlamak</h2>
                <p>Mimari proje ücreti, toplam yapım bütçesinin küçük ama en belirleyici kalemidir: inşaat sırasında harcanacak paranın nasıl harcanacağına bu aşamada karar verilir. İyi çizilmiş bir proje malzeme ve iş kalemlerini netleştirdiği için yapım tekliflerini karşılaştırmayı da kolaylaştırır.</p>
                <p>Projenizin büyüklüğünü ve istediğiniz kapsamı paylaşırsanız size yazılı ve kalem kalem bir teklif hazırlarız.</p>
                <div class="lp-actions">
                    <a class="lp-btn lp-btn-primary" href="https://wa.me/905302466903?text=Merhaba%2C%20projem%20i%C3%A7in%20mimari%20proje%20teklifi%20almak%20istiyorum." target="_blank" rel="noopener noreferrer">Teklif isteyin</a>
                </div>
                <p style="margin-top:28px;font-size:.9rem;color:var(--muted)">Bu yazı genel bilgi amaçlıdır; ücret hesaplama esasları yıllara göre güncellenir.</p>"""

GUIDES = [
    {
        "path": IMAR,
        "crumb": "Arsa ve İmar Kontrolü",
        "article": True,
        "published": "2026-12-22",
        "headline": "Kuşadası'nda arsa almadan önce imar durumu nasıl kontrol edilir?",
        "title": "Arsa Almadan Önce İmar Kontrolü | Kuşadası | BG Studio",
        "description": "Kuşadası'nda arsa almadan önce tapu, imar durum belgesi, TAKS, emsal, çekme mesafeleri, kıyı ve sit alanı kontrolleri. Mimar gözüyle adım adım rehber.",
        "wa": "Merhaba, arsa almadan önce imar durumu için görüş almak istiyorum.",
        "h1": "Arsa almadan önce",
        "h1_em": "imar durumunu okumak",
        "lead": "Kuşadası, Davutlar ve Güzelçamlı'da arsa bakarken satın almadan önce kontrol etmeniz gerekenler: tapu, imar durum belgesi, emsal, çekme mesafeleri, kıyı ve sit alanları.",
        "second_href": "#tapu",
        "second_label": "Yazıyı okuyun",
        "image": "stone-courtyard-house-01",
        "image_alt": "Avlulu taş villa, arsasına yerleşimiyle mimari görsel",
        "image_caption": "Avlulu Taş Villa · mimari tasarım",
        "body": IMAR_BODY,
        "related": [
            ("Kuşadası villa projesi", VILLA, "Arsadan uygulama çizimine villa tasarımı."),
            ("Mimari proje ücreti nasıl belirlenir?", UCRET, "Rehber: ücreti belirleyen etkenler."),
            ("Uygulama projesi ve ruhsat", UYG, "Ruhsat sürecinde mimari projenin yeri."),
        ],
    },
    {
        "path": UCRET,
        "crumb": "Mimari Proje Ücreti",
        "article": True,
        "published": "2026-12-22",
        "headline": "Mimari proje ücreti nasıl belirlenir?",
        "title": "Mimari Proje Ücreti Nasıl Belirlenir? | BG Studio",
        "description": "Mimari proje ücretini belirleyen etkenler, Mimarlar Odası en az ücret hesabı, hizmet kapsamı ve teklifleri karşılaştırırken sorulacak sorular.",
        "wa": "Merhaba, projem için mimari proje teklifi almak istiyorum.",
        "h1": "Mimari proje ücreti",
        "h1_em": "nasıl belirlenir?",
        "lead": "Mimari proje ücretini belirleyen etkenler, Mimarlar Odası'nın en az ücret hesabı ve teklifleri doğru karşılaştırmanın yolu.",
        "second_href": "#etkenler",
        "second_label": "Yazıyı okuyun",
        "image": "modern-clinic-03",
        "image_alt": "Modern klinik mimari ve iç mekân tasarımı",
        "image_caption": "Modern Klinik · mimari ve iç mekân",
        "body": UCRET_BODY,
        "related": [
            ("Uygulama projesi ve ruhsat", UYG, "Uygulama projesinde hangi çizimler var?"),
            ("Kuşadası villa projesi", VILLA, "Villa projesinin aşamaları."),
            ("Arsa almadan önce imar kontrolü", IMAR, "Rehber: imar durumu nasıl okunur?"),
        ],
    },
]

GUIDE_HUB = {
    "path": "/rehber/",
    "title": "Mimarlık Rehberi | Kuşadası'nda Ev ve Arsa | BG Studio",
    "description": "Kuşadası'nda arsa, imar, villa projesi ve mimari proje ücretleri hakkında Mimar Berkant Gökbel'in hazırladığı rehber yazılar.",
    "wa": "Merhaba, projem hakkında bilgi almak istiyorum.",
    "h1": "Rehber",
    "h1_em": "ev yapmadan önce bilinmesi gerekenler",
    "lead": "Kuşadası ve çevresinde arsa almak, ev yaptırmak veya yenilemek isteyenler için mimar gözüyle hazırladığımız rehber yazılar.",
    "second_href": "#yazilar-baslik",
    "second_label": "Yazılara gidin",
    "image": "alpine-stone-house-03",
    "image_alt": "Taş dağ evinin atmosfer görseli",
    "image_caption": "Taş Dağ Evi · atmosfer görseli",
    "intro": "Yeni yazıları zamanla ekliyoruz.",
}
