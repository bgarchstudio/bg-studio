/* Bölümler: Revak tekniklerinin sitedeki uygulamaları. Hepsi Hareket'in tek döngüsünde, kaydırmadan hesaplanır. */
(() => {
  const { clamp, lerp, sakin, ekle } = Hareket;

  /* #about: kurucu cümlesi okuma hızında kelime kelime aydınlanır (opaklık 0,22'den 1'e) */
  const cumle = document.querySelector('#about .studio-story-main');
  if (cumle && !sakin) {
    const metin = cumle.textContent.replace(/\s+/g, ' ').trim();
    cumle.textContent = '';
    const kelimeler = metin.split(' ').map((k, i) => {
      const s = document.createElement('span');
      s.className = 'kelime'; s.textContent = k;
      cumle.append(s, i < metin.split(' ').length - 1 ? ' ' : '');
      return s;
    });
    const son = kelimeler.map(() => -1);
    ekle(cumle, r => {
      const vh = innerHeight, p = (vh * .88 - r.top) / (r.height + vh * .3), n = kelimeler.length;
      kelimeler.forEach((k, i) => {
        const o = Math.round(lerp(.22, 1, clamp(p * n - i)) * 100) / 100;   // değişmeyen kelimeye yazılmaz
        if (o !== son[i]) { son[i] = o; k.style.opacity = o; }
      });
    });
  }
})();
