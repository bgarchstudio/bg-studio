/* Yapının Katmanları: villa turu. Apple'ın ürün sayfalarındaki yöntem: tek ağır video yok, duraklar arası her hareket
   kısa, ayrı ve tam net bir klip. Klip tarayıcının kendi oynatıcısıyla baştan sona oynar; geri gidiş de ayrı (ters)
   kliptir. Sayfanın kaydırması hiç tutulmaz. Düşük çözünürlüklü sürüm yoktur. */
(() => {
  'use strict';
  const root = document.getElementById('exploded-architecture');
  const video = document.getElementById('villaTur');   // yalnızca ilk karenin afişi; klipler üstüne gelir
  if (!root || !video) return;
  const space = root.querySelector('.exploded-scroll-space'), stage = root.querySelector('.exploded-stage');
  const KARE = 288, FPS = 24;
  const masaustu = matchMedia('(min-width: 901px)'), sakin = matchMedia('(prefers-reduced-motion: reduce)');
  const $ = id => document.getElementById(id);
  const PR = $('explodedProgress'), PC = $('explodedPercent');
  const PN = $('explodedPhaseNo'), PK = $('explodedPhaseKicker'), PT = $('explodedPhaseTitle');
  const BOLUM = [   // videodaki bölümlerin başladığı kare
    [0,   'BAŞLANGIÇ', 'Havuz başında, akşam ışığında.',        'START',       'By the pool, in the evening light.'],
    [15,  'KATMANLAR', 'Yapı katmanlarına ayrılır.',             'LAYERS',      'The building separates into its layers.'],
    [66,  'GİRİŞ',     'Taş kemerlerden içeri.',                 'ENTRANCE',    'In through the stone arches.'],
    [111, 'SALON',     'Evin merkezi: salon.',                   'LIVING ROOM', 'The heart of the house: the living room.'],
    [144, 'YEMEK',     'Sofra salona açılır.',                   'DINING',      'The dining table opens onto the living room.'],
    [168, 'MUTFAK',    'Ahşap, taş ve ışıkla mutfak.',           'KITCHEN',     'A kitchen of wood, stone and light.'],
    [208, 'CEPHE',     'Ve yeniden dışarıda: bütün yapı.',       'FACADE',      'And outside again: the whole building.']
  ];
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const en = () => window.bgStudioLanguage === 'en';

  let yuklendi = false, basladi = false, cur = 0, raf = 0, evre = -1;
  let elle = false;               // sayfayı ziyaretçi mi kaydırıyor (tekerlek, parmak, tuş)

  /* Yükleme: ileri giden dört klibin tamamı belleğe alınmadan bölüm açılmaz; o ana kadar (ya da hiç inemezse) bölüm
     tek ekranlık bir fotoğraftır. Oynarken internete ihtiyaç yoktur, bağlantı kopsa da tur takılmaz. */
  const bekle = ms => new Promise(r => setTimeout(r, ms));
  // Kopan ya da duran indirme kaldığı bayttan sürer
  async function indir(u, tur) {
    let parca = [], n = 0, bos = 0;
    while (bos < 6) {
      const iptal = new AbortController(), once = n; let bekci = 0;
      const kur = () => { clearTimeout(bekci); bekci = setTimeout(() => iptal.abort(), 10000); };
      try {
        kur();
        const r = await fetch(u, { signal: iptal.signal, headers: n ? { Range: 'bytes=' + n + '-' } : {} });
        if (r.status === 404) { clearTimeout(bekci); break; }
        if (!r.ok) throw Error(r.status);
        if (n && r.status !== 206) { parca = []; n = 0; }
        const toplam = n + (+r.headers.get('content-length') || 0), oku = r.body.getReader();
        for (;;) { const { done, value } = await oku.read(); if (done) break; parca.push(value); n += value.length; kur(); }
        clearTimeout(bekci);
        if (toplam && n < toplam) throw Error('eksik');
        return URL.createObjectURL(new Blob(parca, { type: tur }));
      } catch (e) { clearTimeout(bekci); bos = n > once ? 0 : bos + 1; await bekle(Math.min(8000, 400 * 2 ** bos)); }
    }
    throw Error('inmedi');
  }

  /* Klipler: 'i1'..'i4' ileri (24 kare/sn), 'g2'..'g4' geri (40 kare/sn). Aynı anda en çok birkaçı çözücüye bağlıdır:
     görünen klip ile o noktadan ileri ve geri gidecek olanlar, ilk kareleri çözülmüş halde bekler. */
  const SINIR = [0, 59, 126, 181, KARE - 1], url = {}, bagli = new Map();
  const no = a => +a[1], ileri = a => a[0] === 'i';
  const zaman = (a, k) => ileri(a) ? (k - SINIR[no(a) - 1] + .5) / FPS : (SINIR[no(a)] - k + .5) / 40;
  const kareOku = (a, v) => ileri(a) ? SINIR[no(a) - 1] + v.currentTime * FPS - .5 : SINIR[no(a)] - v.currentTime * 40 + .5;
  const icerir = (a, k) => k >= SINIR[no(a) - 1] && k <= SINIR[no(a)];
  const asagiAd = k => 'i' + (SINIR.findIndex(n => n > k + .5) + 1 ? SINIR.findIndex(n => n > k + .5) : 4);
  const yukariAd = k => 'g' + Math.max(1, SINIR.findIndex(n => n >= k - .5));
  const katman = document.createElement('div'); katman.className = 'tur-katman'; video.before(katman); katman.append(video);
  let aktif = '', gosterilen = -1;

  function bagla(a) {
    if (bagli.has(a)) return bagli.get(a).hazir;
    const v = document.createElement('video');
    v.className = 'exploded-canvas tur-klip'; v.muted = true; v.playsInline = true; v.preload = 'auto';
    v.setAttribute('disablepictureinpicture', ''); v.setAttribute('aria-hidden', 'true');
    const hazir = new Promise((tamam, hata) => {
      v.addEventListener('loadeddata', () => tamam(v), { once: true });
      v.addEventListener('error', () => {                       // çözücü çökerse (uyku, ekran kartı sıfırlanması) klip bellekten yeniden bağlanır
        if (!v.src) return;
        bagli.delete(a); v.remove(); hata(Error('çözülemedi'));
        if (a === aktif) { aktif = ''; gosterilen = -1; setTimeout(yurut, 300); }
      });
    });
    hazir.catch(() => {});
    bagli.set(a, { v, hazir }); katman.append(v); v.src = url[a]; v.load();
    return hazir;
  }
  function coz(a) { const { v } = bagli.get(a); bagli.delete(a); v.removeAttribute('src'); v.load(); v.remove(); }
  const git_ = (v, t) => Math.abs(v.currentTime - t) < .004 && !v.seeking ? Promise.resolve() : new Promise(tamam => {
    const z = setTimeout(bit, 1500); function bit() { clearTimeout(z); v.removeEventListener('seeked', bit); tamam(); }
    v.addEventListener('seeked', bit); v.currentTime = t;
  });
  // Yeni klip üste gelir; eskisi, yenisinin karesi ekrana gerçekten basılana kadar altta kalır (boş kare görünmez)
  function goster(a, solar) {
    if (a === aktif) return;
    const yeni = bagli.get(a).v; aktif = a;
    bagli.forEach(({ v }) => { v.style.zIndex = v === yeni ? 3 : v.style.opacity === '1' ? 2 : 1; });
    if (solar) { yeni.style.transition = 'none'; yeni.style.opacity = '0'; void yeni.offsetWidth; yeni.style.transition = 'opacity ' + SOLMA + 'ms ease'; }
    else yeni.style.transition = 'none';
    yeni.style.opacity = '1';
    const gizle = () => bagli.forEach(({ v }, ad) => { if (ad !== aktif) { v.style.transition = 'none'; v.style.opacity = ''; v.pause(); } });
    const son_ = () => { if (aktif === a) requestAnimationFrame(() => { if (aktif === a) gizle(); }); };
    if (solar) { setTimeout(son_, SOLMA); return; }
    if (yeni.requestVideoFrameCallback) yeni.requestVideoFrameCallback(son_);
    setTimeout(son_, 400);
  }
  /* Sahneler: sayfa her zaman serbest kayar; tekerlek, parmak ve klavye hiçbir yerde engellenmez, sayfa kendiliğinden
     yer değiştirmez. Kaydırma yalnızca hangi sahnede olunduğunu söyler, sahneye giden klip kendi hızında oynar.
     Ziyaretçi bir sahne öndeyse klip hızlanır; iki ve üstü öndeyse bulunduğu sahneye yumuşakça geçilir.
     0 bir sahne değil giriş anıdır (katlar henüz yukarıda): 1 bina, 2 salon, 3 mutfak, 4 dış cephe. */
  const ESIK = [-.4, .5, 1.05, 1.6];      // sonraki sahnenin başladığı yer, bölümün üstünden ekran boyu olarak
  const PAY = .06, SOLMA = 380;           // sınırda ileri geri titremeyi önleyen pay; sahne atlarken geçiş süresi (ms)
  let istenen = 0, gorunur = false, calisiyor = false, ilk = true;
  function sahneBul(ust, alt, boyu) {
    gorunur = alt > 0 && ust < innerHeight;
    if (ust >= innerHeight) return 0;     // bölüm tamamen aşağıda: bir sonraki inişte katlar yeniden düşsün
    const x = -ust / boyu; let s = istenen;
    while (s < 4 && x >= ESIK[s]) s++;
    while (s > 1 && x < ESIK[s - 1] - PAY) s--;
    return s;
  }
  async function yurut() {
    if (calisiyor || !yuklendi) return;
    calisiyor = true; clearTimeout(komsuZ);
    let hata = 0;
    while (masaustu.matches && hata < 5 && (gosterilen < 0 || Math.round(cur) !== SINIR[istenen])) {
      try { await adim(); hata = 0; } catch (e) { gosterilen = -1; hata++; await bekle(250); }
    }
    calisiyor = false; komsular();
  }
  function adim() {
    if (gosterilen < 0) { const s = ilk && istenen < 2 ? 0 : istenen; ilk = false; return atla(s, false); }
    if (!gorunur) return atla(istenen, false);
    const k = clamp(Math.round(cur), 0, KARE - 1), asagi = SINIR[istenen] > k;
    const a = asagi ? asagiAd(k) : yukariAd(k), son = asagi ? no(a) : no(a) - 1;
    if (sakin.matches || !url[a] || Math.abs(istenen - son) > 1) return atla(istenen, true);
    return oynat(a, son, asagi, k);
  }
  /* Sahnenin net karesine doğrudan geçiş. Kare, o sahneden sonra oynayacak klibin ilk karesidir: aranmadan hazırdır. */
  async function atla(s, yumusak) {
    const k = SINIR[s], yukari = k < cur;
    const a = s === 4 ? (url.g4 ? 'g4' : 'i4') : yukari && s > 1 && url['g' + s] ? 'g' + s : 'i' + (s + 1);
    const v = await bagla(a), solar = yumusak && a !== aktif;
    v.pause(); await git_(v, zaman(a, k));
    goster(a, solar); cur = gosterilen = k; uyan();
    if (solar) await bekle(SOLMA + 40);
  }
  /* Klip kendi hızında oynar. Ziyaretçi geri dönerse ya da çok ileri giderse bulunduğu karede bırakılır, yurut() devam eder. */
  async function oynat(a, son, asagi, k) {
    const sonraki = asagi ? 'i' + (no(a) + 1) : 'g' + (no(a) - 1);
    [...bagli].forEach(([ad, { v }]) => { if (ad !== aktif && ad !== a && ad !== sonraki && v.style.opacity !== '1') coz(ad); });
    const v = await bagla(a);
    await git_(v, zaman(a, k));
    if (url[sonraki]) bagla(sonraki).catch(() => {});
    v.playbackRate = 1;
    const basla = v.play(); goster(a);
    await new Promise((tamam, hata) => {
      const h = SINIR[son]; let onceF = -1, onceT = performance.now(), sonIlerleme = onceT, bitti = false;
      const bit = (e) => { if (bitti) return; bitti = true; v.pause(); gosterilen = Math.round(cur); e ? hata(e) : tamam(); };
      if (basla) basla.catch(e => { if (e.name !== 'AbortError') bit(e); });
      const izle = now => {
        if (bitti) return;
        if (now - onceT > 300) sonIlerleme = now;            // sekme arkadaydı ya da tarayıcı meşguldü
        onceT = now;
        const f = clamp(kareOku(a, v), SINIR[no(a) - 1], SINIR[no(a)]);
        if (Math.abs(f - onceF) > .01) { onceF = f; sonIlerleme = now; }
        // Klip durağın karesinde biter. Zamanı gelince kesilirse ekranda bir iki kare öncesi kalır, o yüzden bitişi beklenir
        if (v.ended || (Math.abs(f - h) < .6 && now - sonIlerleme > 150)) { cur = h; return bit(); }
        cur = f;
        const onde = asagi ? istenen - son : son - istenen;  // ziyaretçi bu klibin varacağı sahnenin kaç sahne ötesinde
        if (onde < 0 || onde > 1 || !gorunur) { cur = Math.round(f); return bit(); }
        if (now - sonIlerleme > 1500) return bit(Error('durdu'));
        const hiz = onde ? (ileri(a) ? 2 : 1.5) : 1; if (v.playbackRate !== hiz) v.playbackRate = hiz;
        if (v.paused && now - sonIlerleme > 120) v.play().catch(() => {});
        requestAnimationFrame(izle);
      };
      requestAnimationFrame(izle);
    });
  }
  /* Durunca: buradan ileri ve geri gidecek klipleri tam bu kareye getir, gerisini çözücüden bırak */
  let komsuZ = 0;
  function komsular() {
    clearTimeout(komsuZ);
    komsuZ = setTimeout(() => {
      if (calisiyor || !yuklendi) return;
      const k = clamp(Math.round(cur), 0, KARE - 1), ist = [asagiAd(k), k > SINIR[1] ? yukariAd(k) : ''].filter(a => url[a] && icerir(a, k));
      [...bagli.keys()].forEach(a => { if (a !== aktif && !ist.includes(a)) coz(a); });
      ist.forEach(a => { if (a !== aktif) bagla(a).then(v => { if (!calisiyor && Math.round(cur) === k) return git_(v, zaman(a, k)); }).catch(() => {}); });
    }, 60);
  }

  let veriVar = false, sonKayma = 0;
  const acik = () => root.classList.contains('tur-acik');
  /* Ekranın gerçek piksel genişliğine göre tek boy: 1920 ya da 2560. İkisi de o ekran için tam nettir. */
  async function boy() {
    const px = Math.max(innerWidth, innerHeight * 16 / 9) * devicePixelRatio;
    if (px <= 2100) return 1920;
    try {
      const m = await navigator.mediaCapabilities.decodingInfo({ type: 'file', video: { contentType: 'video/mp4; codecs="avc1.640032"', width: 2560, height: 1440, bitrate: 16e6, framerate: 40 } });
      if (!m.supported || !m.smooth) return 1920;
    } catch (e) {}
    return 2560;
  }
  // Tamamlanmış evin fotoğrafı: klip inmeyecekse ya da inemediyse bölüm tek ekran olarak böyle kalır, sayfa normal kayar
  function fotografta() { root.classList.remove('tur-acik'); video.poster = video.dataset.foto; video.style.backgroundImage = 'none'; uyan(); }
  async function yukle() {
    if (basladi || !masaustu.matches) return; basladi = true;
    if (sakin.matches || (navigator.connection || {}).saveData) return fotografta();   // az hareket ya da veri tasarrufu isteyene klip hiç inmez
    yaziYukle();
    const D = video.dataset;
    try {
      const yol = D.klip + await boy() + '-', al = a => indir(yol + a + '.mp4', 'video/mp4').then(x => { url[a] = x; });
      await Promise.all(['i1', 'i2', 'i3', 'i4'].map(al));
      await bagla('i1');
      veriVar = true; ac();
      for (const a of ['g4', 'g3', 'g2']) await al(a).then(komsular, () => {});   // inmezse geri gidişte sahneye yumuşakça geçilir
    } catch (e) {
      if (!veriVar) fotografta();
    }
  }
  /* Tur alanını aç. Bölüm aşağı doğru uzadığı için ziyaretçi üstündeyse hiçbir şey oynamaz; tamamen altındaysa
     sayfa uzadığı kadar kaydırılır. Tam bölümün üstünden geçiyorsa geçip gitmesi beklenir. */
  function ac() {
    if (yuklendi || !veriVar || !masaustu.matches) return;
    if (!acik()) {
      const b = root.getBoundingClientRect(), altinda = b.bottom <= 0;
      if ((b.top < 0 && !altinda) || (performance.now() - sonKayma < 200 && (altinda || !elle))) { clearTimeout(ac.z); ac.z = setTimeout(ac, 250); return; }
      const de = document.documentElement, once = root.offsetHeight; de.style.overflowAnchor = 'none';
      root.classList.add('tur-acik');
      if (altinda) scrollTo({ top: scrollY + root.offsetHeight - once, behavior: 'instant' });
      requestAnimationFrame(() => requestAnimationFrame(() => { de.style.overflowAnchor = ''; }));
      dispatchEvent(new Event('resize'));
    }
    yuklendi = true; root.classList.add('tur-hazir'); uyan();
  }

  function evreYaz(i, zorla) {
    if (i === evre && !zorla) return; evre = i; root.dataset.phase = String(i);
    const b = BOLUM[i];
    if (PN) PN.textContent = String(i + 1).padStart(2, '0');
    if (PK) PK.textContent = en() ? b[3] : b[1];
    if (PT) PT.textContent = en() ? b[4] : b[2];
  }
  function dilYaz() {
    root.querySelectorAll('[data-exploded-tr][data-exploded-en]').forEach(e => { e.textContent = en() ? e.dataset.explodedEn : e.dataset.explodedTr; });
    evreYaz(Math.max(0, evre), true);
  }

  /* Işıklı kontur BG STUDIO. Başta yazı videonun içinde çizilir: bölüme girince katlar yukarıdan düşerken
     (2-44. kareler) harf harf belirir, katlar önünden geçer. Son adımda (254-286) yazı bu SVG katmanında, video
     oynarken yeniden çizilir; videonun o karelerinde yazı yoktur. Yollar aynı geometriden (tools/villa-tur/kontur.py). */
  const YZ = $('turYazi'); let yzHarf = [], yzP = -1, yzO = -1;
  const ss = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  let yaziIstendi = false;
  function yaziYukle() {
    if (!YZ || yaziIstendi) return; yaziIstendi = true;
    fetch(YZ.dataset.src).then(r => r.json()).then(h => {
    const ns = 'http://www.w3.org/2000/svg', gruplar = [...YZ.querySelectorAll('g')];   // geniş ışıma, yakın ışıma, çizgi
    yzHarf = h.map(yollar => yollar.flatMap(d => gruplar.map(g => {
      const y = document.createElementNS(ns, 'path'); y.setAttribute('d', d); y.setAttribute('pathLength', '1'); g.appendChild(y); return y;
    })));
    yzP = -1; uyan();
  }).catch(() => {});
  }
  function yaziCiz() {
    if (!yzHarf.length) return;
    const son = cur > 150;
    // 4. adım: video 254. kareden 286. kareye oynarken çizilir; o karelerde yazı tamamen gökte, evin üstünde
    const p = !son ? 0 : sakin.matches ? 1 : clamp((cur - 254) / 32, 0, 1);
    if (Math.abs(p - yzP) > .0005) {
      const atladi = p === 0 && yzP > .1; yzP = p;
      const n = yzHarf.length, gec = .07, pay = 1 - gec * (n - 1);      // harfler sırayla, üst üste binerek
      if (!atladi) yzHarf.forEach((yollar, i) => {      // başka sahneye atlanınca yazı çizili halde görüntüyle birlikte solar
        const e = ss(0, 1, (p - i * gec) / pay), o = (1 - e).toFixed(4);
        yollar.forEach(y => { y.style.strokeDashoffset = o; });
      });
    }
    const op = p > 0 ? 1 : 0;                                // çizim başlamadan katman hiç boyanmaz
    if (op !== yzO) { yzO = op; YZ.style.opacity = op.toFixed(3); YZ.style.visibility = op > 0 ? '' : 'hidden'; }
  }

  let sonP = -1;
  function tick() {
    raf = 0;
    if (!yuklendi || !masaustu.matches) return;
    const b = root.getBoundingClientRect(), boyu = stage.offsetHeight || innerHeight;
    istenen = sahneBul(b.top, b.bottom, boyu);
    // İlerleme doğrudan kaydırmayı gösterir: klip oynarken de ziyaretçinin her hareketi karşılık bulur
    const p = clamp(-b.top / Math.max(1, space.offsetHeight - boyu), 0, 1);
    if (p !== sonP) { sonP = p; if (PR) PR.style.transform = 'scaleX(' + p.toFixed(4) + ')'; if (PC) PC.textContent = String(Math.round(p * 100)).padStart(2, '0') + '%'; }
    let i = 0; while (i < BOLUM.length - 1 && cur >= BOLUM[i + 1][0]) i++; evreYaz(i);
    yaziCiz();
    if (!calisiyor && (gosterilen < 0 || Math.round(cur) !== SINIR[istenen])) yurut();
    if (calisiyor) uyan();
  }
  function uyan() { if (!raf) raf = requestAnimationFrame(tick); }

  // Yalnızca dinlenir, hiçbiri engellenmez: tur alanı açılırken sayfayı kimin kaydırdığı bilinsin
  ['wheel', 'touchmove', 'keydown'].forEach(o => addEventListener(o, () => { elle = true; }, { passive: true }));
  ['mousedown', 'click'].forEach(o => addEventListener(o, () => { elle = false; }, { capture: true, passive: true }));
  addEventListener('scroll', () => { sonKayma = performance.now(); }, { passive: true });
  addEventListener('scroll', uyan, { passive: true });
  addEventListener('resize', uyan, { passive: true });
  addEventListener('bg:languagechange', dilYaz);
  masaustu.addEventListener && masaustu.addEventListener('change', () => { if (niyet) yukle(); uyan(); });
  // İndirme ziyaretçinin ilk kaydırmasıyla başlar: açıp çıkan kimse 36-53 MB indirmez, bölüme inen ise turu hazır bulur.
  // "Bir iki ekran kala" beklenmez, çünkü o kadar kısa sürede klipler çoğu bağlantıda yetişmiyor.
  // Önce yazılar, sonra giriş filmi iner; tur hattı onlarla paylaşmaz (en çok 10 sn bekler)
  let niyet = false;
  const sehir = new Promise((r) => window.bgSehirIndi ? r() : addEventListener('bg-sehir-indi', r, { once: true }));
  const acilis = Promise.race([Promise.all([window.bgYaziHazir, sehir]), bekle(10000)]);
  const indiyse = () => { if (scrollY < 40) return; removeEventListener('scroll', indiyse); niyet = true; acilis.then(yukle, yukle); };
  addEventListener('scroll', indiyse, { passive: true }); indiyse();
  dilYaz(); uyan();
})();
