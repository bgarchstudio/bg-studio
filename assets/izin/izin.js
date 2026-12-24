/* Çerez izni ve ölçüm. Google Analytics yalnız "Kabul et"ten sonra indirilir; o ana kadar ne istek gider ne çerez yazılır.
   Bütün sayfalarda aynı dosya. Tercih tarayıcıda durur (bgstudio-izin), 12 ay sonra yeniden sorulur.
   Ölçülen olaylarda kişisel bilgi (ad, telefon, mesaj) gönderilmez. */
(function (w, d) {
  'use strict';
  var KIMLIK = 'G-QMPP71M8CN', ANAHTAR = 'bgstudio-izin', YIL = 365 * 864e5;
  var root = d.documentElement, kutu = null, donus = null, acildi = false;
  var YAZI = {
    tr: { ad: 'Çerez tercihi', bas: 'Ziyaret istatistiği tutabilir miyiz?', metin: 'Kabul ederseniz Google Analytics çalışır. Reddederseniz site aynı şekilde çalışır. Reklam çerezi kullanmıyoruz.',
      bag: 'Çerez Politikası', red: 'Reddet', kabul: 'Kabul et', acik: 'Şu anki tercihiniz: kabul edildi.', kapali: 'Şu anki tercihiniz: reddedildi.' },
    en: { ad: 'Cookie preference', bas: 'May we keep visit statistics?', metin: 'If you accept, Google Analytics runs. If you decline, the site works the same. We use no advertising cookies.',
      bag: 'Cookie Policy', red: 'Decline', kabul: 'Accept', acik: 'Your current choice: accepted.', kapali: 'Your current choice: declined.' }
  };
  function oku() {
    try { var v = JSON.parse(localStorage.getItem(ANAHTAR)); return v && Date.now() - v.t < YIL ? v : null; } catch (e) { return null; }
  }
  function izinli() { var v = oku(); return !!(v && v.a); }

  /* _ga çerezi 3d.bgstudio.com.tr ile ortaktır: orada izin verilmişse (başka bir _ga_ çerezi varsa) ona dokunulmaz */
  function cerezSil() {
    var adlar = d.cookie.split(';').map(function (c) { return c.trim().split('=')[0]; }), bizim = '_ga_' + KIMLIK.slice(2);
    var baska = adlar.some(function (a) { return a.indexOf('_ga_') === 0 && a !== bizim; });
    adlar.forEach(function (a) {
      if (a !== bizim && (a !== '_ga' || baska)) return;
      ['', ';domain=.' + location.hostname, ';domain=.bgstudio.com.tr'].forEach(function (alan) {
        d.cookie = a + '=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/' + alan;
      });
    });
  }
  function gtag() { w.dataLayer.push(arguments); }
  function baslat() {
    w['ga-disable-' + KIMLIK] = false;
    if (acildi) return;
    acildi = true;
    w.dataLayer = w.dataLayer || [];
    gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    gtag('js', new Date());
    gtag('config', KIMLIK, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = d.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + KIMLIK;
    d.head.appendChild(s);
  }
  /* İlk görünümle yarışmasın: sayfa yüklendikten sonra başlar */
  function sonra(is, ms) {
    var kur = function () { setTimeout(is, ms); };
    if (d.readyState === 'complete') kur(); else w.addEventListener('load', kur, { once: true });
  }
  function olay(ad, bilgi) { if (izinli()) { baslat(); gtag('event', ad, bilgi || {}); } }
  w.bgOlay = olay;

  function sec(kabul) {
    try { localStorage.setItem(ANAHTAR, JSON.stringify({ a: kabul ? 1 : 0, t: Date.now() })); } catch (e) {}
    if (kabul) baslat(); else { w['ga-disable-' + KIMLIK] = true; cerezSil(); }
    kapat();
  }

  var CSS = '.izin{position:fixed;z-index:10030;left:24px;right:106px;bottom:24px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:0 36px;align-items:center;padding:16px 16px 16px 24px;background:#0b0b0b;border:1px solid rgba(198,168,124,.34);color:#fff;opacity:0;visibility:hidden;transform:translateY(12px);transition:opacity .2s ease,transform .26s cubic-bezier(.23,1,.32,1),visibility .26s}' +
    '.izin.acik{opacity:1;visibility:visible;transform:none;transition:opacity .2s ease,transform .26s cubic-bezier(.23,1,.32,1),visibility 0s}' +
    '.izin:focus{outline:none}' +
    '.izin-bas{display:block;margin:0 0 3px;font:500 1.4rem/1.2 "Cormorant Garamond",Georgia,serif;letter-spacing:0;text-transform:none;color:#fff}' +
    '.izin p{margin:0;font:400 13.5px/1.55 Inter,system-ui,sans-serif;letter-spacing:0;color:rgba(255,255,255,.74);text-wrap:pretty}' +
    '.izin .izin-durum{color:#d7ba91}.izin-durum:empty{display:none}' +
    '.izin a{padding:10px 0;color:#d7ba91;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;white-space:nowrap}' +
    '.izin-dugmeler{display:grid;grid-template-columns:1fr 1fr;gap:10px}' +
    '.izin-dugmeler button{min-width:132px;min-height:48px;margin:0;padding:0 14px;border:1px solid rgba(198,168,124,.6);border-radius:0;background:transparent;color:#fff;font:700 12.5px/1 "Space Grotesk",system-ui,sans-serif;letter-spacing:1.2px;text-transform:uppercase;cursor:pointer;transition:background-color .18s ease,border-color .18s ease,transform .16s cubic-bezier(.23,1,.32,1)}' +
    '.izin-dugmeler button:active{transform:scale(.97)}' +
    '@media(hover:hover) and (pointer:fine){.izin-dugmeler button:hover{background:rgba(198,168,124,.14);border-color:#c6a87c}}' +
    '.izin button:focus-visible,.izin a:focus-visible{outline:2px solid #c6a87c;outline-offset:3px}' +
    '@media(max-width:768px){.izin{left:10px;right:10px;bottom:calc(92px + env(safe-area-inset-bottom));display:block;padding:14px 16px 16px;border-radius:20px;max-height:calc(100vh - 180px);max-height:calc(100dvh - 180px);overflow:auto}.izin-bas{font-size:1.3rem}.izin p{font-size:13px;line-height:1.5}.izin-dugmeler{margin-top:12px}.izin-dugmeler button{min-width:0;border-radius:14px}}' +
    'body.whatsapp-chat-open .izin{opacity:0;visibility:hidden}' +
    '@media(prefers-reduced-motion:reduce){.izin{transform:none;transition:opacity .2s ease,visibility .2s}.izin.acik{transition:opacity .2s ease,visibility 0s}}';

  function dil() { return root.lang === 'en' ? 'en' : 'tr'; }
  function yaz() {
    if (!kutu) return;
    var y = YAZI[dil()], v = oku(), q = function (s) { return kutu.querySelector(s); };
    kutu.setAttribute('aria-label', y.ad);
    q('.izin-bas').textContent = y.bas; q('.izin-metin').textContent = y.metin + ' '; q('a').textContent = y.bag;
    q('.izin-durum').textContent = v ? (v.a ? y.acik : y.kapali) : '';
    q('[data-red]').textContent = y.red; q('[data-kabul]').textContent = y.kabul;
  }
  function kur() {
    if (kutu) return;
    var st = d.createElement('style'); st.id = 'izin-stil'; st.textContent = CSS; d.head.appendChild(st);
    kutu = d.createElement('div');
    kutu.className = 'izin'; kutu.tabIndex = -1; kutu.setAttribute('role', 'region');
    kutu.innerHTML = '<div><strong class="izin-bas"></strong><p><span class="izin-metin"></span><a href="/cerez-politikasi/"></a></p><p class="izin-durum"></p></div>' +
      '<div class="izin-dugmeler"><button type="button" data-red></button><button type="button" data-kabul></button></div>';
    d.body.appendChild(kutu);
    kutu.querySelector('[data-red]').addEventListener('click', function () { sec(false); });
    kutu.querySelector('[data-kabul]').addEventListener('click', function () { sec(true); });
    kutu.addEventListener('keydown', function (e) { if (e.key === 'Escape' && oku()) kapat(); });
    new MutationObserver(yaz).observe(root, { attributes: true, attributeFilter: ['lang'] });
  }
  function ac(elle) {
    kur(); yaz(); void kutu.offsetWidth; kutu.classList.add('acik');
    if (elle) { donus = elle; kutu.focus({ preventScroll: true }); }
  }
  function kapat() {
    if (!kutu) return;
    var icinde = kutu.contains(d.activeElement); kutu.classList.remove('acik');
    if (icinde && donus) donus.focus({ preventScroll: true });
    donus = null;
  }

  function yer(e) {
    return e.closest('.project-card') ? 'proje karti' : e.closest('.mobile-contact-bar') ? 'alt cubuk' : e.closest('.whatsapp-widget') ? 'whatsapp dugmesi' :
      e.closest('footer') ? 'alt bilgi' : e.closest('#contact,.lp-contact') ? 'iletisim' : 'sayfa';
  }
  d.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('a[href],[data-izin-ac]');
    if (!t) return;
    if (t.hasAttribute('data-izin-ac')) { e.preventDefault(); ac(t); return; }
    var h = t.getAttribute('href');
    if (h.indexOf('wa.me/') > -1) olay('whatsapp_click', { yer: yer(t) });
    else if (h.indexOf('tel:') === 0) olay('phone_click', { yer: yer(t) });
    else if (h.indexOf('mailto:') === 0) olay('email_click', { yer: yer(t) });
  }, true);

  if (izinli()) sonra(function () { if (izinli()) baslat(); }, 2500); else cerezSil();
  /* Telefonda ilk ekranın düğmelerini örtmemek için ancak aşağı inilince sorulur; o ana kadar zaten ölçüm yoktur */
  if (!oku()) sonra(function () {
    if (!w.matchMedia('(max-width: 768px)').matches) { if (!oku()) ac(); return; }
    var bak = function () { if (w.scrollY < w.innerHeight * .6) return; w.removeEventListener('scroll', bak); if (!oku()) ac(); };
    w.addEventListener('scroll', bak, { passive: true }); bak();
  }, 1500);
})(window, document);
