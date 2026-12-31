(function () {
  var KEY = "ptc-lang-suggest";
  var NAMES = {
    en: "English",
    es: "Español",
    pt: "Português",
    fil: "Filipino",
    ceb: "Cebuano",
    vi: "Tiếng Việt",
    id: "Bahasa Indonesia",
    fr: "Français",
    sw: "Kiswahili",
    am: "አማርኛ",
    ht: "Kreyòl ayisyen",
    hi: "हिन्दी",
    bn: "বাংলা",
    ne: "नेपाली",
    ur: "اردو",
    my: "မြန်မာ",
    km: "ខ្មែរ",
    lo: "ລາວ",
    th: "ไทย",
    "zh-Hans": "简体中文",
    "zh-Hant": "繁體中文",
    ja: "日本語",
    ko: "한국어",
    ms: "Bahasa Melayu",
    dz: "རྫོང་ཁ",
    ar: "العربية",
    ru: "Русский",
    ro: "Română",
    hu: "Magyar",
    mk: "Македонски",
    de: "Deutsch",
    sv: "Svenska"
  };
  var PROMPT = {
    en: "View this page in English?",
    es: "Ver esta página en Español?",
    pt: "Ver esta página em Português?",
    fil: "Tingnan ang pahinang ito sa Filipino?",
    ceb: "Tan-awa kini nga panid sa Cebuano?",
    vi: "Xem trang này bằng Tiếng Việt?",
    id: "Lihat halaman ini dalam Bahasa Indonesia?",
    fr: "Voir cette page en français?",
    sw: "Tazama ukurasa huu kwa Kiswahili?",
    am: "ይህን ገጽ በአማርኛ ይመልከቱ?",
    ht: "Wè paj sa a an kreyòl ayisyen?",
    hi: "यह पृष्ठ हिन्दी में देखें?",
    bn: "এই পৃষ্ঠা বাংলায় দেখবেন?",
    ne: "यो पृष्ठ नेपालीमा हेर्नुहुन्छ?",
    ur: "یہ صفحہ اردو میں دیکھیں؟",
    my: "ဤစာမျက်နှာကို မြန်မာဘာသာဖြင့် ကြည့်မလား?",
    km: "មើលទំព័រនេះជាភាសាខ្មែរ?",
    lo: "ເບິ່ງໜ້ານີ້ເປັນພາສາລາວ?",
    th: "ดูหน้านี้เป็นภาษาไทย?",
    "zh-Hans": "用简体中文查看此页？",
    "zh-Hant": "用繁體中文查看此頁？",
    ja: "このページを日本語で見ますか？",
    ko: "이 페이지를 한국어로 볼까요?",
    ms: "Lihat halaman ini dalam Bahasa Melayu?",
    dz: "ཤོག་ངོས་འདི་རྫོང་ཁར་ལྟ་ཡིན་ནམ།",
    ar: "عرض هذه الصفحة بالعربية؟",
    ru: "Открыть эту страницу по-русски?",
    ro: "Vedeți pagina aceasta în română?",
    hu: "Megnézi ezt az oldalt magyarul?",
    mk: "Да ја видите страницава на македонски?",
    de: "Diese Seite auf Deutsch ansehen?",
    sv: "Visa den här sidan på svenska?"
  };
  var DISMISS = {
    en: "Dismiss",
    es: "Cerrar",
    pt: "Fechar",
    fil: "Isara",
    ceb: "Sirad-i",
    vi: "Đóng",
    id: "Tutup",
    fr: "Fermer",
    sw: "Funga",
    am: "ዝጋ",
    ht: "Fèmen",
    hi: "बंद करें",
    bn: "বন্ধ করুন",
    ne: "बन्द गर्नुहोस्",
    ur: "بند کریں",
    my: "ပိတ်ရန်",
    km: "បិទ",
    lo: "ປິດ",
    th: "ปิด",
    "zh-Hans": "关闭",
    "zh-Hant": "關閉",
    ja: "閉じる",
    ko: "닫기",
    ms: "Tutup",
    dz: "ཁ་རྒྱག",
    ar: "إغلاق",
    ru: "Закрыть",
    ro: "Închide",
    hu: "Bezárás",
    mk: "Затвори",
    de: "Schließen",
    sv: "Stäng"
  };
  // Browser language wins. Country is only used when no site language is listed.
  // The Philippines maps to Filipino. Cebuano appears when the browser language is ceb.
  var COUNTRY = {
    ES: "es", MX: "es", GT: "es", HN: "es", SV: "es", NI: "es", CR: "es", PA: "es",
    CU: "es", DO: "es", PR: "es", CO: "es", VE: "es", EC: "es", PE: "es", BO: "es",
    PY: "es", CL: "es", AR: "es", UY: "es", GQ: "es",
    PT: "pt", BR: "pt", AO: "pt", MZ: "pt", CV: "pt", GW: "pt", ST: "pt", TL: "pt",
    PH: "fil", VN: "vi", ID: "id",
    FR: "fr", BJ: "fr", BI: "fr", CD: "fr", CI: "fr", TG: "fr", RW: "fr",
    HT: "ht", KE: "sw", TZ: "sw", UG: "sw", ET: "am", IN: "hi", BD: "bn",
    NP: "ne", PK: "ur", MM: "my", KH: "km", LA: "lo", TH: "th", CN: "zh-Hans",
    HK: "zh-Hant", MO: "zh-Hant", TW: "zh-Hant", JP: "ja", KR: "ko", MY: "ms",
    BT: "dz", IQ: "ar", KW: "ar", SA: "ar", RU: "ru", RO: "ro", MD: "ro",
    HU: "hu", MK: "mk", DE: "de", SE: "sv"
  };

  function mapTag(tag) {
    var norm = String(tag || "").toLowerCase().replace(/_/g, "-");
    if (norm === "zh" || norm === "zh-cn" || norm === "zh-sg" || norm === "zh-hans") return "zh-Hans";
    if (norm === "zh-tw" || norm === "zh-hk" || norm === "zh-mo" || norm === "zh-hant") return "zh-Hant";
    var primary = norm.split("-")[0];
    if (primary === "tl" || primary === "fil") return "fil";
    if (primary === "ceb") return "ceb";
    if (primary === "id" || primary === "in") return "id";
    if (NAMES[primary]) return primary;
    return "";
  }

  function isBot() {
    if (navigator.webdriver) return true;
    return /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|phantom/i.test(navigator.userAgent || "");
  }

  function remembered() {
    try { return localStorage.getItem(KEY) === "off"; }
    catch (err) { return false; }
  }

  function remember() {
    try { localStorage.setItem(KEY, "off"); }
    catch (err) { /* private mode still hides the bar for this view */ }
  }

  function fromNavigator() {
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    var i, code;
    for (i = 0; i < list.length; i += 1) {
      code = mapTag(list[i]);
      if (code) return code;
    }
    return "";
  }

  function fromCountry() {
    var match = document.cookie.match(/(?:^|; )ptc_country=([A-Za-z]{2})(?:;|$)/);
    if (!match) return "";
    return COUNTRY[match[1].toUpperCase()] || "";
  }

  function currentLang() {
    var query = "";
    try { query = new URL(location.href).searchParams.get("lang") || ""; }
    catch (err) { query = ""; }
    if (mapTag(query)) return mapTag(query);
    if (mapTag(document.documentElement.lang)) return mapTag(document.documentElement.lang);
    var parts = location.pathname.split("/").filter(Boolean);
    if (mapTag(parts[0])) return mapTag(parts[0]);
    return "en";
  }

  function alternate(code) {
    var links = document.querySelectorAll('link[rel="alternate"][hreflang]');
    var i, lang;
    for (i = 0; i < links.length; i += 1) {
      lang = (links[i].getAttribute("hreflang") || "").toLowerCase();
      if (lang === String(code).toLowerCase()) return links[i].getAttribute("href") || "";
    }
    return "";
  }

  function usesLangQuery() {
    var links = document.querySelectorAll('link[rel="alternate"][hreflang]');
    var i;
    for (i = 0; i < links.length; i += 1) {
      if ((links[i].getAttribute("href") || "").indexOf("lang=") !== -1) return true;
    }
    return false;
  }

  function samePage(href) {
    var target = new URL(href, location.href);
    var here = new URL(location.href);
    var path = function (value) {
      return value.length > 1 && value.charAt(value.length - 1) === "/" ? value.slice(0, -1) : value;
    };
    if (target.origin !== here.origin) return false;
    if (path(target.pathname) !== path(here.pathname)) return false;
    return (target.searchParams.get("lang") || "") === (here.searchParams.get("lang") || "");
  }

  function pageHref(code, href) {
    var url = new URL(href, location.href);
    var path;
    if (usesLangQuery() && !url.searchParams.get("lang")) url.searchParams.set("lang", code);
    path = url.pathname;
    if (path !== "/" && path.charAt(path.length - 1) !== "/" && !/\.[a-z0-9]+$/i.test(path)) path += "/";
    return path + url.search + url.hash;
  }

  function show(code, href) {
    var bar = document.createElement("div");
    var link = document.createElement("a");
    var button = document.createElement("button");
    var skip = document.querySelector(".skip-link");
    bar.className = "lang-suggest";
    bar.setAttribute("role", "region");
    bar.setAttribute("aria-live", "polite");
    bar.lang = code;
    link.href = pageHref(code, href);
    link.hreflang = code;
    link.lang = code;
    link.id = "lang-suggest-q";
    link.textContent = PROMPT[code];
    bar.setAttribute("aria-labelledby", "lang-suggest-q");
    button.type = "button";
    button.setAttribute("aria-label", DISMISS[code]);
    button.textContent = "\u00d7";
    link.addEventListener("click", remember);
    button.addEventListener("click", function () {
      remember();
      bar.remove();
    });
    bar.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        remember();
        bar.remove();
      }
    });
    bar.appendChild(link);
    bar.appendChild(button);
    if (skip && skip.parentNode) skip.parentNode.insertBefore(bar, skip.nextSibling);
    else document.body.appendChild(bar);
  }

  var detected, href;
  if (isBot() || remembered()) return;
  detected = fromNavigator() || fromCountry();
  if (!detected || !NAMES[detected] || detected === currentLang()) return;
  href = alternate(detected);
  if (!href || samePage(href)) return;
  show(detected, href);
})();


