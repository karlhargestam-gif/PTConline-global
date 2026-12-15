(function () {
  var params = new URLSearchParams(location.search);
  var requested = params.get("lang");
  var wide = window.matchMedia("(min-width: 720px)");

  function syncFold() {
    var fold = document.querySelector(".ms-lang-fold");
    if (!fold) return;
    fold.open = wide.matches;
  }
  syncFold();
  if (wide.addEventListener) wide.addEventListener("change", syncFold);

  function withLang(href, lang) {
    if (!lang) return href;
    var url = new URL(href, location.origin);
    if (url.origin !== location.origin) return href;
    if (url.pathname.indexOf("/minister-studies/") !== 0) return href;
    url.searchParams.set("lang", lang);
    return url.pathname + url.search;
  }

  function apply(pack, lang) {
    if (!pack) return;
    document.querySelectorAll("[data-ms]").forEach(function (el) {
      var key = el.getAttribute("data-ms");
      if (pack[key]) el.textContent = pack[key];
    });
    document.querySelectorAll("[data-ms-course]").forEach(function (el) {
      var title = pack.courses && pack.courses[el.getAttribute("data-ms-course")];
      if (title) el.textContent = title;
    });
    var stepName = { watch: "watch", read: "read", reflect: "reflect", check: "check", mentor: "mentor", next: "whatNext" };
    document.querySelectorAll("[data-step]").forEach(function (el) {
      var key = stepName[el.getAttribute("data-step")];
      if (key && pack[key]) el.textContent = pack[key];
    });
    if (pack.series) document.title = pack.series;
    document.querySelectorAll("a[href]").forEach(function (el) {
      if (el.hasAttribute("data-ms-lang")) return;
      el.href = withLang(el.getAttribute("href"), lang);
    });
    document.querySelectorAll("[data-ms-lang]").forEach(function (el) {
      var code = el.getAttribute("data-ms-lang");
      if (code === "en") el.href = location.pathname + "?lang=en";
      if (code === lang) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    var nativeName = pack.name || "";
    if (nativeName) {
      document.querySelectorAll(".lang-current, .ms-lang-current").forEach(function (el) {
        el.textContent = nativeName;
        el.lang = lang;
      });
    }
  }

  function guideText(pack, step) {
    var map = { watch: "gWatch", read: "gRead", reflect: "gReflect", check: "gCheck", mentor: "mentorGuide", next: "gNext" };
    return (pack && pack[map[step]]) || "";
  }

  function startPlayer(pack, lang) {
    var node = document.getElementById("ms-course");
    if (!node) return;
    var data = JSON.parse(node.textContent);
    var buttons = document.querySelectorAll("[data-step]");
    var slot = document.getElementById("slot-body");
    var guide = document.getElementById("guide-line");
    if (!buttons.length || !slot) return;
    var key = "ms-step:" + location.pathname;

    function show(step) {
      buttons.forEach(function (button) {
        if (button.getAttribute("data-step") === step) button.setAttribute("aria-current", "step");
        else button.removeAttribute("aria-current");
      });
      slot.textContent = "";
      var label = document.createElement("p");
      label.className = "ms-slot";
      label.textContent = (pack && pack.coming) || data.slot;
      slot.appendChild(label);
      if (step === "next" && data.nextHref) {
        var link = document.createElement("a");
        link.className = "ms-go";
        link.href = withLang(data.nextHref, lang);
        var nextTitle = pack && pack.courses && data.nextLabel;
        link.textContent = data.nextLabel || "Next";
        if (pack && pack.courses) {
          var match = Object.keys(pack.courses).filter(function (slug) {
            return data.nextHref.indexOf("/" + slug + "/") !== -1;
          })[0];
          if (match) link.textContent = pack.courses[match];
        }
        slot.appendChild(link);
      }
      if (guide) guide.textContent = guideText(pack, step) || (data.guide && data.guide[step]) || "";
      try { localStorage.setItem(key, step); } catch (err) {}
    }

    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        show(button.getAttribute("data-step"));
      });
    });
    var saved = "watch";
    try { saved = localStorage.getItem(key) || "watch"; } catch (err) {}
    if (!data.steps[saved]) saved = "watch";
    show(saved);
  }

  fetch("/assets/data/minister-studies-i18n.json")
    .then(function (response) { return response.json(); })
    .then(function (packs) {
      var lang = requested && packs[requested] ? requested : "";
      if (lang) apply(packs[lang], lang);
      startPlayer(lang ? packs[lang] : null, lang);
      document.documentElement.setAttribute("data-ms-ready", "1");
    })
    .catch(function () {
      startPlayer(null, "");
      document.documentElement.setAttribute("data-ms-ready", "1");
    });
})();
