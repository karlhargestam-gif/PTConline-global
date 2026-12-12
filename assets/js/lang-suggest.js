(function () {
  var KEY = "ptc-lang-suggest";
  var NAMES = {
    en: "English",
    es: "Español",
    pt: "Português",
    fil: "Filipino (Tagalog)",
    ceb: "Cebuano",
    vi: "Tiếng Việt (Vietnamese)",
    id: "Bahasa Indonesia"
  };
  var PROMPT = {
    en: "View this page in English?",
    es: "Ver esta página en Español?",
    pt: "Ver esta página em Português?",
    fil: "Tingnan ang pahinang ito sa Filipino (Tagalog)?",
    ceb: "Tan-awa kini nga panid sa Cebuano?",
    vi: "Xem trang này bằng Tiếng Việt (Vietnamese)?",
    id: "Lihat halaman ini dalam Bahasa Indonesia?"
  };
  var DISMISS = {
    en: "Dismiss",
    es: "Cerrar",
    pt: "Fechar",
    fil: "Isara",
    ceb: "Sirad-i",
    vi: "Đóng",
    id: "Tutup"
  };
  // Browser language wins. Country is only used when no site language is listed.
  // The Philippines maps to Filipino. Cebuano appears when the browser language is ceb.
  var COUNTRY = {
    ES: "es", MX: "es", GT: "es", HN: "es", SV: "es", NI: "es", CR: "es", PA: "es",
    CU: "es", DO: "es", PR: "es", CO: "es", VE: "es", EC: "es", PE: "es", BO: "es",
    PY: "es", CL: "es", AR: "es", UY: "es", GQ: "es",
    PT: "pt", BR: "pt", AO: "pt", MZ: "pt", CV: "pt", GW: "pt", ST: "pt", TL: "pt",
    PH: "fil", VN: "vi", ID: "id"
  };

  function mapTag(tag) {
    var primary = String(tag || "").toLowerCase().replace(/_/g, "-").split("-")[0];
    if (primary === "tl" || primary === "fil") return "fil";
    if (primary === "ceb") return "ceb";
    if (primary === "id" || primary === "in") return "id";
    if (primary === "en" || primary === "es" || primary === "pt" || primary === "vi") return primary;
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
      if (lang === code) return links[i].getAttribute("href") || "";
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
