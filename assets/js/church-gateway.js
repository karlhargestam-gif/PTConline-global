(function () {
  var node = document.getElementById("church-copy");
  if (!node) return;
  var data = JSON.parse(node.textContent);
  var codes = { ceb: true, fil: true, en: true };

  function langFrom(search) {
    var value = new URLSearchParams(search).get("lang");
    return codes[value] ? value : "ceb";
  }

  function pageUrl(lang) {
    var canon = document.querySelector('link[rel="canonical"]').href;
    if (lang === "ceb") return canon;
    return canon + "?lang=" + lang;
  }

  function messengerHref(shareUrl) {
    var link = encodeURIComponent(shareUrl);
    var phone = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
    if (phone) return "fb-messenger://share?link=" + link;
    return "https://www.facebook.com/dialog/send?link=" + link + "&redirect_uri=" + link;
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
    var storiesTop = "https://www.pcgmission.org/one-chance/29-stories/";
    if (lang === "fil") storiesTop += "?lang=fil";
    document.querySelectorAll("[data-link='stories']").forEach(function (el) {
      el.href = storiesTop;
    });
    document.querySelectorAll("[data-link='about'], [data-link='hub']").forEach(function (el) {
      var path = el.getAttribute("data-path") || "";
      el.href = !path || lang === "ceb" ? path : path + "?lang=" + lang;
    });
    document.querySelectorAll("[data-link='ask']").forEach(function (el) {
      if (data.messenger) {
        el.href = data.messenger;
        return;
      }
      var path = el.getAttribute("data-path") || "";
      el.href = !path || lang === "ceb" ? path : path + "?lang=" + lang;
    });
    document.querySelectorAll("[data-story]").forEach(function (el) {
      var row = data.stories && data.stories[el.getAttribute("data-story")];
      if (!row) return;
      el.href = row[lang] || row.en;
    });
    var messenger = document.querySelector("[data-messenger-share]");
    if (messenger) messenger.href = messengerHref(pageUrl(lang));
    document.querySelectorAll("[data-set-lang]").forEach(function (el) {
      if (el.getAttribute("data-set-lang") === lang) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    if (data.title) document.title = data.title;
  }

  function showFallback(lang) {
    var shareUrl = pageUrl(lang);
    var row = document.querySelector(".church-messenger-share");
    var note = document.querySelector(".church-copied");
    var messenger = document.querySelector("[data-messenger-share]");
    if (messenger) messenger.href = messengerHref(shareUrl);
    if (row) row.hidden = false;
    if (note) note.hidden = true;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(shareUrl).then(function () {
        if (note) note.hidden = false;
      }, function () {});
    }
  }

  document.querySelectorAll(".church-share").forEach(function (button) {
    button.addEventListener("click", function () {
      var lang = document.documentElement.lang;
      var shareUrl = pageUrl(lang);
      var text = data.copy.startLine && data.copy.startLine[lang];
      if (navigator.share) {
        navigator.share({ title: data.title, text: text, url: shareUrl }).then(function () {}, function (err) {
          if (err && err.name === "AbortError") return;
          showFallback(lang);
        });
        return;
      }
      showFallback(lang);
    });
  });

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
