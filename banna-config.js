/* Banna site config — values used by banna-cart.js and banna.js.

   BANNA_GAS_URL: the Apps Script web-app URL from /orders-sheet/README.md.
     Until it is a real /exec URL the site stores nothing and nothing breaks.

   BANNA_ADS_CONVERSION: Google Ads Purchase send_to for a completed order.
     Format: "AW-16929805337/<label>". This is the live Purchase action.

   BANNA_ADS_DIRECTIONS: Google Ads Get directions send_to for Maps clicks.

   BANNA_ADS_CALL: optional website click-to-call send_to. Leave blank until a
     website Call conversion action exists in Google Ads. Clicks still fire a
     click_to_call event either way. Hosted "Clicks to call" in Ads is a
     Google Business Profile action and does not use this label. */
window.BANNA_GAS_URL = "GAS_WEBAPP_URL_PLACEHOLDER";
window.BANNA_ADS_CONVERSION = "AW-16929805337/LSGDCISaj-ocEJmo4Yg_";
window.BANNA_ADS_DIRECTIONS = "AW-16929805337/iUeVCMa7uawaEJmo4Yg_";
window.BANNA_ADS_CALL = "";
window.BANNA_GA4_ID = "G-9Y5F9Q5H4E";
