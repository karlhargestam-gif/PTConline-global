/* The shared course catalog is one English page. ?lang= selects the chrome. It does not redirect. */
(function () {
  function start() {
    var lang = "";
    try { lang = new URLSearchParams(window.location.search).get("lang") || ""; } catch (err) { return; }
    var chrome = window.PTC_CHROME && window.PTC_CHROME[lang];
    if (!chrome) return;
    document.documentElement.lang = lang;
    document.documentElement.dir = chrome.dir || "ltr";
    document.querySelectorAll("[data-chrome]").forEach(function (el) {
      var key = el.getAttribute("data-chrome");
      if (chrome[key]) el.textContent = chrome[key];
    });
    document.querySelectorAll("[data-chrome-aria]").forEach(function (el) {
      var key = el.getAttribute("data-chrome-aria");
      if (chrome[key]) el.setAttribute("aria-label", chrome[key]);
    });
    var catalog = window.PTC_CATALOG && window.PTC_CATALOG[lang];
    var main = document.querySelector("main.catalog-page");
    if (catalog && main) {
      if (catalog.text) {
        var walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, null);
        var nodes = [];
        var node;
        while ((node = walker.nextNode())) nodes.push(node);
        nodes.forEach(function (item) {
          var key = item.nodeValue.replace(/\s+/g, " ").trim();
          var next = catalog.text[key];
          if (next && next !== key) item.nodeValue = item.nodeValue.replace(key, next);
        });
      }
      if (catalog.href) {
        main.querySelectorAll("a[href]").forEach(function (link) {
          var href = link.getAttribute("href");
          if (catalog.href[href]) link.setAttribute("href", catalog.href[href]);
        });
      }
      if (catalog.title) document.title = catalog.title;
      var description = document.querySelector('meta[name="description"]');
      if (description && catalog.description) description.setAttribute("content", catalog.description);
    }
    document.querySelectorAll("[data-chrome-href]").forEach(function (el) {
      var key = el.getAttribute("data-chrome-href");
      if (chrome[key]) el.setAttribute("href", chrome[key]);
    });
    var current = document.querySelector(".lang-current");
    if (current && chrome.name) current.textContent = chrome.name;
    var word = document.querySelector(".lang-picker-sr");
    if (word && chrome.word) word.textContent = chrome.word + ": ";
    var help = document.getElementById("lang-menu-help");
    if (help && chrome.help) help.textContent = chrome.help;
    var search = document.querySelector(".lang-search");
    if (search && chrome.search) search.setAttribute("aria-label", chrome.search);
    document.querySelectorAll(".lang-menu a[hreflang], .footer-langs a[hreflang]").forEach(function (link) {
      if (link.getAttribute("hreflang") === lang) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
    if (chrome.font && !document.querySelector('link[data-course-font]')) {
      var sheet = document.createElement("link");
      sheet.rel = "stylesheet";
      sheet.href = chrome.font;
      sheet.setAttribute("data-course-font", "1");
      document.head.appendChild(sheet);
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
