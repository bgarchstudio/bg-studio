# -*- coding: utf-8 -*-
"""bgstudio.com.tr davranış testleri. Kullanım (proje kökünden):

    python tools/test/site_testleri.py                 # hepsi
    python tools/test/site_testleri.py -k test_1       # yalnız adında test_1 geçenler

Siteyi kendi yerel sunucusunda açar. Dış adreslere istek çıkmaz: form servisi taklit edilir,
WhatsApp ve Analytics engellenir. Proje dosyalarına yazmaz. Gereken: pip install playwright
"""
import functools
import http.server
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

KOK = Path(__file__).resolve().parents[2]
TELEFON = {"viewport": {"width": 390, "height": 844}, "is_mobile": True, "has_touch": True}
IYI = {"adSoyad": "Deneme", "emailAdresi": "a@example.com", "telefon": "", "projeMesaji": "Merhaba"}
GONDER = "#contactForm .contact-submit"


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def copyfile(self, *a):
        try:
            super().copyfile(*a)
        except ConnectionError:   # sayfa kapanınca yarım kalan indirme
            pass

    def log_message(self, *a):
        pass


def basarili(route):
    route.fulfill(status=200, content_type="application/json",
                  headers={"access-control-allow-origin": "*"}, body='{"success":true}')


class Sunucu(http.server.ThreadingHTTPServer):
    request_queue_size = 128   # varsayılan 5: sayfa aynı anda çok dosya isteyince bağlantı reddediliyordu


