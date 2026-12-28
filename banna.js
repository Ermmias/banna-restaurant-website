/* Banna Restaurant & Bar — static site runtime.
   Small vanilla helpers: language switch, dish filters, photo lightbox, stat counters.
   No frameworks, no CDN dependencies. */
(function () {
  var FULL_MENU = 'https://banna-restaurant.cloveronline.com/menu/all';

  /* Apps Script web app that logs orders and ad clicks to the Google Sheet.
     Paste the deployed /exec URL here — it is the only place it appears.
     See /orders-sheet/README.md. */
  window.BANNA_GAS_URL = window.BANNA_GAS_URL || 'GAS_WEBAPP_URL_PLACEHOLDER';

  /* ---------- Clover online payment ----------
     KEY and MID are public by design: the key only lets Clover's iframe accept a
     card, and the MID is on every receipt. The PRIVATE token is not here and must
     never be — it lives only in the Worker's secret store (see /api/README.md).
     ORDER_API stays empty until the Worker is deployed; while it is empty the cart
     shows the call-to-order button instead of a card form that could not charge. */
  window.BANNA_CLOVER_KEY = window.BANNA_CLOVER_KEY || '69bf1c479ca5807f655b44410ee63081';
  /* Clover's API merchant id (dashboard URL, after /m/) — NOT the billing MID
     shown on the Business information page. The two are different values and the
     API rejects the billing one with 401. */
  window.BANNA_CLOVER_MID = window.BANNA_CLOVER_MID || 'NABWHEFRJNFQ1';
  window.BANNA_ORDER_API  = window.BANNA_ORDER_API  || 'https://banna-order.ermmiastec.workers.dev';

  /* Live Clover prices: one /prices request per page, shared with the cart.
     Static HTML prices stay on screen if the Worker is offline or CORS blocks. */
  if (!window.BannaPrices) {
    window.BannaPrices = (function () {
      var ALIASES = {
        'injera (regular)': 'Injera',
        'injera (teff)': 'Teff Injera',
        'gomen': 'Gomen - Side Order',
        'salad': 'Salad - Side Order',
        'rice': 'Rice - Side Order',
        'defen misir': 'Defen Misir - Side Order',
        'atter': 'Atter - Side Order',
        'cabbage': 'Cabbage - Side Order',
        'fosolia': 'Fosolia - Side Order',
        'traditional coffee': 'Coffee',
        'traditional tea': 'Tea',
        'traditional eritrean/ethiopian coffee': 'Coffee',
        'traditional eritrean/ethiopian tea': 'Tea',
        'classic cappuccino': 'Cappuccino',
        'cafe latte': 'Creamy Café Latte',
        'café latte': 'Creamy Café Latte',
        'korent herbal tea': 'Tea Korent',
        'shakiato': 'Shakiato (Espresso & Spiced Tea Fusion)',
        'coke': 'Coke (Glass Bottle)',
        'topo chico': 'Topo Chico - Glass Bottle',
        'topo chico (glass bottle)': 'Topo Chico - Glass Bottle',
        'sparkling mineral water (large)': 'Sparkling Water - Big Bottle',
        'sparkling mineral water (small)': 'Sparkling Water -  Small Bottle',
        'macaroni pasta': 'Macaroni Sauces'
      };
      function norm(s) { return String(s || '').replace(/\s+/g, ' ').trim().toLowerCase(); }
      function format(n) {
        var v = typeof n === 'number' ? n : parseFloat(String(n || '').replace(/[^0-9.]/g, ''));
        return isFinite(v) && v > 0 ? '$' + v.toFixed(2) : '';
      }
      var promise = null, catalog = null, index = null;
      function buildIndex(items) {
        var idx = {};
        Object.keys(items || {}).forEach(function (k) { idx[norm(k)] = { name: k, price: items[k] }; });
        return idx;
      }
      function lookup(name) {
        if (!catalog || name == null || name === '') return null;
        if (catalog[name] != null) return Number(catalog[name]);
        var hit = index && index[norm(name)];
        if (hit) return Number(hit.price);
        var mapped = ALIASES[norm(name)];
        if (!mapped) return null;
        if (catalog[mapped] != null) return Number(catalog[mapped]);
        hit = index && index[norm(mapped)];
        return hit ? Number(hit.price) : null;
      }
      function resolveName(name) {
        if (!name) return '';
        if (catalog && catalog[name] != null) return name;
        var hit = index && index[norm(name)];
        if (hit) return hit.name;
        return ALIASES[norm(name)] || name;
      }
      function load() {
        if (promise) return promise;
        var api = String(window.BANNA_ORDER_API || 'https://banna-order.ermmiastec.workers.dev').replace(/\/$/, '');
        promise = fetch(api + '/prices', { credentials: 'omit' })
          .then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
          .then(function (d) {
            var items = d && d.items;
            if (!items || typeof items !== 'object') throw new Error('empty prices');
            catalog = items;
            index = buildIndex(items);
            window.BannaPrices.catalog = catalog;
            try { document.dispatchEvent(new CustomEvent('banna-prices', { detail: catalog })); } catch (e) {}
            return catalog;
          })
          .catch(function () { catalog = null; return null; });
        return promise;
      }
      return { load: load, lookup: lookup, resolveName: resolveName, format: format, norm: norm, catalog: null };
    })();
  }

  function dishPrice(p) {
    var n = parseFloat(String(p || '').replace(/[^0-9.]/g, ''));
    return isFinite(n) && n > 0 ? n : 0;
  }
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- language ---------- */
  (function () {
    var node = document.getElementById('i18n');
    var btns = $$('[data-setlang]');
    if (!btns.length) return;
    var dict = {};
    try { dict = node ? JSON.parse(node.textContent) : {}; } catch (e) {}
    var spans = $$('[data-t]');
    var base = {};
    spans.forEach(function (el) { base[el.getAttribute('data-t')] = el.textContent; });

    function apply(lang) {
      var table = lang === 'en' ? null : dict[lang];
      spans.forEach(function (el) {
        var k = el.getAttribute('data-t');
        el.textContent = table && table[k] != null ? table[k] : base[k];
      });
      btns.forEach(function (b) {
        if (b.getAttribute('data-setlang') === lang) b.setAttribute('data-lang-active', 'true');
        else b.removeAttribute('data-lang-active');
      });
      document.documentElement.lang = lang === 'am' ? 'am' : lang === 'ti' ? 'ti' : lang;
      try { localStorage.setItem('banna-lang', lang); } catch (e) {}
    }

    btns.forEach(function (b) {
      b.addEventListener('click', function () { apply(b.getAttribute('data-setlang')); });
    });

    var saved = null;
    try { saved = localStorage.getItem('banna-lang'); } catch (e) {}
    if (saved && saved !== 'en' && dict[saved]) apply(saved);
  })();

  /* ---------- dish filters ---------- */
  (function () {
    var bar = $('.dish-filters');
    if (!bar) return;
    var btns = $$('button[data-cat]', bar);
    var cards = $$('.dish-card[data-cat]');
    var countNode = null;
    (function () {
      var walker = document.createTreeWalker(bar.parentNode || document.body, NodeFilter.SHOW_TEXT);
      var n;
      while ((n = walker.nextNode())) {
        if (/^\s*\d+\s+dish(es)?\s+shown/.test(n.nodeValue)) { countNode = n; break; }
      }
    })();
    if (!btns.length || !cards.length) return;

    function show(cat, btn) {
      var n = 0;
      cards.forEach(function (c) {
        var on = cat === 'all' || c.getAttribute('data-cat') === cat;
        c.hidden = !on;
        c.style.display = on ? '' : 'none';
        if (on) n++;
      });
      btns.forEach(function (b) { b.classList.toggle('filter-on', b === btn); });
      if (countNode) countNode.nodeValue = countNode.nodeValue.replace(/^\s*\d+\s+dish(es)?\s+shown/, n + (n === 1 ? ' dish' : ' dishes') + ' shown');
    }

    btns.forEach(function (b) {
      b.addEventListener('click', function () { show(b.getAttribute('data-cat'), b); });
    });
    if (btns[0]) btns[0].classList.add('filter-on');
  })();

  /* ---------- photo lightbox ---------- */
  (function () {
    var triggers = $$('[data-zoom]');
    if (!triggers.length) return;
    var box = null;

    function close() {
      if (!box) return;
      box.remove();
      box = null;
      document.body.style.overflow = '';
      document.removeEventListener('keydown', onKey);
    }
    function onKey(e) { if (e.key === 'Escape') close(); }

    function open(d) {
      close();
      box = document.createElement('div');
      box.id = 'banna-lightbox';
      box.setAttribute('role', 'dialog');
      box.setAttribute('aria-modal', 'true');
      box.setAttribute('aria-label', d.n);
      box.style.cssText = 'position:fixed;inset:0;z-index:400;background:rgba(20,14,11,.9);backdrop-filter:blur(4px);display:flex;align-items:center;justify-content:center;padding:clamp(16px,4vw,40px)';
      var price = d.p ? '<span style="font:800 17px Archivo,system-ui,sans-serif;color:#C7452B;white-space:nowrap">' + d.p + '</span>' : '';
      var heat = d.h ? '<span style="font:700 12px Archivo,system-ui,sans-serif;letter-spacing:.6px;color:#6B5D52;text-transform:uppercase">' + d.h + '</span>' : '';
      box.innerHTML =
        '<div style="position:relative;width:100%;max-width:820px;display:flex;flex-direction:column;gap:16px">' +
          '<button type="button" data-close aria-label="Close" style="position:absolute;top:12px;right:12px;z-index:2;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:rgba(20,14,11,.55);color:#fff;font-size:22px;line-height:1;cursor:pointer">&times;</button>' +
          '<img class="zoom-frame" src="' + d.s + '" alt="' + d.n.replace(/"/g, '&quot;') + '" style="width:100%;aspect-ratio:1000/512;max-height:62vh;object-fit:cover;border-radius:22px;background:#1B1512;box-shadow:0 26px 60px rgba(0,0,0,.55)">' +
          '<div style="background:#FAF7F3;border-radius:20px;padding:20px 22px;display:flex;flex-wrap:wrap;align-items:center;gap:14px 20px">' +
            '<div style="flex:1 1 240px;min-width:0">' +
              '<div style="display:flex;align-items:baseline;gap:12px;flex-wrap:wrap">' +
                '<h2 style="font:700 22px \'Baloo 2\',cursive;margin:0;color:#1B1512">' + d.n + '</h2>' + price +
              '</div>' +
              (heat ? '<div style="margin-top:4px">' + heat + '</div>' : '') +
              '<p style="font:400 14px/1.6 Archivo,system-ui,sans-serif;color:#6B5D52;margin:8px 0 0;text-wrap:pretty">' + d.d + '</p>' +
            '</div>' +
            (dishPrice(d.p)
              ? '<button type="button" data-lb-add style="display:inline-flex;align-items:center;min-height:48px;padding:0 26px;border-radius:999px;border:1px solid #A93720;background:#C7452B;color:#fff;font:700 15px Archivo,system-ui,sans-serif;white-space:nowrap;cursor:pointer">Add to cart &middot; ' + d.p + '</button>'
              : '<a href="' + FULL_MENU + '" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;min-height:48px;padding:0 26px;border-radius:999px;background:#C7452B;color:#fff;font:700 15px Archivo,system-ui,sans-serif;text-decoration:none;white-space:nowrap">View the full menu</a>') +
          '</div>' +
        '</div>';
      var lbAdd = box.querySelector('[data-lb-add]');
      if (lbAdd) lbAdd.addEventListener('click', function () {
        if (window.BannaCart) window.BannaCart.add({
          name: d.k || d.n, cloverName: d.k || d.n, label: d.n, price: d.p, img: String(d.s || '').split('/').pop()
        });
        close();
      });
      box.addEventListener('click', function (e) {
        if (e.target === box || e.target.hasAttribute('data-close')) close();
      });
      document.body.appendChild(box);
      document.body.style.overflow = 'hidden';
      document.addEventListener('keydown', onKey);
    }

    triggers.forEach(function (t) {
      var card = t.closest('[data-dish]');
      if (!card) return;
      t.addEventListener('click', function () {
        try {
          var d = JSON.parse(card.getAttribute('data-dish'));
          d.k = card.getAttribute('data-clover-name') || d.n;
          open(d);
        } catch (e) {}
      });
    });
  })();

  /* ---------- stat count-up ---------- */
  (function () {
    var sec = $('[data-screen-label="stats-counter"]');
    if (!sec || !('IntersectionObserver' in window)) return;
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var nodes = $$('div', sec).filter(function (el) {
      return el.children.length === 0 && /[0-9]/.test(el.textContent);
    });
    if (!nodes.length) return;

    var targets = [];
    nodes.forEach(function (el) {
      var raw = el.textContent.trim();
      var m = raw.match(/[0-9][0-9.,]*/);
      if (!m) return;
      var numStr = m[0];
      var dot = numStr.indexOf('.');
      targets.push({
        el: el, raw: raw,
        num: parseFloat(numStr.replace(/,/g, '')) || 0,
        dec: dot === -1 ? 0 : numStr.length - dot - 1,
        pre: raw.slice(0, m.index),
        suf: raw.slice(m.index + numStr.length)
      });
    });
    if (!targets.length) return;
    function fmt(t, v) {
      return t.pre + (t.dec ? v.toFixed(t.dec) : Math.floor(v).toLocaleString()) + t.suf;
    }
    targets.forEach(function (t) { t.el.textContent = fmt(t, 0); });

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        io.disconnect();
        var start = performance.now(), dur = 2200;
        (function step(now) {
          var p = Math.min((now - start) / dur, 1);
          var eased = 1 - Math.pow(1 - p, 3);
          targets.forEach(function (t) { t.el.textContent = fmt(t, eased * t.num); });
          if (p < 1) requestAnimationFrame(step);
          else targets.forEach(function (t) { t.el.textContent = t.raw; });
        })(performance.now());
      });
    }, { threshold: 0.3 });
    io.observe(sec);
  })();

  /* ---------- FAQ accordion (collapses on small screens) ---------- */
  (function () {
    var cards = $$('.faq-card');
    if (!cards.length) return;
    cards.forEach(function (card) {
      var head = card.firstElementChild;
      var ans = $('.faq-answer', card);
      var chev = head && head.lastElementChild;
      if (!ans || !head) return;
      head.setAttribute('role', 'button');
      head.setAttribute('tabindex', '0');
      head.setAttribute('aria-expanded', ans.classList.contains('faq-open') ? 'true' : 'false');
      function toggle() {
        var open = !ans.classList.contains('faq-open');
        cards.forEach(function (c) {
          var a = $('.faq-answer', c), hd = c.firstElementChild;
          if (!a) return;
          a.classList.remove('faq-open');
          if (hd) {
            hd.setAttribute('aria-expanded', 'false');
            if (hd.lastElementChild) hd.lastElementChild.style.transform = 'rotate(0deg)';
          }
        });
        if (open) {
          ans.classList.add('faq-open');
          head.setAttribute('aria-expanded', 'true');
          if (chev) chev.style.transform = 'rotate(180deg)';
        }
      }
      head.addEventListener('click', toggle);
      head.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); }
      });
    });
  })();

  /* ---------- dish cards: Add to cart buttons ---------- */
  (function () {
    $$('[data-dish] [data-add]').forEach(function (btn) {
      var card = btn.closest('[data-dish]');
      btn.addEventListener('click', function () {
        var d;
        try { d = JSON.parse(card.getAttribute('data-dish')); } catch (e) { return; }
        if (window.BannaCart) window.BannaCart.add({
          name: card.getAttribute('data-clover-name') || d.n,
          cloverName: card.getAttribute('data-clover-name') || d.n,
          label: d.n, price: d.p, img: String(d.s || '').split('/').pop()
        });
      });
    });
  })();

  /* ---------- Google Ads: outbound order-click conversions ----------
     Checkout happens on Clover, a domain we don't control, so the real
     Purchase event can't fire here. We count the click through to the
     ordering page instead. Uber Eats / DoorDash are tracked automatically
     by Google Ads, so they're left alone. */
  (function () {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || !/cloveronline\.com/.test(a.href)) return;
      /* Disabled: this label is now the real Purchase conversion (trackPurchase).
         Firing it on a click would count $1 fake purchases. */
      return;
      if (typeof gtag !== 'function') return;
      var card = a.closest('[data-dish]');
      var dish = '';
      try { dish = card ? JSON.parse(card.getAttribute('data-dish')).n : ''; } catch (err) {}
      gtag('event', 'conversion', {
        send_to: 'AW-16929805337/LSGDCISaj-ocEJmo4Yg_',
        value: 1.0,
        currency: 'USD',
        transaction_id: '',
        items: dish ? [{ item_name: dish }] : undefined
      });
    }, true);
  })();

  /* ---------- True purchase matching: log click + gclid for offline conversion import ----------
     Logs {gclid, dish, uid, timestamp} to a Google Sheet via Apps Script web app,
     so a later Clover order can be matched to this click and uploaded to Google Ads
     as a real Purchase conversion. See /conversion-tracking/README.md. */
  (function () {
    var GAS_WEBAPP_URL = window.BANNA_GAS_URL || '';

    function getGclid() {
      try {
        var fromUrl = new URLSearchParams(window.location.search).get('gclid');
        if (fromUrl) return fromUrl;
        var m = document.cookie.match(/(?:^|;\s*)_gcl_aw=([^;]+)/);
        if (m) {
          var parts = decodeURIComponent(m[1]).split('.');
          return parts.length >= 3 ? parts[2] : '';
        }
      } catch (err) {}
      return '';
    }

    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a || !/cloveronline\.com/.test(a.href)) return;
      if (!GAS_WEBAPP_URL || GAS_WEBAPP_URL === 'GAS_WEBAPP_URL_PLACEHOLDER') return;

      var gclid = getGclid();
      if (!gclid) return; // not an ad-attributable visit, skip logging

      var card = a.closest('[data-dish]');
      var dish = '';
      try { dish = card ? JSON.parse(card.getAttribute('data-dish')).n : ''; } catch (err) {}
      var uid = Date.now() + '-' + Math.random().toString(36).slice(2, 8);

      try {
        navigator.sendBeacon(GAS_WEBAPP_URL, new Blob(
          [JSON.stringify({ gclid: gclid, dish: dish, uid: uid })],
          { type: 'text/plain' }
        ));
      } catch (err) {}
    }, true);
  })();

  /* ---------- Google Ads conversions ----------
     Labels live in banna-config.js so they can be pasted in one place.
     A blank or *_LABEL value does not fire. */
  function adsLabel(sendTo, fallback) {
    var raw = sendTo || fallback || '';
    if (!raw || /_LABEL$/.test(raw)) return '';
    return raw.indexOf('/') === -1 ? raw : raw.split('/').pop();
  }
  window.BANNA_ADS = window.BANNA_ADS || {
    id: 'AW-16929805337',
    directionsLabel: adsLabel(window.BANNA_ADS_DIRECTIONS, 'iUeVCMa7uawaEJmo4Yg_'),
    callLabel: adsLabel(window.BANNA_ADS_CALL, ''),
    cloverLabel: 'LSGDCISaj-ocEJmo4Yg_',
    internalLabel: adsLabel(window.BANNA_ADS_CONVERSION, 'LSGDCISaj-ocEJmo4Yg_')
  };
  window.bannaConversion = function (label, params) {
    var c = window.BANNA_ADS;
    if (!label || /_LABEL$/.test(label)) return false;
    if (typeof gtag !== 'function') return false;
    var payload = { send_to: c.id + '/' + label };
    if (params) for (var k in params) payload[k] = params[k];
    gtag('event', 'conversion', payload);
    return true;
  };
  /* Google Ads purchase conversion — fired once per order id after a real
     card charge, and again from the confirmation screen as a safety net.
     localStorage + transaction_id stop double counts. */
  window.trackPurchase = function (order) {
    if (!order || /TEST/i.test(order.customerName || '')) return false;
    var c = window.BANNA_ADS;
    var label = c.internalLabel || adsLabel(window.BANNA_ADS_CONVERSION, '');
    if (!label || /_LABEL$/.test(label)) return false;
    if (typeof gtag !== 'function') return false;
    var seen = 'banna_ads_purchase_' + (order.orderNumber || '');
    try {
      if (order.orderNumber && localStorage.getItem(seen) === '1') return true;
    } catch (e) {}
    var digits = String(order.phone || '').replace(/\D/g, '');
    if (digits.length === 10) digits = '1' + digits;
    var ud = {};
    if (order.email) ud.email = String(order.email).trim().toLowerCase();
    if (digits.length === 11) ud.phone_number = '+' + digits;
    if (ud.email || ud.phone_number) gtag('set', 'user_data', ud);
    gtag('event', 'conversion', {
      send_to: c.id + '/' + label,
      value: Number(order.total) || 0,
      currency: 'USD',
      transaction_id: order.orderNumber
    });
    try { if (order.orderNumber) localStorage.setItem(seen, '1'); } catch (e) {}
    return true;
  };
  (function () {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      if (/(google\.[a-z.]+\/maps|maps\.google\.)/.test(a.href)) {
        window.bannaConversion(window.BANNA_ADS.directionsLabel);
        try {
          if (typeof gtag === 'function') {
            gtag('event', 'get_directions', {
              source: 'maps_link',
              send_to: window.BANNA_GA4_ID || 'G-9Y5F9Q5H4E'
            });
          }
        } catch (err) {}
      }
      if (/^tel:/i.test(a.getAttribute('href') || '')) {
        try {
          if (typeof gtag === 'function') {
            gtag('event', 'click_to_call', {
              phone_number: '+12147580752',
              send_to: window.BANNA_GA4_ID || 'G-9Y5F9Q5H4E'
            });
          }
        } catch (err) {}
        if (window.BANNA_ADS.callLabel) window.bannaConversion(window.BANNA_ADS.callLabel);
      }
    }, true);
  })();

  /* Sticky mobile Call / Order / Directions bar. Hidden while the cart bar
     is open so the two never stack on top of each other. */
  (function () {
    if (document.getElementById('banna-mobile-cta')) return;
    var maps = 'https://www.google.com/maps/dir/?api=1&destination=Banna+Restaurant+%26+Bar%2C+9560+Skillman+St+%23120%2C+Dallas%2C+TX+75243';
    var style = document.createElement('style');
    style.textContent = [
      '.banna-mobile-cta{display:none}',
      '@media (max-width:640px){',
      '.banna-mobile-cta{display:flex!important;position:fixed!important;left:0;right:0;bottom:0;z-index:140;gap:8px;padding:8px 10px calc(8px + env(safe-area-inset-bottom));background:#1B1512;box-shadow:0 -8px 24px rgba(27,21,18,.28)}',
      '.banna-mobile-cta a{flex:1 1 0!important;display:inline-flex!important;align-items:center;justify-content:center;min-height:46px;margin:0!important;padding:0 8px!important;border-radius:100px;font:800 13.5px Archivo,system-ui,sans-serif;text-decoration:none}',
      '.banna-mobile-cta .cta-call,.banna-mobile-cta .cta-dir{background:transparent;color:#F6EBD9;border:1px solid rgba(246,235,217,.28)}',
      '.banna-mobile-cta .cta-order{background:#C7452B;color:#fff;border:1px solid #A93720}',
      'body{padding-bottom:calc(84px + env(safe-area-inset-bottom))}',
      '[data-screen-label="footer"]{padding-bottom:calc(88px + env(safe-area-inset-bottom))!important}',
      '.hero-late-note{display:block}',
      '}'
    ].join('');
    document.head.appendChild(style);
    var bar = document.createElement('div');
    bar.id = 'banna-mobile-cta';
    bar.className = 'banna-mobile-cta';
    bar.setAttribute('role', 'navigation');
    bar.setAttribute('aria-label', 'Call, order, or get directions');
    bar.innerHTML =
      '<a class="cta-call" href="tel:+12147580752">Call</a>' +
      '<a class="cta-order" href="/menu/#order">Order</a>' +
      '<a class="cta-dir" href="' + maps + '" target="_blank" rel="noopener">Directions</a>';
    document.body.appendChild(bar);
    function sync() {
      var count = 0;
      try { count = window.BannaCart && window.BannaCart.count ? window.BannaCart.count() : 0; } catch (e) {}
      bar.style.display = count ? 'none' : '';
    }
    sync();
    setInterval(sync, 800);
  })();

  /* ---------- nav dropdown ----------
     Closes on outside click, on tapping one of its own links (otherwise a
     same-page anchor leaves it hanging open, and the next tap on "More" only
     closes it, which reads as a dead button), and on a back-button restore,
     where Safari brings the page back with the panel still open. */
  document.addEventListener('click', function (e) {
    $$('details[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); });
  });
  $$('details').forEach(function (d) {
    d.querySelectorAll('a[href]').forEach(function (a) {
      a.addEventListener('click', function () { d.removeAttribute('open'); });
    });
  });
  window.addEventListener('pageshow', function () {
    $$('details[open]').forEach(function (d) { d.removeAttribute('open'); });
  });

  /* ---------- live Clover prices on dish and drink cards ---------- */
  (function () {
    function apply(catalog) {
      if (!catalog || !window.BannaPrices) return;
      var P = window.BannaPrices;
      $$('[data-dish]').forEach(function (card) {
        var d;
        try { d = JSON.parse(card.getAttribute('data-dish')); } catch (e) { return; }
        var key = card.getAttribute('data-clover-name') || d.n;
        var price = P.lookup(key);
        if (price == null) return;
        var formatted = P.format(price);
        d.p = formatted;
        card.setAttribute('data-dish', JSON.stringify(d));
        var el = card.querySelector('.fan-fav-price');
        if (!el) {
          var h3 = card.querySelector('h3');
          el = h3 && h3.nextElementSibling;
        }
        if (el) el.textContent = formatted;
      });
      $$('.drink-grid article').forEach(function (card) {
        var row = card.querySelector('div[style*="justify-content:space-between"]') || card;
        var spans = row.querySelectorAll('span');
        var name = spans[0] ? String(spans[0].textContent || '').trim() : '';
        var key = card.getAttribute('data-clover-name') || name;
        var price = P.lookup(key);
        if (price == null) return;
        if (spans[1]) spans[1].textContent = P.format(price);
      });
    }
    function start() {
      if (!window.BannaPrices) return;
      window.BannaPrices.load().then(apply);
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
    else start();
  })();
})();