/* Newsletter signup: PCG Global Missions Mailchimp audience, shown above the footer on every page. */
(function () {
  if (window.__pcgNewsletterSignup) return;
  window.__pcgNewsletterSignup = true;

  var ACTION = "https://pcg.us3.list-manage.com/subscribe/post?u=88c9b92be739a7dcb99fb48b7&id=5449fea6cb";
  var HONEYPOT = "b_88c9b92be739a7dcb99fb48b7_5449fea6cb";
  var FALLBACK = "http://eepurl.com/jj9uYY";

  /* [heading, button, email label] */
  var T = {
    en: ["Stay connected with PCG Global Missions", "Subscribe", "Email address"],
    es: ["Mantente conectado con PCG Global Missions", "Suscribirse", "Correo electrónico"],
    pt: ["Fique conectado à PCG Global Missions", "Inscrever-se", "E-mail"],
    fil: ["Manatiling konektado sa PCG Global Missions", "Mag-subscribe", "Email address"],
    ceb: ["Magpabiling konektado sa PCG Global Missions", "Mag-subscribe", "Email address"],
    vi: ["Luôn kết nối với PCG Global Missions", "Đăng ký", "Địa chỉ email"],
    id: ["Tetap terhubung dengan PCG Global Missions", "Berlangganan", "Alamat email"],
    fr: ["Restez connecté avec PCG Global Missions", "S’abonner", "Adresse e-mail"],
    sw: ["Endelea kuwasiliana na PCG Global Missions", "Jisajili", "Barua pepe"],
    am: ["ከPCG Global Missions ጋር ተገናኝተው ይቆዩ", "ይመዝገቡ", "ኢሜይል አድራሻ"],
    ht: ["Rete konekte ak PCG Global Missions", "Abòne", "Adrès imèl"],
    hi: ["PCG Global Missions से जुड़े रहें", "सदस्यता लें", "ईमेल पता"],
    bn: ["PCG Global Missions-এর সঙ্গে যুক্ত থাকুন", "সাবস্ক্রাইব করুন", "ইমেইল ঠিকানা"],
    ne: ["PCG Global Missions सँग जोडिएर रहनुहोस्", "सदस्यता लिनुहोस्", "इमेल ठेगाना"],
    ur: ["PCG Global Missions سے جڑے رہیں", "سبسکرائب کریں", "ای میل پتہ"],
    my: ["PCG Global Missions နှင့် အဆက်အသွယ်မပြတ်ရှိနေပါ", "စာရင်းသွင်းရန်", "အီးမေးလ်လိပ်စာ"],
    km: ["រក្សាទំនាក់ទំនងជាមួយ PCG Global Missions", "ជាវ", "អាសយដ្ឋានអ៊ីមែល"],
    lo: ["ຕິດຕໍ່ກັບ PCG Global Missions ຢູ່ສະເໝີ", "ລົງທະບຽນ", "ທີ່ຢູ່ອີເມວ"],
    th: ["ติดตามข่าวสารจาก PCG Global Missions", "สมัครรับข่าวสาร", "อีเมล"],
    "zh-Hans": ["与 PCG Global Missions 保持联系", "订阅", "电子邮箱"],
    "zh-Hant": ["與 PCG Global Missions 保持聯繫", "訂閱", "電子郵件"],
    ja: ["PCG Global Missions の最新情報を受け取る", "登録する", "メールアドレス"],
    ko: ["PCG Global Missions 소식을 받아보세요", "구독하기", "이메일 주소"],
    ms: ["Kekal berhubung dengan PCG Global Missions", "Langgan", "Alamat e-mel"],
    dz: ["PCG Global Missions དང་འབྲེལ་བ་འཐབ་སྟེ་སྡོད།", "ཐོ་བཀོད་འབད།", "གློག་འཕྲིན་ཁ་བྱང་།"],
    ar: ["ابقَ على تواصل مع PCG Global Missions", "اشترك", "البريد الإلكتروني"],
    ru: ["Оставайтесь на связи с PCG Global Missions", "Подписаться", "Электронная почта"],
    ro: ["Rămâi conectat cu PCG Global Missions", "Abonează-te", "Adresă de e-mail"],
    hu: ["Maradjon kapcsolatban a PCG Global Missions munkájával", "Feliratkozás", "E-mail-cím"],
    mk: ["Останете поврзани со PCG Global Missions", "Претплатете се", "Е-пошта"],
    de: ["Bleiben Sie mit PCG Global Missions verbunden", "Abonnieren", "E-Mail-Adresse"],
    sv: ["Håll kontakten med PCG Global Missions", "Prenumerera", "E-postadress"],
    nv: ["Stay connected with PCG Global Missions", "Subscribe", "Email address"],
    cro: ["Stay connected with PCG Global Missions", "Subscribe", "Email address"],
    lkt: ["Stay connected with PCG Global Missions", "Subscribe", "Email address"]
  };

  var CSS = [
    ".pcg-newsletter{background:#F5F5F7;border-top:1px solid #E5E5EA;border-bottom:1px solid #E5E5EA;color:#1D1D1F;padding:40px 20px;font-family:-apple-system,BlinkMacSystemFont,\"SF Pro Text\",\"SF Pro Display\",\"Inter\",system-ui,\"Open Sans\",sans-serif;text-align:center;box-sizing:border-box}",
    ".pcg-newsletter *,.pcg-newsletter *::before,.pcg-newsletter *::after{box-sizing:border-box}",
    ".pcg-newsletter-inner{max-width:560px;margin:0 auto}",
    ".pcg-newsletter-title{margin:0 0 18px;font-size:clamp(1.25rem,2.4vw,1.6rem);font-weight:500;line-height:1.25;letter-spacing:-.005em;color:#1D1D1F;text-transform:none}",
    ".pcg-newsletter-row{display:flex;gap:10px;justify-content:center;align-items:stretch}",
    ".pcg-newsletter input[type=email]{flex:1 1 auto;min-width:0;height:48px;padding:0 16px;border:1px solid #D2D2D7;border-radius:10px;background:#FFFFFF;color:#1D1D1F;font:inherit;font-size:16px;margin:0}",
    ".pcg-newsletter input[type=email]:focus{outline:2px solid #C8102E;outline-offset:1px;border-color:#C8102E}",
    ".pcg-newsletter button{flex:0 0 auto;height:48px;min-height:44px;padding:0 22px;border:0;border-radius:10px;background:#C8102E;color:#FFFFFF;font:inherit;font-size:16px;font-weight:600;cursor:pointer;white-space:nowrap}",
    ".pcg-newsletter button:hover{background:#A50D26}",
    ".pcg-newsletter button:focus-visible{outline:2px solid #1D1D1F;outline-offset:2px}",
    ".pcg-newsletter-hp{position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important}",
    "@media (max-width:480px){.pcg-newsletter{padding:32px 18px}.pcg-newsletter-row{flex-direction:column}.pcg-newsletter button{width:100%}}"
  ].join("");

  function lang() {
    var l = (document.documentElement.getAttribute("lang") || "en").trim();
    if (T[l]) return l;
    var base = l.split("-")[0];
    if (T[base]) return base;
    var seg = (location.pathname.split("/")[1] || "");
    if (T[seg]) return seg;
    return "en";
  }

  function build() {
    if (document.querySelector(".pcg-newsletter")) return;
    var code = lang();
    var t = T[code];
    if (!document.getElementById("pcg-newsletter-style")) {
      var style = document.createElement("style");
      style.id = "pcg-newsletter-style";
      style.textContent = CSS;
      document.head.appendChild(style);
    }
    var section = document.createElement("section");
    section.className = "pcg-newsletter";
    section.id = "newsletter-signup";
    section.setAttribute("aria-labelledby", "pcg-newsletter-title");
    section.setAttribute("lang", code);
    var uid = "pcg-newsletter-email";
    section.innerHTML =
      '<div class="pcg-newsletter-inner">' +
      '<h2 class="pcg-newsletter-title" id="pcg-newsletter-title"></h2>' +
      '<form action="' + ACTION.replace(/&/g, "&amp;") + '" method="post" target="_blank" novalidate="novalidate">' +
      '<div class="pcg-newsletter-row">' +
      '<label class="pcg-newsletter-hp" for="' + uid + '"></label>' +
      '<input type="email" name="EMAIL" id="' + uid + '" autocomplete="email" required>' +
      '<button type="submit"></button>' +
      '</div>' +
      '<div class="pcg-newsletter-hp" aria-hidden="true"><input type="text" name="' + HONEYPOT + '" tabindex="-1" value="" autocomplete="off"></div>' +
      '</form>' +
      '<noscript><p><a href="' + FALLBACK + '"></a></p></noscript>' +
      '</div>';
    section.querySelector(".pcg-newsletter-title").textContent = t[0];
    section.querySelector("button").textContent = t[1];
    var input = section.querySelector("input[type=email]");
    input.placeholder = t[2];
    section.querySelector("label").textContent = t[2];
    var ns = section.querySelector("noscript a");
    if (ns) ns.textContent = t[1];

    var form = section.querySelector("form");
    form.addEventListener("submit", function (event) {
      if (!input.checkValidity() || !input.value.trim()) {
        event.preventDefault();
        input.reportValidity();
      }
    });

    var footer = document.querySelector("footer");
    if (footer && footer.parentNode) footer.parentNode.insertBefore(section, footer);
    else document.body.appendChild(section);
    keepClearOfFixedBars(section);
  }

  /* Pages with a fixed bottom bar (church hubs and gateways) get room to scroll the button above it. */
  function keepClearOfFixedBars(section) {
    function measure() {
      var extra = 0;
      var all = document.body.querySelectorAll("*");
      for (var i = 0; i < all.length; i++) {
        var el = all[i];
        if (section.contains(el)) continue;
        var cs = window.getComputedStyle(el);
        if (cs.position !== "fixed" || cs.display === "none" || cs.visibility === "hidden") continue;
        var r = el.getBoundingClientRect();
        if (r.height < 8 || r.height > window.innerHeight * 0.5 || r.width < window.innerWidth * 0.3) continue;
        if (Math.abs(r.bottom - window.innerHeight) > 40) continue;
        if (r.top < window.innerHeight * 0.5) continue;
        extra = Math.max(extra, window.innerHeight - r.top);
      }
      section.style.marginBottom = extra ? Math.ceil(extra + 12) + "px" : "";
    }
    measure();
    window.addEventListener("resize", measure);
    window.addEventListener("load", measure);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build);
  else build();
})();
