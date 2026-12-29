/* Bölümler: Revak tekniklerinin sitedeki uygulamaları. Hepsi Hareket'in tek döngüsünde, kaydırmadan hesaplanır. */
(() => {
  const { clamp, lerp, sakin, sabitOran, ekle } = Hareket;

  /* #about: kurucu cümlesi okuma hızında kelime kelime aydınlanır (opaklık 0,22'den 1'e) */
  const cumle = document.querySelector('#about .studio-story-main');
  if (cumle && !sakin) {
    let metin = cumle.textContent.replace(/\s+/g, ' ').trim(), kelimeler, son;
    const bol = () => {
      cumle.textContent = '';
      kelimeler = metin.split(' ').map((k, i) => {
        const s = document.createElement('span');
        s.className = 'kelime'; s.textContent = k;
        cumle.append(...(i ? [' ', s] : [s]));
        return s;
      });
      son = kelimeler.map(() => -1);
    };
    bol();
    // Sözlük bütün cümleyi tanır, tek tek kelimeleri değil: dil değişince cümle yeniden bölünür.
    addEventListener('bg:languagechange', () => {
      const yeni = window.bgTranslateString ? window.bgTranslateString(metin) : metin;
      if (yeni !== metin) { metin = yeni; bol(); dispatchEvent(new Event('scroll')); }
    });
    ekle(cumle, r => {
      const vh = innerHeight, p = (vh * .88 - r.top) / (r.height + vh * .3), n = kelimeler.length;
      kelimeler.forEach((k, i) => {
        const o = Math.round(lerp(.22, 1, clamp(p * n - i)) * 100) / 100;   // değişmeyen kelimeye yazılmaz
        if (o !== son[i]) { son[i] = o; k.style.opacity = o; }
      });
    });
  }

  /* #process: kat planı kaydırdıkça kendini çizer. Dört çizim katmanı dört adıma denk gelir
     (zemin ızgarası, duvarlar, iç düzen ve peyzaj, ölçüler). Plan verisi Revak'tan. */
  const surec = document.getElementById('process');
  const yan = surec && surec.querySelector('.process-editorial-sticky');
  if (surec && yan) {
    const box = (x, y, w, h, c = '') => [`M${x} ${y}h${w}v${h}h${-w}z`, c];
    const ring = (x, y, r, c = '') => [`M${x - r} ${y}a${r} ${r} 0 1 1 ${2 * r} 0a${r} ${r} 0 1 1 ${-2 * r} 0`, c];
    const cols = [...Array(8)].map((_, i) => 110 + i * 500 / 7);
    const plan = [
      [...cols.map(x => [`M${x} 40V540`, 't']), ['M50 150H670', 't'], ['M50 330H670', 't'], ['M50 385H670', 't'], ['M20 90C160 20 420 70 700 30', 't'], ['M20 590C220 540 500 600 700 550', 't']],
      [['M110 385V150H610V385', 'w'], ...cols.map(x => box(x - 7, 378, 14, 14, 'w')), ['M420 150V262', 'w'], ['M285 150V232', 'w'], ['M110 330H610M110 334H610', ''], ...cols.slice(0, 7).map(x => [`M${x + 7} 385A28.7 28.7 0 0 1 ${x + 64.4} 385`, 't'])],
      [box(140, 165, 100, 32), box(120, 210, 30, 66), ring(192, 240, 20), box(305, 220, 84, 34), ...[318, 347, 376].flatMap(x => [ring(x, 208, 7), ring(x, 266, 7)]), box(470, 225, 105, 26), box(435, 158, 160, 18), box(150, 445, 300, 86, 'h'), ['M165 470q14-8 28 0t28 0M250 500q14-8 28 0t28 0M350 468q14-8 28 0t28 0', 'h'], box(60, 415, 600, 140), ring(585, 485, 34, 'h'), ring(585, 485, 22, 'h'), ring(585, 485, 4), ring(52, 250, 22, 'h'), ring(48, 310, 18, 'h'), ring(668, 200, 24, 'h')],
      [['M110 112H610M110 104V120M610 104V120', ''], ['M420 132H610M420 126V138M285 132H420M285 126V138M110 132H285', ''], ['M32 150V385M24 150H40M24 385H40', ''], ...[...Array(11)].map((_, i) => [`M${118 + i * 45} 372l26-34`, 't']), ['M640 100L640 60M632 72L640 58L648 72', '']]
    ];
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'surec-plan'); svg.setAttribute('viewBox', '0 0 720 600');
    svg.setAttribute('preserveAspectRatio', 'xMinYMax meet'); svg.setAttribute('aria-hidden', 'true'); svg.setAttribute('focusable', 'false');
    svg.innerHTML = plan.map(g => `<g>${g.map(([d, c]) => `<path pathLength="1" class="${c}" d="${d}"/>`).join('')}</g>`).join('');
    yan.prepend(svg);
    const katman = [...svg.querySelectorAll('g')].map(g => [...g.querySelectorAll('path')]);
    const son = katman.map(g => g.map(() => -1));
    const ciz = p => katman.forEach((g, i) => {
      const kp = sakin ? 1 : clamp(p * katman.length - i + .35), n = g.length;   // her adımın diliminde çizilir, biraz önce başlar
      g.forEach((e, j) => {
        const q = Math.round(clamp(kp * 1.6 - j / n * .6) * 1000) / 1000;
        if (q === son[i][j]) return; son[i][j] = q;
        e.style.strokeDashoffset = 1 - q; e.style.visibility = q ? 'visible' : 'hidden';
      });
    });
    const masaustu = matchMedia('(min-width: 1100px) and (min-height: 760px)');   // bölüm yalnızca burada sabitlenir
    ciz(0);
    // Plan başlıkla yan metin arasındaki boşluğa sığar; boşluk dar ekranda azsa hiç gösterilmez
    const bas = surec.querySelector('.process-editorial-head'); let olcu = false;
    addEventListener('resize', () => { olcu = false; }, { passive: true });
    ekle(surec, r => {
      if (!masaustu.matches) return;
      if (!olcu) {
        olcu = true;
        const bosluk = yan.getBoundingClientRect().top - bas.getBoundingClientRect().bottom - 36 - 40;
        svg.style.height = Math.min(300, Math.max(0, bosluk)) + 'px';
        svg.style.display = bosluk < 140 ? 'none' : '';
      }
      ciz(sabitOran(r));
    });
  }

  /* Başlıklar: harfler dardan genişe açılarak yerine oturur, bir kez, 22 ms arayla.
     Sitenin span/b kuralları tutmasın diye kendi etiketleri kullanılır. Harfler yalnızca açılış boyunca ayrı durur; bitince başlık düz metne döner, dil düğmesi onu yine çevirir. */
  if (!sakin && 'IntersectionObserver' in window) {
    const ayir = h => {
      const dugumler = []; const w = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) if (w.currentNode.nodeValue.trim()) dugumler.push(w.currentNode);
      const metin = dugumler.map(d => d.nodeValue).join(' ').replace(/\s+/g, ' ').trim();   // <br> ile bölünen kelimeler bitişmesin
      let n = 0;
      dugumler.forEach(d => {
        const kap = document.createElement('harf-k'); kap.dataset.asil = d.nodeValue; kap.setAttribute('aria-hidden', 'true');
        d.nodeValue.split(/(\s+)/).forEach(k => {
          if (!k.trim()) { if (k) kap.append(' '); return; }
          const s = document.createElement('harf-s');
          for (const c of k) { const b = document.createElement('harf-b'); b.textContent = c; b.style.setProperty('--i', n++); s.append(b); }
          kap.append(s);
        });
        d.replaceWith(kap);
      });
      h.setAttribute('aria-label', metin); h.dataset.harf = n;
    };
    const birlestir = h => {
      h.querySelectorAll('harf-k').forEach(k => k.replaceWith(document.createTextNode(window.bgTranslateString ? window.bgTranslateString(k.dataset.asil) : k.dataset.asil)));
      h.removeAttribute('aria-label'); h.classList.remove('harf', 'harf-ac');
    };
    const bekleyen = new Set();
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      const h = e.target; io.unobserve(h); bekleyen.delete(h);
      h.classList.add('harf-ac');
      setTimeout(() => birlestir(h), (+h.dataset.harf || 0) * 22 + 1150);
    }), { rootMargin: '0px 0px -12% 0px' });
    const basliklar = [...document.querySelectorAll('main h2, body > section h2, section h2')].map(h => [h, h.getBoundingClientRect().top]);   // önce hepsini oku, sonra böl
    basliklar.forEach(([h, ust]) => {
      if (h.closest('#exploded-architecture, footer') || h.querySelector('[data-contact-tr]') || ust < innerHeight) return;
      if (bekleyen.has(h)) return;
      ayir(h); h.classList.add('harf'); bekleyen.add(h); io.observe(h);
    });
    // Dil değişince henüz açılmamış başlıklar yeni dilde yeniden kurulur
    addEventListener('bg:languagechange', () => bekleyen.forEach(h => { birlestir(h); ayir(h); h.classList.add('harf'); }));
  }
})();
