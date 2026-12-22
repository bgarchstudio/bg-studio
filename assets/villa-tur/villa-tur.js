/* Yapının Katmanları: villa turu videosu kaydırmayla oynar (Revak mantığı).
   Görüntü = f(kaydırma): kaydırma yalnızca hedefi verir, gösterilen kare ona ~0,4 sn'de süzülür.
   Video her karesi anahtar kare olacak biçimde kodlandı; her arama tek kare çözer, kare doğrudan
   tarayıcının video katmanında gösterilir (ana iş parçacığında doku yüklemesi yok). */
(() => {
  'use strict';
  const root = document.getElementById('exploded-architecture');
  let video = document.getElementById('villaTur');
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

  let yuklendi = false, basladi = false, cur = 0, hedef = 0, son = 0, raf = 0, istenen = -1, araniyor = false, evre = -1;
  let gecis = 0, sonDurak = -1;   // süren geçişin rAF'ı; sayfanın üstünde durduğu durak (yoksa -1)
  let oynuyor = false;   // ileri geçişlerde video kendi akışıyla, gerçek hızda oynar; kare = videonun anlık zamanı

  /* Yükleme iki adımda: önce 1280px hafif kopya (~5 MB) iner ve tur hemen oynar; sonra 2560px keskin video
     arka planda iner ve aynı kareye gelince boşluk olmadan yerine geçer. Videolar bir kerede belleğe alınır:
     her yerde anında arama, sunucunun parça isteği desteğine bağlı kalmaz. */
  const blobAl = u => fetch(u).then(r => { if (!r.ok) throw Error(r.status); return r.blob(); }).then(b => URL.createObjectURL(b));
  function yukle() {
    if (basladi || !masaustu.matches) return; basladi = true; yaziYukle();
    const hizli = video.dataset.srcHizli, net = video.dataset.src;
    const hazir = () => { yuklendi = true; root.classList.add('tur-hazir'); istenen = -1; araniyor = false; ara(); uyan(); };
    const kur = (u, sonra) => { video.addEventListener('loadeddata', sonra, { once: true }); video.src = u; video.load(); };
    blobAl(hizli || net)
      .then(u => kur(u, () => { hazir(); if (hizli) netZamani(net); }))
      .catch(() => { video.preload = 'auto'; kur(net, hazir); });
  }
  // Keskin video (~39 MB) ziyaretçi kaydırmaya başlayınca iner: sayfaya bakıp çıkan boşuna indirmez.
  // Veri tasarrufu açıksa, bağlantı yavaşsa ya da ekran 1280 pikselden darsa hafif kopya yeter.
  function netZamani(u) {
    const b = navigator.connection || {};
    if (b.saveData || /2g|3g/.test(b.effectiveType || '') || innerWidth * devicePixelRatio <= 1280) return;
    if (scrollY > 0) netYukle(u); else addEventListener('scroll', () => netYukle(u), { once: true, passive: true });
  }
  function netYukle(u) {
    blobAl(u).then(url => {
      const v2 = document.createElement('video');
      v2.className = video.className; v2.muted = true; v2.playsInline = true; v2.preload = 'auto';
      v2.setAttribute('disablepictureinpicture', ''); v2.style.opacity = '0';
      video.after(v2);
      v2.addEventListener('loadeddata', function gec() {
        if (gecis) { setTimeout(gec, 250); return; }     // geçiş sürerken değiştirme, durakta değiştir
        const k = clamp(Math.round(cur), 0, KARE - 1);
        v2.addEventListener('seeked', () => {           // keskin video aynı karede: hafif kopyanın yerine geç
          if (gecis || Math.round(cur) !== k) { setTimeout(gec, 250); return; }   // arama sürerken tur başlamış: sonraki durakta dene
          const eski = video, eskiUrl = eski.src;
          v2.id = eski.id; v2.setAttribute('aria-label', eski.getAttribute('aria-label') || '');
          eski.remove(); eski.removeAttribute('src'); eski.load();   // kaldırılan video kaynağını bıraksın, yoksa silinen adresi istemeye devam eder
          v2.style.opacity = '';
          video = v2; istenen = k; araniyor = false;
          v2.addEventListener('seeked', bulundu); ara();
          if (eskiUrl.startsWith('blob:')) URL.revokeObjectURL(eskiUrl);
        }, { once: true });
        v2.currentTime = (k + .5) / FPS;
      }, { once: true });
      v2.src = url; v2.load();
    }).catch(() => {});                                 // inmezse hafif kopyayla devam
  }
  // Aynı anda tek arama: biri bitince en güncel kareye gidilir, aramalar kuyrukta birikmez
  function bulundu() { araniyor = false; ara(); }
  video.addEventListener('seeked', bulundu);
  function ara() {
    if (!yuklendi || araniyor || oynuyor) return;     // oynarken arama yapma, akışı bozar
    const k = clamp(Math.round(cur), 0, KARE - 1); if (k === istenen) return;
    istenen = k; araniyor = true; video.currentTime = (k + .5) / FPS;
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
    if (!masaustu.matches) { root.classList.remove('is-exploded-pinned', 'is-exploded-pinned-end'); return; }
    const dt = clamp((now - (son || now)) / 1000, .001, .1); son = now;
    hedef = olc() * (KARE - 1);
    const fark = hedef - cur;
    if (oynuyor) cur = clamp(video.currentTime * FPS - .5, 0, KARE - 1);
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
  let durT = 0, oturuyor = 0, sonY = -1, oncekiY = scrollY, yon = 0;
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
    if (Math.abs(scrollY - sonY) < 2) return;               // kendi oturma kaydırmamızın olayı
    const dy = scrollY - oncekiY; if (Math.abs(dy) >= 1) yon = Math.sign(dy); oncekiY = scrollY;
    if (girdi(scrollY - dy, Math.sign(dy))) return;
    sonDurak = -1;
    birak(); durT = setTimeout(otur, 220);
  }, { passive: true });
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(o => addEventListener(o, birak, { passive: true }));

  /* Duraktan durağa tur: sahne sabitken her kaydırma hareketi turu bir sonraki durağa kendiliğinden oynatır.
     Duraklar ölçülmüş net karelerdir: başlangıç, bina yazının önüne inip oturmuş (59; çatı duvara göre 58. karede durur, optik akışla ölçüldü), salon (126), mutfak (181), dış görünüm (287).
     İlk durakta yukarı, son durakta aşağı kaydırınca sayfa normal akar. Kaydırma çubuğu sürüklemesi serbest kalır. */
  const DURAK = [0, 59, 126, 181, KARE - 1];   // ekrandaki sayaçta 1, 60, 127, 182, 288
  // 0 bir ekran değil, giriş anıdır: aşağı inen ziyaretçi sahne sabitlendiği anda katların düşüşünü (0→59) izler,
  // yukarı çıkan 59'dan doğrudan bölümün dışına çıkar. Böylece tur dört ekrandır: bina, salon, mutfak, dış cephe.
  let kilitBitis = 0, dokY = null;
  function bolge() {
    const y = scrollY, t = root.getBoundingClientRect().top + y;
    const d = Math.max(1, space.offsetHeight - Math.max(1, stage.offsetHeight || innerHeight));
    return { y, t, d, k: (y - t) / d * (KARE - 1) };
  }
  /* Bölüme giriş, iki yönde aynı: aşağı inerken sahne sabitlenince katlar düşmeye başlar (0→59), alttan yukarı
     gelirken önce son durakta (dış cephe) durulur. Yalnızca ziyaretçi tekerlek, parmak ya da ok tuşlarıyla
     kaydırıyorsa: menüden başka bölüme giden, kaydırma çubuğunu çeken ya da End'e basan ziyaretçi durdurulmaz. */
  let elle = false;
  function girdi(oncekiYer, yonu) {
    if (!elle || !yonu || !yuklendi || !masaustu.matches || gecis) return false;
    const { y, t, d, k } = bolge();
    if (yonu > 0) {
      if (oncekiYer >= t - 1 || y < t - 1 || k >= DURAK[1] - .5) return false;
      birak(); cur = 0;
      if (sakin.matches) git(DURAK[1]); else oynat(DURAK[1]);
      return true;
    }
    if (oncekiYer <= t + d + 1 || y > t + d + 1 || k <= DURAK[3] + .5) return false;
    birak(); tut(KARE - 1, 380); return true;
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
    const { y, t, d, k } = bolge();
    if (y < t - 2 || y > t + d + 2) return false;           // sahne sabit değil
    if (gecis || performance.now() < kilitBitis) return true; // oynarken ve hemen sonrasında gelen tekerlek ataleti yutulur
    const hedefK = yonu > 0 ? DURAK.find(n => n > k + .5) : [...DURAK].reverse().find(n => n < k - .5);
    if (hedefK === undefined) return false;                 // son/ilk durak: bölümden çık
    birak();
    if (sakin.matches) { git(hedefK); kilitBitis = performance.now() + 500; return true; }
    if (yonu > 0) oynat(hedefK); else sar(hedefK);
    return true;
  }
  /* Geri geçiş (ve oynatma reddedilirse ileri geçiş): kaydırma yumuşakça hedefe gider, kareler aramayla gelir (~1,7x hız). */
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
  /* İleri geçiş: video tarayıcının kendi çözücüsüyle gerçek hızda (24 kare/sn) oynar, kare atlamaz; mutfaktaki
     hareketler olduğu gibi görünür. Sayfa konumu videoyu izler; hedef karede durur ve tam o kareye oturur. */
  function oynat(hedefK) {
    const v = video, bas = clamp(Math.round(cur), 0, KARE - 1);
    let sonF = -1, sonIlerleme = performance.now();
    oynuyor = true; v.playbackRate = 1;
    const birakOynat = () => { cancelAnimationFrame(gecis); gecis = 0; oynuyor = false; istenen = -1; araniyor = false; v.pause(); };
    const izle = now => {
      const f = v.currentTime * FPS - .5;
      if (Math.abs(f - sonF) > .01) { sonF = f; sonIlerleme = now; }
      // Hedefe varıldı ya da video 2 sn'dir ilerlemiyor (çözücü takıldı, tarayıcı durdurdu): ziyaretçi kilitli kalmasın
      if (f >= hedefK - .5 || v.ended || now - sonIlerleme > 2000) {
        birakOynat(); cur = hedefK; ara(); git(hedefK); kilitBitis = performance.now() + 450; uyan(); return;
      }
      if (v.paused && now - sonIlerleme > 300) v.play().catch(() => {});
      const { t, d } = bolge();
      sonY = oncekiY = Math.round(t + clamp(f, 0, KARE - 1) / (KARE - 1) * d); scrollTo({ top: sonY, behavior: 'instant' });
      gecis = requestAnimationFrame(izle);
    };
    v.currentTime = (bas + .5) / FPS;
    const p = v.play();
    gecis = requestAnimationFrame(izle); uyan();
    if (p && p.catch) p.catch(e => { if (e.name === 'NotAllowedError' && oynuyor) { birakOynat(); sar(hedefK); } });   // otomatik oynatma kapalı: aramayla git
  }
  addEventListener('wheel', e => {
    if (e.ctrlKey || Math.abs(e.deltaY) < Math.abs(e.deltaX) || Math.abs(e.deltaY) < 2) return;
    elle = true;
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

  new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { yukle(); uyan(); } }), { rootMargin: '1800px 0px' }).observe(root);
  addEventListener('scroll', uyan, { passive: true });
  addEventListener('resize', () => { if (sonDurak >= 0 && !gecis && masaustu.matches) git(sonDurak); uyan(); }, { passive: true });
  addEventListener('bg:languagechange', dilYaz);
  masaustu.addEventListener && masaustu.addEventListener('change', () => { yukle(); uyan(); });
  // Sayfa yüklenir yüklenmez indirmeye başla: ziyaretçi bölüme geldiğinde tur hazır olsun
  const erken = () => setTimeout(yukle, 200);
  if (document.readyState === 'complete') erken(); else addEventListener('load', erken, { once: true });
  dilYaz(); uyan();
})();
