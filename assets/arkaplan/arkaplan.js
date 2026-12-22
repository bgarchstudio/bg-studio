/* Arka plan filmleri. Video tumuyle bellege inmeden baslamaz: ortasinda donmaz.
   Ilk kare bekleme fotografiyla ayni ve hareketsizdir; gecis gorunmez. Ekran disinda durur.
   Dosyalar: <ad>-1920.mp4, <ad>-2560.mp4 (data-tek yoksa), varsa <ad>-mobil.mp4 (tools/arkaplan ile uretilir). */
(function () {
  'use strict';
  var bag = navigator.connection || {};
  var sade = matchMedia('(prefers-reduced-motion: reduce)').matches || bag.saveData || /(^|-)2g$/.test(bag.effectiveType || '');
  /* Villa turu indirmeye giris filmi bitince baslar (villa-tur.js). */
  function sira() { window.bgSehirIndi = true; dispatchEvent(new Event('bg-sehir-indi')); }
  if (sade) { sira(); return; }
  var telefon = matchMedia('(max-width: 768px)').matches;
  var bekle = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };

  /* Baglanti koparsa kaldigi yerden surer. */
  async function indir(u, oncelik) {
    var parca = [], var_ = 0;
    for (var d = 0; d < 6; d++) {
      var iptal = new AbortController(), bekci = 0;
      var kur = function () { clearTimeout(bekci); bekci = setTimeout(function () { iptal.abort(); }, 10000); };
      try {
        kur();
        var c = await fetch(u, { signal: iptal.signal, priority: oncelik, headers: var_ ? { Range: 'bytes=' + var_ + '-' } : {} });
        if (!c.ok) { if (c.status === 404) { clearTimeout(bekci); return null; } throw 0; }
        if (var_ && c.status !== 206) { parca = []; var_ = 0; }
        var o = c.body.getReader();
        for (;;) { var p = await o.read(); kur(); if (p.done) break; parca.push(p.value); var_ += p.value.length; }
        clearTimeout(bekci);
        return URL.createObjectURL(new Blob(parca, { type: 'video/mp4' }));
      } catch (e) { clearTimeout(bekci); await bekle(800 * (d + 1)); }
    }
    return null;
  }

  /* Kutuyu gercek piksellerle dolduracak boy; 2560 yalnizca cihaz akici cozebiliyorsa. */
  async function boy(v) {
    if (telefon) return v.hasAttribute('data-mobil') ? 'mobil' : '1920';
    if (v.hasAttribute('data-tek')) return '1920';   // kaynagi 2560 olmayan film
    var k = v.getBoundingClientRect();
    if (Math.max(k.width, k.height * 16 / 9) * (devicePixelRatio || 1) <= 2100) return '1920';
    try {
      var y = await navigator.mediaCapabilities.decodingInfo({ type: 'file', video: { contentType: 'video/mp4; codecs="avc1.640032"', width: 2560, height: 1440, bitrate: 6e6, framerate: 30 } });
      return y.supported && y.smooth ? '2560' : '1920';
    } catch (e) { return '1920'; }
  }

  function kur(v) {
    var kutu = v.closest('section, header') || v.parentElement;
    var ad = v.getAttribute('data-arkaplan'), gorunur = false, hazir = false, basladi = false;
    v.muted = v.defaultMuted = v.playsInline = v.loop = true;

    function oyna() {
      if (!hazir || !gorunur || document.hidden) return;
      var s = v.play(); if (s && s.catch) s.catch(function () {});
    }
    async function yukle() {
      if (basladi) return; basladi = true;
      var b = await boy(v);
      if (v.hasAttribute('data-foto')) v.poster = ad + '-' + b + '.webp';
      var u = await indir(ad + '-' + b + '.mp4', v.hasAttribute('data-ilk') ? 'high' : 'low');
      if (v.hasAttribute('data-ilk')) sira();
      v.addEventListener('error', function () { if (b !== '1920') { b = '1920'; v.src = ad + '-1920.mp4'; oyna(); } });
      v.preload = 'auto';
      v.src = u || ad + '-' + b + '.mp4';
      hazir = true; oyna();
    }
    v.addEventListener('playing', function () {
      v.classList.add('is-ready'); kutu.classList.add('video-ready');
    }, { once: true });
    /* Ekrandayken bizden habersiz durursa surdurur (en cok 5 kez). */
    var surdur = 5;
    v.addEventListener('pause', function () { if (gorunur && !document.hidden && surdur-- > 0) setTimeout(oyna, 300); });
    /* Tarayici kendiliginden oynatmayi reddederse ilk dokunusta baslar. */
    ['pointerdown', 'touchstart', 'keydown', 'wheel'].forEach(function (o) {
      addEventListener(o, function () { if (v.paused) oyna(); }, { passive: true });
    });
    document.addEventListener('visibilitychange', function () { if (document.hidden) v.pause(); else oyna(); });
    addEventListener('pageshow', oyna);
    new IntersectionObserver(function (e) {
      gorunur = e[e.length - 1].isIntersecting;
      if (gorunur) oyna(); else v.pause();
    }, { rootMargin: '80px 0px' }).observe(kutu);

    if (v.hasAttribute('data-ilk')) {
      var git = function () { setTimeout(yukle, telefon ? 2500 : 300); };
      if (document.readyState === 'complete') git(); else addEventListener('load', git, { once: true });
    } else {
      /* Bolume iki ekran kala indirmeye baslar; gelindiginde hazirdir. */
      var g = new IntersectionObserver(function (e) {
        if (e[e.length - 1].isIntersecting) { g.disconnect(); yukle(); }
      }, { rootMargin: '200% 0px' });
      g.observe(kutu);
    }
  }
  if ('IntersectionObserver' in window) document.querySelectorAll('video[data-arkaplan]').forEach(kur);
})();
