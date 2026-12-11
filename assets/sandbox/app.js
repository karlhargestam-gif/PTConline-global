(function () {
  var KEY = "ptc-sandbox-missiology-v1";
  var STEPS = ["watch", "read", "reflect", "check", "mentor", "next"];
  var STEP_KEYS = { watch: "stepsWatch", read: "stepsRead", reflect: "stepsReflect", check: "stepsCheck", mentor: "stepsMentor", next: "stepsNext" };
  var state = load();
  try {
    var queryLang = new URLSearchParams(window.location.search).get("lang");
    if (queryLang && window.SANDBOX_I18N[queryLang]) state.lang = queryLang;
  } catch (err) { /* keep saved language */ }
  var tourTimer = null;
  var tourIndex = 0;
  var tourPaused = false;

  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      if (raw) return JSON.parse(raw);
    } catch (err) { /* keep defaults */ }
    return { lang: "en", view: "orient", week: 1, step: "watch", pace: 6, done: {}, journal: {}, mentorNotes: {}, quiz: {}, name: "", last: null, completedOn: "" };
  }

  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (err) { /* private mode */ }
  }

  function pack() {
    return window.SANDBOX_I18N[state.lang] || window.SANDBOX_I18N.en;
  }

  function t() { return pack().t; }

  function contentLang() {
    return state.lang === "es" || state.lang === "pt" ? state.lang : "en";
  }

  function tx(node) {
    if (!node) return "";
    if (typeof node === "string") return node;
    return node[contentLang()] || node.en || "";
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
    if (list.indexOf(step) === -1) list.push(step);
    state.done[key] = list;
    state.last = { view: "week", week: n, step: step };
    save();
    render();
  }

  function lockup() {
    return (
      '<aside class="partner-lockup">' +
      '<p class="partner-title">' + esc(t().partnership) + "</p>" +
      '<p class="partner-sub">' + esc(t().partnershipSub) + "</p>" +
      "</aside>"
    );
  }

  function avatar() {
    return (
      '<div class="guide" aria-hidden="true">' +
      '<svg class="guide-svg" viewBox="0 0 160 180">' +
      '<ellipse cx="80" cy="168" rx="36" ry="8" fill="#1a2740"/>' +
      '<path d="M48 92h64l-8 62H56z" fill="#F6F3EE"/>' +
      '<path d="M58 96h44v28H58z" fill="#d42a1b"/>' +
      '<circle cx="80" cy="58" r="28" fill="#f3d2b3"/>' +
      '<path d="M52 52c4-22 52-22 56 0-8-8-48-8-56 0z" fill="#332D26"/>' +
      '<circle cx="70" cy="60" r="3" fill="#332D26"/><circle cx="90" cy="60" r="3" fill="#332D26"/>' +
      '<path d="M72 72c6 6 12 6 18 0" fill="none" stroke="#332D26" stroke-width="2" stroke-linecap="round"/>' +
      '<rect x="46" y="118" width="28" height="20" rx="2" fill="#102033"/>' +
      '<path d="M48 120h24M48 126h24M48 132h16" stroke="#F6F3EE" stroke-width="1"/>' +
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

  function nextUp() {
    var week = window.MOE_COURSE.weeks.filter(function (item) { return weekStatus(item.n) !== "done"; })[0];
    if (!week) return { week: 6, step: "next", title: t().certificateTitle };
    var step = ["watch", "read", "reflect", "check", "mentor"].filter(function (name) { return !isStepDone(week.n, name); })[0] || "next";
    return { week: week.n, step: step, title: tx(week.title) };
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

  function shell(inner) {
    var langs = ["en", "es", "pt", "fil", "ceb"].map(function (code) {
      var item = window.SANDBOX_I18N[code];
      var current = code === state.lang ? ' aria-current="true"' : "";
      return '<button type="button" class="lang-pill" data-lang="' + code + '"' + current + ">" + esc(item.label) + "</button>";
    }).join("");
    var draft = pack().draft ? '<p class="draft-banner" role="status">' + esc(t().draftNote) + "</p>" : "";
    var resume = "";
    if (state.last && state.view === "orient") {
      resume = '<p class="resume-bar"><span>' + esc(t().resumeTitle) + '</span> <button type="button" class="button" data-resume="1">' + esc(t().resumeAction) + "</button></p>";
    }
    return (
      '<div class="sandbox-tools">' +
      '<div class="lang-pills" role="group" aria-label="' + esc(t().langLabel) + '">' + langs + "</div>" +
      draft +
      '<p class="video-note">' + esc(t().videosInEnglish) + "</p>" +
      "</div>" +
      '<nav class="sandbox-nav" aria-label="' + esc(t().navMap) + '">' +
      '<button type="button" data-go="orient"' + (state.view === "orient" ? ' aria-current="page"' : "") + ">" + esc(t().navOrient) + "</button>" +
      '<button type="button" data-go="map"' + (state.view === "map" ? ' aria-current="page"' : "") + ">" + esc(t().navMap) + "</button>" +
      "</nav>" +
      progressHead() +
      resume +
      inner
    );
  }

  function renderOrient() {
    var bubble = t().tour[tourIndex] || t().tour[0];
    var files = window.MOE_COURSE.materials.map(function (item) {
      var note = item.href.indexOf("the-core.pdf") !== -1 ? "<p>" + esc(t().coreNote) + "</p>" : "";
      return "<li><a href=\"" + esc(item.href) + "\">" + esc(tx(item.title)) + "</a> <span class=\"file-size\">(" + esc(item.size) + ")</span>" + note + "</li>";
    }).join("");
    var orient = window.MOE_COURSE.orientationVideo;
    var tracks = orient.tracks.map(function (track) {
      return '<track kind="subtitles" src="' + esc(track.src) + '" srclang="' + esc(track.srclang) + '" label="' + esc(track.label) + '"' + (track.srclang === "pt" ? " default" : "") + ">";
    }).join("");
    return shell(
      lockup() +
      '<section class="orient" aria-labelledby="orient-title">' +
      '<p class="kicker">' + esc(t().orientKicker) + "</p>" +
      '<details class="about-preview"><summary>' + esc(t().aboutTitle) + "</summary><p>" + esc(t().aboutBody) + "</p></details>" +
      '<div class="orient-grid">' +
      '<div class="guide guide-hero">' + avatar().replace('class="guide"', 'class="guide-still"') + "</div>" +
      '<div class="' + (tourPaused ? "" : "is-talking") + '">' +
      '<h2 id="orient-title">' + esc(t().guideLabel) + "</h2>" +
      '<p class="speech" aria-live="polite">' + esc(bubble) + "</p>" +
      '<div class="tour-actions">' +
      '<button type="button" class="button" data-tour="toggle">' + esc(tourPaused ? t().tourPlay : t().tourPause) + "</button>" +
      '<button type="button" data-tour="replay">' + esc(t().tourReplay) + "</button>" +
      "</div>" +
      '<div class="video-slot" data-slot="avatar-video"><p>' + esc(t().videoSlot) + "</p></div>" +
      "</div></div>" +
      "<h3>" + esc(t().materialsTitle) + "</h3>" +
      '<ul class="file-list">' + files + "</ul>" +
      '<p><a href="' + esc(window.MOE_COURSE.godsStory.href) + '">' + esc(t().godsStory) + "</a>" +
      (state.lang === "en" ? "" : ' <span class="file-size">' + esc(t().englishPage) + "</span>") + "</p>" +
      '<figure class="orient-video"><figcaption>' + esc(tx(orient.title)) + "</figcaption>" +
      '<video controls preload="metadata" src="' + esc(orient.src) + '">' + tracks + "</video>" +
      "<p>" + esc(t().captionNote) + " " + esc(fill(t().durationLine, { time: orient.duration })) + "</p></figure>" +
      '<p><a href="/courses/missiology/">' + esc(t().openCourse) + "</a></p>" +
      '<p><button type="button" class="button" data-go="map">' + esc(t().navMap) + "</button></p>" +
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
      return (
        '<li class="map-card' + (week.n === here ? " is-here" : "") + '">' +
        '<p class="map-num">' + esc(fill(t().weekLabel, { n: week.n })) + "</p>" +
        "<h3>" + esc(tx(week.title)) + "</h3>" +
        "<p>" + esc(label) + " · " + weekPct(week.n) + "%</p>" +
        "<p>" + esc(fill(t().durationLine, { time: week.duration })) + "</p>" +
        "<p>" + esc(fill(t().estimateLine, { time: week.estimate })) + "</p>" +
        hereMark +
        '<button type="button" class="button" data-week="' + week.n + '">' + esc(t().openWeek) + "</button></li>"
      );
    }).join("");
    var plan = planSlots().map(function (courseWeek, index) {
      if (!courseWeek) return "<li>" + esc(fill(t().planLine, { plan: index + 1, course: "—" })) + "</li>";
      return "<li>" + esc(fill(t().planLine, { plan: index + 1, course: courseWeek + " " + tx(weekBy(courseWeek).title) })) + "</li>";
    }).join("");
    var up = nextUp();
    return shell(
      lockup() +
      '<section class="map-section" aria-labelledby="map-title">' +
      '<aside class="next-card"><p class="kicker">' + esc(t().nextUp) + "</p><h3>" + esc(up.title) + "</h3><p>" + esc(t().streakLabel) + ": " + streakCount() + '</p><p><button type="button" class="button" data-week="' + up.week + '" data-open-step="' + esc(up.step) + '">' + esc(t().resumeAction) + "</button></p></aside>" +
      '<h2 id="map-title">' + esc(t().mapTitle) + "</h2>" +
      '<ol class="map-path">' + cards + "</ol>" +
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

  function renderWeek() {
    var week = weekBy(state.week) || weekBy(1);
    var step = state.step;
    var tabs = STEPS.map(function (name) {
      var done = isStepDone(week.n, name) ? " is-done" : "";
      var current = name === step ? ' aria-current="step"' : "";
      return '<button type="button" class="step-tab' + done + '" data-step="' + name + '"' + current + ">" + esc(t()[STEP_KEYS[name]]) + "</button>";
    }).join("");
    var body = "";
    if (step === "watch") {
      body = '<figure><figcaption>' + esc(tx(week.video.title)) + "</figcaption>" +
        '<video controls preload="metadata" src="' + esc(week.video.src) + '">' + tracksHtml(week.video.tracks) + "</video>" +
        "<p>" + esc(t().captionNote) + "</p><p>" + esc(fill(t().durationLine, { time: week.duration })) + "</p><p>" + esc(fill(t().estimateLine, { time: week.estimate })) + "</p></figure>";
    } else if (step === "read") {
      var reads = week.readings.map(function (item) {
        var file = window.MOE_COURSE.materials.filter(function (row) { return row.id === item.file; })[0];
        var link = file ? ' <a href="' + esc(file.href) + '">' + esc(tx(file.title)) + "</a> <span class=\"file-size\">(" + esc(file.size) + ")</span>" : " <span class=\"file-size\">" + esc(t().notPosted) + "</span>";
        return "<li>" + esc(tx(item)) + link + "</li>";
      }).join("");
      var extras = week.extras.map(function (item) {
        if (item.href) return "<li><a href=\"" + esc(item.href) + "\" target=\"_blank\" rel=\"noopener noreferrer\">" + esc(tx(item)) + "</a></li>";
        return "<li>" + esc(tx(item)) + " — " + esc(t().notPosted) + "</li>";
      }).join("");
      body = "<ul class=\"file-list\">" + reads + extras + "</ul>";
    } else if (step === "reflect") {
      body = '<label for="journal">' + esc(t().journalLabel) + "</label>" +
        '<textarea id="journal" data-journal="' + week.n + '" placeholder="' + esc(t().journalPlaceholder) + '">' + esc(state.journal[String(week.n)] || "") + "</textarea>" +
        '<p><button type="button" data-export="' + week.n + '">' + esc(t().exportJournal) + "</button> " +
        '<button type="button" data-print="journal">' + esc(t().printJournal) + "</button></p>";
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
    return shell(
      '<section class="week-section" aria-labelledby="week-title">' +
      '<p><button type="button" data-go="map">' + esc(t().backMap) + "</button></p>" +
      '<p class="kicker">' + esc(fill(t().weekLabel, { n: week.n })) + "</p>" +
      '<h2 id="week-title">' + esc(tx(week.title)) + "</h2>" +
      '<div class="step-tabs" role="tablist">' + tabs + "</div>" +
      '<div class="step-panel">' +
      '<div class="hint"><div class="guide guide-step">' + avatar().replace('class="guide"', 'class="guide-still"') + '</div><p><strong>' + esc(t().guideLabel) + ".</strong> " + esc(t().hints[step]) + "</p></div>" +
      body + action +
      "</div></section>"
    );
  }

  function quizBlock(week, index, question) {
    var chosen = state.quiz[week.n + ":" + index];
    var buttons = question.options.map(function (option, optionIndex) {
      return '<button type="button" data-quiz="' + index + '" data-value="' + optionIndex + '">' + esc(tx(option)) + "</button>";
    }).join("");
    var feedback = "";
    if (chosen != null && chosen !== "") {
      var ok = Number(chosen) === question.answer;
      feedback = '<p class="quiz-feedback" role="status"><strong>' + esc(ok ? t().quizRight : t().quizWrong) + "</strong> " + esc(tx(question.explain)) + "</p>";
    }
    return '<fieldset class="quiz"><legend>' + esc(tx(question.prompt)) + "</legend>" + buttons + feedback + "</fieldset>";
  }

  function renderCertificate() {
    if (!courseDone()) {
      return shell(lockup() + '<section><h2>' + esc(t().certificateTitle) + "</h2><p>" + esc(t().certificateLocked) + '</p><p><button type="button" class="button" data-go="map">' + esc(t().navMap) + "</button></p></section>");
    }
    return shell(
      '<article class="certificate" id="certificate">' +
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
      "</article>"
    );
  }

  function render() {
    var root = document.getElementById("sandbox-app");
    if (!root) return;
    document.documentElement.lang = state.lang === "fil" ? "fil" : state.lang === "ceb" ? "ceb" : state.lang;
    if (courseDone() && !state.completedOn) {
      state.completedOn = new Date().toLocaleDateString(state.lang === "en" ? "en" : state.lang, { year: "numeric", month: "long", day: "numeric" });
      save();
    }
    document.querySelectorAll("[data-header-lang]").forEach(function (link) {
      if (link.dataset.headerLang === state.lang) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
    var lead = document.getElementById("sandbox-lead");
    if (lead) lead.textContent = t().pageLead;
    var html = state.view === "map" ? renderMap() : state.view === "week" ? renderWeek() : state.view === "certificate" ? renderCertificate() : renderOrient();
    root.innerHTML = html;
    if (state.view === "orient") startTour();
    else stopTour();
  }

  function startTour() {
    stopTour();
    if (tourPaused) return;
    tourTimer = window.setInterval(function () {
      tourIndex = (tourIndex + 1) % t().tour.length;
      var bubble = document.querySelector(".speech");
      if (bubble) bubble.textContent = t().tour[tourIndex];
      else render();
    }, 10000);
  }

  function stopTour() {
    if (tourTimer) window.clearInterval(tourTimer);
    tourTimer = null;
  }

  function onClick(event) {
    var langLink = event.target.closest("[data-header-lang]");
    if (langLink) {
      event.preventDefault();
      state.lang = langLink.dataset.headerLang;
      if (window.history && history.replaceState) history.replaceState(null, "", "?lang=" + state.lang);
      save();
      render();
      return;
    }
    var target = event.target.closest("button");
    if (!target) return;
    if (target.dataset.lang) {
      state.lang = target.dataset.lang;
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
    if (target.dataset.tour === "toggle") {
      tourPaused = !tourPaused;
      if (tourPaused) stopTour();
      else startTour();
      render();
      return;
    }
    if (target.dataset.tour === "replay") {
      tourIndex = 0;
      tourPaused = false;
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
