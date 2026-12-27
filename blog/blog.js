/* Banna Blog: category filters + Klaviyo newsletter signup (company Yjj7RU). */
(function () {
  'use strict';

  function loadKlaviyo(done) {
    if (window.klaviyo && typeof window.klaviyo.identify === 'function') {
      done();
      return;
    }
    var existing = document.querySelector('script[src*="klaviyo.js"]');
    if (!existing) {
      var k = document.createElement('script');
      k.async = true;
      k.src = 'https://static.klaviyo.com/onsite/js/klaviyo.js?company_id=Yjj7RU';
      document.head.appendChild(k);
    }
    var tries = 0;
    (function wait() {
      tries += 1;
      if (window.klaviyo && typeof window.klaviyo.identify === 'function') {
        done();
        return;
      }
      if (tries > 20) {
        done();
        return;
      }
      setTimeout(wait, 150);
    })();
  }

  function identifyAndTrack(email, source) {
    try {
      if (window.klaviyo) {
        window.klaviyo.identify({ $email: email, $source: source });
        window.klaviyo.track('Signed Up For Newsletter', { source: source, page: location.pathname });
      } else if (window._klOnsite) {
        window._klOnsite.push(['identify', { $email: email, $source: source }]);
        window._klOnsite.push(['track', 'Signed Up For Newsletter', { source: source }]);
      }
    } catch (err) { /* still confirm to the guest if Klaviyo is blocked */ }
  }

  /* ---------- category filters ---------- */
  (function () {
    var bar = document.querySelector('[data-blog-filters]');
    if (!bar) return;
    var buttons = Array.prototype.slice.call(bar.querySelectorAll('button[data-filter]'));
    var cards = Array.prototype.slice.call(document.querySelectorAll('[data-story]'));
    var featured = document.querySelector('[data-featured]');
    if (!buttons.length) return;

    function apply(cat, btn) {
      cards.forEach(function (card) {
        var on = cat === 'all' || card.getAttribute('data-story') === cat;
        card.hidden = !on;
      });
      if (featured) {
        var showFeatured = cat === 'all' || featured.getAttribute('data-story') === cat;
        featured.hidden = !showFeatured;
      }
      buttons.forEach(function (b) {
        var active = b === btn;
        b.classList.toggle('filter-on', active);
        b.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
    }

    buttons.forEach(function (b) {
      b.addEventListener('click', function () { apply(b.getAttribute('data-filter'), b); });
    });
  })();

  /* ---------- newsletter forms ---------- */
  Array.prototype.slice.call(document.querySelectorAll('[data-newsletter-form]')).forEach(function (form) {
    var emailInput = form.querySelector('input[type="email"]');
    var errorEl = form.querySelector('[data-form-error]');
    var successEl = form.parentNode.querySelector('[data-form-success]') || form.querySelector('[data-form-success]');
    var source = form.getAttribute('data-source') || 'Blog newsletter';

    function showError(msg) {
      if (!errorEl) return;
      errorEl.hidden = !msg;
      errorEl.textContent = msg || '';
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var email = (emailInput && emailInput.value || '').trim();
      var valid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      if (!email) {
        showError('Please enter your email so we can send the note.');
        emailInput && emailInput.focus();
        return;
      }
      if (!valid) {
        showError('That email does not look quite right. Try again?');
        emailInput && emailInput.focus();
        return;
      }
      showError('');
      var submitBtn = form.querySelector('button[type="submit"]');
      if (submitBtn) submitBtn.disabled = true;

      loadKlaviyo(function () {
        identifyAndTrack(email, source);
        form.hidden = true;
        if (successEl) {
          successEl.hidden = false;
          successEl.focus && successEl.focus();
        }
      });
    });
  });
})();
