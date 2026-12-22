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

  /* Yükleme iki adımda: önce 1280px hafif kopya (~5 MB) iner ve tur hemen oynar; sonra 2560px keskin video
     arka planda iner ve aynı kareye gelince boşluk olmadan yerine geçer. Videolar bir kerede belleğe alınır:
     her yerde anında arama, sunucunun parça isteği desteğine bağlı kalmaz. */
  const blobAl = u => fetch(u).then(r => { if (!r.ok) throw Error(r.status); return r.blob(); }).then(b => URL.createObjectURL(b));
  function yukle() {
    if (basladi || !masaustu.matches) return; basladi = true;
    const hizli = video.dataset.srcHizli, net = video.dataset.src;
    const hazir = () => { yuklendi = true; root.classList.add('tur-hazir'); istenen = -1; araniyor = false; ara(); uyan(); };
    const kur = (u, sonra) => { video.addEventListener('loadeddata', sonra, { once: true }); video.src = u; video.load(); };
    blobAl(hizli || net)
      .then(u => kur(u, () => { hazir(); if (hizli) netYukle(net); }))
      .catch(() => { video.preload = 'auto'; kur(net, hazir); });
  }
  function netYukle(u) {
    blobAl(u).then(url => {
      const v2 = document.createElement('video');
      v2.className = video.className; v2.muted = true; v2.playsInline = true; v2.preload = 'auto';
      v2.setAttribute('disablepictureinpicture', ''); v2.style.opacity = '0';
      video.after(v2);
      v2.addEventListener('loadeddata', () => {
        const k = clamp(Math.round(cur), 0, KARE - 1);
        v2.addEventListener('seeked', () => {           // keskin video aynı karede: hafif kopyanın yerine geç
          const eski = video, eskiUrl = eski.src;
          v2.id = eski.id; v2.setAttribute('aria-label', eski.getAttribute('aria-label') || '');
          eski.remove(); v2.style.opacity = '';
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
    if (!yuklendi || araniyor) return;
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
    if (sakin.matches || Math.abs(fark) < .01) cur = hedef; else cur += fark * (1 - Math.exp(-10.5 * dt));   // 30, 60, 144 Hz'de aynı süzülme
    ara();
    const p = cur / (KARE - 1);
    if (PR) PR.style.transform = 'scaleX(' + p.toFixed(4) + ')';
    if (PC) PC.textContent = String(Math.round(p * 100)).padStart(2, '0') + '%';
    if (FL) FL.textContent = pad(Math.round(cur) + 1) + ' / ' + KARE;
    root.classList.toggle('bg-yazi', cur < 42 || cur > 246);   // dev yazi gorunurken bolum basligi cekilir
    root.classList.toggle('tur-ilerledi', cur > 100);           // ice girince giris yazisi cekilir
    let i = 0; while (i < BOLUM.length - 1 && cur >= BOLUM[i + 1][0]) i++; evreYaz(i);
    if (cur !== hedef) uyan(); else son = 0;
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
    birak(); durT = setTimeout(otur, 220);
  }, { passive: true });
  ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(o => addEventListener(o, birak, { passive: true }));

  new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { yukle(); uyan(); } }), { rootMargin: '1800px 0px' }).observe(root);
  addEventListener('scroll', uyan, { passive: true });
  addEventListener('resize', uyan, { passive: true });
  addEventListener('bg:languagechange', dilYaz);
  masaustu.addEventListener && masaustu.addEventListener('change', () => { yukle(); uyan(); });
  // Sayfa yüklenir yüklenmez indirmeye başla: ziyaretçi bölüme geldiğinde tur hazır olsun
  const erken = () => setTimeout(yukle, 200);
  if (document.readyState === 'complete') erken(); else addEventListener('load', erken, { once: true });
  dilYaz(); uyan();
})();
