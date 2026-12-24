// English for the subpages. Built by _seo/ceviri.py into assets/dil/en.js, which
// is only downloaded once a visitor picks EN. The Turkish HTML stays the source:
// each text block is matched by a hash of its text with numbered inline tags.
(function () {
    var M = /*SOZLUK*/{};
    var d = document, root = d.documentElement, log = null;
    var INLINE = /^(A|B|STRONG|EM|I|SPAN|SMALL|BR|SUP|SUB|ABBR|TIME|MARK)$/, SKIP = /^(SCRIPT|STYLE|SVG|NOSCRIPT|VIDEO)$/i;
    var DATE = /© \d{4}|\d\d\.\d\d\.\d{4}/g;
    function norm(s) { return s.replace(/\s+/g, ' ').trim(); }
    function find(s) {
        var dates = [], h = 2166136261, i;
        s = norm(s).replace(DATE, function (m) { dates.push(m); return '¤'; });
        for (i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619);
        var t = M[(h >>> 0).toString(36)];
        return t && t.replace(/¤/g, function () { return dates.shift(); });
    }
    function simple(e) { return Array.prototype.every.call(e.children, function (x) { return INLINE.test(x.tagName) && simple(x); }); }
    function sign(e, els) {
        var s = '';
        e.childNodes.forEach(function (n) {
            if (n.nodeType === 3) s += n.data;
            else if (n.nodeType === 1) {
                var k = els.push(n);
                s += n.tagName === 'BR' ? '<' + k + '/>' : '<' + k + '>' + sign(n, els) + '</' + k + '>';
            }
        });
        return s;
    }
    function keep(n) { log.push(function (kids) { return function () { n.replaceChildren.apply(n, kids); }; }(Array.prototype.slice.call(n.childNodes))); }
    function block(e) {
        var els = [], t = find(sign(e, els)), at = [e], re = /<(\/?)(\d+)(\/?)>|[^<]+/g, m;
        if (!t) return;
        // The same nodes are kept, so links, observers and listeners stay attached.
        [e].concat(els).forEach(keep);
        [e].concat(els).forEach(function (n) { n.replaceChildren(); });
        while ((m = re.exec(t))) {
            if (!m[2]) at[at.length - 1].append(m[0]);
            else if (m[1]) at.pop();
            else { var n = els[m[2] - 1]; at[at.length - 1].append(n); if (!m[3]) at.push(n); }
        }
    }
    function walk(e) {
        if (SKIP.test(e.tagName)) return;
        var texts = Array.prototype.filter.call(e.childNodes, function (n) { return n.nodeType === 3 && norm(n.data); });
        if (texts.length && simple(e)) return block(e);
        texts.forEach(function (n) {
            var t = find(n.data), old = n.data;
            if (t) { log.push(function () { n.data = old; }); n.data = old.match(/^\s*/)[0] + t + old.match(/\s*$/)[0]; }
        });
        Array.prototype.slice.call(e.children).forEach(walk);
    }
    function attr(e, name, value) {
        var old = e.getAttribute(name);
        if (value && value !== old) { log.push(function () { e.setAttribute(name, old); }); e.setAttribute(name, value); }
    }
    window.bgEn = function (on) {
        if (on === !!log) return;
        if (!on) { var undo = log; log = null; while (undo.length) undo.pop()(); return; }
        log = [];
        var title = d.title; log.push(function () { d.title = title; }); d.title = find(title) || title;
        walk(d.body);
        d.querySelectorAll('[aria-label],[alt],[title],[placeholder]').forEach(function (e) {
            ['aria-label', 'alt', 'title', 'placeholder'].forEach(function (n) { var v = e.getAttribute(n); if (v) attr(e, n, find(v)); });
        });
        d.querySelectorAll('meta[name="description"]').forEach(function (e) { attr(e, 'content', find(e.content)); });
        d.querySelectorAll('a[href*="wa.me"][href*="text="]').forEach(function (e) {
            var p = e.getAttribute('href').split('text='), t = find(decodeURIComponent(p[1]));
            if (t) attr(e, 'href', p[0] + 'text=' + encodeURIComponent(t));
        });
    };
})();
