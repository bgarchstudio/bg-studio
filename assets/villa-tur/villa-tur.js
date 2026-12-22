/* Yapının Katmanları: villa turu. Apple'ın ürün sayfalarındaki yöntem: tek ağır video yok, duraklar arası her hareket
   kısa, ayrı ve tam net bir klip. Klip tarayıcının kendi oynatıcısıyla baştan sona oynar; geri gidiş de ayrı (ters)
   kliptir, hiçbir geçişte arama yapılmaz. Düşük çözünürlüklü sürüm yoktur. */
(() => {
  'use strict';
  const root = document.getElementById('exploded-architecture');
  const video = document.getElementById('villaTur');   // yalnızca ilk karenin afişi; klipler üstüne gelir
  if (!root || !video) return;
  const space = root.querySelector('.exploded-scroll-space'), stage = root.querySelector('.exploded-stage');
  const KARE = 288, FPS = 24;
  const masaustu = matchMedia('(min-width: 901px)'), sakin = matchMedia('(prefers-reduced-motion: reduce)');
  const $ = id => document.getElementById(id);
  const PR = $('explodedProgress'), PC = $('explodedPercent'), FL = $('explodedFrameLabel');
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
  const pad = n => String(n).padStart(3, '0');
  const en = () => window.bgStudioLanguage === 'en';

  let yuklendi = false, basladi = false, cur = 0, hedef = 0, son = 0, raf = 0, evre = -1;
  let elle = false;               // sayfayı ziyaretçi mi kaydırıyor (tekerlek, parmak, ok tuşu)
  let gecis = 0, sonDurak = -1;   // süren geçişin rAF'ı; sayfanın üstünde durduğu durak (yoksa -1)
  let oynuyor = false;   // ileri geçişlerde video kendi akışıyla, gerçek hızda oynar; kare = videonun anlık zamanı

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

  /* Klipler: 'i1'..'i4' ileri (24 kare/sn), 'g1'..'g4' geri (40 kare/sn). Aynı anda en çok birkaçı çözücüye bağlıdır:
     görünen klip ile o noktadan ileri ve geri gidecek olanlar, ilk kareleri çözülmüş halde bekler. */
  const SINIR = [0, 59, 126, 181, KARE - 1], url = {}, bagli = new Map();
  const no = a => +a[1], ileri = a => a[0] === 'i';
  const zaman = (a, k) => ileri(a) ? (k - SINIR[no(a) - 1] + .5) / FPS : (SINIR[no(a)] - k + .5) / 40;
  const kareOku = (a, v) => ileri(a) ? SINIR[no(a) - 1] + v.currentTime * FPS - .5 : SINIR[no(a)] - v.currentTime * 40 + .5;
  const icerir = (a, k) => k >= SINIR[no(a) - 1] && k <= SINIR[no(a)];
  const asagiAd = k => 'i' + (SINIR.findIndex(n => n > k + .5) + 1 ? SINIR.findIndex(n => n > k + .5) : 4);
  const yukariAd = k => 'g' + Math.max(1, SINIR.findIndex(n => n >= k - .5));
  const katman = document.createElement('div'); katman.className = 'tur-katman'; video.before(katman); katman.append(video);
  let aktif = '', gosterilen = -1, araniyor = false;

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
        if (a === aktif) { aktif = ''; gosterilen = -1; if (!oynuyor) setTimeout(ara, 300); }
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
  function goster(a) {
    if (a === aktif) return;
    const yeni = bagli.get(a).v; aktif = a;
    bagli.forEach(({ v }) => { v.style.zIndex = v === yeni ? 3 : v.style.opacity === '1' ? 2 : 1; }); yeni.style.opacity = '1';
    const gizle = () => bagli.forEach(({ v }, ad) => { if (ad !== aktif) { v.style.opacity = ''; v.pause(); } });
    const son_ = () => { if (aktif === a) requestAnimationFrame(() => { if (aktif === a) gizle(); }); };
    if (yeni.requestVideoFrameCallback) yeni.requestVideoFrameCallback(son_);
    setTimeout(son_, 400);
  }
  /* Serbest konum: kaydırma çubuğu, yenileme, azaltılmış hareket. Tek arama sürer, bitince en güncel kareye gidilir. */
  async function ara() {
    if (!yuklendi || araniyor || oynuyor) return;
    const k = clamp(Math.round(cur), 0, KARE - 1); if (k === gosterilen) return;
    araniyor = true;
    try {
      const a = aktif && icerir(aktif, k) ? aktif : 'i' + Math.max(1, SINIR.findIndex(n => n >= k)), v = await bagla(a);
      if (!oynuyor) { await git_(v, zaman(a, k)); if (!oynuyor) { goster(a); gosterilen = k; } }
    } catch (e) { await bekle(300); }
    araniyor = false; if (!oynuyor) { if (Math.round(cur) !== gosterilen) ara(); else komsular(); }
  }
  /* Durunca: buradan ileri ve geri gidecek klipleri tam bu kareye getir, gerisini çözücüden bırak */
  let komsuZ = 0;
  function komsular() {
    clearTimeout(komsuZ);
    komsuZ = setTimeout(() => {
      if (oynuyor || araniyor || gecis || !yuklendi) return;
      const k = clamp(Math.round(cur), 0, KARE - 1), ist = [asagiAd(k), yukariAd(k)].filter(a => url[a] && icerir(a, k));
      [...bagli.keys()].forEach(a => { if (a !== aktif && !ist.includes(a)) coz(a); });
      ist.forEach(a => { if (a !== aktif) bagla(a).then(v => { if (!oynuyor && Math.round(cur) === k) return git_(v, zaman(a, k)); }).catch(() => {}); });
    }, 60);
  }

  let veriVar = false, sonKayma = 0;
  const acik = () => root.classList.contains('tur-acik');
  /* Ekranın gerçek piksel genişliğine göre tek boy: 1920 ya da 2560. İkisi de o ekran için tam nettir. */
  async function boy() {
    const px = Math.max(innerWidth, innerHeight * 16 / 9) * devicePixelRatio;
    if (px <= 2100 || (navigator.connection || {}).saveData) return 1920;
    try {
      const m = await navigator.mediaCapabilities.decodingInfo({ type: 'file', video: { contentType: 'video/mp4; codecs="avc1.640032"', width: 2560, height: 1440, bitrate: 16e6, framerate: 40 } });
      if (!m.supported || !m.smooth) return 1920;
    } catch (e) {}
    return 2560;
  }
  async function yukle() {
    if (basladi || !masaustu.matches) return; basladi = true; yaziYukle();
    const D = video.dataset;
    try {
      const yol = D.klip + await boy() + '-', al = a => indir(yol + a + '.mp4', 'video/mp4').then(x => { url[a] = x; });
      await Promise.all(['i1', 'i2', 'i3', 'i4'].map(al));
      await bagla('i1');
      veriVar = true; ac();
      for (const a of ['g1', 'g2', 'g3', 'g4']) await al(a).then(komsular, () => {});   // inmezse geri gidiş ileri klipten kare kare gelir
    } catch (e) {
      // Klipler inemedi: bölüm tamamlanmış evin fotoğrafı olarak kalır, sayfa normal kayar
      if (!veriVar) { root.classList.remove('tur-acik'); video.poster = D.foto; video.style.backgroundImage = 'none'; uyan(); }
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
      if (altinda) { oncekiY = scrollY + root.offsetHeight - once; sonY = oncekiY; scrollTo({ top: sonY, behavior: 'instant' }); }
      requestAnimationFrame(() => requestAnimationFrame(() => { de.style.overflowAnchor = ''; }));
      dispatchEvent(new Event('resize'));
    }
    yuklendi = true; root.classList.add('tur-hazir'); cur = hedef = olc() * (KARE - 1); ara(); uyan();
    if (elle && yon > 0 && performance.now() - sonKayma < 600) girdi(scrollY - 1, 1);   // tam o sırada bölüme giriyorsa ilk adım başlasın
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
      yzP = p;
      const n = yzHarf.length, gec = .07, pay = 1 - gec * (n - 1);      // harfler sırayla, üst üste binerek
      yzHarf.forEach((yollar, i) => {
        const e = ss(0, 1, (p - i * gec) / pay), o = (1 - e).toFixed(4);
        yollar.forEach(y => { y.style.strokeDashoffset = o; });
      });
    }
    const op = p > 0 ? 1 : 0;                                // çizim başlamadan katman hiç boyanmaz
    if (op !== yzO) { yzO = op; YZ.style.opacity = op.toFixed(3); YZ.style.visibility = op > 0 ? '' : 'hidden'; }
  }

  function olc() {
    const y = scrollY, t = root.getBoundingClientRect().top + y;
    const d = Math.max(1, space.offsetHeight - Math.max(1, stage.offsetHeight || innerHeight));
    if (y < t) root.classList.remove('is-exploded-pinned', 'is-exploded-pinned-end');
    else if (y <= t + d) { root.classList.add('is-exploded-pinned'); root.classList.remove('is-exploded-pinned-end'); }
    else { root.classList.remove('is-exploded-pinned'); root.classList.add('is-exploded-pinned-end'); }
    return clamp((y - t) / d, 0, 1);
  }

  function tick(now) {
    raf = 0;
    if (!yuklendi) { root.classList.remove('is-exploded-pinned', 'is-exploded-pinned-end'); if (acik()) olc(); return; }
    if (!masaustu.matches) { root.classList.remove('is-exploded-pinned', 'is-exploded-pinned-end'); return; }
    const dt = clamp((now - (son || now)) / 1000, .001, .1); son = now;
    hedef = olc() * (KARE - 1);
    const fark = hedef - cur;
    if (oynuyor) { if (oynayan) cur = clamp(kareOku(oynayan, bagli.get(oynayan).v), 0, KARE - 1); }
    else { if (sakin.matches || Math.abs(fark) < .01) cur = hedef; else cur += fark * (1 - Math.exp(-10.5 * dt)); ara(); }   // 30, 60, 144 Hz'de aynı süzülme
    const p = cur / (KARE - 1);
    if (PR) PR.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    if (PC) PC.textContent = String(Math.round(p * 100)).padStart(2, '0') + '%';
    if (FL) FL.textContent = pad(Math.round(cur) + 1) + ' / ' + KARE;
    root.classList.toggle('bg-yazi', cur < 42 || cur > 246);   // dev yazi gorunurken bolum basligi cekilir
    root.classList.toggle('tur-ilerledi', cur > 100);           // ice girince giris yazisi cekilir
    let i = 0; while (i < BOLUM.length - 1 && cur >= BOLUM[i + 1][0]) i++; evreYaz(i);
    yaziCiz();
    if (oynuyor || cur !== hedef) uyan(); else son = 0;
  }
  function uyan() { if (!raf) raf = requestAnimationFrame(tick); }

  /* Durunca net kare: videoda kamera hareket ederken çizilen kareler kayıttan bulanık. Kaydırma durunca
     sayfa, kameranın durduğu en yakın keskin kareye yumuşakça oturur; dış cephe kareleri zaten net. */
  // Optik akışla ölçüldü (hareket ≤ 1,6 px/kare = net): kamera içeride yalnızca salonda (126) ve mutfakta (181) durur;
  // 0–21, 27–66 ve 245–287 dış cephe kareleri zaten sakin. Arada (yemek dahil) kamera hep hareketli, net kare yok.
  const NET = [21, 27, 66, 126, 181, 245];
  const serbest = k => k <= 21 || (k >= 27 && k <= 66) || k >= 245;
  let dokundu = false, durT = 0, oturuyor = 0, sonY = -1, oncekiY = scrollY, yon = 0;
  // Kaydırılan yöndeki ilk net kare: aşağı inen ileri, yukarı çıkan geri gider; o yönde net kare kalmadıysa en yakını
  const yakinNet = k => {
    const yonde = NET.filter(n => yon > 0 ? n >= k : yon < 0 ? n <= k : true);
    return (yonde.length ? yonde : NET).reduce((a, b) => Math.abs(b - k) < Math.abs(a - k) ? b : a);
  };
  function otur() {
    if (!yuklendi || !masaustu.matches) return;
    const y = scrollY, t = root.getBoundingClientRect().top + y;
    const d = Math.max(1, space.offsetHeight - Math.max(1, stage.offsetHeight || innerHeight));
    if (y <= t || y >= t + d) return;                       // yalnızca sahne sabitken
    const k = (y - t) / d * (KARE - 1); if (serbest(k)) return;
    const hedefY = Math.round(t + yakinNet(k) / (KARE - 1) * d), bas = y, fark = hedefY - bas;
    if (Math.abs(fark) < 2) return;
    if (sakin.matches) { sonY = oncekiY = hedefY; scrollTo({ top: hedefY, behavior: 'instant' }); return; }
    const sure = clamp(Math.abs(fark) * 1.1, 380, 1100), t0 = performance.now();
    const adim = now => {
      const p = clamp((now - t0) / sure, 0, 1), e = 1 - Math.pow(1 - p, 3);   // ease-out: hızlı başlar, yumuşak oturur
      sonY = oncekiY = Math.round(bas + fark * e); scrollTo({ top: sonY, behavior: 'instant' });
      oturuyor = p < 1 ? requestAnimationFrame(adim) : 0;
    };
    oturuyor = requestAnimationFrame(adim);
  }
  function birak() { if (oturuyor) { cancelAnimationFrame(oturuyor); oturuyor = 0; } clearTimeout(durT); }
  addEventListener('scroll', () => {
    sonKayma = performance.now();
    if (Math.abs(scrollY - sonY) < 2) return;               // kendi oturma kaydırmamızın olayı
    sonY = -9;                                              // ziyaretçi durağa tam geri dönerse kendi kaydırmamız sanılmasın
    const dy = scrollY - oncekiY; if (Math.abs(dy) >= 1) yon = dokundu ? Math.sign(dy) : 0;   // tarayıcının yenilemede eski yere dönüşü yön sayılmaz
     oncekiY = scrollY;
    if (girdi(scrollY - dy, Math.sign(dy))) return;
    sonDurak = -1;
    birak(); durT = setTimeout(otur, 220);
  }, { passive: true });
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(o => addEventListener(o, () => { dokundu = true; birak(); }, { passive: true }));

  /* Duraktan durağa tur: sahne sabitken her kaydırma hareketi turu bir sonraki durağa kendiliğinden oynatır.
     Duraklar ölçülmüş net karelerdir: başlangıç, bina yazının önüne inip oturmuş (59; çatı duvara göre 58. karede durur, optik akışla ölçüldü), salon (126), mutfak (181), dış görünüm (287).
     İlk durakta yukarı, son durakta aşağı kaydırınca sayfa normal akar. Kaydırma çubuğu sürüklemesi serbest kalır. */
  const DURAK = [0, 59, 126, 181, KARE - 1];   // ekrandaki sayaçta 1, 60, 127, 182, 288
  // 0 bir ekran değil, giriş anıdır: aşağı inen ziyaretçi sahne sabitlendiği anda katların düşüşünü (0→59) izler,
  // yukarı çıkan 59'dan doğrudan bölümün dışına çıkar. Böylece tur dört ekrandır: bina, salon, mutfak, dış cephe.
  let kilitBitis = 0, dokY = null, sonTeker = 0;
  function bolge() {
    const y = scrollY, t = root.getBoundingClientRect().top + y;
    const d = Math.max(1, space.offsetHeight - Math.max(1, stage.offsetHeight || innerHeight));
    return { y, t, d, k: (y - t) / d * (KARE - 1) };
  }
  /* Üstteki kartlar menü çubuğunun altında kaybolduğu an: bölüm üst kenardan bu kadar aşağıdayken ilk adım başlar */
  const kartlar = document.querySelector('.quality-grid'), cubuk = document.querySelector('.site-nav');
  function esik() {
    if (!kartlar || !cubuk) return 0;
    return clamp(root.getBoundingClientRect().top - kartlar.getBoundingClientRect().bottom + cubuk.getBoundingClientRect().bottom, 0, innerHeight * .45);
  }
  /* Bölüme giriş: kartlar kaybolunca sayfa kendiliğinden sahneye oturur ve katlar düşmeye başlar (0→59). Alttan yukarı
     gelirken de aynısı: sahne yerine oturduğu an mutfağa geri gidilir, aynı görüntüde ikinci bir çevirme istenmez. Yalnızca ziyaretçi tekerlek, parmak ya da ok tuşlarıyla
     kaydırıyorsa: menüden başka bölüme giden, kaydırma çubuğunu çeken ya da End'e basan ziyaretçi durdurulmaz. */
  function girdi(oncekiYer, yonu) {
    if (!elle || !yonu || !yuklendi || !masaustu.matches || gecis) return false;
    const { y, t, d, k } = bolge();
    if (yonu > 0) {
      if (oncekiYer >= t - 1 || y < t - esik() || k >= DURAK[1] - .5) return false;
      birak(); cur = 0;
      if (sakin.matches) git(DURAK[1]); else gec(DURAK[1]);
      return true;
    }
    if (oncekiYer <= t + d + 1 || y > t + d + 1 || k <= DURAK[3] + .5) return false;
    birak(); cur = KARE - 1;
    if (sakin.matches) tut(DURAK[3], 380); else gec(DURAK[3]);
    return true;
  }
  // Sayfayı tam bir durağa oturt. Ölçü her seferinde yeniden alınır: pencere boyu değişse de durak kaymaz
  function git(k) { const { t, d } = bolge(); sonDurak = k; sonY = oncekiY = Math.round(t + k / (KARE - 1) * d); scrollTo({ top: sonY, behavior: 'instant' }); }
  // Tarayıcının sürmekte olan tekerlek kayması bitene kadar durakta tut
  function tut(k, ms) {
    const bitis = performance.now() + ms; oturt();
    function oturt() { git(k); if (performance.now() < bitis) gecis = requestAnimationFrame(oturt); else { gecis = 0; kilitBitis = performance.now() + 450; } }
    uyan();
  }
  function durakla(yonu) {                                  // true: hareket bizde; false: sayfa normal kaysın
    if (!yuklendi || !masaustu.matches) return false;
    if (gecis) return true;                                 // sahneye oturma da geçişin parçası
    const { y, t, d, k } = bolge();
    if (y < t - 2 || y > t + d + 2) return false;           // sahne sabit değil
    if ( performance.now() < kilitBitis) return true; // oynarken ve hemen sonrasında gelen tekerlek ataleti yutulur
    const hedefK = yonu > 0 ? DURAK.find(n => n > k + .5) : [...DURAK].reverse().find(n => n < k - .5);
    if (hedefK === undefined) return false;                 // son/ilk durak: bölümden çık
    birak();
    if (sakin.matches) { git(hedefK); kilitBitis = performance.now() + 500; return true; }
    gec(hedefK);
    return true;
  }
  /* Yedek geçiş (tarayıcı oynatmayı reddederse ya da ters klip henüz inmediyse): aynı net kliplerden kare kare gider. */
  function sar(hedefK) {
    const { y: bas, t, d, k } = bolge();
    const cikis = hedefK === 0 ? Math.round(innerHeight * .6) : 0;     // ilk duraktan yukarı: bölümün dışına kadar
    const fark = Math.round(t + hedefK / (KARE - 1) * d) - cikis - bas;
    const sure = clamp(Math.abs(hedefK - k) / 40, .9, 2.6) * 1000, t0 = performance.now();
    const adim = now => {
      const p = clamp((now - t0) / sure, 0, 1), e = p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;  // yumuşak başla, yumuşak dur
      sonY = oncekiY = Math.round(bas + fark * e); scrollTo({ top: sonY, behavior: 'instant' });
      if (p < 1) gecis = requestAnimationFrame(adim); else { gecis = 0; sonDurak = cikis ? -1 : hedefK; kilitBitis = performance.now() + 450; }
    };
    gecis = requestAnimationFrame(adim);
  }
  /* Geçiş: hazır bekleyen klip baştan sona oynar, sayfa konumu onu izler, son karede tam durağa oturulur. */
  let oynayan = '';
  function gec(hedefK) {
    const bas = clamp(Math.round(cur), 0, KARE - 1), asagi = hedefK > bas, a = asagi ? asagiAd(bas) : yukariAd(bas);
    if (!url[a]) { sar(hedefK); return; }
    const basY = scrollY, t0 = performance.now(), cikis = hedefK === 0;
    let v = null, sonF = -1, sonIlerleme = t0, sonKare = t0;
    const birakOynat = () => { cancelAnimationFrame(gecis); gecis = 0; oynuyor = false; oynayan = ''; if (v) v.pause(); };
    const vazgec = () => { if (!oynuyor) return; birakOynat(); gosterilen = -1; sar(hedefK); uyan(); };
    oynuyor = true;
    const izle = now => {
      gecis = requestAnimationFrame(izle);
      if (now - sonKare > 300) sonIlerleme = now;                        // sekme arkadaydı ya da tarayıcı meşguldü
      sonKare = now;
      const f = v ? clamp(kareOku(a, v), 0, KARE - 1) : bas;
      if (Math.abs(f - sonF) > .01) { sonF = f; sonIlerleme = now; }
      const { t, d } = bolge(), yer = t + f / (KARE - 1) * d, p = clamp((now - t0) / 600, 0, 1);
      if (v && (v.ended || (asagi ? f >= hedefK - .5 : f <= hedefK + .5))) {
        birakOynat(); cur = gosterilen = hedefK; kilitBitis = performance.now() + 450;
        if (cikis) { sonDurak = -1; sonY = oncekiY = Math.round(t - innerHeight * .6); scrollTo({ top: sonY, behavior: 'instant' }); } else git(hedefK);
        uyan(); komsular(); return;
      }
      if (now - sonIlerleme > 1500) { vazgec(); return; }
      if (v && v.paused && now - sonIlerleme > 120) v.play().catch(() => {});
      let y;
      if (cikis) { const q = (bas - f) / bas; y = basY + (t - innerHeight * .6 - basY) * q * q * (3 - 2 * q); }   // ilk duraktan yukarı: bölümün dışına kadar
      else y = yer + ((asagi ? Math.min(basY, yer) : Math.max(basY, yer)) - yer) * Math.pow(1 - p, 3);             // sahneye yumuşakça otur
      sonY = oncekiY = Math.round(y); scrollTo({ top: sonY, behavior: 'instant' });
    };
    gecis = requestAnimationFrame(izle); uyan();
    bagla(a).then(async e => {
      await git_(e, zaman(a, bas)); if (!oynuyor) return;
      const s = e.play(); goster(a); v = e; oynayan = a; if (s) await s;
    }).catch(e => { if (e.name !== 'AbortError') vazgec(); });
  }
  addEventListener('wheel', e => {
    if (e.ctrlKey || Math.abs(e.deltaY) < Math.abs(e.deltaX) || Math.abs(e.deltaY) < 2) return;
    elle = true;
    // Durağa varınca yalnızca önceki çevirmenin ataleti yutulur; tekerlek durup yeniden çevrildiyse bu yeni bir harekettir
    const simdi = performance.now(); if (simdi - sonTeker > 130 && simdi > kilitBitis - 330) kilitBitis = 0; sonTeker = simdi;
    if (durakla(Math.sign(e.deltaY))) e.preventDefault();
  }, { passive: false });
  addEventListener('keydown', e => {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName) || e.target.isContentEditable) return;
    const yonu = { ArrowDown: 1, PageDown: 1, ' ': e.shiftKey ? -1 : 1, ArrowUp: -1, PageUp: -1 }[e.key];
    if (e.key === ' ' && e.target.closest && e.target.closest('a,button,summary,[role=button]')) return;   // boşluk düğmeye basar
    elle = !!yonu;
    if (yonu && durakla(yonu)) e.preventDefault();
  });
  ['mousedown', 'click'].forEach(o => addEventListener(o, () => { elle = false; }, { capture: true, passive: true }));
  addEventListener('touchstart', e => { dokY = e.touches[0].clientY; }, { passive: true });
  addEventListener('touchmove', e => {
    elle = true;
    if (dokY === null) { if (gecis) e.preventDefault(); return; }   // geçiş sürerken parmak sayfayı kaydırmasın
    const dy = dokY - e.touches[0].clientY; if (Math.abs(dy) < 24) { const { y, t, d } = bolge(); if (y >= t - 2 && y <= t + d + 2 && yuklendi) e.preventDefault(); return; }
    if (durakla(Math.sign(dy))) { e.preventDefault(); dokY = null; }
  }, { passive: false });
  addEventListener('touchend', () => { dokY = null; }, { passive: true });

  addEventListener('scroll', uyan, { passive: true });
  addEventListener('resize', () => { if (sonDurak >= 0 && !gecis && masaustu.matches) git(sonDurak); uyan(); }, { passive: true });
  addEventListener('bg:languagechange', dilYaz);
  masaustu.addEventListener && masaustu.addEventListener('change', () => { yukle(); uyan(); });
  // Açılışın yazı tipleri iner inmez başlar: ilk ekranı yavaşlatmaz, ziyaretçi bölüme geldiğinde tur hazır olur
  // Önce yazılar, sonra giriş filmi iner; tur hattı onlarla paylaşmaz (en çok 10 sn bekler)
  const sehir = new Promise((r) => window.bgSehirIndi ? r() : addEventListener('bg-sehir-indi', r, { once: true }));
  Promise.race([Promise.all([window.bgYaziHazir, sehir]), bekle(10000)]).then(yukle, yukle);
  dilYaz(); uyan();
})();
