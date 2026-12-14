(function () {
  var node = document.getElementById("church-copy");
  if (!node) return;
  var data = JSON.parse(node.textContent);
  var codes = { ceb: true, fil: true, en: true };

  function langFrom(search) {
    var value = new URLSearchParams(search).get("lang");
    return codes[value] ? value : "ceb";
  }

  function apply(lang) {
    document.documentElement.lang = lang;
    var copy = data.copy;
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var table = copy[el.getAttribute("data-i18n")];
      if (table && table[lang]) el.textContent = table[lang];
    });
    var training = lang === "en"
      ? "/courses/missiology/semester/"
      : "/courses/missiology/semester/?lang=" + lang;
    var catalog = lang === "en" ? "/courses/" : "/courses/?lang=" + lang;
    document.querySelectorAll("[data-link='training']").forEach(function (el) {
      el.href = training;
    });
    document.querySelectorAll("[data-link='catalog']").forEach(function (el) {
      el.href = catalog;
    });
    document.querySelectorAll("[data-set-lang]").forEach(function (el) {
      if (el.getAttribute("data-set-lang") === lang) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    if (data.title) document.title = data.title;
  }

  document.querySelectorAll("[data-set-lang]").forEach(function (el) {
    el.addEventListener("click", function (event) {
      var next = el.getAttribute("data-set-lang");
      if (!codes[next]) return;
      event.preventDefault();
      var path = next === "ceb" ? location.pathname : location.pathname + "?lang=" + next;
      history.pushState({ lang: next }, "", path);
      apply(next);
    });
  });

  window.addEventListener("popstate", function () {
    apply(langFrom(location.search));
  });

  apply(langFrom(location.search));
})();
