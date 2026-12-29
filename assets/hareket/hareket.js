/* Akıcılık çekirdeği (Revak'tan): tek döngü, zamana bağlı izleme, yay fiziği. Kütüphane gerekmez. */
window.Hareket = (() => {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, t) => a + (b - a) * t;
  const step = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };   // a ile b arasında 0'dan 1'e yumuşak geçiş
  const sakin = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isler = []; let once = 0, sn = .016, uyku = false;
  const ease = k => 1 - Math.exp(-sn * k);                // 30, 60, 144 Hz ekranda aynı süzülme

  // Hedefi yumuşakça izleyen sayı. k: 10 çevik, 4 ağır. atla: fark bundan büyükse süzülmez, doğrudan oraya gider
  const izle = (k, atla = Infinity) => { let v = null; return h => { const f = v === null ? 0 : Math.abs(h - v); return v = v === null || sakin || f < 1e-4 || f > atla ? h : v + (h - v) * ease(k); }; };

  // Yay: hedefe giderken hız kazanır, hafifçe taşar, oturur. Kısa adımlarla hesaplanır, yavaş karede patlamaz
  const yay = (sertlik = 62, sonum = 10.5) => { const y = { x: 0, v: 0, git(h) {
    if (sakin) { y.x = h; y.v = 0; return y; }
    const n = Math.ceil(sn / .017), d = sn / n;
    for (let i = 0; i < n; i++) { y.v += ((h - y.x) * sertlik - y.v * sonum) * d; y.x += y.v * d; } return y; } }; return y; };

  const gorunur = r => r.bottom > -50 && r.top < innerHeight + 50;
  const sabitOran = r => clamp(-r.top / (r.height - innerHeight));     // içi ekrana yapışan uzun bölüm: 0..1

  // Bütün sayfanın tek döngüsü. Ekranda olmayan bölüm hesaplanmaz; hiçbiri ekranda değilse döngü uyur, kaydırınca uyanır
  const ekle = (el, f) => { isler.push([el, f]); uyan(); };
  const tik = t => {
    if (document.visibilityState === 'visible') {
      sn = once ? clamp((t - once) / 1000, .001, .4) : .016; once = t;
      const r = isler.map(([el]) => el.getBoundingClientRect());       // önce hepsini oku, sonra yaz: sayfa takılmaz
      let ekranda = false;
      isler.forEach(([, f], i) => { if (gorunur(r[i])) { ekranda = true; f(r[i], t, sn); } });
      if (!ekranda) { uyku = true; return; }
    }
    requestAnimationFrame(tik);
  };
  const uyan = () => { if (uyku) { uyku = false; once = 0; requestAnimationFrame(tik); } };
  addEventListener('scroll', uyan, { passive: true });
  addEventListener('resize', uyan, { passive: true });
  if ('ResizeObserver' in window) new ResizeObserver(uyan).observe(document.body);   // içerik açılıp kapanınca bölüm kaydırmadan da ekrana girebilir
  requestAnimationFrame(tik);
  return { clamp, lerp, step, sakin, izle, yay, sabitOran, ekle };
})();
