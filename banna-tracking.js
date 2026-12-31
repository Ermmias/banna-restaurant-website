/* Shared analytics gate. Load this synchronously in <head> before any
   GA4, Google Ads, or Clarity tag. Real US visitors keep the existing
   tracking. Automated browsers and non-US time zones skip every tag
   and event. Override for testing: ?debug_tracking=1 */
(function () {
  var US_ZONES = {
    'America/New_York': 1,
    'America/Detroit': 1,
    'America/Kentucky/Louisville': 1,
    'America/Kentucky/Monticello': 1,
    'America/Indiana/Indianapolis': 1,
    'America/Indiana/Vincennes': 1,
    'America/Indiana/Winamac': 1,
    'America/Indiana/Marengo': 1,
    'America/Indiana/Petersburg': 1,
    'America/Indiana/Vevay': 1,
    'America/Chicago': 1,
    'America/Indiana/Tell_City': 1,
    'America/Indiana/Knox': 1,
    'America/Menominee': 1,
    'America/North_Dakota/Center': 1,
    'America/North_Dakota/New_Salem': 1,
    'America/North_Dakota/Beulah': 1,
    'America/Denver': 1,
    'America/Boise': 1,
    'America/Phoenix': 1,
    'America/Los_Angeles': 1,
    'America/Anchorage': 1,
    'America/Juneau': 1,
    'America/Sitka': 1,
    'America/Metlakatla': 1,
    'America/Yakutat': 1,
    'America/Nome': 1,
    'America/Adak': 1,
    'Pacific/Honolulu': 1,
    'America/Puerto_Rico': 1,
    'America/St_Thomas': 1,
    'Pacific/Guam': 1,
    'Pacific/Saipan': 1,
    'Pacific/Pago_Pago': 1,
    'Pacific/Midway': 1,
    'Pacific/Wake': 1,
    'Pacific/Johnston': 1,
    'America/Atka': 1,
    'America/Fort_Wayne': 1,
    'America/Indianapolis': 1,
    'America/Knox_IN': 1,
    'America/Louisville': 1,
    'America/Shiprock': 1,
    'Navajo': 1,
    'US/Eastern': 1,
    'US/Central': 1,
    'US/Mountain': 1,
    'US/Pacific': 1,
    'US/Alaska': 1,
    'US/Aleutian': 1,
    'US/Arizona': 1,
    'US/East-Indiana': 1,
    'US/Hawaii': 1,
    'US/Indiana-Starke': 1,
    'US/Michigan': 1,
    'US/Samoa': 1
  };

  function debugOverride() {
    try {
      return /(?:^|[?&])debug_tracking=1(?:&|$)/.test(String(location.search || ''));
    } catch (e) {
      return false;
    }
  }

  function isAutomatedBrowser() {
    try {
      if (navigator.webdriver === true) return true;
    } catch (e) {}
    var ua = '';
    try { ua = String(navigator.userAgent || ''); } catch (e2) {}
    if (!ua) return false;
    var lower = ua.toLowerCase();
    if (/headlesschrome|phantomjs|slimerjs|htmlunit|lighthouse|chrome-lighthouse|pagespeed|puppeteer|playwright|selenium|webdriver/.test(lower)) {
      return true;
    }
    /* Token match so a real phone brand such as CUBOT is not treated as a bot. */
    if (/(?:^|[^a-z0-9])(?:bot|crawler|spider)(?:[^a-z0-9]|$)/.test(lower)) return true;
    if (/googlebot|bingbot|yandexbot|baiduspider|duckduckbot|facebookexternalhit|twitterbot|linkedinbot|applebot|semrushbot|ahrefsbot|dotbot|petalbot|bytespider|gptbot|claudebot|ccbot|amazonbot|ia_archiver/.test(lower)) {
      return true;
    }
    return false;
  }

  function timeZone() {
    try {
      if (typeof Intl === 'undefined' || !Intl.DateTimeFormat) return '';
      var tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
      return tz ? String(tz) : '';
    } catch (e) {
      return '';
    }
  }

  function isUsTimeZone(tz) {
    if (!tz) return true;
    return US_ZONES[tz] === 1;
  }

  var allowed = debugOverride() || (!isAutomatedBrowser() && isUsTimeZone(timeZone()));
  window.BANNA_TRACKING_ALLOWED = allowed;
  if (!allowed) return;

  var tag = document.createElement('script');
  tag.async = true;
  tag.src = 'https://www.googletagmanager.com/gtag/js?id=G-9Y5F9Q5H4E';
  document.head.appendChild(tag);

  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', 'G-9Y5F9Q5H4E');
  window.gtag('config', 'AW-16929805337', { allow_enhanced_conversions: true });
})();