class Testler(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sunucu = Sunucu(
            ("127.0.0.1", 0), functools.partial(Sessiz, directory=str(KOK)))
        threading.Thread(target=cls.sunucu.serve_forever, daemon=True).start()
        cls.adres = f"http://127.0.0.1:{cls.sunucu.server_port}/"
        cls.pw = sync_playwright().start()
        cls.tarayici = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.tarayici.close()
        cls.pw.stop()
        cls.sunucu.shutdown()

    def ac(self, yol="", cevap=basarili, dil="tr", saat=False, **ayar):
        """Sayfayı açar; form servisine giden istekler self.giden listesinde toplanır."""
        c = self.tarayici.new_context(**{"viewport": {"width": 1440, "height": 900}, "reduced_motion": "reduce", **ayar})
        self.addCleanup(c.close)
        self.giden, self.hatalar = [], []

        def kapi(route):
            url = route.request.url
            if "web3forms" in url:
                self.giden.append(route.request.post_data_buffer.decode("utf-8", "replace"))
                return cevap(route)
            if url.startswith(self.adres) and not url.endswith(".mp4"):
                return route.continue_()
            return route.abort()

        c.route("**/*", kapi)
        c.add_init_script("localStorage.setItem('bgstudio-izin', JSON.stringify({a:0,t:Date.now()}));"
                          f"localStorage.setItem('bgstudio-language', '{dil}');")
        p = c.new_page()
        p.on("pageerror", lambda e: self.hatalar.append(str(e)))
        if saat:
            p.clock.install()
        p.goto(self.adres + yol, wait_until="load")
        p.wait_for_timeout(600)
        return p

    def doldur(self, p, **alanlar):
        p.evaluate("x => { for (const k in x) document.getElementById(k).value = x[k]; }", {**IYI, **alanlar})

    def gonder(self, p, **alanlar):
        """Formu doldurup gönderir; servise giden isteği ya da None döndürür."""
        once = len(self.giden)
        self.doldur(p, **alanlar)
        p.evaluate("s => document.querySelector(s).click()", GONDER)
        p.wait_for_timeout(350)
        return self.giden[-1] if len(self.giden) > once else None

    def bekle(self, p, kosul, ms=8000):
        """wait_for_function sayfanın güvenlik kuralına (CSP) takılır; bu, dışarıdan yoklar."""
        for _ in range(ms // 100):
            if p.evaluate(kosul):
                return
            p.wait_for_timeout(100)
        self.fail("beklenen durum oluşmadı: " + kosul)

    def uyari(self, p):
        return p.evaluate("document.getElementById('formToast').classList.contains('show')")

    # ---- 1: eksik ya da fazla haneli telefon ----
    def test_1a_eksik_fazla_haneli_numara_gonderilmez(self):
        p = self.ac()
        for no in ("+90 530 246 69 0", "90 530 246 69 0", "0090 530 246 69 0", "+90 530 246", "530 246 69 033",
                   "0530 246 69 0", "0530 246 69 033", "+90 530 246 69 033", "wa.me/90530246690"):
            with self.subTest(no=no):
                self.assertIsNone(self.gonder(p, telefon=no), "eksik/fazla haneli numara gönderildi")
                self.assertIn("Numara eksik", p.text_content("#telefonHata"))

    def test_1b_dogru_numaralar_gider(self):
        p = self.ac()
        for no, wa in (("0530 246 69 03", "905302466903"), ("5302466903", "905302466903"),
                       ("+90 (0530) 246 69 03", "905302466903"), ("9005302466903", "905302466903"),
                       ("https://wa.me/905302466903", "905302466903"), ("0256 614 10 00", "902566141000"),
                       ("+49 151 23456789", "4915123456789"), ("0049 151 23456789", "4915123456789"),
                       ("+1 212 555 0123", "12125550123")):
            with self.subTest(no=no):
                istek = self.gonder(p, telefon=no)
                self.assertIsNotNone(istek, "doğru numara gönderilmedi")
                self.assertIn("https://wa.me/" + wa + "\r\n", istek)

    def test_1c_telefon_bos_birakilabilir(self):
        self.assertIsNotNone(self.gonder(self.ac()))

    # ---- 2: form servisi yanıt vermezse ----
    def test_2a_yanit_gelmezse_uyari_cikar_dugme_acilir(self):
        p = self.ac(cevap=lambda r: None, saat=True)
        self.doldur(p)
        p.evaluate("s => document.querySelector(s).click()", GONDER)
        p.clock.run_for(10000)
        self.assertTrue(p.is_disabled(GONDER), "10 saniyede vazgeçmemeli, yavaş bağlantı olabilir")
        p.clock.run_for(15000)
        p.wait_for_timeout(200)
        p.clock.run_for(500)
        self.assertFalse(p.is_disabled(GONDER), "düğme kilitli kaldı")
        self.assertTrue(self.uyari(p), "uyarı çıkmadı")
        self.assertIn("PROJE TALEBİNİ GÖNDER", p.inner_text(GONDER))
        self.assertEqual(p.input_value("#projeMesaji"), IYI["projeMesaji"], "yazılan kayboldu")

    def test_2b_gonderilirken_dil_degisince_etiket_bozulmaz(self):
        bekleyen = []
        p = self.ac(cevap=bekleyen.append)
        self.gonder(p)
        self.assertIn("GÖNDERİLİYOR", p.inner_text(GONDER))
        p.evaluate("document.querySelector('.language-btn[data-lang=\"en\"]').click()")
        p.wait_for_timeout(300)
        self.assertIn("SENDING", p.inner_text(GONDER))
        basarili(bekleyen[0])
        p.wait_for_timeout(300)
        self.assertIn("SEND PROJECT INQUIRY", p.inner_text(GONDER))
        p.evaluate("document.querySelector('.language-btn[data-lang=\"tr\"]').click()")
        p.wait_for_timeout(300)
        self.assertIn("PROJE TALEBİNİ GÖNDER", p.inner_text(GONDER))

    # ---- 3: yalnız boşluk ----
    def test_3_yalniz_bosluk_gonderilmez(self):
        p = self.ac()
        self.assertIsNone(self.gonder(p, adSoyad="   "), "boş ad gönderildi")
        self.assertIsNone(self.gonder(p, projeMesaji=" \n  "), "boş mesaj gönderildi")
        self.assertIsNotNone(self.gonder(p, adSoyad=" Ali ", projeMesaji=" x "))

    # ---- 4: Hizmet Bulucu özeti ziyaretçinin yazısını silmez ----
    def bulucu(self, p):
        p.evaluate("""() => {
            const g = id => document.getElementById(id);
            for (let i = 0; i < 6; i++) g('serviceFinderBack').click();
            for (const k of ['structure', 'stage', 'visualization']) {
                document.querySelector(`.service-finder-option[data-finder-key="${k}"]`).click();
                g('serviceFinderNext').click();
            }
            g('serviceFinderNext').click(); g('serviceFinderTransfer').click(); }""")

    def test_4_ozet_yeniden_aktarilinca_not_silinmez(self):
        for dil, baslik in (("tr", "Hizmet Bulucu Özeti"), ("en", "Service Finder Summary")):
            for ara in ("\n", "\n\n"):
                with self.subTest(dil=dil, ara=repr(ara)):
                    p = self.ac(dil=dil)
                    p.fill("#projeMesaji", "")
                    self.bulucu(p)
                    ozet = p.input_value("#projeMesaji").rstrip()
                    self.assertTrue(ozet.startswith(baslik))
                    p.fill("#projeMesaji", "Selam\n" + ozet + ara + "Arsam Davutlar'da.\n\nİki kat olsun.")
                    self.bulucu(p)
                    self.assertEqual(p.input_value("#projeMesaji"),
                                     "Selam\n" + ozet + "\n\nArsam Davutlar'da.\n\nİki kat olsun.")

    # ---- 5: telefonda adres çubuğu kart görsellerini durdurmaz ----
    def test_5_adres_cubugu_kart_gorsellerini_durdurmaz(self):
        p = self.ac(reduced_motion="no-preference", **TELEFON)
        donuyor = "document.querySelector('#projects .project-card').classList.contains('carousel-playing')"
        p.evaluate("document.querySelector('#projects .project-card').scrollIntoView({block:'center',behavior:'instant'})")
        self.bekle(p, donuyor)
        p.set_viewport_size({"width": 390, "height": 788})
        p.wait_for_timeout(700)
        self.assertTrue(p.evaluate(donuyor), "görsel döngüsü durdu")
        p.set_viewport_size({"width": 844, "height": 390})
        p.wait_for_timeout(100)
        self.assertEqual(self.hatalar, [])

    # ---- 6: geri tuşu ----
    def test_6_geri_tusu_eski_yere_doner(self):
        for hareket in ("reduce", "no-preference"):
            with self.subTest(hareket=hareket):
                p = self.ac(reduced_motion=hareket)
                p.mouse.wheel(0, 300)
                p.wait_for_timeout(500)
                once = p.evaluate("scrollY")
                p.click('.site-nav a[href="#contact"]')
                self.bekle(p, "scrollY > 3000")
                p.wait_for_timeout(1500)
                p.go_back()
                self.bekle(p, f"Math.abs(scrollY - {once}) < 5")   # normal harekette yumuşak kayarak döner

    # ---- 7: WhatsApp düğmesinin ekran okuyucu etiketi ----
    def test_7_whatsapp_etiketi_secili_dilde(self):
        s = "button.mobile-contact-item"
        for dil, acik, kapali in (("tr", "WhatsApp chat penceresini kapat", "WhatsApp chat penceresini aç"),
                                  ("en", "Close WhatsApp chat", "Open WhatsApp chat")):
            with self.subTest(dil=dil):
                p = self.ac(dil=dil, **TELEFON)
                p.click(s)
                self.assertEqual(p.get_attribute(s, "aria-label"), acik)
                p.evaluate("closeWhatsappChat()")
                self.assertEqual(p.get_attribute(s, "aria-label"), kapali)
        p.evaluate("document.querySelector('.language-btn[data-lang=\"tr\"]').click()")
        p.wait_for_timeout(300)
        self.assertEqual(p.get_attribute(s, "aria-label"), "WhatsApp chat penceresini aç")

    # ---- 8: uzun mesajın sınırına denk gelen emoji ----
    def test_8_sinirdaki_emoji_uyariyi_engellemez(self):
        p = self.ac(cevap=lambda r: r.abort())
        for mesaj in ("a" * 1199 + "😀 devam", "a" * 1198 + "😀 devam", "kısa 😀"):
            with self.subTest(uzunluk=len(mesaj)):
                self.gonder(p, projeMesaji=mesaj)
                p.wait_for_timeout(300)
                self.assertTrue(self.uyari(p), "uyarı çıkmadı")
                self.assertIn("wa.me/905302466903?text=", p.get_attribute("#formToast a", "href"))
        self.assertEqual(self.hatalar, [])

    # ---- 9: yıl site tarihinden gelir ----
    def kopya(self, site_tarihi, bugun):
        """Sayfaların ve _seo aracının geçici kopyası; aracın tarihi ve "bugün"ü verilen günlerdir."""
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        kok = Path(t.name)
        shutil.copytree(KOK / "_seo", kok / "_seo", ignore=shutil.ignore_patterns("__pycache__"))
        sayfalar = [f for f in subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "*.html"], cwd=KOK, encoding="utf-8",
                                              capture_output=True, check=True).stdout.split("\n") if f and not f.startswith("ESK")]
        for f in sayfalar + ["llms.txt", "sitemap.xml"]:
            (kok / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(KOK / f, kok / f)
        arac = kok / "_seo" / "seo_sync.py"
        metin = re.sub(r'SITE_UPDATED = "[^"]*"', f'SITE_UPDATED = "{site_tarihi}"', arac.read_text("utf-8"))
        arac.write_text(metin.replace("date.today().isoformat()", repr(bugun)), "utf-8")

        def calistir(*ek):
            s = subprocess.run([sys.executable, "-X", "utf8", str(arac), *ek], capture_output=True, encoding="utf-8")
            return s.returncode, s.stdout + s.stderr
        return kok, sayfalar, calistir

    def test_9a_yil_ve_tarih_butun_sayfalarda_ilerler(self):
        kok, sayfalar, calistir = self.kopya("2031-01-31", "2031-01-31")
        for ek in ([], ["--check"]):
            kod, cikti = calistir(*ek)
            self.assertEqual(kod, 0, cikti)
        for f in sayfalar:
            metin = (kok / f).read_text("utf-8")
            with self.subTest(sayfa=f):
                self.assertEqual(set(re.findall(r"© (\d{4})", metin)), {"2031"})
                self.assertEqual(set(re.findall(r'class="site-updated">.*?<time datetime="([^"]*)">([^<]*)<', metin, re.S)),
                                 {("2031-01-31", "31.01.2031")})

    def test_9b_yil_degisince_ingilizce_alt_bilgi_kalir(self):
        p = self.ac("kusadasi-mimar/")
        p.evaluate("""() => { const w = document.createTreeWalker(document.querySelector('footer'), 4);
            while (w.nextNode()) w.currentNode.data = w.currentNode.data.replace(/© \\d{4}/, '© 2031'); }""")
        p.evaluate("document.querySelector('.lp-lang-btn[data-lang=\"en\"]').click()")
        self.bekle(p, "document.documentElement.lang === 'en'")
        p.wait_for_timeout(500)
        self.assertRegex(p.inner_text("footer"), r"(?i)© 2031 BG Studio Architecture · Architect Berkant Gökbel · Last updated: \d\d\.\d\d\.\d{4}")

    # ---- 10: eksik e-posta adresi ----
    def test_10a_eksik_eposta_gonderilmez(self):
        for dil, ornek in (("tr", "Örnek: ornek@email.com"), ("en", "Example: name@example.com")):
            p = self.ac(dil=dil)
            for adres in ("ali@gmail", "ali@gmailcom", "ali.veli@gmail", "ali@gmail.c"):
                with self.subTest(dil=dil, adres=adres):
                    p.fill("#emailAdresi", "")
                    self.assertIsNone(self.gonder(p, emailAdresi=adres), "eksik adres gönderildi")
                    self.assertIn(ornek, p.evaluate("document.getElementById('emailAdresi').validationMessage"))
            with self.subTest(dil=dil, adres="düzeltilince"):
                p.fill("#emailAdresi", "ali@gmail.com")
                p.click(GONDER)
                p.wait_for_timeout(350)
                self.assertEqual(len(self.giden), 1, "düzeltilen adres gönderilmedi")

    def test_10b_dogru_epostalar_gider(self):
        p = self.ac()
        for adres in ("ali@gmail.com", "ali.veli+ev@firma.com.tr", "a@b.co", "info@studio.architecture"):
            with self.subTest(adres=adres):
                self.assertIsNotNone(self.gonder(p, emailAdresi=adres), "doğru adres gönderilmedi")

    # ---- 11: elle yazılan site tarihi unutulursa araç durur ----
    def test_11_site_tarihi_denetlenir(self):
        def degistir(kok):
            f = kok / "rehber" / "index.html"
            f.write_bytes(re.sub(rb"(<main\b.*?<p[^>]*>)", rb"\1Yeni metin. ", f.read_bytes(), count=1, flags=re.S))

        def dosyalar(kok):
            return {f: f.read_bytes() for f in kok.rglob("*") if f.is_file() and "__pycache__" not in f.parts}

        for ad, tarih, bugun, metin_degisti, beklenen in (
                ("olmayan gün", "2027-02-31", "2027-03-01", False, "geçerli bir gün değil"),
                ("ters yazım", "31.01.2027", "2027-01-31", False, "geçerli bir gün değil"),
                ("gelecek", "2027-02-02", "2027-02-01", False, "gelecekte"),
                ("metin değişti, tarih eski", "2027-01-31", "2027-02-01", True, "rehber")):
            with self.subTest(ad):
                kok, _, calistir = self.kopya(tarih, bugun)
                if metin_degisti:
                    degistir(kok)
                once = dosyalar(kok)
                for ek in (["--check"], []):
                    kod, cikti = calistir(*ek)
                    self.assertNotEqual(kod, 0, "araç uyarmadı")
                    self.assertIn(beklenen, cikti)
                    self.assertNotIn("Traceback", cikti)
                self.assertEqual(dosyalar(kok), once, "hata varken dosya yazıldı")
        with self.subTest("metin değişti, tarih bugün"):
            kok, _, calistir = self.kopya("2027-02-01", "2027-02-01")
            degistir(kok)
            self.assertEqual(calistir()[0], 0)
            self.assertIn("<lastmod>2027-02-01</lastmod>", (kok / "sitemap.xml").read_text("utf-8"))
        with self.subTest("metin aynı, tarih eski olabilir"):
            self.assertEqual(self.kopya("2027-01-31", "2027-06-01")[2]()[0], 0)

    # ---- 12: mesaj en çok 5.000 karakter ----
    def test_12_uzun_mesaj_kesilmez_uyari_verir(self):
        for dil, uyari in (("tr", "en fazla 5.000 karakter olabilir. Şu an 5.012"), ("en", "up to 5,000 characters. It is now 5,012")):
            with self.subTest(dil=dil):
                p = self.ac(dil=dil)
                self.assertIsNone(self.gonder(p, projeMesaji="a" * 5012), "5.012 karakter gönderildi")
                self.assertIn(uyari, p.evaluate("document.getElementById('projeMesaji').validationMessage"))
                self.assertEqual(len(p.input_value("#projeMesaji")), 5012, "yazılan kesildi")
                p.fill("#projeMesaji", "b" * 5000)
                p.click(GONDER)
                p.wait_for_timeout(350)
                self.assertEqual(len(self.giden), 1, "kısaltılan mesaj gönderilmedi")
                self.assertIn("b" * 5000 + "\r\n", self.giden[0])

    # ---- 13: mesaj sayacı ----
    def test_13_mesaj_sayaci(self):
        sayac = "document.getElementById('mesajSayac').textContent"
        asti = "document.getElementById('mesajSayac').classList.contains('is-over')"
        p = self.ac()
        self.assertEqual(p.evaluate(sayac), "0 / 5.000 karakter")
        p.fill("#projeMesaji", "a" * 5000)
        self.assertEqual((p.evaluate(sayac), p.evaluate(asti)), ("5.000 / 5.000 karakter", False))
        p.fill("#projeMesaji", "a" * 5012)
        self.assertEqual((p.evaluate(sayac), p.evaluate(asti)), ("5.012 / 5.000 karakter", True))
        p.evaluate("document.querySelector('.language-btn[data-lang=\"en\"]').click()")
        p.wait_for_timeout(300)
        self.assertEqual(p.evaluate(sayac), "5,012 / 5,000 characters")
        p.fill("#projeMesaji", "")
        self.bulucu(p)
        uzunluk = len(p.input_value("#projeMesaji"))
        self.assertGreater(uzunluk, 0)
        self.assertEqual(p.evaluate(sayac), f"{uzunluk} / 5,000 characters", "Hizmet Bulucu aktarınca sayaç güncellenmedi")
        self.assertIsNotNone(self.gonder(p))
        self.assertEqual((p.evaluate(sayac), p.evaluate(asti)), ("0 / 5,000 characters", False), "gönderince sıfırlanmadı")
        self.assertEqual(self.hatalar, [])

    # ---- Çalışan özellikler bozulmasın ----
    def test_14_genel_dugme_parlamasi_yok(self):
        """Yalın `button:hover` kuralı bütün düğmelere sızar (altbilgideki "Çerez tercihleri" gibi)."""
        for dosya in ("index.html", "kusadasi-mimar/index.html", "kvkk/index.html", "404.html"):
            metin = (KOK / dosya).read_text(encoding="utf-8")
            secici = re.findall(r"(?:^|[{},>])\s*button:hover\s*[,{]", metin)
            self.assertEqual(secici, [], dosya)

    def test_15_hareket_dongusu_uyur_ve_uyanir(self):
        """Tepede boşta ölçüm yapmaz; kaydırınca kurucu cümlesi yine aydınlanır."""
        s = self.tarayici.new_page(viewport={"width": 1440, "height": 900})
        s.goto(self.adres, wait_until="domcontentloaded")
        s.wait_for_selector("#about .kelime", state="attached")
        s.wait_for_timeout(1500)
        s.evaluate("""() => { const o = document.querySelector('#about .studio-story-main'); window.sayac = 0;
            const asil = o.getBoundingClientRect; o.getBoundingClientRect = function () { window.sayac++; return asil.call(this); }; }""")
        s.wait_for_timeout(500)
        self.assertLess(s.evaluate("window.sayac"), 5)
        s.evaluate("""() => { const r = document.querySelector('#about .studio-story-main').getBoundingClientRect();
            scrollTo({ top: scrollY + r.bottom - innerHeight * .3, behavior: 'instant' }); }""")
        self.bekle(s, "[...document.querySelectorAll('#about .kelime')].every(k => k.style.opacity === '1')")
        s.close()

    def test_a_cift_tiklama_tek_istek_ve_basari_mesaji(self):
        bekleyen = []
        p = self.ac(cevap=bekleyen.append)
        self.doldur(p)
        p.evaluate("s => { const b = document.querySelector(s); b.click(); b.click(); b.click(); }", GONDER)
        p.wait_for_timeout(300)
        self.assertEqual(len(self.giden), 1)
        basarili(bekleyen[0])
        p.wait_for_timeout(400)
        self.assertTrue(self.uyari(p))
        self.assertIn("Mesajınız alındı", p.text_content("#formToast"))
        self.assertEqual(p.input_value("#projeMesaji"), "", "form boşalmadı")

    def test_b_genislik_degisince_kart_durumu_temizlenir(self):
        p = self.ac(reduced_motion="no-preference", viewport={"width": 700, "height": 900})
        p.evaluate("document.querySelector('#projects .project-card').classList.add('active')")
        p.set_viewport_size({"width": 1300, "height": 900})
        p.wait_for_timeout(600)
        self.assertFalse(p.evaluate("document.querySelector('#projects .project-card').classList.contains('active')"))

    def test_c_sayfalar_hatasiz_acilir(self):
        for yol in ("", "kusadasi-mimar/", "hizmetler/", "rehber/", "hizmet-bolgeleri/", "kvkk/", "404.html"):
            for ekran in ({}, TELEFON):
                with self.subTest(yol=yol or "ana", telefon=bool(ekran)):
                    p = self.ac(yol, **ekran)
                    self.assertEqual(self.hatalar, [])
                    self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth - innerWidth"), 0, "yatay taşma")


if __name__ == "__main__":
    unittest.main(verbosity=2)
