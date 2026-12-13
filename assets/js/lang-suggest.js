(function () {
  var KEY = "ptc-lang-suggest";
  var NAMES = {
    en: "English",
    es: "Español",
    pt: "Português",
    fil: "Filipino (Tagalog)",
    ceb: "Cebuano",
    vi: "Tiếng Việt (Vietnamese)",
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
    fil: "Tingnan ang pahinang ito sa Filipino (Tagalog)?",
    ceb: "Tan-awa kini nga panid sa Cebuano?",
    vi: "Xem trang này bằng Tiếng Việt (Vietnamese)?",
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
