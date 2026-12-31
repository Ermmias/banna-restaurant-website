/* Banna site config — values used by banna-cart.js and banna.js.

   BANNA_GAS_URL: the Apps Script web-app URL from /orders-sheet/README.md.
     Until it is a real /exec URL the site stores nothing and nothing breaks.

   BANNA_ADS_CONVERSION: Google Ads Purchase send_to for a completed on-site
     order. Format: "AW-16929805337/<label>". Keep this Purchase action intact
     for when on-site Clover checkout is enabled. Do not reuse it for outbound
     Clover clicks.

   BANNA_ADS_DIRECTIONS: Google Ads Get directions send_to for Maps clicks.

   BANNA_ADS_CALL: website click-to-call send_to. Clicks also fire a GA4
     click_to_call event. Hosted "Clicks to call" in Ads is a Google Business
     Profile action and does not use this label.

   BANNA_ADS_CLOVER / BANNA_ADS_UBEREATS / BANNA_ADS_DOORDASH: outbound
     online-ordering click send_to values. Real card checkout happens off-site.

   BANNA_CLARITY_ID: Microsoft Clarity project ID. banna.js injects the Clarity
     tag only when this is non-empty, the tracking gate allowed the visit,
     and only once per page. */
window.BANNA_GAS_URL = "GAS_WEBAPP_URL_PLACEHOLDER";
window.BANNA_ADS_CONVERSION = "AW-16929805337/LSGDCISaj-ocEJmo4Yg_";
window.BANNA_ADS_DIRECTIONS = "AW-16929805337/iUeVCMa7uawaEJmo4Yg_";
window.BANNA_ADS_CALL = "AW-16929805337/eTl9CI2BqNYdEJmo4Yg_";
window.BANNA_ADS_CLOVER = "AW-16929805337/zDHvCJPy1eocEJmo4Yg_";
window.BANNA_ADS_UBEREATS = "AW-16929805337/0a6wCIeaj-ocEJmo4Yg_";
window.BANNA_ADS_DOORDASH = "AW-16929805337/p9EoCL6RmeocEJmo4Yg_";
window.BANNA_GA4_ID = "G-9Y5F9Q5H4E";
window.BANNA_CLARITY_ID = "101knqgz544";
