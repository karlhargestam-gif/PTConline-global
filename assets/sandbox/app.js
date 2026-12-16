(function () {
  var KEY = "ptc-sandbox-missiology-v1";
  var STEPS = ["watch", "read", "reflect", "check", "mentor", "next"];
  var STEP_KEYS = { watch: "stepsWatch", read: "stepsRead", reflect: "stepsReflect", check: "stepsCheck", mentor: "stepsMentor", next: "stepsNext" };
  var state = load();
  var SITE_LANGS = ["en", "es", "pt", "fil", "ceb", "vi", "id", "fr", "sw", "am", "ht", "hi", "bn", "ne", "ur", "my", "km", "lo", "th", "zh-Hans", "zh-Hant", "ja", "ko", "ms", "dz", "ar", "ru", "ro", "hu", "mk", "de", "sv"];

  function rememberedLang() {
    try { return localStorage.getItem("ptc-lang") || ""; }
    catch (err) { return ""; }
  }

  function rememberLang(code) {
    if (SITE_LANGS.indexOf(code) === -1) return;
    try { localStorage.setItem("ptc-lang", code); }
    catch (err) { /* private mode */ }
  }

  try {
    var params = new URLSearchParams(window.location.search);
    var queryLang = params.get("lang") || "";
    var weekParam = Number(params.get("week") || "");
    var chosen = "";
    if (SITE_LANGS.indexOf(queryLang) !== -1) chosen = queryLang;
    else if (SITE_LANGS.indexOf(rememberedLang()) !== -1) chosen = rememberedLang();
    if (chosen) {
      state.lang = chosen;
      rememberLang(chosen);
      if (!queryLang && window.history && history.replaceState) {
        params.set("lang", chosen);
        history.replaceState(null, "", "?" + params.toString());
      }
    }
    if (weekParam >= 1 && weekParam <= 6) {
      state.view = "week";
      state.week = weekParam;
      state.step = "watch";
      state.last = { view: "week", week: weekParam, step: "watch" };
    }
  } catch (err) { /* keep the saved place */ }
  var tourOpen = false;

  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      if (raw) return attachCohort(JSON.parse(raw));
    } catch (err) { /* keep defaults */ }
    return attachCohort({ lang: "en", view: "orient", week: 1, step: "watch", pace: 6, done: {}, journal: {}, mentorNotes: {}, quiz: {}, name: "", last: null, completedOn: "" });
  }

  function attachCohort(saved) {
    try {
      var cohort = JSON.parse(localStorage.getItem("ptc-cohort") || "null");
      if (cohort && cohort.id && cohort.course === "missiology") saved.cohortId = cohort.id;
    } catch (err) { /* keep the saved place */ }
    return saved;
  }

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (err) { /* private mode */ }
  }

  function pack() {
    return window.SANDBOX_I18N[state.lang] || window.SANDBOX_I18N.en;
  }

  function t() {
    var base = pack().t;
    var chrome = window.PTC_CHROME && window.PTC_CHROME[state.lang];
    if (!chrome || state.lang === "en" || window.SANDBOX_I18N[state.lang]) return base;
    return Object.assign({}, base, {
      guideLabel: chrome.guide || base.guideLabel,
      langLabel: chrome.word || base.langLabel,
      navMap: chrome.semesterMap || base.navMap,
      mapTitle: chrome.semesterMap || base.mapTitle,
    });
  }

  function contentLang() {
    if (state.lang === "es" || state.lang === "pt" || state.lang === "fil" || state.lang === "ceb" || state.lang === "vi" || state.lang === "id" || state.lang === "ne" || state.lang === "ur") return state.lang;
    return "en";
  }

  function phrase(text) {
    if (text == null) return "";
    var map = window.MOE_PHRASES && window.MOE_PHRASES[state.lang];
    if (map && Object.prototype.hasOwnProperty.call(map, text)) return map[text];
    return String(text);
  }

  function tx(node) {
    if (!node) return "";
    if (typeof node === "string") return phrase(node);
    if (node[state.lang]) return node[state.lang];
    return phrase(node.en || "");
  }

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fill(template, fields) {
    return String(template).replace(/\{(\w+)\}/g, function (_, key) { return fields[key] == null ? "" : fields[key]; });
  }

  function weekBy(n) {
    return window.MOE_COURSE.weeks.filter(function (week) { return week.n === n; })[0];
  }

  function doneSteps(n) {
    return state.done[String(n)] || [];
  }

  function isStepDone(n, step) {
    return doneSteps(n).indexOf(step) !== -1;
  }

  function weekStatus(n) {
    var count = ["watch", "read", "reflect", "check", "mentor"].filter(function (step) { return isStepDone(n, step); }).length;
    if (count === 0) return "todo";
    if (count === 5) return "done";
    return "doing";
  }

  function courseDone() {
    return window.MOE_COURSE.weeks.every(function (week) { return weekStatus(week.n) === "done"; });
  }

  function hereWeek() {
    var found = window.MOE_COURSE.weeks.filter(function (week) { return weekStatus(week.n) !== "done"; })[0];
    return found ? found.n : 6;
  }

  function mark(n, step) {
    var key = String(n);
    var list = doneSteps(n).slice();
    var fresh = list.indexOf(step) === -1;
    if (fresh) list.push(step);
    state.done[key] = list;
    state.last = { view: "week", week: n, step: step };
    var finished = fresh && weekStatus(n) === "done";
    save();
    render();
    if (finished) celebrate();
  }

  function celebrate() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var layer = document.createElement("div");
    var colors = ["#d42a1b", "#f0b429", "#1f7a3a", "#332D26", "#fff"];
    var i;
    layer.className = "confetti";
    layer.setAttribute("aria-hidden", "true");
    for (i = 0; i < 26; i++) {
      var bit = document.createElement("i");
      bit.style.left = (6 + Math.random() * 88) + "%";
      bit.style.background = colors[i % colors.length];
      bit.style.animationDelay = (Math.random() * 0.12) + "s";
      layer.appendChild(bit);
    }
    document.body.appendChild(layer);
    window.setTimeout(function () { if (layer.parentNode) layer.parentNode.removeChild(layer); }, 1300);
  }

  function oneChanceLine() {
    return t().oneChanceLine || "Offered under the One Chance initiative of PCG Global Missions, in partnership with Mission One Eleven.";
  }

  function certLogos() {
    var ids = ["pcg-global-missions", "ptc", "one-chance"];
    (window.MOE_COURSE.partners || []).forEach(function (partner) {
      if (partner.logo) ids.push(partner.logo);
    });
    var marks = window.PTC_CERT_MARKS || {};
    return '<div class="cert-logos">' + ids.map(function (id) {
      var mark = marks[id];
      if (!mark) return "";
      return '<img src="' + mark.uri + '" alt="' + esc(mark.name) + '">';
    }).join("") + "</div>";
  }

  function lockup() {
    return (
      '<aside class="partner-lockup">' +
      '<p class="partner-title">' + esc(t().partnership) + "</p>" +
      '<p class="partner-sub">' + esc(t().partnershipSub) + "</p>" +
      "</aside>"
    );
  }

  function avatar(extra) {
    return (
      '<div class="guide ' + extra + '" aria-hidden="true">' +
      '<svg class="guide-svg" viewBox="0 0 280 340">' +
      '<circle cx="140" cy="168" r="124" fill="#fff"/>' +
      '<ellipse cx="140" cy="322" rx="86" ry="12" fill="#e7dfd4"/>' +
      '<path d="M78 196c-18 18-22 58-16 92h36l8-64 14 64h40l-16-70 18 70h36c8-36 2-76-18-96-16 22-40 34-62 34s-28-8-40-30z" fill="#fff"/>' +
      '<path d="M118 168h46c10 22 8 44-2 62h-44c-8-18-10-40 0-62z" fill="#d42a1b"/>' +
      '<path d="M186 188c28 6 42 34 46 62" fill="none" stroke="#c4896a" stroke-width="18" stroke-linecap="round"/>' +
      '<g transform="translate(196,214)">' +
      '<rect width="58" height="44" rx="5" fill="#243044"/>' +
      '<rect x="5" y="5" width="48" height="34" rx="3" fill="#fbf8f4"/>' +
      '<path d="M12 16h34M12 24h34M12 32h22" stroke="#c9bfb2" stroke-width="2" stroke-linecap="round"/>' +
      "</g>" +
      '<rect x="122" y="150" width="36" height="22" rx="10" fill="#c4896a"/>' +
      '<circle cx="140" cy="118" r="58" fill="#c4896a"/>' +
      '<ellipse cx="86" cy="122" rx="9" ry="13" fill="#b87b5e"/>' +
      '<ellipse cx="194" cy="122" rx="9" ry="13" fill="#b87b5e"/>' +
      '<path d="M90 112c6-46 94-50 108 2-12-28-36-40-54-40s-46 12-54 38z" fill="#3a2a22"/>' +
      '<g class="guide-eyes">' +
      '<ellipse class="guide-eye" cx="120" cy="122" rx="7" ry="8" fill="#332D26"/>' +
      '<ellipse class="guide-eye" cx="162" cy="122" rx="7" ry="8" fill="#332D26"/>' +
      '<circle cx="122" cy="120" r="2.2" fill="#fff"/>' +
      '<circle cx="164" cy="120" r="2.2" fill="#fff"/>' +
      "</g>" +
      '<path d="M122 146c10 12 28 12 38 0" fill="none" stroke="#6b3d32" stroke-width="3.5" stroke-linecap="round"/>' +
      '<ellipse cx="104" cy="138" rx="9" ry="5" fill="#e8a598" opacity=".7"/>' +
      '<ellipse cx="176" cy="138" rx="9" ry="5" fill="#e8a598" opacity=".7"/>' +
      "</svg></div>"
    );
  }

  function overallPct() {
    var total = window.MOE_COURSE.weeksCount * 5;
    var got = 0;
    window.MOE_COURSE.weeks.forEach(function (week) {
      got += ["watch", "read", "reflect", "check", "mentor"].filter(function (step) { return isStepDone(week.n, step); }).length;
    });
    return total ? Math.round((got / total) * 100) : 0;
  }

  function weekPct(n) {
    var count = ["watch", "read", "reflect", "check", "mentor"].filter(function (step) { return isStepDone(n, step); }).length;
    return Math.round((count / 5) * 100);
  }

  function streakCount() {
    var n = 0;
    window.MOE_COURSE.weeks.forEach(function (week) {
      if (n === week.n - 1 && weekStatus(week.n) === "done") n = week.n;
    });
    return n;
  }

  function anyStarted() {
    return window.MOE_COURSE.weeks.some(function (week) { return weekStatus(week.n) !== "todo"; });
  }

  function nextUp() {
    if (!state.preread && !anyStarted()) {
      return { preread: true, week: 1, step: "watch", title: t().preKicker };
    }
    var week = window.MOE_COURSE.weeks.filter(function (item) { return weekStatus(item.n) !== "done"; })[0];
    if (!week) return { week: 6, step: "next", title: t().certificateTitle };
    var step = ["watch", "read", "reflect", "check", "mentor"].filter(function (name) { return !isStepDone(week.n, name); })[0] || "next";
    return { week: week.n, step: step, title: tx(week.title) };
  }

  function bookLink() {
    var book = window.MOE_COURSE.preread;
    if (!book.href) return '<span class="link-pending">' + esc(t().preLink) + "</span>";
    var primary = '<a class="book-primary" href="' + esc(book.href) + '" target="_blank" rel="noopener noreferrer">' + esc(t().preLink) + "</a>";
    var secondary = "";
    if (book.paperback) {
      secondary = '<a class="book-secondary" href="' + esc(book.paperback) + '" target="_blank" rel="noopener noreferrer">' + esc(t().prePaperback) + "</a>";
    }
    return '<span class="book-links">' + primary + secondary + "</span>";
  }

  function bookCard() {
    var book = window.MOE_COURSE.preread;
    var done = !!state.preread;
    var action = done
      ? '<p class="marked">' + esc(t().preMarked) + "</p>"
      : '<p><button type="button" class="button secondary" data-preread="1">' + esc(t().preMark) + "</button></p>";
    return (
      '<article class="book-card">' +
      '<p class="kicker">' + esc(t().preKicker) + "</p>" +
      "<h2>" + esc(book.title) + "</h2>" +
      '<p class="book-author">' + esc(book.author) + "</p>" +
      "<p>" + esc(book.publisher) + " · ISBN " + esc(book.isbn) + " · " + esc(book.date) + "</p>" +
      "<p>" + esc(t().preNote) + "</p>" +
      bookLink() +
      action +
      "</article>"
    );
  }

  function progressHead() {
    var pct = overallPct();
    var c = 2 * Math.PI * 28;
    var dash = (pct / 100) * c;
    var bits = window.MOE_COURSE.weeks.map(function (week) {
      return '<span class="week-bit" style="--p:' + weekPct(week.n) + '" title="' + esc(fill(t().weekLabel, { n: week.n })) + '"></span>';
    }).join("");
    return (
      '<div class="progress-head" aria-label="' + pct + '%">' +
      '<svg class="ring" viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="28"/><circle class="ring-value" cx="36" cy="36" r="28" style="stroke-dasharray:' + dash.toFixed(1) + ' ' + c.toFixed(1) + '"/></svg>' +
      '<div><strong>' + pct + '%</strong><div class="week-bits">' + bits + "</div></div></div>"
    );
  }

  function tools() {
    var langs = ["en", "es", "pt", "fil", "ceb", "vi", "id"].map(function (code) {
      var item = window.SANDBOX_I18N[code];
      var current = code === state.lang ? ' aria-current="true"' : "";
      return '<button type="button" class="lang-pill" data-lang="' + code + '"' + current + ">" + esc(item.label) + "</button>";
    }).join("");
    var draft = pack().draft ? '<p class="draft-banner" role="status">' + esc(t().draftNote) + "</p>" : "";
    return (
      '<div class="sandbox-tools">' +
      '<div class="lang-pills" role="group" aria-label="' + esc(t().langLabel) + '">' + langs + "</div>" +
      draft +
      '<p class="video-note">' + esc(t().videosInEnglish) + "</p>" +
      '<nav class="sandbox-nav" aria-label="' + esc(t().navMap) + '">' +
      '<button type="button" data-go="orient"' + (state.view === "orient" ? ' aria-current="page"' : "") + ">" + esc(t().navOrient) + "</button>" +
      '<button type="button" data-go="map"' + (state.view === "map" ? ' aria-current="page"' : "") + ">" + esc(t().navMap) + "</button>" +
      "</nav></div>"
    );
  }

  function renderOrient() {
    var bubble = t().tour[0];
    var tourList = t().tour.map(function (line) { return "<li>" + esc(line) + "</li>"; }).join("");
    var files = window.MOE_COURSE.materials.map(function (item) {
      return "<li><a href=\"" + esc(item.href) + "\">" + esc(tx(item.title)) + "</a> <span class=\"file-size\">(" + esc(item.size) + ")</span></li>";
    }).join("");
    var orient = window.MOE_COURSE.orientationVideo;
    var tracks = orient.tracks.map(function (track) {
      return '<track kind="subtitles" src="' + esc(track.src) + '" srclang="' + esc(track.srclang) + '" label="' + esc(track.label) + '"' + (track.srclang === "pt" ? " default" : "") + ">";
    }).join("");
    var primary = state.last
      ? '<button type="button" class="button" data-resume="1">' + esc(t().navResume) + "</button>"
      : '<button type="button" class="button" data-start="1">' + esc(t().startWeek) + "</button>";
    return (
      '<section class="hero" aria-label="' + esc(t().guideLabel) + '">' +
      '<div class="guide-hero">' + avatar("guide-still") + "</div>" +
      '<div class="hero-copy">' +
      '<p class="speech" aria-live="polite">' + esc(bubble) + "</p>" +
      primary +
      "</div></section>" +
      bookCard() +
      tools() +
      progressHead() +
      lockup() +
      '<section class="rest">' +
      '<p class="kicker">' + esc(t().orientKicker) + "</p>" +
      '<p><button type="button" class="button secondary" data-tour="open" aria-expanded="' + (tourOpen ? "true" : "false") + '">' + esc(t().takeTour) + "</button></p>" +
      '<ol class="tour-list"' + (tourOpen ? "" : " hidden") + ">" + tourList + "</ol>" +
      "<h2>" + esc(t().materialsTitle) + "</h2>" +
      '<ul class="file-list">' + files + "</ul>" +
      '<p><a href="' + esc(storyHref()) + '">' + esc(t().godsStory) + "</a>" +
      (state.lang === "en" ? "" : ' <span class="file-size">' + esc(t().englishPage) + "</span>") + "</p>" +
      '<figure class="player orient-video"><figcaption>' + esc(tx(orient.title)) + "</figcaption>" +
      '<div class="player-frame"><video controls preload="metadata" src="' + esc(orient.src) + '">' + tracks + "</video>" +
      '<span class="duration-chip">' + esc(orient.duration) + "</span></div>" +
      "<p>" + esc(t().captionNote) + " " + esc(fill(t().durationLine, { time: orient.duration })) + "</p></figure>" +
      '<p><a href="' + (state.lang === "en" ? "/courses/missiology/" : "/" + state.lang + "/courses/missiology/") + '">' + esc(openCourseLabel()) + "</a></p>" +
      '<p><button type="button" class="button secondary" data-go="map">' + esc(t().navMap) + "</button></p>" +
      "</section>"
    );
  }

  function planSlots() {
    var pace = state.pace;
    var slots = [];
    var i;
    for (i = 1; i <= pace; i++) slots.push(null);
    window.MOE_COURSE.weeks.forEach(function (week, index) {
      var at = Math.round(index * (pace - 1) / 5);
      slots[at] = week.n;
    });
    return slots;
  }

  function renderMap() {
    var here = hereWeek();
    var cards = window.MOE_COURSE.weeks.map(function (week) {
      var status = weekStatus(week.n);
      var label = status === "done" ? t().statusDone : status === "doing" ? t().statusDoing : t().statusTodo;
      var hereMark = week.n === here ? '<p class="here">' + esc(t().youAreHere) + "</p>" : "";
      var reading = week.readings.map(function (item) { return esc(tx(item)); }).join("<br>");
      var node = status === "done" ? "✓" : String(week.n);
      return (
        '<li class="map-card ' + status + (week.n === here ? " is-here" : "") + '">' +
        '<span class="node" aria-hidden="true">' + node + "</span>" +
        '<p class="map-num">' + esc(fill(t().weekLabel, { n: week.n })) + ' <span class="status-pill">' + esc(label) + "</span></p>" +
        "<h3>" + esc(tx(week.title)) + "</h3>" +
        "<p>" + esc(fill(t().durationLine, { time: week.duration })) + "</p>" +
        '<p class="map-read">' + reading + "</p>" +
        "<p>" + esc(fill(t().estimateLine, { time: week.estimate })) + "</p>" +
        hereMark +
        '<button type="button" class="button secondary" data-week="' + week.n + '">' + esc(t().openWeek) + "</button></li>"
      );
    }).join("");
    var plan = planSlots().map(function (courseWeek, index) {
      if (!courseWeek) return "<li>" + esc(fill(t().planLine, { plan: index + 1, course: "—" })) + "</li>";
      return "<li>" + esc(fill(t().planLine, { plan: index + 1, course: courseWeek + " " + tx(weekBy(courseWeek).title) })) + "</li>";
    }).join("");
    var up = nextUp();
    var upButton = up.preread
      ? '<button type="button" class="button" data-preread="1">' + esc(t().preMark) + "</button>"
      : '<button type="button" class="button" data-week="' + up.week + '" data-open-step="' + esc(up.step) + '">' + esc(state.last ? t().navResume : t().startWeek) + "</button>";
    var preNode = state.preread ? "✓" : "•";
    return (
      '<section class="map-section" aria-labelledby="map-title">' +
      '<aside class="next-card"><div class="next-copy"><p class="kicker">' + esc(t().nextUp) + "</p><h2 id=\"map-title\">" + esc(up.title) + "</h2><p>" + esc(t().streakLabel) + ": " + streakCount() + "</p><p>" + upButton + "</p></div>" + progressHead() + "</aside>" +
      '<h2 class="path-title">' + esc(t().mapTitle) + "</h2>" +
      '<ol class="timeline"><li class="map-card preread' + (state.preread ? " done" : "") + '"><span class="node" aria-hidden="true">' + preNode + "</span>" + bookCard() + "</li>" + cards + "</ol>" +
      tools() +
      lockup() +
      "<h3>" + esc(t().paceTitle) + "</h3>" +
      '<p>' + esc(t().paceNote) + "</p>" +
      '<div class="pace-pills" role="group" aria-label="' + esc(t().paceTitle) + '">' +
      [6, 9, 12].map(function (pace) {
        return '<button type="button" data-pace="' + pace + '"' + (state.pace === pace ? ' aria-pressed="true"' : ' aria-pressed="false"') + ">" + esc(t()["pace" + pace]) + "</button>";
      }).join("") +
      "</div>" +
      '<ol class="plan-list">' + plan + "</ol>" +
      "</section>"
    );
  }

  function tracksHtml(tracks) {
    return tracks.map(function (track) {
      var on = track.srclang === "en" ? " default" : "";
      return '<track kind="subtitles" src="' + esc(track.src) + '" srclang="' + esc(track.srclang) + '" label="' + esc(track.label) + '"' + on + ">";
    }).join("");
  }

  function stepper(week) {
    return '<ol class="stepper">' + STEPS.map(function (name, index) {
      var done = isStepDone(week.n, name);
      var current = name === state.step;
      var cls = (done ? " is-done" : "") + (current ? " is-current" : "");
      var markIcon = done ? "✓" : String(index + 1);
      return '<li class="' + cls.trim() + '"><button type="button" class="step-tab' + cls + '" data-step="' + name + '"' + (current ? ' aria-current="step"' : "") + '><span class="step-mark" aria-hidden="true">' + markIcon + '</span><span class="step-label">' + esc(t()[STEP_KEYS[name]]) + "</span></button></li>";
    }).join("") + "</ol>";
  }

  function renderWeek() {
    var week = weekBy(state.week) || weekBy(1);
    var step = state.step;
    var body = "";
    if (step === "watch") {
      body = '<figure class="player"><figcaption>' + esc(tx(week.video.title)) + "</figcaption>" +
        '<div class="player-frame"><video controls preload="metadata" src="' + esc(week.video.src) + '">' + tracksHtml(week.video.tracks) + "</video>" +
        '<span class="duration-chip">' + esc(week.duration) + "</span></div>" +
        "<p>" + esc(t().captionNote) + "</p><p>" + esc(fill(t().durationLine, { time: week.duration })) + "</p><p>" + esc(fill(t().estimateLine, { time: phrase(week.estimate) })) + "</p></figure>";
    } else if (step === "read") {
      var reads = week.readings.map(function (item) {
        var file = window.MOE_COURSE.materials.filter(function (row) { return row.id === item.file; })[0];
        var link = file ? ' <a href="' + esc(file.href) + '">' + esc(tx(file.title)) + "</a> <span class=\"file-size\">(" + esc(file.size) + ")</span>" : "";
        return "<li>" + esc(tx(item)) + link + "</li>";
      }).join("");
      var extras = week.extras.map(function (item) {
        if (item.href) return "<li><a href=\"" + esc(item.href) + "\" target=\"_blank\" rel=\"noopener noreferrer\">" + esc(tx(item)) + "</a></li>";
        return "<li>" + esc(tx(item)) + "</li>";
      }).join("");
      body = (week.n === 1 ? '<p class="pre-reminder">' + esc(t().preIfYet) + " <strong>" + esc(window.MOE_COURSE.preread.title) + "</strong>, " + esc(window.MOE_COURSE.preread.author) + ". " + bookLink() + "</p>" : "") +
        "<ul class=\"file-list\">" + reads + extras + "</ul>";
    } else if (step === "reflect") {
      body = '<label for="journal">' + esc(t().journalLabel) + "</label>" +
        '<textarea id="journal" data-journal="' + week.n + '" placeholder="' + esc(t().journalPlaceholder) + '">' + esc(state.journal[String(week.n)] || "") + "</textarea>" +
        '<p class="action-row"><button type="button" class="button secondary" data-export="' + week.n + '">' + esc(t().exportJournal) + "</button> " +
        '<button type="button" class="button secondary" data-print="journal">' + esc(t().printJournal) + "</button></p>";
    } else if (step === "check") {
      var questions = (window.MOE_QUIZ[week.n] || []);
      body = questions.map(function (question, index) { return quizBlock(week, index, question); }).join("");
    } else if (step === "mentor") {
      var questions = t().mentorQs.map(function (line) {
        return "<li>" + esc(fill(line, { recording: tx(week.video.title), discussion: tx(week.discussion) })) + "</li>";
      }).join("");
      body = "<p>" + esc(t().mentorIntro) + "</p><ol>" + questions + "</ol>" +
        '<label for="mentor-note">' + esc(t().mentorNote) + "</label>" +
        '<textarea id="mentor-note" data-mentor="' + week.n + '">' + esc(state.mentorNotes[String(week.n)] || "") + "</textarea>";
    } else {
      var ready = ["watch", "read", "reflect", "check", "mentor"].every(function (name) { return isStepDone(week.n, name); });
      if (!ready) body = "<p>" + esc(t().nextLocked) + "</p>";
      else if (week.n < 6) body = "<p>" + esc(t().nextReady) + '</p><p><button type="button" class="button" data-week="' + (week.n + 1) + '">' + esc(t().nextGo) + "</button></p>";
      else body = "<p>" + esc(t().nextReady) + '</p><p><button type="button" class="button" data-go="certificate">' + esc(t().nextCertificate) + "</button></p>";
    }
    var done = isStepDone(week.n, step);
    var action = step === "next" ? "" : (
      done ? '<p class="marked">' + esc(t().marked) + "</p>" :
      '<p><button type="button" class="button" data-mark="' + step + '">' + esc(t().markDone) + "</button></p>"
    );
    return (
      '<section class="week-section" aria-labelledby="week-title">' +
      '<div class="course-bar">' +
      '<button type="button" class="button secondary" data-go="map">' + esc(t().backMap) + "</button>" +
      '<div class="course-bar-title"><p class="kicker">' + esc(fill(t().weekLabel, { n: week.n })) + '</p><h2 id="week-title">' + esc(tx(week.title)) + "</h2></div>" +
      progressHead() +
      "</div>" +
      stepper(week) +
      '<div class="week-layout step-panel">' +
      '<aside class="guide-card"><div class="guide-step">' + avatar("guide-still") + '</div><p><strong>' + esc(t().guideLabel) + ".</strong> " + esc(t().hints[step]) + "</p></aside>" +
      '<div class="week-main">' + body + action + "</div>" +
      "</div>" +
      tools() +
      "</section>"
    );
  }

  function quizBlock(week, index, question) {
    var chosen = state.quiz[week.n + ":" + index];
    var buttons = question.options.map(function (option, optionIndex) {
      var pressed = chosen != null && chosen !== "" && Number(chosen) === optionIndex;
      return '<button type="button" class="choice" data-quiz="' + index + '" data-value="' + optionIndex + '" aria-pressed="' + (pressed ? "true" : "false") + '">' + esc(tx(option)) + "</button>";
    }).join("");
    var feedback = "";
    if (chosen != null && chosen !== "") {
      var ok = Number(chosen) === question.answer;
      feedback = '<p class="quiz-feedback ' + (ok ? "is-right" : "is-wrong") + '" role="status"><strong>' + esc(ok ? t().quizRight : t().quizWrong) + "</strong> " + esc(tx(question.explain)) + "</p>";
    }
    return '<fieldset class="quiz"><legend>' + esc(tx(question.prompt)) + "</legend>" + buttons + feedback + "</fieldset>";
  }

  function renderCertificate() {
    if (!courseDone()) {
      return tools() + lockup() + '<section><h2>' + esc(t().certificateTitle) + "</h2><p>" + esc(t().certificateLocked) + '</p><p><button type="button" class="button" data-go="map">' + esc(t().navMap) + "</button></p></section>";
    }
    return tools() +
      '<article class="certificate" id="certificate">' +
      certLogos() +
      '<p class="cert-offer">' + esc(oneChanceLine()) + "</p>" +
      lockup() +
      '<p class="kicker">' + esc(t().certificateKicker) + "</p>" +
      "<h2>" + esc(t().certificateTitle) + "</h2>" +
      "<p class=\"cert-name\">" + esc(state.name || t().certificateNamePh) + "</p>" +
      "<p>Missiology of Unreached People Groups</p>" +
      "<p class=\"cert-date\">" + esc(state.completedOn || "") + "</p>" +
      '<label for="cert-name">' + esc(t().certificateName) + "</label>" +
      '<input id="cert-name" data-name="1" type="text" maxlength="120" value="' + esc(state.name) + '" placeholder="' + esc(t().certificateNamePh) + '">' +
      "<p>" + esc(t().certificateBody) + "</p>" +
      '<p><button type="button" class="button" data-print="certificate">' + esc(t().certificatePrint) + "</button></p>" +
      "</article>";
  }

  function openCourseLabel() {
    if (window.SANDBOX_I18N[state.lang]) return t().openCourse;
    var chrome = window.PTC_CHROME && window.PTC_CHROME[state.lang];
    return (chrome && chrome.openCourse) || t().openCourse;
  }

  function closeLangMenu() {
    var menu = document.getElementById("lang-menu");
    var button = document.querySelector(".lang-picker-button");
    if (menu) {
      menu.setAttribute("hidden", "");
      menu.dataset.holding = "";
    }
    if (button) button.setAttribute("aria-expanded", "false");
  }

  function applyChrome(chrome) {
    if (!chrome) return;
    document.documentElement.lang = state.lang || "en";
    document.documentElement.dir = chrome.dir || "ltr";
    document.querySelectorAll("[data-chrome]").forEach(function (el) {
      var key = el.getAttribute("data-chrome");
      if (chrome[key]) el.textContent = chrome[key];
    });
    document.querySelectorAll("[data-chrome-href]").forEach(function (el) {
      var key = el.getAttribute("data-chrome-href");
      if (chrome[key]) el.setAttribute("href", chrome[key]);
    });
    document.querySelectorAll("[data-chrome-aria]").forEach(function (el) {
      var key = el.getAttribute("data-chrome-aria");
      if (chrome[key]) el.setAttribute("aria-label", chrome[key]);
    });
    if (chrome.font && !document.querySelector('link[data-course-font]')) {
      var link = document.createElement("link");
      link.rel = "stylesheet";
      link.href = chrome.font;
      link.setAttribute("data-course-font", "1");
      document.head.appendChild(link);
    }
  }

  function storyHref() {
    var href = window.MOE_COURSE.godsStory.href;
    if (!state.lang || state.lang === "en") return href;
    return href + (href.indexOf("?") === -1 ? "?" : "&") + "lang=" + encodeURIComponent(state.lang);
  }

  function lessonNote(chrome) {
    if (window.SANDBOX_I18N[state.lang]) return "";
    if (!chrome || !chrome.lessonNote) return "";
    var href = "/" + state.lang + "/courses/missiology/";
    return '<p class="lesson-lang-note">' + esc(chrome.lessonNote) + ' <a href="' + href + '">' + esc(chrome.lessonBack || "") + "</a></p>";
  }

  function render() {
    var root = document.getElementById("sandbox-app");
    if (!root) return;
    document.documentElement.lang = state.lang || "en";
    if (courseDone() && !state.completedOn) {
      state.completedOn = new Date().toLocaleDateString(state.lang === "en" ? "en" : state.lang, { year: "numeric", month: "long", day: "numeric" });
      save();
    }
    document.querySelectorAll("[data-header-lang]").forEach(function (link) {
      if (link.dataset.headerLang === state.lang) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
    var langNames = { en: "English", es: "Español", pt: "Português", fil: "Filipino", ceb: "Cebuano", vi: "Tiếng Việt", id: "Bahasa Indonesia", ne: "नेपाली", ur: "اردو" };
    var langWords = { en: "Language", es: "Idioma", pt: "Idioma", fil: "Wika", ceb: "Pinulongan", vi: "Ngôn ngữ", id: "Bahasa", ne: "भाषा", ur: "زبان" };
    var langHelp = { en: "Choose your language", es: "Elige tu idioma", pt: "Escolha o seu idioma", fil: "Piliin ang wika", ceb: "Pilia ang pinulongan", vi: "Chọn ngôn ngữ", id: "Pilih bahasa", ne: "आफ्नो भाषा छान्नुहोस्", ur: "اپنی زبان چنیں" };
    var chrome = window.PTC_CHROME && window.PTC_CHROME[state.lang];
    var langCurrent = document.querySelector(".lang-current");
    if (langCurrent) langCurrent.textContent = (chrome && chrome.name) || langNames[state.lang] || langNames.en;
    applyChrome(chrome);
    var langSr = document.querySelector(".lang-picker-sr");
    if (langSr) langSr.textContent = ((chrome && chrome.word) || langWords[state.lang] || langWords.en) + ": ";
    var langHelpEl = document.getElementById("lang-menu-help");
    if (langHelpEl) langHelpEl.textContent = (chrome && chrome.help) || langHelp[state.lang] || langHelp.en;
    var search = document.querySelector(".lang-search");
    if (search && chrome && chrome.search) search.setAttribute("aria-label", chrome.search);
    var lead = document.getElementById("sandbox-lead");
    if (lead) lead.textContent = t().pageLead;
    var offer = document.getElementById("one-chance-line");
    if (offer) offer.textContent = oneChanceLine();
    var courseTitle = document.getElementById("course-title");
    if (courseTitle && t().courseTitle) courseTitle.textContent = t().courseTitle;
    var courseKicker = document.getElementById("course-kicker");
    if (courseKicker && t().paceKicker) courseKicker.textContent = t().paceKicker;
    var html = state.view === "map" ? renderMap() : state.view === "week" ? renderWeek() : state.view === "certificate" ? renderCertificate() : renderOrient();
    root.innerHTML = lessonNote(chrome) + html;
  }

  function onClick(event) {
    var langLink = event.target.closest("[data-header-lang]");
    if (langLink) {
      event.preventDefault();
      state.lang = langLink.dataset.headerLang;
      rememberLang(state.lang);
      if (window.history && history.replaceState) history.replaceState(null, "", "?lang=" + state.lang);
      save();
      closeLangMenu();
      render();
      return;
    }
    var target = event.target.closest("button");
    if (!target) return;
    if (target.dataset.lang) {
      state.lang = target.dataset.lang;
      rememberLang(state.lang);
      if (window.history && history.replaceState) history.replaceState(null, "", "?lang=" + state.lang);
      save();
      render();
      return;
    }
    if (target.dataset.go) {
      state.view = target.dataset.go;
      state.last = { view: state.view, week: state.week, step: state.step };
      save();
      render();
      return;
    }
    if (target.dataset.preread) {
      state.preread = true;
      save();
      render();
      return;
    }
    if (target.dataset.start) {
      state.view = "week";
      state.week = 1;
      state.step = "watch";
      state.last = { view: "week", week: 1, step: "watch" };
      save();
      render();
      return;
    }
    if (target.dataset.resume) {
      if (state.last) {
        state.view = state.last.view || "week";
        state.week = state.last.week || hereWeek();
        state.step = state.last.step || "watch";
      } else {
        state.view = "week";
        state.week = hereWeek();
        state.step = "watch";
      }
      save();
      render();
      return;
    }
    if (target.dataset.week) {
      state.view = "week";
      state.week = Number(target.dataset.week);
      state.step = target.dataset.openStep || "watch";
      state.last = { view: "week", week: state.week, step: "watch" };
      save();
      render();
      return;
    }
    if (target.dataset.step) {
      state.step = target.dataset.step;
      state.last = { view: "week", week: state.week, step: state.step };
      save();
      render();
      return;
    }
    if (target.dataset.pace) {
      state.pace = Number(target.dataset.pace);
      save();
      render();
      return;
    }
    if (target.dataset.mark) {
      mark(state.week, target.dataset.mark);
      return;
    }
    if (target.dataset.quiz) {
      state.quiz[state.week + ":" + target.dataset.quiz] = target.dataset.value;
      save();
      render();
      return;
    }
    if (target.dataset.tour === "open") {
      tourOpen = !tourOpen;
      render();
      return;
    }
    if (target.dataset.export) {
      var text = state.journal[target.dataset.export] || "";
      var blob = new Blob([text], { type: "text/plain" });
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      link.href = url;
      link.download = "missiology-journal-week-" + target.dataset.export + ".txt";
      link.click();
      URL.revokeObjectURL(url);
      return;
    }
    if (target.dataset.print) window.print();
  }

  function onInput(event) {
    var el = event.target;
    if (el.dataset.journal) {
      state.journal[el.dataset.journal] = el.value;
      save();
    }
    if (el.dataset.mentor) {
      state.mentorNotes[el.dataset.mentor] = el.value;
      save();
    }
    if (el.dataset.name) {
      state.name = el.value;
      save();
    }
  }

  document.addEventListener("click", onClick);
  document.addEventListener("input", onInput);
  render();
})();
