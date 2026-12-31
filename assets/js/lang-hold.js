(function () {
  var KEY = "ptc-lang";
  var CODES = ["en", "es", "pt", "fil", "ceb", "vi", "id", "fr", "sw", "am", "ht", "hi", "bn", "ne", "ur", "my", "km", "lo", "th", "zh-Hans", "zh-Hant", "ja", "ko", "ms", "dz", "ar", "ru", "ro", "hu", "mk", "de", "sv"];

  function known(code) {
    return CODES.indexOf(code) !== -1;
  }

  function fromPage() {
    var query = "";
    try { query = new URLSearchParams(window.location.search).get("lang") || ""; }
    catch (err) { query = ""; }
    if (known(query)) return query;
    var part = window.location.pathname.split("/").filter(Boolean)[0] || "";
    if (known(part)) return part;
    return "";
  }

  function save(code) {
    if (!known(code)) return;
    try { localStorage.setItem(KEY, code); }
    catch (err) { /* private mode */ }
    document.cookie = "ptc_lang=" + encodeURIComponent(code) + "; Path=/; Max-Age=31536000; SameSite=Lax";
  }

  function saved() {
    try { return localStorage.getItem(KEY) || ""; }
    catch (err) { return ""; }
  }

  var here = fromPage();
  if (here) save(here);

  document.addEventListener("click", function (event) {
    var link = event.target && event.target.closest ? event.target.closest("a[hreflang]") : null;
    if (!link) return;
    var code = link.getAttribute("hreflang") || "";
    if (known(code)) save(code);
  }, true);

  function decorate() {
    var code = here || saved();
    if (!known(code) || code === "en") return;
    document.querySelectorAll("a[href]").forEach(function (link) {
      var href = link.getAttribute("href") || "";
      if (href.indexOf("pcgmission.org") === -1) return;
      try {
        var url = new URL(link.href, window.location.href);
        if (url.hostname.indexOf("pcgmission.org") === -1) return;
        if (url.pathname === "/app" || url.pathname === "/app/" || url.pathname.indexOf("/app/") === 0) return;
        if (!url.searchParams.get("lang")) {
          url.searchParams.set("lang", code);
          link.href = url.toString();
        }
      } catch (err) { /* leave the link */ }
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", decorate);
  else decorate();
})();
