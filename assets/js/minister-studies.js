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
    if (window.ptcRefreshStart) window.ptcRefreshStart(pack);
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
    var tribalNote = document.querySelector(".ms-tribal-note");
    if (tribalNote && pack.tribalNote) tribalNote.textContent = pack.tribalNote;
    var nativeName = pack.name || "";
    if (nativeName) {
      document.querySelectorAll(".lang-current,.ms-lang-current").forEach(function (el) {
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
      if (guide) guide.textContent = "";
      paintActivities(step);
      if (step === "mentor") {
        label.textContent = (data.guide && data.guide.mentor) || "Be mentored.";
      } else if (step === "next") {
        label.textContent = "";
        var cards = document.querySelectorAll(".ms-outline > li");
        var here = window.MS_UNIT || 0;
        if (here + 1 < cards.length) {
          var nextTitle = cards[here + 1].querySelector("[data-lesson]");
          var go = document.createElement("button");
          go.type = "button";
          go.className = "button";
          go.textContent = nextTitle ? nextTitle.textContent : "Next unit";
          go.addEventListener("click", function () { openUnit(here + 1); });
          slot.appendChild(go);
        } else if (data.nextHref) {
          var link = document.createElement("a");
          link.className = "ms-go";
          link.href = withLang(data.nextHref, lang);
          link.textContent = data.nextLabel || "Next";
          if (pack && pack.courses) {
            var match = Object.keys(pack.courses).filter(function (slug) {
              return data.nextHref.indexOf("/" + slug + "/") !== -1;
            })[0];
            if (match) link.textContent = pack.courses[match];
          }
          slot.appendChild(link);
        }
      } else {
        label.textContent = (data.guide && data.guide[step]) || data.slot || "Content coming";
      }
      paintHint(step);
      paintMark(step);
      try { localStorage.setItem(key, step); } catch (err) {}
    }
    window.MS_SHOW = show;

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

  function guideStrings(lang) {
    var table = window.SANDBOX_I18N;
    if (!table) return null;
    var pack = table[lang] || table.en;
    return pack ? pack.t : null;
  }

  function avatar(extra) {
    return (
      '<div class="guide ' + extra + '" aria-hidden="true">' +
      '<svg class="guide-svg" viewBox="0 0 280 340">' +
      '<circle cx="140" cy="168" r="124" fill="#fff"/>' +
      '<ellipse cx="140" cy="322" rx="86" ry="12" fill="#C7C7CC"/>' +
      '<path d="M78 196c-18 18-22 58-16 92h36l8-64 14 64h40l-16-70 18 70h36c8-36 2-76-18-96-16 22-40 34-62 34s-28-8-40-30z" fill="#fff"/>' +
      '<path d="M118 168h46c10 22 8 44-2 62h-44c-8-18-10-40 0-62z" fill="#d42a1b"/>' +
      '<path d="M186 188c28 6 42 34 46 62" fill="none" stroke="#c4896a" stroke-width="18" stroke-linecap="round"/>' +
      '<g transform="translate(196,214)">' +
      '<rect width="58" height="44" rx="5" fill="#243044"/>' +
      '<rect x="5" y="5" width="48" height="34" rx="3" fill="#F5F5F7"/>' +
      '<path d="M12 16h34M12 24h34M12 32h22" stroke="#C7C7CC" stroke-width="2" stroke-linecap="round"/>' +
      "</g>" +
      '<rect x="122" y="150" width="36" height="22" rx="10" fill="#c4896a"/>' +
      '<circle cx="140" cy="118" r="58" fill="#c4896a"/>' +
      '<ellipse cx="86" cy="122" rx="9" ry="13" fill="#b87b5e"/>' +
      '<ellipse cx="194" cy="122" rx="9" ry="13" fill="#b87b5e"/>' +
      '<path d="M90 112c6-46 94-50 108 2-12-28-36-40-54-40s-46 12-54 38z" fill="#3a2a22"/>' +
      '<g class="guide-eyes">' +
      '<ellipse class="guide-eye" cx="120" cy="122" rx="7" ry="8" fill="#111111"/>' +
      '<ellipse class="guide-eye" cx="162" cy="122" rx="7" ry="8" fill="#111111"/>' +
      '<circle cx="122" cy="120" r="2.2" fill="#fff"/>' +
      '<circle cx="164" cy="120" r="2.2" fill="#fff"/>' +
      "</g>" +
      '<path d="M122 146c10 12 28 12 38 0" fill="none" stroke="#6b3d32" stroke-width="3.5" stroke-linecap="round"/>' +
      '<ellipse cx="104" cy="138" rx="9" ry="5" fill="#e8a598" opacity=".7"/>' +
      '<ellipse cx="176" cy="138" rx="9" ry="5" fill="#e8a598" opacity=".7"/>' +
      "</svg></div>"
    );
  }

  var PROG = "ptc-minister-progress-v1";
  var TRACK = ["watch", "read", "reflect", "check", "mentor"];

  function loadProg() {
    try { return JSON.parse(localStorage.getItem(PROG)) || { done: {} }; }
    catch (err) { return { done: {} }; }
  }

  function saveProg(data) {
    try { localStorage.setItem(PROG, JSON.stringify(data)); } catch (err) {}
  }

  function courseIdFromPath(path) {
    var parts = String(path || "").split("?")[0].split("/").filter(Boolean);
    return parts.length ? parts[parts.length - 1] : "";
  }

  function doneList(id) {
    var data = loadProg();
    return (data.done && data.done[id]) || [];
  }

  function markStep(id, step) {
    var data = loadProg();
    data.done = data.done || {};
    var list = (data.done[id] || []).slice();
    if (list.indexOf(step) === -1) list.push(step);
    data.done[id] = list;
    saveProg(data);
  }

  function pct(id) {
    var list = doneList(id);
    var count = TRACK.filter(function (step) { return list.indexOf(step) !== -1; }).length;
    return Math.round((count / TRACK.length) * 100);
  }

  function ring(value) {
    var c = 2 * Math.PI * 28;
    var dash = (value / 100) * c;
    return (
      '<div class="progress-head" aria-label="' + value + '%">' +
      '<svg class="ring" viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="28"/><circle class="ring-value" cx="36" cy="36" r="28" style="stroke-dasharray:' + dash.toFixed(1) + " " + c.toFixed(1) + '"/></svg>' +
      "<div><strong>" + value + "%</strong></div></div>"
    );
  }

  function mountGuide(lang) {
    var copy = guideStrings(lang || "en");
    if (!copy) return;
    var host = document.getElementById("lesson") || document.querySelector(".ms-list") || document.querySelector(".ms-panel");
    if (!host || document.getElementById("sandbox-app")) return;
    var block = document.createElement("div");
    block.id = "sandbox-app";
    var tour = (copy.tour || []).map(function (line) { return "<li>" + line.replace(/&/g, "&amp;").replace(/</g, "&lt;") + "</li>"; }).join("");
    block.innerHTML =
      '<section class="hero" aria-label="' + (copy.guideLabel || "Guide") + '">' +
      '<div class="guide-hero">' + avatar("guide-still") + "</div>" +
      '<div class="hero-copy">' +
      '<p class="speech">' + (copy.tour && copy.tour[0] ? copy.tour[0].replace(/&/g, "&amp;").replace(/</g, "&lt;") : "") + "</p>" +
      '<p class="kicker">' + (copy.orientKicker || "") + "</p>" +
      '<p><button type="button" class="button secondary" data-tour="open">' + (copy.takeTour || "") + "</button></p>" +
      '<ol class="tour-list" hidden>' + tour + "</ol>" +
      ring(0) +
      "</div></section>";
    host.parentNode.insertBefore(block, host);
    var value = document.getElementById("ms-course") ? pct(courseIdFromPath(location.pathname)) : levelPct();
    var head = block.querySelector(".progress-head");
    if (head) head.outerHTML = ring(value);
    var button = block.querySelector("[data-tour]");
    var list = block.querySelector(".tour-list");
    if (button && list) {
      button.addEventListener("click", function () {
        var open = list.hasAttribute("hidden");
        if (open) list.removeAttribute("hidden");
        else list.setAttribute("hidden", "");
        button.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }
    var cards = document.querySelectorAll(".ms-list > li");
    if (cards.length && !document.getElementById("ms-course")) {
      var ol = document.querySelector(".ms-list");
      ol.classList.add("timeline");
      cards.forEach(function (li, index) {
        li.classList.add("map-card");
        var node = document.createElement("span");
        node.className = "node";
        node.setAttribute("aria-hidden", "true");
        node.textContent = String(index + 1);
        li.insertBefore(node, li.firstChild);
        var link = li.querySelector("a");
        if (!link) return;
        var id = courseIdFromPath(link.getAttribute("href"));
        var pill = document.createElement("span");
        pill.className = "status-pill";
        pill.dataset.progressFor = id;
        var value = pct(id);
        pill.textContent = value === 100 ? copy.statusDone : value > 0 ? copy.statusDoing : copy.statusTodo;
        link.appendChild(pill);
      });
    }
    var lesson = document.getElementById("lesson");
    if (lesson && !lesson.querySelector(".guide-card")) {
      var aside = document.createElement("aside");
      aside.className = "guide-card";
      var tour = (copy.tour || []).map(function (line) {
        return "<li>" + line.replace(/&/g, "&amp;").replace(/</g, "&lt;") + "</li>";
      }).join("");
      aside.innerHTML = '<div class="guide-step">' + avatar("guide-still") + "</div>" +
        '<p class="kicker">' + (copy.orientKicker || "") + "</p>" +
        '<p id="guide-hint"><strong>' + (copy.guideLabel || "") + ".</strong> <span></span></p>" +
        '<p><button type="button" class="button secondary" data-tour="unit">' + (copy.takeTour || "") + "</button></p>" +
        '<ol class="tour-list" hidden>' + tour + "</ol>";
      var tourButton = aside.querySelector("[data-tour]");
      var tourList = aside.querySelector(".tour-list");
      if (tourButton && tourList) {
        tourButton.addEventListener("click", function () {
          var open = tourList.hasAttribute("hidden");
          if (open) tourList.removeAttribute("hidden");
          else tourList.setAttribute("hidden", "");
          tourButton.setAttribute("aria-expanded", open ? "true" : "false");
        });
      }
      lesson.insertBefore(aside, lesson.firstChild);
      var id = courseIdFromPath(location.pathname);
      var meter = document.createElement("div");
      meter.id = "ms-progress";
      meter.innerHTML = ring(pct(id));
      lesson.insertBefore(meter, lesson.firstChild);
    }
    window.MS_GUIDE = copy;
    var current = document.querySelector("[data-step][aria-current]");
    paintHint(current ? current.getAttribute("data-step") : "watch");
    paintMark(current ? current.getAttribute("data-step") : "watch");
  }

  function levelPct() {
    var links = document.querySelectorAll(".ms-list a");
    if (!links.length) return 0;
    var total = 0;
    links.forEach(function (link) { total += pct(courseIdFromPath(link.getAttribute("href"))); });
    return Math.round(total / links.length);
  }

  function paintHint(step) {
    var copy = window.MS_GUIDE;
    var hint = document.querySelector("#guide-hint span");
    if (copy && hint && copy.hints) hint.textContent = copy.hints[step] || "";
  }

  function paintMark(step) {
    var copy = window.MS_GUIDE;
    var slot = document.getElementById("slot-body");
    if (!copy || !slot) return;
    var row = document.getElementById("ms-mark");
    if (!row) {
      row = document.createElement("p");
      row.id = "ms-mark";
      row.className = "action-row";
      var button = document.createElement("button");
      button.type = "button";
      button.className = "button";
      button.addEventListener("click", function () {
        var current = document.querySelector("[data-step][aria-current]");
        var name = current ? current.getAttribute("data-step") : "";
        if (TRACK.indexOf(name) === -1) return;
        markStep(unitId(window.MS_UNIT || 0), name);
        paintMark(name);
        paintUnitStatus();
      });
      var note = document.createElement("span");
      note.className = "marked";
      row.appendChild(button);
      row.appendChild(note);
      slot.parentNode.insertBefore(row, slot.nextSibling);
    }
    var button = row.querySelector("button");
    var note = row.querySelector(".marked");
    if (TRACK.indexOf(step) === -1) {
      row.hidden = true;
      return;
    }
    row.hidden = false;
    var done = doneList(unitId(window.MS_UNIT || 0)).indexOf(step) !== -1;
    button.hidden = done;
    button.textContent = copy.markDone || "";
    note.textContent = done ? (copy.marked || "") : "";
  }

  fetch("/assets/data/minister-studies-i18n.json")
    .then(function (response) { return response.json(); })
    .then(function (packs) {
      var lang = requested && packs[requested] ? requested : "";
      if (lang) apply(packs[lang], lang);
      if (document.documentElement.getAttribute("data-ms-region") === "US" || document.querySelector("[data-step-player]")) {
        loadCatalog(lang || "en");
        return;
      }
      startPlayer(lang ? packs[lang] : null, lang);
      mountGuide(lang || "en");
      loadCatalog(lang || "en");
    })
    .catch(function () {
      if (document.documentElement.getAttribute("data-ms-region") === "US" || document.querySelector("[data-step-player]")) {
        markReady();
        return;
      }
      startPlayer(null, "");
      mountGuide("en");
      loadCatalog("en");
    });

  function kindOf(title) {
    var text = String(title || "").toLowerCase();
    if (/\bquiz\b|\btest\b/.test(text)) return "check";
    if (/reflect/.test(text)) return "reflect";
    if (/^video\b|^supplemental video|^podcast\b/.test(text)) return "watch";
    return "read";
  }

  function unitId(index) {
    return courseIdFromPath(location.pathname) + "#" + index;
  }

  function paintActivities(step) {
    var items = document.querySelectorAll("#lesson-activities li");
    var any = false;
    items.forEach(function (li) {
      var show = li.getAttribute("data-kind") === step;
      li.hidden = !show;
      if (show) any = true;
    });
    var list = document.getElementById("lesson-activities");
    if (list) list.hidden = !any;
  }

  function paintUnitStatus() {
    var copy = window.MS_GUIDE;
    document.querySelectorAll(".ms-outline > li").forEach(function (card, index) {
      var pill = card.querySelector(".status-pill");
      if (!pill || !copy) return;
      var value = pct(unitId(index));
      pill.textContent = value === 100 ? copy.statusDone : value > 0 ? copy.statusDoing : copy.statusTodo;
    });
    var meter = document.getElementById("ms-progress");
    if (meter && window.MS_UNIT != null) meter.innerHTML = ring(pct(unitId(window.MS_UNIT)));
  }

  function showLesson(index) {
    var cards = document.querySelectorAll(".ms-outline > li");
    if (!cards.length) return;
    var card = cards[index];
    if (!card) return;
    window.MS_UNIT = index;
    cards.forEach(function (el, item) {
      var button = el.querySelector("[data-lesson]");
      if (!button) return;
      if (item === index) button.setAttribute("aria-current", "true");
      else button.removeAttribute("aria-current");
    });
    var title = card.querySelector("[data-lesson]");
    var heading = document.getElementById("lesson-title");
    if (heading && title) {
      heading.textContent = title.getAttribute("data-en") || title.textContent;
    }
    var from = card.querySelector(".ms-activities");
    var to = document.getElementById("lesson-activities");
    if (from && to) {
      to.innerHTML = "";
      from.querySelectorAll("li").forEach(function (li) {
        var item = li.cloneNode(true);
        item.hidden = false;
        item.setAttribute("data-kind", kindOf(item.getAttribute("data-en") || item.textContent));
        to.appendChild(item);
      });
    }
    paintUnitStatus();
    if (window.MS_SHOW) window.MS_SHOW("watch");
  }

  function openUnit(index) {
    var lesson = document.getElementById("lesson");
    showLesson(index);
    if (lesson) {
      lesson.hidden = false;
      lesson.scrollIntoView({ block: "start" });
    }
    if (history.replaceState) history.replaceState(null, "", "#unit-" + (index + 1));
  }

  function bindLessons() {
    var lesson = document.getElementById("lesson");
    if (lesson && !lesson.querySelector("[data-back-map]")) {
      var back = document.createElement("p");
      back.innerHTML = '<button type="button" class="button secondary" data-back-map="1">Course map</button>';
      lesson.insertBefore(back, lesson.firstChild);
      back.querySelector("button").addEventListener("click", function () {
        lesson.hidden = true;
        var map = document.querySelector(".ms-outline");
        if (map) map.scrollIntoView({ block: "start" });
        if (history.replaceState) history.replaceState(null, "", location.pathname + location.search);
      });
    }
    document.querySelectorAll(".ms-outline > li").forEach(function (card, index) {
      if (!card.querySelector(".status-pill")) {
        var pill = document.createElement("span");
        pill.className = "status-pill";
        var button = card.querySelector("[data-lesson]");
        if (button) button.appendChild(pill);
      }
    });
    paintUnitStatus();
    document.querySelectorAll(".ms-outline [data-lesson]").forEach(function (button) {
      if (button.dataset.bound) return;
      button.dataset.bound = "1";
      button.addEventListener("click", function () {
        openUnit(Number(button.getAttribute("data-lesson")));
      });
    });
    var heading = document.getElementById("lesson-title");
    var stepper = lesson && lesson.querySelector(".ms-stepper");
    var acts = document.getElementById("lesson-activities");
    var slot = document.getElementById("slot-body");
    if (heading && stepper && acts && slot) {
      heading.after(stepper);
      stepper.after(acts);
      acts.after(slot);
    }
    var hash = location.hash.match(/^#unit-(\d+)$/);
    if (hash) openUnit(Number(hash[1]) - 1);
    else if (lesson) lesson.hidden = true;
    document.querySelectorAll("a.start-course").forEach(function (link) {
      if (link.dataset.startBound) return;
      var href = link.getAttribute("href") || "";
      if (href !== "#unit-1" && href !== "#lesson") return;
      link.dataset.startBound = "1";
      link.addEventListener("click", function (event) {
        if (document.documentElement.getAttribute("data-ms-region") === "US") return;
        event.preventDefault();
        openUnit(0);
      });
    });
  }

  function applyCatalog(pack) {
    if (!pack) return;
    document.querySelectorAll("[data-cat-desc]").forEach(function (el) {
      var slug = el.getAttribute("data-cat-desc");
      if (pack.desc && pack.desc[slug]) el.textContent = pack.desc[slug];
    });
    if (!pack.lines) return;
    document.querySelectorAll("[data-ol]").forEach(function (el) {
      var key = el.getAttribute("data-en");
      if (key && pack.lines[key]) el.textContent = pack.lines[key];
    });
  }

  function markReady() {
    document.documentElement.setAttribute("data-ms-ready", "1");
    document.documentElement.setAttribute("data-cat-ready", "1");
  }

  function loadCatalog(lang) {
    bindLessons();
    if (!lang || lang === "en" || !document.querySelector("[data-ol], [data-cat-desc]")) {
      markReady();
      return;
    }
    fetch("/assets/data/minister-catalog-i18n.json")
      .then(function (response) { return response.json(); })
      .then(function (packs) {
        applyCatalog(packs[lang]);
        showLesson(0);
        markReady();
      })
      .catch(function () { markReady(); });
  }
})();
