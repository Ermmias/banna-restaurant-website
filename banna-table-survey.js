/* Banna table QR survey — two questions, shown only for utm_source=table_qr.
   No personal info is collected. The only outbound signal is one gtag event. */
(function () {
  var STORAGE_KEY = 'banna_table_survey_done';
  var CARD_ID = 'banna-table-survey';
  var STYLE_ID = 'banna-table-survey-style';
  var firstVisit = null;
  var submitted = false;
  var placeTimer = null;

  function fromTableQr() {
    try {
      return new URLSearchParams(location.search).get('utm_source') === 'table_qr';
    } catch (e) {
      return /(?:^|[?&])utm_source=table_qr(?:&|$)/.test(location.search || '');
    }
  }

  function alreadyDone() {
    try { return localStorage.getItem(STORAGE_KEY) === '1'; } catch (e) { return false; }
  }

  function markDone() {
    try { localStorage.setItem(STORAGE_KEY, '1'); } catch (e) {}
  }

  function sendEvent(foundVia) {
    var payload = {
      first_visit: firstVisit === 'yes' || firstVisit === 'no' ? firstVisit : 'unknown',
      found_via: foundVia
    };
    try {
      if (typeof gtag === 'function') {
        gtag('event', 'table_survey', payload);
      }
    } catch (e) {}
  }

  function injectStyle() {
    if (document.getElementById(STYLE_ID)) return;
    var style = document.createElement('style');
    style.id = STYLE_ID;
    style.textContent = [
      '#' + CARD_ID + '{position:fixed;left:12px;right:12px;bottom:16px;z-index:160;',
      'max-width:420px;margin:0 auto;box-sizing:border-box;pointer-events:none;',
      'font-family:Archivo,system-ui,sans-serif;color:#1B1512}',
      '#' + CARD_ID + ' .bts-card{pointer-events:auto;position:relative;background:#FAF7F3;',
      'border:1px solid rgba(27,21,18,.14);border-radius:18px;',
      'box-shadow:0 14px 34px rgba(27,21,18,.22);padding:16px 16px 14px;',
      'max-height:min(72vh,560px);overflow:auto}',
      '#' + CARD_ID + ' .bts-close{position:absolute;top:8px;right:8px;width:36px;height:36px;',
      'border:0;border-radius:10px;background:transparent;color:#1B1512;font:700 22px/1 Archivo,system-ui,sans-serif;',
      'cursor:pointer}',
      '#' + CARD_ID + ' .bts-close:hover,#' + CARD_ID + ' .bts-close:focus-visible{background:#F2EBE1;color:#C7452B}',
      '#' + CARD_ID + ' .bts-close:focus-visible{outline:2px solid #E8B26A;outline-offset:1px}',
      '#' + CARD_ID + ' h2{margin:0 36px 12px 0;font:700 20px/1.2 "Baloo 2",Archivo,system-ui,sans-serif}',
      '#' + CARD_ID + ' .bts-q{margin:0 0 12px}',
      '#' + CARD_ID + ' .bts-label{margin:0 0 8px;font:700 13.5px/1.3 Archivo,system-ui,sans-serif}',
      '#' + CARD_ID + ' .bts-row,#' + CARD_ID + ' .bts-opts{display:flex;flex-wrap:wrap;gap:8px}',
      '#' + CARD_ID + ' button.bts-opt{appearance:none;min-height:40px;padding:8px 12px;border-radius:999px;',
      'border:1px solid rgba(27,21,18,.16);background:#fff;color:#1B1512;',
      'font:600 13px Archivo,system-ui,sans-serif;cursor:pointer}',
      '#' + CARD_ID + ' button.bts-opt:hover{border-color:#C7452B;color:#C7452B}',
      '#' + CARD_ID + ' button.bts-opt[aria-pressed="true"]{background:#C7452B;border-color:#C7452B;color:#fff}',
      '#' + CARD_ID + ' button.bts-opt:focus-visible{outline:2px solid #E8B26A;outline-offset:2px}',
      '#' + CARD_ID + ' .bts-thanks{margin:8px 0 4px;font:700 20px/1.25 "Baloo 2",Archivo,system-ui,sans-serif;color:#1B1512}',
      '#' + CARD_ID + ' .bts-gold{display:block;width:42px;height:4px;border-radius:99px;background:#E8B26A;margin:0 0 10px}',
      '@media (min-width:769px){#' + CARD_ID + '{left:auto;right:18px;margin:0;width:360px}}'
    ].join('');
    document.head.appendChild(style);
  }

  function overlaps(a, b) {
    return !(a.right <= b.left || a.left >= b.right || a.bottom <= b.top || a.top >= b.bottom);
  }

  function giftRects() {
    var rects = [];
    document.querySelectorAll('klaviyo-gift').forEach(function (el) {
      var wrap = el.shadowRoot && el.shadowRoot.querySelector('.wrap');
      if (!wrap) return;
      var r = wrap.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) rects.push(r);
    });
    document.querySelectorAll('[class*="kl-teaser"]').forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) rects.push(r);
    });
    return rects;
  }

  function placeCard(root) {
    if (!root || !root.isConnected) return;
    var gap = 12;
    var bottom = 16;
    var sticky = document.getElementById('banna-mobile-cta');
    try {
      if (sticky && !sticky.hidden && getComputedStyle(sticky).display !== 'none') {
        var sr = sticky.getBoundingClientRect();
        if (sr.height > 0) bottom = Math.max(bottom, Math.ceil(window.innerHeight - sr.top + gap));
      }
    } catch (e) {}

    try {
      var cartHost = document.querySelector('banna-cart');
      var cartBar = cartHost && cartHost.shadowRoot && cartHost.shadowRoot.querySelector('.bar');
      if (cartBar) {
        var cr = cartBar.getBoundingClientRect();
        if (cr.height > 0) bottom = Math.max(bottom, Math.ceil(window.innerHeight - cr.top + gap));
      }
    } catch (e) {}

    root.style.bottom = bottom + 'px';

    var card = root.querySelector('.bts-card');
    if (!card) return;
    var cardRect = card.getBoundingClientRect();
    giftRects().forEach(function (gr) {
      if (!overlaps(cardRect, gr)) return;
      var stacked = Math.ceil(window.innerHeight - gr.top + gap);
      if (stacked > bottom) {
        bottom = stacked;
        root.style.bottom = bottom + 'px';
        cardRect = card.getBoundingClientRect();
      }
    });
  }

  function startPlacing(root) {
    placeCard(root);
    if (placeTimer) clearInterval(placeTimer);
    placeTimer = setInterval(function () { placeCard(root); }, 400);
    window.addEventListener('resize', function () { placeCard(root); });
  }

  function stopPlacing() {
    if (placeTimer) {
      clearInterval(placeTimer);
      placeTimer = null;
    }
  }

  function hideCard(root) {
    stopPlacing();
    if (root && root.parentNode) root.parentNode.removeChild(root);
  }

  function closeCard(root) {
    markDone();
    hideCard(root);
  }

  function showThanks(root) {
    var card = root.querySelector('.bts-card');
    card.innerHTML =
      '<span class="bts-gold" aria-hidden="true"></span>' +
      '<p class="bts-thanks" role="status">Thanks! Enjoy your meal.</p>';
    placeCard(root);
    setTimeout(function () { hideCard(root); }, 2000);
  }

  function optionButton(label, value, group) {
    return '<button type="button" class="bts-opt" data-group="' + group + '" data-value="' + value + '" aria-pressed="false">' + label + '</button>';
  }

  function buildCard() {
    var root = document.createElement('div');
    root.id = CARD_ID;
    root.setAttribute('role', 'dialog');
    root.setAttribute('aria-modal', 'false');
    root.setAttribute('aria-labelledby', 'banna-table-survey-title');
    root.innerHTML =
      '<div class="bts-card">' +
        '<button type="button" class="bts-close" aria-label="Close survey">&times;</button>' +
        '<span class="bts-gold" aria-hidden="true"></span>' +
        '<h2 id="banna-table-survey-title">Quick question</h2>' +
        '<div class="bts-q">' +
          '<p class="bts-label" id="bts-q1">First time at Banna?</p>' +
          '<div class="bts-row" role="group" aria-labelledby="bts-q1">' +
            optionButton('Yes', 'yes', 'first') +
            optionButton('No', 'no', 'first') +
          '</div>' +
        '</div>' +
        '<div class="bts-q">' +
          '<p class="bts-label" id="bts-q2">How did you find us?</p>' +
          '<div class="bts-opts" role="group" aria-labelledby="bts-q2">' +
            optionButton('Google search', 'google_search', 'found') +
            optionButton('Google Maps', 'google_maps', 'found') +
            optionButton('Instagram or TikTok', 'social', 'found') +
            optionButton('Friend or family', 'friend', 'found') +
            optionButton('Walked or drove by', 'walk_by', 'found') +
            optionButton('Other', 'other', 'found') +
          '</div>' +
        '</div>' +
      '</div>';

    root.querySelector('.bts-close').addEventListener('click', function () {
      closeCard(root);
    });

    root.addEventListener('click', function (e) {
      var btn = e.target.closest && e.target.closest('button.bts-opt');
      if (!btn || submitted) return;
      var group = btn.getAttribute('data-group');
      var value = btn.getAttribute('data-value');
      if (group === 'first') {
        firstVisit = value;
        root.querySelectorAll('button[data-group="first"]').forEach(function (b) {
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        return;
      }
      if (group === 'found') {
        submitted = true;
        markDone();
        sendEvent(value);
        showThanks(root);
      }
    });

    return root;
  }

  function start() {
    if (!fromTableQr() || alreadyDone()) return;
    if (document.getElementById(CARD_ID)) return;
    injectStyle();
    var root = buildCard();
    document.body.appendChild(root);
    startPlacing(root);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
