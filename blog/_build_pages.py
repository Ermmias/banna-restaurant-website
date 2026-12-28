#!/usr/bin/env python3
"""Generate Banna blog HTML pages. Run from repo root: python3 blog/_build_pages.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SOCIAL = r'''
  <div class="social-bar" style="display:flex;justify-content:center;align-items:center;gap:18px;padding:7px 12px;background:#1B1512;line-height:1">
    <a class="hv0" href="https://www.instagram.com/banna_restaurant/" target="_blank" aria-label="Instagram" style="display:flex;opacity:.92">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><rect x="2" y="2" width="20" height="20" rx="6" stroke="#E9E0D4" stroke-width="2"></rect><circle cx="12" cy="12" r="4.5" stroke="#E9E0D4" stroke-width="2"></circle><circle cx="17.3" cy="6.7" r="1.3" fill="#E9E0D4"></circle></svg>
    </a>
    <a class="hv1" href="https://www.facebook.com/profile.php?id=61593342351493" target="_blank" aria-label="Facebook" style="display:flex;opacity:.92">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="10" stroke="#E9E0D4" stroke-width="2"></circle><path d="M13.5 21V13h2.2l.3-2.6h-2.5V8.8c0-.75.2-1.26 1.28-1.26h1.37V5.2C15.9 5.14 15.1 5 14.2 5c-2.1 0-3.5 1.28-3.5 3.63v2.02H8.5V13h2.2v8h2.8Z" fill="#E9E0D4"></path></svg>
    </a>
    <a class="hv2" href="https://www.tiktok.com/@banna_restaurant" target="_blank" aria-label="TikTok" style="display:flex;opacity:.92">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M16 3c.4 2.3 1.9 3.9 4 4.2v3.1c-1.5 0-2.9-.5-4-1.3v6.4c0 3.4-2.7 6.1-6.1 6.1S3.8 18.8 3.8 15.4 6.5 9.3 9.9 9.3c.4 0 .8 0 1.1.1v3.2a3 3 0 1 0 2.1 2.9V3H16Z" fill="#E9E0D4"></path></svg>
    </a>
    <a class="hv3" href="https://share.google/0nRGXuikmYu6KPP50" target="_blank" aria-label="Google Business Profile" style="display:flex;opacity:.92">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M21.6 12.23c0-.68-.06-1.36-.18-2H12v3.79h5.4a4.62 4.62 0 0 1-2 3.03v2.5h3.23c1.9-1.75 2.97-4.32 2.97-7.32Z" fill="#E9E0D4"></path><path d="M12 22c2.7 0 4.97-.89 6.63-2.42l-3.23-2.5c-.9.6-2.06.95-3.4.95-2.6 0-4.8-1.76-5.6-4.12H3.07v2.58A10 10 0 0 0 12 22Z" fill="#E9E0D4" opacity=".7"></path><path d="M6.4 13.91a6 6 0 0 1 0-3.82V7.51H3.07a10 10 0 0 0 0 8.98l3.33-2.58Z" fill="#E9E0D4" opacity=".5"></path><path d="M12 5.98c1.47 0 2.79.5 3.82 1.5l2.87-2.87A9.6 9.6 0 0 0 12 2a10 10 0 0 0-8.93 5.51l3.33 2.58c.8-2.36 3-4.11 5.6-4.11Z" fill="#E9E0D4" opacity=".85"></path></svg>
    </a>
    <a class="hv4" href="https://www.yelp.com/biz/banna-restaurant-and-bar-dallas-4" target="_blank" aria-label="Yelp" style="display:flex;opacity:.92">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M11 3.2a1.4 1.4 0 0 0-1.9 1.3l.3 6.8a1.3 1.3 0 0 0 2.1 1l3.6-3.2a1.4 1.4 0 0 0-.3-2.3L11.4 3.4a1.3 1.3 0 0 0-.4-.2Z" fill="#E9E0D4"></path><path d="M6.7 13.4a1.3 1.3 0 0 0-1.6 1.6l1.4 4.4a1.4 1.4 0 0 0 2.2.7l4-2.9a1.3 1.3 0 0 0-.5-2.4l-5.5-1.4Z" fill="#E9E0D4" opacity=".75"></path><path d="M13.5 15.9a1.3 1.3 0 0 0-1.8 1.6l1.9 4.4a1.4 1.4 0 0 0 2.4.2l2.5-3.7a1.3 1.3 0 0 0-.9-2Z" fill="#E9E0D4" opacity=".55"></path><path d="M18.3 10.3a1.3 1.3 0 0 0 0-2.1l-4-2.5a1.4 1.4 0 0 0-2 1.6l1.2 4.5a1.3 1.3 0 0 0 2.1.7l2.7-2.2Z" fill="#E9E0D4" opacity=".9"></path></svg>
    </a>
    <a class="hv5" href="https://banna-restaurant.cloveronline.com/" target="_blank" aria-label="Order on Clover" style="display:flex;opacity:.92">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 4.5c-1.1 0-2 .9-2 2 0 1 .7 1.8 1.6 1.9-1 .3-2.6 1-2.6 3.1 0 0-1.8-1.4-3.6-.5-1.4.7-1.9 2.3-1.3 3.6a2.9 2.9 0 0 0 3.9 1.4c1.7-.8 2-2.7 2-2.7s.3 1.9 2 2.7a2.9 2.9 0 0 0 3.9-1.4c.6-1.3.1-2.9-1.3-3.6-1.8-.9-3.6.5-3.6.5 0-2.1-1.6-2.8-2.6-3.1.9-.1 1.6-.9 1.6-1.9 0-1.1-.9-2-2-2Z" fill="#E9E0D4"></path></svg>
    </a>
  </div>
'''

NAV_CSS = r'''
    body{margin:0;font-family:'Archivo',system-ui,sans-serif;background:#FAF7F3;color:#1B1512}
    a{color:#1B1512;text-decoration:none}
    a:hover{color:#C7452B}
    .lang-switch button[data-lang-active="true"]{background:#1B1512!important;color:#F6EBD9!important}
    .more-page{display:none}
    @media (max-width:1000px){.more-page{display:block}}
    @media (max-width:640px){
      .social-bar{display:none!important}
      nav{display:flex!important;flex-direction:row!important;flex-wrap:wrap!important;align-items:center!important;justify-content:flex-start!important;gap:10px!important;row-gap:8px!important;padding:9px 14px!important;border-bottom-width:2px!important}
      nav img{height:42px!important}
      nav>a:first-child{order:1!important;flex:0 0 auto!important}
      nav>div:last-child{display:contents!important}
      [data-screen-label="nav-links"]{order:3!important;flex:1 1 100%!important;width:100%!important;min-width:100%!important;flex-wrap:nowrap!important;overflow:visible!important;justify-content:flex-start!important;align-items:center!important;gap:18px!important;padding:0!important}
      [data-screen-label="nav-links"] a,[data-screen-label="nav-links"] summary{font-size:14.5px!important}
      nav details{position:relative!important}
      nav details>div{position:absolute!important;top:calc(100% + 9px)!important;left:0!important;right:auto!important;transform:none!important;width:max-content!important;min-width:190px!important;max-width:78vw!important;max-height:66vh!important;overflow-y:auto!important;z-index:140!important}
      body{overflow-x:hidden}
    }
    @media (max-width:400px){ nav img{height:34px!important} }
    nav .lang-switch{display:none!important}
    nav>div:last-child>a{display:none!important}
    nav details>div{max-height:calc(100dvh - 264px)!important;min-height:150px!important;padding-bottom:88px!important;overflow-y:auto!important;-webkit-overflow-scrolling:touch!important;overscroll-behavior:contain!important}
    @media (max-width:1000px){
      nav [data-screen-label="nav-links"]>a{display:none!important}
    }
    .hv0:hover,.hv1:hover,.hv2:hover,.hv3:hover,.hv4:hover,.hv5:hover{opacity:1;transform:scale(1.1)}
    .hv6:hover,.hv7:hover,.hv8:hover,.hv9:hover,.hv10:hover,.hv11:hover,.hv12:hover,.hv13:hover,.hv14:hover,.hv15:hover,.hv16:hover,.hv17:hover,.hv18:hover,.hv19:hover,.hv20:hover{background:#F2EBE1}
    [data-t]{display:inline}
    nav, nav details, nav>div[data-screen-label="nav-links"]{overflow:visible!important}
    @media (max-width:1000px){
      nav{flex-wrap:nowrap!important;align-items:center!important;gap:10px!important}
      nav [data-screen-label="nav-links"]>a{display:none!important}
      nav>div[data-screen-label="nav-links"]{order:0!important;flex:0 0 auto!important;width:auto!important;min-width:0!important;margin:0 0 0 auto!important;overflow:visible!important;justify-content:flex-end!important}
      nav>a:first-child{margin-right:auto!important}
      nav details{position:relative!important;z-index:141!important}
      nav details>summary{display:inline-flex!important;align-items:center!important;justify-content:center!important;min-width:88px!important;height:44px!important;padding:0 18px!important;border-radius:100px!important;border:1px solid rgba(27,21,18,0.24)!important;background:transparent!important;font:700 14px 'Archivo'!important;color:#1B1512!important}
      nav details[open]>summary{background:#1B1512!important;color:#F6EBD9!important;border-color:#1B1512!important}
      nav details>div{position:absolute!important;top:calc(100% + 10px)!important;left:auto!important;right:0!important;transform:none!important;box-sizing:border-box!important;width:min(calc(100vw - 28px),320px)!important;max-width:calc(100vw - 28px)!important;max-height:calc(100dvh - 88px)!important;overflow-y:auto!important;z-index:140!important;padding:8px!important;padding-bottom:10px!important}
      nav details>div>a{display:flex!important;align-items:center!important;min-height:46px!important;padding:0 12px!important}
    }
    @media (max-width:640px){
      nav{flex-wrap:nowrap!important;padding:8px 14px!important}
      nav img{height:34px!important}
      nav>a:first-child{margin-right:auto!important}
      nav>div[data-screen-label="nav-links"]{order:4!important;flex:0 0 auto!important;width:auto!important;min-width:0!important;margin:0!important;overflow:visible!important}
    }
    nav details>div{min-width:240px!important;min-height:0!important;padding-bottom:10px!important;box-sizing:border-box!important}
    .nav-socials{display:flex!important;flex-wrap:wrap;align-items:center;gap:4px;margin-top:6px;padding:10px 2px 2px;border-top:1px solid rgba(27,21,18,0.12)}
    .nav-socials a{display:inline-flex!important;align-items:center;justify-content:center;width:34px;height:34px;min-height:34px!important;padding:0!important;border-radius:10px}
    .nav-socials a:hover{background:#F2EBE1}
    .nav-review{display:flex!important;align-items:center;justify-content:center;min-height:40px!important;color:#C7452B!important;font:700 13px 'Archivo'!important}

'''

I18N = r'''{"es":{"0":"Menú","1":"Nosotros","2":"Reseñas","3":"Preguntas","4":"Más ▾","5":"Menú","6":"Nosotros","7":"Vegano","8":"Reseñas","9":"Preguntas","10":"Blog","11":"Contacto","12":"Ordenar en línea","13":"★ Déjanos una Reseña en Google","14":"Vegano","15":"Ordena Ahora","16":"DESDE LA COCINA","17":"Historias de injera, berbere y café.","18":"Guías, tradiciones y notas de temporada desde nuestra cocina en Skillman St.","19":"Leer la historia destacada","20":"Unirse al boletín","21":"Historia destacada","22":"Todas","23":"Guía","24":"Vegano","25":"Tradición","26":"Sabor","27":"Más historias","28":"BOLETÍN DE BANNA","29":"Notas de temporada, noches de café y mesas llenas.","30":"Recibe avisos de especiales de temporada, noches de café tradicional, menús veganos de ayuno y eventos en Dallas.","31":"Especiales de temporada y platos nuevos","32":"Noches de café tradicional (buna)","33":"Menús veganos de Tsom y ayuno","34":"Eventos del restaurante en Dallas","35":"Tu correo","36":"Nombre (opcional)","37":"Suscribirme","38":"Revisa tu bandeja: ya estás en la lista de Banna.","39":"Al suscribirte aceptas recibir correos de Banna Restaurant & Bar. Cancela cuando quieras.","40":"\"La hospitalidad habesha significa que nadie se va de la mesa con hambre, ni como un extraño.\"","41":"EXPLORAR","42":"Menú","43":"Nosotros","44":"Blog","45":"Vegano","46":"Preguntas","47":"Contacto","48":"SÍGUENOS Y OPINA","49":"★ Déjanos una Reseña en Google","50":"© 2026 Banna Restaurant & Bar. Todos los derechos reservados.","51":"Hecho con amor en Dallas, TX","52":"Volver al blog","53":"Sigue leyendo"},"am":{"0":"ምናሌ","1":"ስለ እኛ","2":"ግምገማዎች","3":"ጥያቄዎች","4":"ተጨማሪ ▾","5":"ምናሌ","6":"ስለ እኛ","7":"ቬጋን","8":"ግምገማዎች","9":"ጥያቄዎች","10":"ብሎግ","11":"አግኙን","12":"በመስመር ላይ ይዘዙ","13":"★ በጉግል ግምገማ ይተውልን","14":"ቬጋን","15":"አሁን ይዘዙ","16":"ከወጥ ቤት","17":"የእንጀራ፣ የበርበሬ እና የቡና ታሪኮች።","18":"ከስኪልማን ጎዳና ወጥ ቤታችን መመሪያዎች፣ ባህሎች እና ወቅታዊ ማስታወሻዎች።","19":"ተለይቶ የቀረበውን ታሪክ ያንብቡ","20":"ለጋዜጣ ይመዝገቡ","21":"ተለይቶ የቀረበ ታሪክ","22":"ሁሉም","23":"መመሪያ","24":"ቬጋን","25":"ባህል","26":"ጣዕም","27":"ተጨማሪ ታሪኮች","28":"የባና ጋዜጣ","29":"ወቅታዊ ማስታወሻዎች፣ የቡና ምሽቶች እና የተሞሉ ጠረጴዛዎች።","30":"ስለ ወቅታዊ ልዩ ምግቦች፣ ባህላዊ የቡና ምሽቶች፣ የቬጋን ጾም ምናሌዎች እና በዳላስ ስለሚደረጉ ዝግጅቶች ማስታወቂያ ይቀበሉ።","31":"ወቅታዊ ልዩ ምግቦች እና አዲስ ምግቦች","32":"ባህላዊ የቡና ምሽቶች","33":"የጾም እና የቬጋን ምናሌዎች","34":"በዳላስ የምግብ ቤት ዝግጅቶች","35":"ኢሜይልዎ","36":"ስም (አማራጭ)","37":"ይመዝገቡኝ","38":"ገቢ መልእክትዎን ይመልከቱ፦ አሁን በባና ዝርዝር ላይ ነዎት።","39":"በመመዝገብ ከባና ሬስቶራንት እና ባር ኢሜይሎችን ለመቀበል ተስማምተዋል። በማንኛውም ጊዜ መውጣት ይችላሉ።","40":"«የሐበሻ እንግዳ ተቀባይነት ማለት ማንም ከጠረጴዛው በረሃብ ወይም እንደ እንግዳ አይሄድም።»","41":"ያስሱ","42":"ምናሌ","43":"ስለ እኛ","44":"ብሎግ","45":"ቬጋን","46":"ጥያቄዎች","47":"አግኙን","48":"ይከተሉን እና ይገምግሙ","49":"★ በጉግል ግምገማ ይተውልን","50":"© 2026 ባና ሬስቶራንት እና ባር። ሁሉም መብቶች የተጠበቁ ናቸው።","51":"በፍቅር በዳላስ ቴክሳስ የተሰራ","52":"ወደ ብሎግ ተመለስ","53":"ማንበብ ይቀጥሉ"},"ti":{"0":"ዝርዝር","1":"ብዛዕባና","2":"ግምገማታት","3":"ሕቶታት","4":"ተወሳኺ ▾","5":"ዝርዝር","6":"ብዛዕባና","7":"ቬጋን","8":"ግምገማታት","9":"ሕቶታት","10":"ብሎግ","11":"ርኸቡና","12":"ብመስመር ኣዘዙ","13":"★ ኣብ ጉግል ግምገማ ግደፉልና","14":"ቬጋን","15":"ሕጂ ኣዘዙ","16":"ካብ ክሽነ","17":"ዛንታታት እንጀራ፣ በርበረን ቡንን።","18":"ካብ ክሽነና ኣብ ስኪልማን ጎደና መምርሒታት፣ ባህልታትን ወቅታዊ መዘኻኸሪታትን።","19":"ነቲ ፍሉይ ዛንታ ኣንብብ","20":"ናብ ጋዜጣ ተመዝገብ","21":"ፍሉይ ዛንታ","22":"ኩሉ","23":"መምርሒ","24":"ቬጋን","25":"ባህሊ","26":"ጣዕሚ","27":"ተወሳኺ ዛንታታት","28":"ጋዜጣ ባና","29":"ወቅታዊ መዘኻኸሪታት፣ ምሸታት ቡንን ዝመልአ ጣውላታትን።","30":"ብዛዕባ ወቅታዊ ፍሉያት፣ ባህላዊ ምሸታት ቡን፣ ናይ ጾም ቬጋን ዝርዝርን ኣብ ዳላስ ዝግበሩ ፍጻመታትን ሓበሬታ ተቐበል።","31":"ወቅታዊ ፍሉያትን ሓደስቲ ብልዕታትን","32":"ባህላዊ ምሸታት ቡን","33":"ናይ ጾምን ቬጋንን ዝርዝር","34":"ኣብ ዳላስ ፍጻመታት ቤት-መግቢ","35":"ኢመይልካ","36":"ስም (ኣማራጺ)","37":"ተመዝገብ","38":"ሳጹንካ ርአ፦ ሕጂ ኣብ ዝርዝር ባና ኣለኻ።","39":"ብምምዝጋብ ካብ ባና ቤት-መግብን መስተን ኢመይል ንምቕባል ተሰማሚዕካ። ኣብ ዝኾነ ግዜ ክትወጽእ ትኽእል።","40":"«ሓበሻዊ ኣቀባብላ ማለት ካብ ጣውላ ብጥሜት ወይ ከም ጋሻ ዝወጽእ የለን ማለት እዩ።»","41":"ርአዩ","42":"ዝርዝር","43":"ብዛዕባና","44":"ብሎግ","45":"ቬጋን","46":"ሕቶታት","47":"ርኸቡና","48":"ስዓቡናን ገምግሙናን","49":"★ ኣብ ጉግል ግምገማ ግደፉልና","50":"© 2026 ባና ቤት-መግብን መስተን። ኩሉ መሰላት ዝተሓለወ እዩ።","51":"ብፍቕሪ ኣብ ዳላስ ተክሳስ ዝተሰርሐ","52":"ናብ ብሎግ ተመለስ","53":"ምንባብ ቀጽል"}}'''


def nav(img_prefix):
    return f'''
  <nav style="position:sticky;top:0;z-index:50;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:14px clamp(20px,5vw,48px);background:rgba(255,247,234,0.92);backdrop-filter:blur(6px);border-bottom:3px solid #1B1512">
    <a href="/" style="display:flex;align-items:center;gap:10px">
      <img src="{img_prefix}img/banna-logo-cropped-transparent.png" alt="Banna Restaurant and Bar logo" style="height:52px;width:auto;display:block">
    </a>
    <div style="display:flex;align-items:center;gap:clamp(10px,2.5vw,28px);flex-wrap:wrap;overflow:visible;justify-content:center;min-width:0;flex:1 1 auto" data-screen-label="nav-links">
      <a href="/menu/" style="font:600 15px 'Archivo';white-space:nowrap"><span data-t="0">Menu</span></a>
      <a href="/about/" style="font:600 15px 'Archivo';white-space:nowrap"><span data-t="1">About</span></a>
      <a href="/reviews/" style="font:600 15px 'Archivo';white-space:nowrap"><span data-t="2">Reviews</span></a>
      <a href="/faq/" style="font:600 15px 'Archivo';white-space:nowrap"><span data-t="3">FAQ</span></a>
      <details style="position:relative">
        <summary style="font:600 15px 'Archivo';white-space:nowrap;cursor:pointer;list-style:none"><span data-t="4">More ▾</span></summary>
        <div style="position:absolute;top:calc(100% + 10px);left:50%;transform:translateX(-50%);background:#FAF7F3;border:1px solid rgba(27,21,18,0.14);border-radius:16px;box-shadow:0 6px 18px rgba(27,21,18,0.08);padding:10px;display:flex;flex-direction:column;gap:4px;min-width:150px;z-index:70">
          <a class="more-page hv6" href="/menu/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="5">Menu</span></a>
          <a class="hv8" href="/vegan/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="7">Vegan</span></a>
          <a class="more-page hv7" href="/about/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="6">About</span></a>
          <a class="more-page hv9" href="/reviews/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="8">Reviews</span></a>
          <a class="hv11" href="/blog/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="10">Blog</span></a>
          <a class="more-page hv10" href="/faq/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="9">FAQ</span></a>
          <a class="hv13" href="/contact/" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="11">Contact</span></a>
          <a class="hv14" href="/menu/#order" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="12">Order Online</span></a>
          <div class="nav-socials">
            <a href="https://www.instagram.com/banna_restaurant/" target="_blank" rel="noopener" aria-label="Instagram" title="Instagram"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="6" stroke="#1B1512" stroke-width="2"></rect><circle cx="12" cy="12" r="4.5" stroke="#1B1512" stroke-width="2"></circle><circle cx="17.3" cy="6.7" r="1.3" fill="#1B1512"></circle></svg></a>
            <a href="https://www.tiktok.com/@banna_restaurant" target="_blank" rel="noopener" aria-label="TikTok" title="TikTok"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M16 3c.4 2.3 1.9 3.9 4 4.2v3.1c-1.5 0-2.9-.5-4-1.3v6.4c0 3.4-2.7 6.1-6.1 6.1S3.8 18.8 3.8 15.4 6.5 9.3 9.9 9.3c.4 0 .8 0 1.1.1v3.2a3 3 0 1 0 2.1 2.9V3H16Z" fill="#1B1512"></path></svg></a>
            <a href="https://www.facebook.com/profile.php?id=61593342351493" target="_blank" rel="noopener" aria-label="Facebook" title="Facebook"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="10" stroke="#1B1512" stroke-width="2"></circle><path d="M13.5 21V13h2.2l.3-2.6h-2.5V8.8c0-.75.2-1.26 1.28-1.26h1.37V5.2C15.9 5.14 15.1 5 14.2 5c-2.1 0-3.5 1.28-3.5 3.63v2.02H8.5V13h2.2v8h2.8Z" fill="#1B1512"></path></svg></a>
            <a href="https://www.youtube.com/@BannaRestaurantandBar" target="_blank" rel="noopener" aria-label="YouTube" title="YouTube"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="2.5" y="6" width="19" height="12" rx="3.2" stroke="#1B1512" stroke-width="1.8"></rect><path d="M10.4 9.4v5.2L15.2 12 10.4 9.4Z" fill="#1B1512"></path></svg></a>
            <a href="https://x.com/BannaRestaurant" target="_blank" rel="noopener" aria-label="X" title="X"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 4h4.2l4.1 5.7L16.8 4H20l-6.1 7.2L20.2 20h-4.2l-4.5-6.2L7.2 20H4l6.5-7.6L4 4Z" fill="#1B1512"></path></svg></a>
            <a href="https://www.linkedin.com/company/banna-resturant-and-bar/" target="_blank" rel="noopener" aria-label="LinkedIn" title="LinkedIn"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3" stroke="#1B1512" stroke-width="1.8"></rect><path d="M8 10.2V17M8 7.4v.2M11.2 17v-4.1c0-1.5.9-2.5 2.3-2.5 1.3 0 2.1.9 2.1 2.5V17" stroke="#1B1512" stroke-width="1.8" stroke-linecap="round"></path></svg></a>
            <a href="https://www.yelp.com/biz/banna-restaurant-and-bar-dallas-4" target="_blank" rel="noopener" aria-label="Yelp" title="Yelp"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M11 3.2a1.4 1.4 0 0 0-1.9 1.3l.3 6.8a1.3 1.3 0 0 0 2.1 1l3.6-3.2a1.4 1.4 0 0 0-.3-2.3L11.4 3.4a1.3 1.3 0 0 0-.4-.2Z" fill="#1B1512"></path><path d="M6.7 13.4a1.3 1.3 0 0 0-1.6 1.6l1.4 4.4a1.4 1.4 0 0 0 2.2.7l4-2.9a1.3 1.3 0 0 0-.5-2.4l-5.5-1.4Z" fill="#1B1512" opacity=".75"></path><path d="M13.5 15.9a1.3 1.3 0 0 0-1.8 1.6l1.9 4.4a1.4 1.4 0 0 0 2.4.2l2.5-3.7a1.3 1.3 0 0 0-.9-2Z" fill="#1B1512" opacity=".55"></path><path d="M18.3 10.3a1.3 1.3 0 0 0 0-2.1l-4-2.5a1.4 1.4 0 0 0-2 1.6l1.2 4.5a1.3 1.3 0 0 0 2.1.7l2.7-2.2Z" fill="#1B1512" opacity=".9"></path></svg></a>
            <a href="https://share.google/0nRGXuikmYu6KPP50" target="_blank" rel="noopener" aria-label="Google Business Profile" title="Google Business Profile"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M21.6 12.23c0-.68-.06-1.36-.18-2H12v3.79h5.4a4.62 4.62 0 0 1-2 3.03v2.5h3.23c1.9-1.75 2.97-4.32 2.97-7.32Z" fill="#1B1512"></path><path d="M12 22c2.7 0 4.97-.89 6.63-2.42l-3.23-2.5c-.9.6-2.06.95-3.4.95-2.6 0-4.8-1.76-5.6-4.12H3.07v2.58A10 10 0 0 0 12 22Z" fill="#1B1512" opacity=".7"></path><path d="M6.4 13.91a6 6 0 0 1 0-3.82V7.51H3.07a10 10 0 0 0 0 8.98l3.33-2.58Z" fill="#1B1512" opacity=".5"></path><path d="M12 5.98c1.47 0 2.79.5 3.82 1.5l2.87-2.87A9.6 9.6 0 0 0 12 2a10 10 0 0 0-8.93 5.51l3.33 2.58c.8-2.36 3-4.11 5.6-4.11Z" fill="#1B1512" opacity=".85"></path></svg></a>
          </div>
          <a class="nav-review hv19" href="https://g.page/r/CTMm5qcwNgbJEAE/review" target="_blank" rel="noopener" style="font:600 14px 'Archivo';white-space:nowrap;padding:8px 10px;border-radius:10px"><span data-t="13">★ Leave a Google Review</span></a>
        </div>
      </details>
    </div>
    <div style="display:flex;align-items:center;gap:12px;flex-shrink:0">
      <a class="hv21" href="/vegan/" style="display:inline-flex;align-items:center;gap:7px;background:#3E6B2E;color:#FFFFFF;font:600 13px 'Archivo';padding:9px 16px;border-radius:100px;border:1px solid rgba(27,21,18,0.14);white-space:nowrap"><span data-t="14">Vegan</span></a>
      <a class="hv22" href="https://banna-restaurant.cloveronline.com/menu/all" style="background:#C7452B;color:#FFFFFF;font:600 13px 'Archivo';padding:9px 18px;border-radius:100px;border:1px solid rgba(27,21,18,0.14);white-space:nowrap"><span data-t="15">Order Now</span></a>
    </div>
  </nav>
'''


def footer(img_prefix):
    return f'''
  <div class="ribbon" data-screen-label="ribbon-bottom" aria-hidden="true">
    <div class="ribbon-track">
      <div class="ribbon-item"><span style="font-weight:700">★ 4.8 on Google</span><span style="opacity:.45">◦</span>Injera made from scratch every day<span style="opacity:.45">◦</span>Family-style platters made for sharing<span style="opacity:.45">◦</span>Dallas, Texas — 9560 Skillman St #120<span style="opacity:.45">◦</span>Bar till 2 AM · Kitchen till 10 PM<span style="opacity:.45">◦</span>Vegan &amp; fasting plates all day<span style="opacity:.45">◦</span></div>
      <div class="ribbon-item"><span style="font-weight:700">★ 4.8 on Google</span><span style="opacity:.45">◦</span>Injera made from scratch every day<span style="opacity:.45">◦</span>Family-style platters made for sharing<span style="opacity:.45">◦</span>Dallas, Texas — 9560 Skillman St #120<span style="opacity:.45">◦</span>Bar till 2 AM · Kitchen till 10 PM<span style="opacity:.45">◦</span>Vegan &amp; fasting plates all day<span style="opacity:.45">◦</span></div>
    </div>
  </div>
  <footer class="site-footer" data-screen-label="footer">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="{img_prefix}img/banna-logo-cropped-transparent.png" alt="Banna Restaurant and Bar logo">
        <p><span data-t="40">"Habesha hospitality means no one leaves the table hungry, or a stranger."</span></p>
        <p>Eritrean &amp; Ethiopian Restaurant and Bar · 9560 Skillman St #120, Dallas, TX 75243</p>
        <div class="footer-col" style="margin-top:10px">
          <a href="tel:+12147580752" style="color:#B07A2B">(214) 758-0752</a>
          <a href="mailto:Banna9560@gmail.com" style="color:#B07A2B">Banna9560@gmail.com</a>
          <span style="color:#B8A88E">Bar open daily 11 AM – 2 AM · Kitchen till 10 PM</span>
        </div>
      </div>
      <div class="footer-links">
        <div>
          <div class="footer-col-title"><span data-t="41">EXPLORE</span></div>
          <div class="footer-col">
            <a href="/menu/"><span data-t="42">Menu</span></a>
            <a href="/about/"><span data-t="43">About</span></a>
            <a href="/blog/"><span data-t="44">Blog</span></a>
            <a href="/vegan/"><span data-t="45">Vegan</span></a>
            <a href="/faq/"><span data-t="46">FAQ</span></a>
            <a href="/contact/"><span data-t="47">Contact</span></a>
            <a href="/blog/#newsletter">Newsletter</a>
            <a href="/menu/#order">Order Online</a>
          </div>
        </div>
        <div>
          <div class="footer-col-title"><span data-t="48">FOLLOW &amp; REVIEW</span></div>
          <div class="footer-col">
            <a href="https://www.instagram.com/banna_restaurant/" target="_blank" rel="noopener">Instagram</a>
            <a href="https://www.facebook.com/profile.php?id=61593342351493" target="_blank" rel="noopener">Facebook</a>
            <a href="https://www.tiktok.com/@banna_restaurant" target="_blank" rel="noopener">TikTok</a>
            <a href="https://www.yelp.com/biz/banna-restaurant-and-bar-dallas-4" target="_blank" rel="noopener">Yelp</a>
            <a href="https://g.page/r/CTMm5qcwNgbJEAE/review" target="_blank" rel="noopener"><span data-t="49">★ Leave us a Google Review</span></a>
          </div>
        </div>
      </div>
    </div>
    <div class="footer-base">
      <p><span data-t="50">© 2026 Banna Restaurant &amp; Bar. All rights reserved.</span></p>
      <p><span data-t="51">Made with love in Dallas, TX</span></p>
    </div>
  </footer>
'''


def newsletter_block(source, compact=False):
    pad = "clamp(40px,7vw,72px)" if compact else "clamp(56px,9vw,96px)"
    return f'''
  <section class="newsletter section" id="newsletter" data-screen-label="newsletter" style="padding:{pad} clamp(20px,5vw,48px)">
    <div class="wrap newsletter-grid">
      <div>
        <div class="section-kicker" style="color:#E8B26A"><span data-t="28">BANNA NEWSLETTER</span></div>
        <h2><span data-t="29">Seasonal notes, coffee nights, and full tables.</span></h2>
        <p class="lead"><span data-t="30">Get word of seasonal specials, traditional coffee nights, vegan fasting menus, and Dallas restaurant events.</span></p>
        <ul class="perk-list">
          <li><span data-t="31">Seasonal specials and new plates</span></li>
          <li><span data-t="32">Traditional coffee (buna) nights</span></li>
          <li><span data-t="33">Vegan Tsom and fasting menus</span></li>
          <li><span data-t="34">Dallas restaurant events</span></li>
        </ul>
      </div>
      <div class="signup-card">
        <h3>Join the table list</h3>
        <p class="hint">A short note when something is worth leaving the house for. No daily inbox clutter.</p>
        <form class="signup-form" data-newsletter-form data-source="{source}" novalidate>
          <label for="nl-name-{source.replace(" ","-")}">Name <span style="font-weight:400;color:#63513F">(optional)</span></label>
          <input id="nl-name-{source.replace(" ","-")}" type="text" name="name" autocomplete="name" placeholder="Your name">
          <label for="nl-email-{source.replace(" ","-")}"><span data-t="35">Your email</span></label>
          <input id="nl-email-{source.replace(" ","-")}" type="email" name="email" required autocomplete="email" inputmode="email" placeholder="you@email.com">
          <p class="form-error" data-form-error hidden role="alert"></p>
          <button class="btn btn-primary" type="submit"><span data-t="37">Subscribe</span></button>
        </form>
        <p class="form-success" data-form-success hidden role="status" tabindex="-1"><span data-t="38">You're on the list — watch your inbox for a note from Banna.</span></p>
        <p class="fine"><span data-t="39">By signing up you agree to receive emails from Banna Restaurant &amp; Bar. Unsubscribe anytime.</span></p>
      </div>
    </div>
  </section>
'''


def head(title, description, canonical, img_prefix, css_href, preload, extra_ld=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="YVP5F9O3p79gfH5Fa-7eeqNoMP1qU7tPxDP2pk967j0" />
<title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow">
  <meta name="author" content="Banna Restaurant and Bar">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="https://bannarestaurant.com/img/banna-cover.jpg">
  <meta property="og:url" content="{canonical}">
  <meta property="og:site_name" content="Banna Restaurant and Bar">
  <meta property="og:locale" content="en_US">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="https://bannarestaurant.com/img/banna-cover.jpg">
  <meta name="theme-color" content="#C7452B">
  <link rel="icon" href="{img_prefix}img/banna-favicon.png">
  <link rel="preload" as="image" href="{preload}" fetchpriority="high">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600..800&amp;family=Archivo:wght@400..900&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{css_href}">
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-9Y5F9Q5H4E"></script>
  <script>
  /* Klaviyo still waits for first interaction (or 3.5s idle) so it never blocks first paint */
  (function(){{
    var fired=false;
    function load(){{
      if(fired)return; fired=true;
      var k=document.createElement('script');
      k.async=true; k.src='https://static.klaviyo.com/onsite/js/klaviyo.js?company_id=Yjj7RU';
      document.head.appendChild(k);
    }}
    ['pointerdown','keydown','touchstart','scroll'].forEach(function(e){{
      window.addEventListener(e, load, {{once:true, passive:true}});
    }});
    if('requestIdleCallback' in window){{requestIdleCallback(load,{{timeout:3500}});}}else{{setTimeout(load,3500);}}
  }})();
  </script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-9Y5F9Q5H4E');
    gtag('config', 'AW-16929805337', {{allow_enhanced_conversions: true}});
  </script>
  <script>!function(){{if(!window.klaviyo){{window._klOnsite=window._klOnsite||[];try{{window.klaviyo=new Proxy({{}},{{get:function(n,i){{return"push"===i?function(){{var n;(n=window._klOnsite).push.apply(n,arguments)}}:function(){{for(var n=arguments.length,o=new Array(n),w=0;w<n;w++)o[w]=arguments[w];var t="function"==typeof o[o.length-1]?o.pop():void 0,e=new Promise((function(n){{window._klOnsite.push([i].concat(o,[function(i){{t&&t(i),n(i)}}]))}}));return e}}}}}})}}catch(n){{window.klaviyo=window.klaviyo||[],window.klaviyo.push=function(){{var n;(n=window._klOnsite).push.apply(n,arguments)}}}}}}}}();</script>
  {extra_ld}
  <style>
{NAV_CSS}
  </style>
</head>
'''


def scripts(js_prefix, banna_prefix):
    return f'''
<script id="i18n" type="application/json">{I18N}</script>
<script src="/klaviyo-gift.js" defer></script>
<script src="{banna_prefix}banna-config.js" defer></script>
<script src="{banna_prefix}banna.js" defer></script>
<script src="{js_prefix}blog.js" defer></script>
</body>
</html>
'''


STORIES = [
    {
        "slug": "first-timers-guide",
        "cat": "guide",
        "cat_label": "Guide",
        "title": "A First-Timer's Guide to Injera and Sharing Platters",
        "deck": "How to sit down at a Habesha table, tear injera with your right hand, and share a platter the way Dallas first-timers wish someone had told them.",
        "img": "meat-veggie-combo.jpg",
        "alt": "A sharing platter of meat, vegetables, and rolled injera at Banna",
        "read": "7 min read",
        "body": '''
        <p>If this is your first Eritrean or Ethiopian meal, the plate can look like a celebration you were not briefed on. Injera, stews, salads, and rolled bread sit together on one tray. Forks are optional. The meal is meant to be shared. At Banna on Skillman Street, that is still how we like to serve it.</p>
        <h2>Injera is the plate, the utensil, and the bread</h2>
        <p>Injera is a spongy, slightly tangy flatbread made from fermented teff flour. It lines the platter, soaks up the wats, and becomes the utensil. Tear a piece with your right hand, pinch a bite of stew or vegetable, and eat. The left hand stays off the shared bread. If you want extra, ask for a side of injera — we make it from scratch every day.</p>
        <h2>Start with a combo if you are new</h2>
        <p>A sharing platter is the easiest first order. Our Meat &amp; Veggie Combo puts tibs, a wat, lentils, greens, and salads on one injera so the table can taste both the simmered side of the kitchen and the sizzling side. The Veggie Special Combo does the same for a fully plant-based table. Come hungry: these trays are built for two to four people, not a solo lunch you hide from your friends.</p>
        <div class="article-note">A good first visit: one combo, extra injera if the table is large, and coffee at the end if you have time. Ask your server to walk you through the plate. Habesha hospitality means nobody is left guessing.</div>
        <h2>Tibs, wats, and how spicy is spicy</h2>
        <p>Tibs are sautéed meat dishes — lamb, beef, or chicken — often finished with onion, rosemary, jalapeño, and awaze or a milder sauce. Wats are slow-simmered stews built on berbere, the red chile-and-spice blend behind Key Wat and many meat stews. Heat is real, but it is not a dare. Tell your server if you want mild, and lean on shiro, lentils, or cabbage if you want warmth without fire.</p>
        <h2>Eat with people, not in a hurry</h2>
        <p>These meals were built for company. Order for the table, pass the platter, and stay for tea or buna if the night is still young. The restaurant and bar are open daily from 11am to 2am at 9560 Skillman St #120. The kitchen closes at 10pm. Walk-ins are welcome. If you are feeding a group, call (214) 758-0752 and we will help you build the tray.</p>
        ''',
    },
    {
        "slug": "vegan-tsom",
        "cat": "vegan",
        "cat_label": "Vegan",
        "title": "Year-Round Vegan Tsom: Fasting Plates at Banna",
        "deck": "Tsom is the Orthodox fasting tradition behind some of the best vegan food in Eritrean and Ethiopian cooking. At Banna, those plates stay on the menu every day of the year.",
        "img": "veggie-platter-wide.jpg",
        "alt": "A colorful vegan platter of lentils, greens, stews, and injera",
        "read": "6 min read",
        "body": '''
        <p>In Eritrean and Ethiopian Orthodox Christian life, Tsom is a fasting season when many people set aside meat, dairy, eggs, and sometimes oil-rich cooking. The kitchen answered with lentils, split peas, chickpeas, collard greens, cabbage, beets, and stews that do not need butter to taste complete. That tradition is why Habesha food is one of the most generous vegan cuisines in the world.</p>
        <h2>Fasting food is not a side menu</h2>
        <p>A fasting platter — often called beyaynetu, a combination of many dishes — is a full meal. Misir wat (red lentils), kik alicha (yellow split peas), gomen (collard greens), atkilt (cabbage and vegetables), shiro (chickpea stew), and salad sit together on injera. The flavors come from onion, garlic, ginger, berbere, turmeric, and time. Nothing is standing in for meat. The vegetables are the point.</p>
        <h2>We serve it every day, not only during Lent</h2>
        <p>Guests ask us this constantly: do you only make vegan food during fasting seasons? No. Banna's Veggie Special Combo and vegan platters are on the menu year-round. Dallas has plenty of vegan diners who are not observing Tsom, and plenty of guests who are. Both should be able to sit down on a Tuesday in July and eat well.</p>
        <div class="article-note">Injera made from teff is naturally vegan. Ask if you need a fully fasting plate with no niter kibbeh (spiced butter) — our kitchen already cooks a deep bench of dishes that way.</div>
        <h2>What to order if you eat vegan</h2>
        <p>Start with the Veggie Special Combo if you want the full picture. Add shiro if you love a thick, savory stew you can scoop for days. Gomen and cabbage sides travel well. If someone at the table eats meat, a mixed platter still works: vegan dishes and tibs can share the same injera without anyone feeling like they ordered the compromise meal.</p>
        <p>Read more about our plant-based plates on the <a href="/vegan/">vegan menu page</a>, or come in and let the platter speak for itself.</p>
        ''',
    },
    {
        "slug": "buna-coffee-ceremony",
        "cat": "tradition",
        "cat_label": "Tradition",
        "title": "The Buna Ceremony: Coffee as Hospitality",
        "deck": "Ethiopia is the birthplace of coffee. In Eritrean and Ethiopian homes, buna is a ceremony of roasting, pouring, and staying long enough for a second cup.",
        "img": "jebena-bunna-ceremony.jpg",
        "alt": "A clay jebena pouring coffee into small cups during a buna ceremony",
        "read": "6 min read",
        "body": '''
        <p>Buna — coffee — is older here than the café. Ethiopia is the birthplace of Coffea arabica, and in Eritrean and Ethiopian homes the coffee ceremony is how guests are welcomed, how neighbors linger, and how a meal finds its ending. At Banna, we still treat it that way: roast, grind, brew, and pour, with the scent of the beans arriving before the cup does.</p>
        <h2>What happens in a ceremony</h2>
        <p>Green beans are roasted until they shine, then ground. The coffee brews in a jebena, the round clay pot with a long neck and a pouring spout. The first round is often called abol, the second tona, the third baraka — a blessing. Cups are small. The point is not a giant mug on the way out the door. The point is to sit.</p>
        <h2>Incense, popcorn, and time</h2>
        <p>A full ceremony often includes incense and a snack such as popcorn. The room changes. Conversation slows down. That is intentional. Coffee here is hospitality, not a caffeine delivery system. If you have only ever had coffee as a commute ritual, the ceremony can feel almost formal — and then, after the first pour, it feels like being invited in.</p>
        <div class="article-note">Ask your server for the coffee ceremony. We pour throughout the day at varying times, because roasting and brewing on the spot takes a little while. It is worth the wait.</div>
        <h2>How to drink it</h2>
        <p>Some guests take buna black. Others add sugar. Milk is less traditional in a ceremony, though we also serve espresso drinks if that is what you want after dinner. Stay for more than one cup if you can. The second pour is often the one people remember.</p>
        <p>If you are planning a gathering, mention the ceremony when you call. It turns a meal into an evening.</p>
        ''',
    },
    {
        "slug": "berbere-wats-tibs",
        "cat": "flavor",
        "cat_label": "Flavor",
        "title": "Berbere, Slow Wats, and Sizzling Tibs",
        "deck": "What goes into the red spice blend, why wats need time, and how tibs became the skillet dish Dallas keeps ordering.",
        "img": "shekla-beef-tibs.jpg",
        "alt": "Sizzling shekla beef tibs in a clay skillet with injera and salad",
        "read": "7 min read",
        "body": '''
        <p>If injera is the table, berbere is the color of the kitchen. The blend is deep red, warm, and layered — chile, garlic, ginger, fenugreek, korarima, rue, and more, depending on the house. At Banna we treat berbere as a foundation, not a sprinkle. It goes into wats that simmer until the oil rises, and it shows up in awaze, the sauce that clings to lamb tibs.</p>
        <h2>Wats are stews with patience</h2>
        <p>A wat is not a quick pan sauce. Onions cook down first, often for a long time, until they are sweet and almost jammy. Then the spices bloom, the liquid goes in, and the pot stays on the heat until the flavors marry. Key Wat is the deep red, berbere-forward stew. Alicha is the milder, turmeric-gold cousin. Doro Wat, chicken with egg, is the celebration dish many guests come looking for. Lentil wats prove the same method works without meat.</p>
        <h2>Tibs are the other tempo</h2>
        <p>Tibs move fast. Cubed beef, lamb, or chicken hit a hot pan with onion, rosemary, and chile, then arrive still sizzling. Shekla Beef Tibs come in a clay dish that keeps the heat at the table. Awaze Lamb Tibs lean tangy and rich rather than simply hot. If you want drama and aroma, order tibs. If you want depth and a sauce that soaks the injera, order a wat. Most tables want both.</p>
        <div class="article-note">First time with berbere? Pair a wat with a milder side — cabbage, lentils, or salad — and extra injera. The bread cools the chile and carries the spice.</div>
        <h2>Why we talk about the spice at all</h2>
        <p>Berbere is easy to flatten into "Ethiopian chili powder." It is more interesting than that. The blend changes from kitchen to kitchen, and the best versions taste toasted, floral, and warm rather than only hot. When a wat is right, you taste the onion and the chile and the long simmer together. That is the flavor we are chasing on Skillman Street.</p>
        <p>See the current tibs and wats on the <a href="/menu/">menu</a>, or order a combo and let the platter introduce you.</p>
        ''',
    },
]


def listing_page():
    img = "../"
    featured = STORIES[0]
    cards = []
    for s in STORIES[1:]:
        cards.append(f'''
        <a class="card" data-story="{s["cat"]}" href="/blog/{s["slug"]}/">
          <div class="card-photo"><img src="{img}img/{s["img"]}" alt="{s["alt"]}" width="800" height="500" loading="lazy" decoding="async"></div>
          <div class="card-body">
            <div class="meta"><span>{s["cat_label"]}</span><span>{s["read"]}</span></div>
            <h3>{s["title"]}</h3>
            <p>{s["deck"]}</p>
            <span class="read">Read the story →</span>
          </div>
        </a>''')
    ld = '''<script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Blog",
    "name": "Banna Blog",
    "url": "https://bannarestaurant.com/blog/",
    "description": "Stories from Banna Restaurant and Bar in Dallas: injera, vegan Tsom plates, the buna coffee ceremony, and berbere wats.",
    "publisher": { "@type": "Restaurant", "name": "Banna Restaurant and Bar" }
  }
  </script>'''
    html = head(
        "Banna Blog &amp; Newsletter | Eritrean &amp; Ethiopian Stories from Dallas",
        "Stories from Banna Restaurant and Bar on Skillman St: a first-timer's guide to injera, year-round vegan Tsom plates, the buna coffee ceremony, and berbere wats. Join the newsletter.",
        "https://bannarestaurant.com/blog/",
        img, "blog.css", f"{img}img/menu-hero-spread.jpg", ld,
    )
    html += f'''<body>
<klaviyo-gift></klaviyo-gift>
<div style="min-height:100vh;background:#FAF7F3;overflow-x:clip">
{SOCIAL}
{nav(img)}
  <header class="blog-hero">
    <div class="blog-hero-media">
      <img src="{img}img/menu-hero-spread.jpg" alt="A table of tibs, pasta, stews, and injera at Banna" width="1400" height="900">
    </div>
    <div class="blog-hero-inner">
      <div class="kicker"><span data-t="16">FROM THE KITCHEN</span></div>
      <h1><span data-t="17">Stories of injera, berbere, and coffee.</span></h1>
      <p class="lead"><span data-t="18">Guides, traditions, and seasonal notes from our kitchen on Skillman St in Dallas.</span></p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="/blog/{featured["slug"]}/"><span data-t="19">Read the featured story</span></a>
        <a class="btn btn-ghost" href="#newsletter"><span data-t="20">Join the newsletter</span></a>
      </div>
    </div>
  </header>

  <section class="section" data-screen-label="featured-story">
    <div class="wrap">
      <div class="section-kicker"><span data-t="21">FEATURED STORY</span></div>
      <a class="featured" data-featured data-story="{featured["cat"]}" href="/blog/{featured["slug"]}/">
        <div class="featured-photo">
          <img src="{img}img/{featured["img"]}" alt="{featured["alt"]}" width="1000" height="800">
        </div>
        <div class="featured-copy">
          <div class="meta"><span class="chip">{featured["cat_label"]}</span><span>{featured["read"]}</span></div>
          <h2>{featured["title"]}</h2>
          <p>{featured["deck"]}</p>
          <span class="read" style="font:700 14px Archivo;color:#C7452B">Read the full guide →</span>
        </div>
      </a>
    </div>
  </section>

  <section class="section" style="padding-top:0" data-screen-label="story-grid">
    <div class="wrap">
      <div class="section-head">
        <div>
          <div class="section-kicker">THE JOURNAL</div>
          <h2><span data-t="27">More stories from the table</span></h2>
        </div>
      </div>
      <div class="filters" data-blog-filters role="toolbar" aria-label="Filter stories">
        <button type="button" class="filter-on" data-filter="all" aria-pressed="true"><span data-t="22">All</span></button>
        <button type="button" data-filter="guide" aria-pressed="false"><span data-t="23">Guide</span></button>
        <button type="button" data-filter="vegan" aria-pressed="false"><span data-t="24">Vegan</span></button>
        <button type="button" data-filter="tradition" aria-pressed="false"><span data-t="25">Tradition</span></button>
        <button type="button" data-filter="flavor" aria-pressed="false"><span data-t="26">Flavor</span></button>
      </div>
      <div class="story-grid">
        {''.join(cards)}
      </div>
    </div>
  </section>
{newsletter_block("Blog newsletter")}
{footer(img)}
</div>
{scripts("", "../")}
'''
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def article_page(story):
    img = "../../"
    related = [s for s in STORIES if s["slug"] != story["slug"]][:3]
    rel_html = []
    for s in related:
        rel_html.append(f'''
        <a class="card" href="/blog/{s["slug"]}/">
          <div class="card-photo"><img src="{img}img/{s["img"]}" alt="{s["alt"]}" width="640" height="400" loading="lazy" decoding="async"></div>
          <div class="card-body">
            <div class="meta"><span>{s["cat_label"]}</span></div>
            <h3>{s["title"]}</h3>
            <span class="read">Read →</span>
          </div>
        </a>''')
    ld = f'''<script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "{story["title"]}",
    "description": "{story["deck"]}",
    "image": "https://bannarestaurant.com/img/{story["img"]}",
    "author": {{ "@type": "Organization", "name": "Banna Restaurant and Bar" }},
    "publisher": {{ "@type": "Organization", "name": "Banna Restaurant and Bar", "logo": {{ "@type": "ImageObject", "url": "https://bannarestaurant.com/img/banna-logo-cropped-transparent.png" }} }},
    "mainEntityOfPage": "https://bannarestaurant.com/blog/{story["slug"]}/"
  }}
  </script>'''
    html = head(
        f'{story["title"]} | Banna Blog',
        story["deck"].replace('"', "&quot;"),
        f'https://bannarestaurant.com/blog/{story["slug"]}/',
        img, "../blog.css", f'{img}img/{story["img"]}', ld,
    )
    html += f'''<body>
<klaviyo-gift></klaviyo-gift>
<div style="min-height:100vh;background:#FAF7F3;overflow-x:clip">
{SOCIAL}
{nav(img)}
  <header class="article-hero">
    <div class="article-hero-inner">
      <p style="margin:0 0 12px"><a href="/blog/" style="color:#E8B26A;font:600 13px Archivo"><span data-t="52">Back to the blog</span></a></p>
      <div class="meta" style="color:#E8B26A"><span class="chip">{story["cat_label"]}</span><span>{story["read"]}</span></div>
      <h1>{story["title"]}</h1>
      <p class="deck">{story["deck"]}</p>
    </div>
    <div class="article-cover">
      <img src="{img}img/{story["img"]}" alt="{story["alt"]}" width="1200" height="640">
    </div>
  </header>
  <article class="article-shell">
    <div class="article-body">
      {story["body"]}
    </div>
  </article>
  <section class="related wrap">
    <h2><span data-t="53">Keep reading</span></h2>
    <div class="related-grid">
      {''.join(rel_html)}
    </div>
  </section>
{newsletter_block("Blog article newsletter", compact=True)}
{footer(img)}
</div>
{scripts("../", "../../")}
'''
    out = ROOT / story["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    listing_page()
    for story in STORIES:
        article_page(story)
    print("wrote blog pages")
