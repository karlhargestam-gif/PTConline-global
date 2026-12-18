/* Step player. One course file, one guide file, this script.
   US visitors never reach this mount: the page hides it before paint. */
(function () {
  var E = window.StepEngine;
  var mount = document.querySelector("[data-step-player]");
  if (!mount || !E) return;
  var root = document.getElementById("main") || mount;
  var playerLang = "en";
  try { playerLang = E.languageFromLocation(location.pathname, location.search); } catch (err) { playerLang = "en"; }
  var namLangs = {};
  String(document.documentElement.getAttribute("data-nam-langs") || "nv,cro,lkt").split(",").forEach(function (code) {
    code = code.trim();
    if (code) namLangs[code] = true;
  });
  if (namLangs[playerLang]) {
    document.documentElement.removeAttribute("data-ms-region");
  }
  if (document.documentElement.getAttribute("data-ms-region") === "US") {
    document.documentElement.setAttribute("data-step-ready", "1");
    return;
  }

  var cacheKey = "ptc-step-cache-" + (mount.getAttribute("data-course") || "course");
  var mode = "home";
  var openIndex = -1;
  var course = null;
  var items = [];
  var copy = {};
  var state = null;
  var quizPick = null;
  var deepChapter = "";
  var WEEK_WORD = {
    es: "Semana",
    pt: "Semana",
    fil: "Linggo",
    ceb: "Semana",
    vi: "Tuần",
    id: "Minggu",
    ne: "हप्ता",
    ur: "ہفتہ",
    nv: "Damóo",
    cro: "Baapé",
    lkt: "Okó"
  };
  var PLAYER_LANGS = E.MENU_CODES;

  function fill(template, map) {
    return String(template || "").replace(/\{(\w+)\}/g, function (_, key) {
      return map[key] == null ? "" : String(map[key]);
    });
  }

  function avatar() {
    return (
      '<svg viewBox="0 0 280 340" aria-hidden="true">' +
      '<circle cx="140" cy="168" r="124" fill="#fff"/>' +
      '<ellipse cx="140" cy="322" rx="86" ry="12" fill="#C7C7CC"/>' +
      '<path d="M78 196c-18 18-22 58-16 92h36l8-64 14 64h40l-16-70 18 70h36c8-36 2-76-18-96-16 22-40 34-62 34s-28-8-40-30z" fill="#fff"/>' +
      '<path d="M118 168h46c10 22 8 44-2 62h-44c-8-18-10-40 0-62z" fill="#d42a1b"/>' +
      '<path d="M186 188c28 6 42 34 46 62" fill="none" stroke="#c4896a" stroke-width="18" stroke-linecap="round"/>' +
      '<g transform="translate(196,214)"><rect width="58" height="44" rx="5" fill="#243044"/>' +
      '<rect x="5" y="5" width="48" height="34" rx="3" fill="#F5F5F7"/>' +
      '<path d="M12 16h34M12 24h34M12 32h22" stroke="#C7C7CC" stroke-width="2" stroke-linecap="round"/></g>' +
      '<rect x="122" y="150" width="36" height="22" rx="10" fill="#c4896a"/>' +
      '<circle cx="140" cy="118" r="58" fill="#c4896a"/>' +
      '<ellipse cx="86" cy="122" rx="9" ry="13" fill="#b87b5e"/>' +
      '<ellipse cx="194" cy="122" rx="9" ry="13" fill="#b87b5e"/>' +
      '<path d="M90 112c6-46 94-50 108 2-12-28-36-40-54-40s-46 12-54 38z" fill="#3a2a22"/>' +
      '<ellipse cx="120" cy="122" rx="7" ry="8" fill="#111111"/>' +
      '<ellipse cx="162" cy="122" rx="7" ry="8" fill="#111111"/>' +
      '<circle cx="122" cy="120" r="2.2" fill="#fff"/><circle cx="164" cy="120" r="2.2" fill="#fff"/>' +
      '<path d="M122 146c10 12 28 12 38 0" fill="none" stroke="#6b3d32" stroke-width="3.5" stroke-linecap="round"/>' +
      "</svg>"
    );
  }

  function checkMark() {
    return '<svg class="step-check" viewBox="0 0 24 24" aria-hidden="true" width="18" height="18"><path d="M5 12l5 5L20 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  }

  function save() {
    if (course) {
      state.title = course.title || state.title || "";
      state.href = location.pathname + location.search;
      state.complete = E.certificateReady(items, state);
    }
    E.writeCourse(course.id, state);
  }

  var EN = {
    welcome: "Welcome. We will take this one step at a time.",
    welcomeBack: "Welcome back. You left off at {place}.",
    chapter: "Here's what we'll do in this chapter.",
    reading: "This step is a reading. Take it slowly.",
    video: "This step is a video. Press play when you are ready.",
    article: "This step is an article. Read it, then continue.",
    assignment: "This step is a reflection. Write what you want to remember.",
    quiz: "This step is a quiz. Answer, then see how you did.",
    link: "This step is a link. Open it, then come back.",
    resource: "This step is a file. Open it, then continue.",
    coming: "This step is not on the page yet.",
    writeSome: "Write a little more in the box, then continue.",
    needWords: "Write a little more before this step is complete.",
    openHere: "Open here",
    missedTitle: "Review the questions you missed",
    correctAnswer: "The line to remember",
    journal: "My journal",
    journalEmpty: "Your reflections for this course will gather here.",
    quizRetry: "Pass each quiz to open the completion record. You can try again. Your best score is kept.",
    stepsLeft: "Finish the earlier steps to open the completion record.",
    lockedPreview: "This step opens after the earlier steps.",
    preview: "Preview",
    charsLeft: "{n} more characters"
  };

  function say(key) {
    if (copy && copy[key]) return copy[key];
    return EN[key] || EN.coming;
  }

  function guideKey(item) {
    if (!item) return "welcome";
    var assessment = item.assessment;
    if (assessment && assessment.kind === "assignment") return "assignment";
    if (assessment && assessment.kind === "quiz") return "quiz";
    if (item.type === "Reflection Assignment") return "assignment";
    if (item.type === "Quiz") return "quiz";
    var kind = (item.body && item.body.kind) || "coming";
    if (kind === "video") return "video";
    if (kind === "article" || kind === "stack") return "article";
    if (kind === "link") return "link";
    if (kind === "resource" || kind === "file" || kind === "slide" || kind === "chart" || kind === "download") return "resource";
    if (kind === "reading") return "reading";
    return "coming";
  }

  function speak(text) {
    var line = text || EN.coming;
    root.querySelectorAll(".step-stage .step-guide-line").forEach(function (node) {
      node.textContent = line;
    });
    root.querySelectorAll(".course-landing .step-guide-line, .dmd-hero .step-guide-line").forEach(function (node) {
      node.textContent = state.guideClosed ? "" : line;
    });
  }

  function openStage() {
    var stage = document.getElementById("step-stage");
    if (stage) stage.hidden = false;
    document.body.classList.add("step-open");
  }

  function closeStage() {
    var stage = document.getElementById("step-stage");
    var cert = document.getElementById("cert-screen");
    if (stage) stage.hidden = true;
    if (cert) cert.hidden = true;
    document.body.classList.remove("step-open");
  }

  function guideFor(item, freshChapter, extra) {
    var bits = [];
    if (!item && !state.welcomed && state.done.length === 0 && mode === "home") {
      bits.push(say("welcome"));
    } else if (!item && mode === "home" && (state.done.length || state.place)) {
      var place = items[E.currentLiveIndex(E.doneSet(state.done), items)];
      if (place) bits.push(fill(say("welcomeBack"), { place: place.title }));
    }
    if (item && freshChapter) bits.push(say("chapter"));
    if (item) bits.push(say(guideKey(item)));
    if (extra) bits.push(extra);
    if (!bits.length) bits.push(item ? say(guideKey(item)) : say("welcome"));
    speak(bits.filter(Boolean).join(" "));
  }

  function paintProgress() {
    var pair = E.progressPair(state.done, items);
    var pct = pair.percent;
    root.querySelectorAll(".step-progress-bar").forEach(function (bar) { bar.style.width = pct + "%"; });
    root.querySelectorAll("[data-progress-label]").forEach(function (label) { label.textContent = pct + "%"; });
    root.querySelectorAll("[data-step-count]").forEach(function (count) {
      count.textContent = pair.done + "/" + pair.total;
    });
    root.querySelectorAll(".step-progress").forEach(function (meter) {
      meter.setAttribute("aria-valuenow", String(pct));
      meter.setAttribute("aria-valuetext", pct + "%");
    });
    var chapters = E.chapterProgress(state.done, items);
    root.querySelectorAll("[data-chapter-meter]").forEach(function (node) {
      var row = chapters[node.getAttribute("data-chapter-meter")];
      node.textContent = row && row.total ? row.done + "/" + row.total : "";
    });
  }

  function paintOutline() {
    var set = E.doneSet(state.done);
    var current = E.currentLiveIndex(set, items);
    root.querySelectorAll("[data-step]").forEach(function (button) {
      var n = Number(button.getAttribute("data-step"));
      var item = items[n];
      var placeholder = item && E.isPlaceholder(item);
      var reachable = E.isOpen(set, n, items) || !!set[n];
      var name = set[n] && !placeholder ? "done" : n === current ? "current" : placeholder && reachable ? "soon" : reachable ? "current" : "locked";
      if (name === "current" && n !== current) name = "open";
      button.classList.toggle("is-done", name === "done");
      button.classList.toggle("is-current", name === "current");
      button.classList.toggle("is-locked", name === "locked");
      button.classList.toggle("is-soon", name === "soon");
      button.disabled = false;
      if (name === "locked") button.setAttribute("aria-disabled", "true");
      else button.removeAttribute("aria-disabled");
      if (name === "current") button.setAttribute("aria-current", "step");
      else button.removeAttribute("aria-current");
      var mark = button.querySelector(".step-state");
      if (!mark) return;
      var word = name === "done" ? copy.done : name === "current" ? copy.current : name === "locked" ? copy.locked : copy.preview || "Preview";
      var icon = name === "done" ? checkMark() : name === "locked" ? '<svg class="step-lock" viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="11" width="12" height="9" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>' : "";
      mark.innerHTML = icon + '<span class="step-sr">' + E.esc(word) + "</span>";
    });
    paintProgress();
  }

  function upgradeOutline() {
    var cursor = 0;
    root.querySelectorAll(".step-units > li > ol > li").forEach(function (chapter) {
      if (chapter.querySelector(".step-chapter-toggle")) return;
      var heading = null;
      var list = null;
      Array.prototype.forEach.call(chapter.children, function (child) {
        if (child.tagName === "H3") heading = child;
        if (child.tagName === "OL") list = child;
      });
      if (!heading || !list) return;
      var count = list.querySelectorAll("[data-step]").length;
      var first = items[cursor];
      cursor += count;
      var key = first ? first.unitIndex + ":" + first.chapterIndex : "";
      chapter.classList.add("step-chapter");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "step-chapter-toggle";
      btn.setAttribute("aria-expanded", "true");
      var name = document.createElement("span");
      name.className = "step-chapter-name";
      name.textContent = heading.textContent;
      var meter = document.createElement("span");
      meter.className = "step-chapter-meter";
      meter.setAttribute("data-chapter-meter", key);
      btn.appendChild(name);
      btn.appendChild(meter);
      chapter.insertBefore(btn, heading);
      heading.remove();
      btn.addEventListener("click", function () {
        var collapsed = chapter.classList.toggle("is-collapsed");
        btn.setAttribute("aria-expanded", collapsed ? "false" : "true");
      });
    });
  }

  function setHash(hash) {
    var next = location.pathname + location.search + (hash || "");
    if (history.replaceState) history.replaceState(null, "", next);
  }

  function closeOutline() {
    var stage = document.getElementById("step-stage");
    if (stage) stage.classList.remove("is-outline");
    var toggle = document.getElementById("step-outline-toggle");
    if (toggle) {
      toggle.setAttribute("aria-expanded", "false");
      var label = toggle.querySelector("span");
      if (label) label.textContent = copy.outline || "Outline";
    }
  }

  function paragraphs(list) {
    return (list || []).map(function (line) { return "<p>" + E.esc(line) + "</p>"; }).join("");
  }

  function renderArticle(part) {
    var source = part.source
      ? "<p><a href=\"" + E.esc(part.source) + "\">" + E.esc(copy.source) + "</a></p>"
      : "";
    return (
      "<article class=\"step-piece\">" +
      "<h3>" + E.esc(part.title) + "</h3>" +
      "<p class=\"step-credit\">" + E.esc(part.credit || part.author || "") + "</p>" +
      paragraphs(part.paragraphs) +
      source +
      "</article>"
    );
  }

  function renderLink(part) {
    return (
      "<p><a href=\"" + E.esc(part.source) + "\">" + E.esc(part.title) + "</a></p>" +
      "<p>" + E.esc(part.author || "") + "</p>" +
      "<p>" + E.esc(part.note || "") + "</p>"
    );
  }

  function renderReading(item) {
    var body = item.body || {};
    var raw = item.chapterTitle || "";
    var number = (raw.match(/^Chapter\s+\d+/i) || [""])[0].replace(/^chapter/i, "Chapter");
    var name = raw.replace(/^Chapter\s+\d+\s*[-–—]\s*/i, "");
    var html = "<p class=\"read-card\"><svg class=\"step-ico\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M6 4h8a3 3 0 0 1 3 3v13H9a3 3 0 0 0-3 3z\"/></svg><span>Read: " + E.esc(number) + ", \"" + E.esc(name) + "\" — Nearer to God by Dr. Wayman Ming Jr. (Chosen)</span></p>";
    (body.scripture || []).forEach(function (row) {
      html += "<blockquote class=\"step-scripture\"><p>" + E.esc(row.text) + "</p><p>" + E.esc(row.translation) + ". " + E.esc(row.ref) + ".</p></blockquote>";
    });
    (body.excerpts || []).forEach(function (row) {
      html += "<section class=\"step-piece\"><h3>" + E.esc(row.heading || "") + "</h3>" + paragraphs(row.paragraphs) + "<p class=\"step-credit\">" + E.esc(row.credit) + "</p></section>";
    });
    return html;
  }

  function renderVideo(body) {
    if (body.src) {
      var tracks = (body.tracks || []).map(function (track) {
        var chosen = playerLang && track.srclang === playerLang ? " default" : "";
        return '<track kind="subtitles" src="' + E.esc(track.src) + '" srclang="' + E.esc(track.srclang) + '" label="' + E.esc(track.label) + '"' + chosen + ">";
      }).join("");
      return (
        '<div class="step-video"><video controls preload="none" src="' + E.esc(body.src) + '">' +
        tracks + "</video><p>" + E.esc(body.videoTitle || "") + "</p></div>"
      );
    }
    var playAttr = body.vimeo ? " data-vimeo=\"" + E.esc(body.vimeo) + "\"" : " data-yt=\"" + E.esc(body.youtube || "") + "\"";
    return (
      "<div class=\"step-video\">" +
      "<button type=\"button\" class=\"step-play\"" + playAttr + ">" +
      "<span>" + E.esc(copy.play) + "</span>" +
      "<span>" + E.esc(body.videoTitle || "") + "</span>" +
      "</button></div>"
    );
  }

  function renderResource(body) {
    var href = body.href || body.src || "";
    var docType = body.docType || body.format || "File";
    var size = body.size ? " · " + body.size : "";
    var title = body.title || href;
    var note = body.note ? "<p>" + E.esc(body.note) + "</p>" : "";
    var pdf = /\.pdf(\?|$)/i.test(href);
    var frame = pdf
      ? "<div class=\"step-resource-frame\"><iframe title=\"" + E.esc(title) + "\" hidden data-src=\"" + E.esc(href) + "\"></iframe>" +
        "<button type=\"button\" class=\"button secondary step-resource-open\">" + E.esc(copy.openHere || "Open here") + "</button></div>"
      : "";
    return (
      "<article class=\"step-resource\">" +
      "<p class=\"step-resource-meta\">" + E.esc(docType) + E.esc(size) + "</p>" +
      "<p><a class=\"button\" href=\"" + E.esc(href) + "\"" + (/^(https?:)?\/\//i.test(href) || /\.pdf(\?|$)/i.test(href) ? " target=\"_blank\" rel=\"noopener noreferrer\"" : "") + ">" + E.esc(title) + "</a></p>" +
      note + frame + "</article>"
    );
  }

  function renderComing() {
    return "<p class=\"step-coming\">" + E.esc(copy.contentComing) + "</p>";
  }

  function renderBody(item) {
    var body = item.body || { kind: "coming" };
    if (body.kind === "reading") return renderReading(item);
    if (body.kind === "video") return renderVideo(body);
    if (body.kind === "article") return renderArticle(body);
    if (body.kind === "resource" || body.kind === "file" || body.kind === "slide" || body.kind === "chart" || body.kind === "download") return renderResource(body);
    if (body.kind === "link") return renderLink(body);
    if (body.kind === "stack") {
      return (body.parts || []).map(function (part) {
        if (part.kind === "article") return renderArticle(part);
        if (part.kind === "link") return renderLink(part);
        if (part.kind === "resource" || part.kind === "file" || part.kind === "slide" || part.kind === "chart") return renderResource(part);
        return renderComing();
      }).join("");
    }
    if (item.assessment && item.assessment.status === "live" && item.assessment.kind === "assignment" && item.assessment.prompt) {
      var value = state.answers[item.assessment.id] || "";
      var min = reflectionMin(item);
      return (
        "<p>" + E.esc(item.assessment.prompt) + "</p>" +
        "<label class=\"step-label\" for=\"step-answer\">" + E.esc(copy.yourAnswer) + "</label>" +
        "<textarea id=\"step-answer\" rows=\"6\" data-min=\"" + min + "\">" + E.esc(value) + "</textarea>" +
        "<p id=\"step-need\" class=\"step-need\" role=\"status\" hidden></p>" +
        "<p id=\"step-chars\" class=\"step-note\"></p>" +
        "<p class=\"step-note\">" + E.esc(copy.save || "Your writing is saved on this device.") + "</p>" +
        "<p class=\"step-actions\"><button type=\"button\" class=\"button secondary\" id=\"step-print-answer\">" + E.esc(copy.printAnswer) + "</button>" +
        "<button type=\"button\" class=\"button secondary\" id=\"step-download-answer\">" + E.esc(copy.downloadAnswer) + "</button></p>"
      );
    }
    if (item.assessment && item.assessment.status === "live" && item.assessment.kind === "quiz" && item.assessment.questions && item.assessment.questions.length) {
      return renderQuiz(item);
    }
    return renderComing();
  }

  function renderQuiz(item) {
    var questions = item.assessment.questions;
    if (quizPick.phase === "result") return renderQuizResult(item);
    var index = quizPick.index || 0;
    var question = questions[index];
    var locked = quizPick.phase === "feedback";
    var choices = (question.choices || []).map(function (choice, choiceIndex) {
      var cls = "step-choice";
      if (locked && choiceIndex === Number(quizPick.picks[index])) {
        cls += choiceIndex === Number(question.answer) ? " is-right" : " is-wrong";
      }
      return "<button type=\"button\" class=\"" + cls + "\" data-choice=\"" + choiceIndex + "\"" + (locked ? " disabled" : "") + ">" + E.esc(choice) + "</button>";
    }).join("");
    var feedback = quizPick.feedback ? "<p class=\"step-feedback\" role=\"status\">" + E.esc(quizPick.feedback) + "</p>" : "";
    return (
      "<p>" + E.esc(copy.passMark) + "</p>" +
      "<p class=\"step-qcount\">" + (index + 1) + " / " + questions.length + "</p>" +
      "<h3>" + E.esc(question.text) + "</h3>" +
      "<div class=\"step-choices\">" + choices + "</div>" +
      feedback
    );
  }

  function renderQuizResult(item) {
    var scored = quizPick.scored || { percent: 0, passed: false };
    var prior = state.quizzes[item.assessment.id] || {};
    var best = typeof prior.best === "number" ? prior.best : scored.percent;
    var review = quizPick.review || [];
    var missed = review.map(function (row) {
      return "<li><p>" + E.esc(row.text) + "</p><p>" + E.esc(copy.yourAnswer || "Your answer") + ": " + E.esc(row.picked) + "</p><p>" + E.esc(copy.correctAnswer || "The line to remember") + ": " + E.esc(row.correct) + "</p><p>" + E.esc(row.explain) + "</p></li>";
    }).join("");
    var again = scored.passed ? "" : "<p><button type=\"button\" class=\"button\" id=\"step-try-again\">" + E.esc(copy.tryAgain || "Try again") + "</button></p>";
    var list = missed ? "<h3>" + E.esc(copy.missedTitle || "Review the questions you missed") + "</h3><ol class=\"step-missed\">" + missed + "</ol>" : "";
    return (
      "<p class=\"step-feedback\" role=\"status\">" + E.esc(String(scored.percent)) + "%. " + E.esc(scored.passed ? copy.right : copy.wrong) + "</p>" +
      "<p>" + E.esc(copy.passMark) + " " + E.esc(String(best)) + "%.</p>" +
      list + again
    );
  }

  function bindBody(item) {
    var play = root.querySelector(".step-play");
    if (play) {
      play.addEventListener("click", function () {
        var yt = play.getAttribute("data-yt");
        var vimeo = play.getAttribute("data-vimeo");
        if (!yt && !vimeo) return;
        var frame = document.createElement("iframe");
        frame.src = vimeo ? "https://player.vimeo.com/video/" + vimeo : "https://www.youtube-nocookie.com/embed/" + yt;
        frame.title = play.querySelector("span:last-child").textContent;
        frame.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
        frame.allowFullscreen = true;
        frame.className = "step-frame";
        play.parentNode.replaceChild(frame, play);
      });
    }
    var openFile = root.querySelector(".step-resource-open");
    if (openFile) {
      openFile.addEventListener("click", function () {
        var frame = openFile.parentNode.querySelector("iframe");
        if (!frame) return;
        frame.src = frame.getAttribute("data-src") || "";
        frame.hidden = false;
        openFile.hidden = true;
      });
    }
    var answer = document.getElementById("step-answer");
    if (answer && item.assessment) {
      var keep = function () {
        state.answers[item.assessment.id] = answer.value;
        save();
        paintReflection(item);
        var primary = document.getElementById("step-primary");
        if (primary) primary.disabled = !canComplete(item);
      };
      answer.addEventListener("input", keep);
      answer.addEventListener("change", keep);
      paintReflection(item);
    }
    var printBtn = document.getElementById("step-print-answer");
    if (printBtn) printBtn.addEventListener("click", function () { window.print(); });
    var downloadBtn = document.getElementById("step-download-answer");
    if (downloadBtn && item.assessment) {
      downloadBtn.addEventListener("click", function () {
        var blob = new Blob([state.answers[item.assessment.id] || ""], { type: "text/plain" });
        var url = URL.createObjectURL(blob);
        var link = document.createElement("a");
        link.href = url;
        link.download = item.assessment.id + "-reflection.txt";
        document.body.appendChild(link);
        link.click();
        link.remove();
        URL.revokeObjectURL(url);
      });
    }
    root.querySelectorAll(".step-choice").forEach(function (button) {
      button.addEventListener("click", function () { answerQuestion(item, Number(button.getAttribute("data-choice"))); });
    });
    var again = document.getElementById("step-try-again");
    if (again) again.addEventListener("click", function () { retryQuiz(item); });
  }

  function reflectionMin(item) {
    var min = item.assessment && item.assessment.minChars;
    return typeof min === "number" && min > 0 ? min : 40;
  }

  function paintReflection(item) {
    var box = document.getElementById("step-answer");
    var need = document.getElementById("step-need");
    var chars = document.getElementById("step-chars");
    if (!box) return;
    var min = reflectionMin(item);
    var left = min - String(box.value || "").trim().length;
    if (chars) chars.textContent = left > 0 ? fill(copy.charsLeft || say("charsLeft"), { n: left }) : "";
    if (need && left <= 0) need.hidden = true;
  }

  function answerQuestion(item, choice) {
    if (!quizPick || quizPick.phase === "feedback" || quizPick.phase === "result") return;
    var questions = item.assessment.questions;
    var index = quizPick.index || 0;
    var question = questions[index];
    var right = Number(choice) === Number(question.answer);
    quizPick.picks[index] = choice;
    quizPick.correct = right;
    quizPick.phase = "feedback";
    quizPick.feedback = right ? (copy.right + " " + (question.explain || "")) : (copy.wrong + " " + (question.explain || ""));
    showStep(item.n);
  }

  function advanceQuiz(item) {
    if (!quizPick || quizPick.phase !== "feedback") return;
    var questions = item.assessment.questions;
    var index = quizPick.index || 0;
    if (index + 1 < questions.length) {
      quizPick.index = index + 1;
      quizPick.feedback = "";
      quizPick.phase = "ask";
      showStep(item.n);
      return;
    }
    var scored = E.scoreQuiz(questions, quizPick.picks, item.assessment.passMark || course.passMark || 80);
    var prior = state.quizzes[item.assessment.id] || { best: 0, attempts: 0, passed: false };
    prior.attempts += 1;
    prior.best = E.bestScore(prior.best, scored.percent);
    prior.passed = prior.passed || scored.passed;
    state.quizzes[item.assessment.id] = prior;
    quizPick.scored = scored;
    quizPick.review = E.missedQuestions(questions, quizPick.picks);
    quizPick.finished = scored.passed;
    quizPick.phase = "result";
    quizPick.feedback = "";
    save();
    showStep(item.n);
  }

  function retryQuiz(item) {
    quizPick = { n: item.n, index: 0, picks: [], feedback: "", phase: "ask", finished: false, review: [] };
    showStep(item.n);
  }

  function showHome() {
    mode = "home";
    openIndex = -1;
    closeOutline();
    closeStage();
    setHash("");
    var start = document.getElementById("step-start");
    if (start) {
      start.hidden = false;
      start.disabled = false;
      start.textContent = state.done.length ? (copy.continue || "Continue where you left off") : (copy.startCourse || "Start course");
    }
    guideFor(null);
    paintProgress();
    paintOutline();
    window.scrollTo(0, 0);
  }

  function showFinish() {
    mode = "finish";
    openStage();
    var screen = document.getElementById("cert-screen");
    var sheet = document.getElementById("cert-sheet");
    if (E.certificateReady(items, state)) {
      if (!state.completedOn) state.completedOn = E.todayISO();
      if (!state.certificateNumber) state.certificateNumber = E.certificateNumber(state.completedOn, E.randomSalt(4));
      save();
      var record = {
        name: state.name || "",
        title: course.title,
        code: course.code,
        level: course.level,
        completionLine: course.completionLine,
        credentialLine: course.credentialLine,
        oneChanceLine: course.oneChanceLine || "",
        dateLabel: E.displayDate(state.completedOn),
        average: E.averageScore(items, state.quizzes),
        hasQuizzes: E.liveQuizzes(items).length > 0,
        number: state.certificateNumber,
        scores: E.chapterScores(items, state.quizzes),
        partners: course.partners || []
      };
      var nativeTrack = !!namLangs[playerLang];
      var ministerCourse = location.pathname.indexOf("/minister-studies/") === 0
        || /Minister/.test(course.completionLine || "");
      if (ministerCourse) {
        record.logoIds = ["pcg-global-missions", "ptc"];
        record.partners = [];
        record.oneChanceLine = "";
      }
      if (nativeTrack && ministerCourse) {
        record.completionLine = "Course completed – PCG Minister's Study Series on PTC";
        record.credentialLine = "Submit this printed certificate to Brother David Alvarez, Native American Ministries Director, to apply for Exhorter, Licensed, or Ordained ministerial credentials. This certificate records that the course is complete and is for that submission.";
      }
      if (sheet) sheet.innerHTML = E.certificateHtml(record);
      if (screen) screen.hidden = false;
      var learner = document.getElementById("step-learner");
      if (learner) learner.value = state.name || "";
      speak(copy.certificate);
      if (learner && !learner.dataset.bound) {
        learner.dataset.bound = "1";
        learner.addEventListener("input", function (event) {
          state.name = event.target.value;
          save();
          var shown = document.querySelector(".cert-name");
          if (shown) shown.textContent = event.target.value;
        });
      }
      var printCert = document.getElementById("step-print-cert");
      var downloadCert = document.getElementById("step-download-cert");
      if (printCert && !printCert.dataset.bound) {
        printCert.dataset.bound = "1";
        printCert.addEventListener("click", function () {
          document.body.classList.add("step-printing");
          window.print();
          window.setTimeout(function () { document.body.classList.remove("step-printing"); }, 500);
        });
      }
      if (downloadCert && !downloadCert.dataset.bound) {
        downloadCert.dataset.bound = "1";
        downloadCert.addEventListener("click", function () {
          var lines = [
            "Certificate of Completion",
            record.completionLine,
            state.name,
            record.title + " " + record.code,
            record.level,
            record.dateLabel,
            record.hasQuizzes === false ? "" : "Average quiz score " + record.average + "%",
            record.number,
            record.oneChanceLine,
            record.credentialLine
          ];
          function save(image) {
            var blob = new Blob([E.pdfBytes(lines, image)], { type: "application/pdf" });
            var url = URL.createObjectURL(blob);
            var link = document.createElement("a");
            link.href = url;
            link.download = course.id + "-completion.pdf";
            document.body.appendChild(link);
            link.click();
            link.remove();
            URL.revokeObjectURL(url);
          }
          var box = document.querySelector("#cert-sheet.cert-logos");
          var imgs = box ? Array.prototype.slice.call(box.querySelectorAll("img")) : [];
          if (!imgs.length || imgs.some(function (img) { return !img.complete || !img.naturalWidth; })) {
            save(null);
            return;
          }
          var gap = 28;
          var height = 140;
          var widths = imgs.map(function (img) { return Math.round(height * img.naturalWidth / img.naturalHeight); });
          var total = widths.reduce(function (sum, width) { return sum + width; }, 0) + gap * Math.max(0, imgs.length - 1);
          var canvas = document.createElement("canvas");
          canvas.width = total;
          canvas.height = height;
          var ctx = canvas.getContext("2d");
          ctx.fillStyle = "#ffffff";
          ctx.fillRect(0, 0, total, height);
          var x = 0;
          imgs.forEach(function (img, index) {
            ctx.drawImage(img, x, 0, widths[index], height);
            x += widths[index] + gap;
          });
          var data = canvas.toDataURL("image/jpeg", 0.92);
          var bin = atob(data.split(",")[1]);
          var bytes = new Uint8Array(bin.length);
          for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
          save({ bytes: bytes, width: total, height: height, single: box.classList.contains("is-single") });
        });
      }
      return;
    }
    var waitingOnQuiz = E.liveQuizzes(items).some(function (item) {
      var row = state.quizzes[item.assessment.id];
      return !(row && row.passed);
    });
    var line = waitingOnQuiz ? (copy.quizRetry || copy.quizWait) : (copy.stepsLeft || copy.quizWait);
    document.getElementById("step-pane").innerHTML = "<h2>" + E.esc(copy.courseWalked) + "</h2><p>" + E.esc(line) + "</p>";
    speak(line);
  }

  function showCelebrate(item) {
    mode = "celebrate";
    openStage();
    var lastInUnit = true;
    items.forEach(function (other) {
      if (other.unitIndex === item.unitIndex && other.n > item.n) lastInUnit = false;
    });
    var message = lastInUnit ? copy.unitDone : copy.chapterDone;
    document.getElementById("step-pane").innerHTML = "<h2>" + E.esc(message) + "</h2>";
    speak(message);
    var primary = document.getElementById("step-primary");
    primary.hidden = false;
    primary.disabled = false;
    primary.textContent = copy.continue;
    paintProgress();
    paintOutline();
  }

  function readAnswer(item) {
    var box = document.getElementById("step-answer");
    if (box && item.assessment && item.assessment.kind === "assignment") {
      state.answers[item.assessment.id] = box.value;
      save();
      return box.value;
    }
    return item.assessment ? state.answers[item.assessment.id] : "";
  }

  function canComplete(item) {
    if (E.isPlaceholder(item)) return true;
    var assessment = item.assessment;
    if (!assessment || assessment.status !== "live") return true;
    if (assessment.kind === "assignment") return E.assignmentReady(readAnswer(item), reflectionMin(item));
    if (assessment.kind === "quiz") return !!(state.quizzes[assessment.id] && state.quizzes[assessment.id].passed);
    return true;
  }

  function chapterName(item) {
    var raw = item.chapterTitle || "";
    if (!playerLang || playerLang === "en" || !item.titles) return raw;
    var name = item.titles[playerLang];
    var match = raw.match(/^Week\s+(\d+)/);
    if (!name || !match) return raw;
    var word = WEEK_WORD[playerLang] || "Week";
    return word + " " + match[1] + ": " + name;
  }

  function showLockedPreview(item) {
    mode = "preview";
    openStage();
    openIndex = item.n;
    closeOutline();
    setHash("#step-" + item.n);
    document.getElementById("step-pane").innerHTML =
      "<p class=\"step-kicker\">" + E.esc(copy.preview || "Preview") + "</p>" +
      "<p class=\"step-type-label\">" + E.esc(item.type) + "</p>" +
      "<h2>" + E.esc(item.title) + "</h2>" +
      "<p>" + E.esc(copy.lockedPreview || "This step opens after the earlier steps.") + "</p>";
    var primary = document.getElementById("step-primary");
    var back = document.getElementById("step-back");
    if (primary) {
      primary.hidden = false;
      primary.disabled = true;
      primary.textContent = copy.locked || "Locked";
    }
    if (back) back.hidden = false;
    guideFor(item, false, copy.lockedPreview);
    paintOutline();
  }

  function showStep(index) {
    var item = items[index];
    if (!item) return;
    var set = E.doneSet(state.done);
    var inDeepWeek = deepChapter && item.chapterTitle === deepChapter;
    if (!inDeepWeek && !E.isOpen(set, index, items) && !set[index]) {
      showLockedPreview(item);
      return;
    }
    mode = "step";
    openStage();
    openIndex = index;
    state.place = index;
    var freshChapter = !state.seenChapters[item.chapterTitle];
    state.seenChapters[item.chapterTitle] = true;
    state.welcomed = true;
    save();
    closeOutline();
    setHash("#step-" + index);
    if (!quizPick || quizPick.n !== index) {
      var priorQuiz = item.assessment && item.assessment.kind === "quiz" ? state.quizzes[item.assessment.id] : null;
      quizPick = {
        n: index,
        index: 0,
        picks: [],
        feedback: "",
        phase: priorQuiz && priorQuiz.passed ? "result" : "ask",
        finished: !!(priorQuiz && priorQuiz.passed),
        scored: priorQuiz && priorQuiz.passed ? { percent: priorQuiz.best || 0, passed: true, correct: 0, total: 0 } : null,
        review: [],
        correct: false
      };
    }
    var chapterCount = item.chapterSize;
    var label = fill(copy.stepOf, {
      n: item.activityIndex + 1,
      m: chapterCount,
      chapter: E.chapterLabel(chapterName(item))
    });
    document.getElementById("step-pane").innerHTML =
      "<p class=\"step-kicker\">" + E.esc(label) + "</p>" +
      "<p class=\"step-type-label\">" + E.esc(item.type) + "</p>" +
      "<h2>" + E.esc(item.title) + "</h2>" +
      renderBody(item);
    bindBody(item);
    var primary = document.getElementById("step-primary");
    var back = document.getElementById("step-back");
    var quizMode = item.assessment && item.assessment.kind === "quiz" && item.assessment.status === "live";
    primary.hidden = false;
    primary.textContent = quizMode && quizPick.phase === "feedback" ? (copy.next || "Next") : (copy.complete || "Complete & continue");
    primary.disabled = quizMode ? (quizPick.phase === "feedback" ? false : !canComplete(item)) : (item.assessment && item.assessment.kind === "assignment" ? !canComplete(item) : false);
    if (back) back.hidden = false;
    var extra = quizPick && quizPick.phase === "feedback" ? (quizPick.correct ? copy.right : copy.wrong) : "";
    guideFor(item, freshChapter, extra);
    paintOutline();
    var current = root.querySelector("[data-step=\"" + index + "\"]");
    if (current) current.setAttribute("aria-current", "step");
  }

  function completeCurrent() {
    var item = items[openIndex];
    if (!item) return;
    if (item.assessment && item.assessment.kind === "assignment" && !E.assignmentReady(readAnswer(item), reflectionMin(item))) {
      var need = document.getElementById("step-need");
      if (need) {
        need.hidden = false;
        need.textContent = copy.tooShort || say("needWords");
      }
      var box = document.getElementById("step-answer");
      if (box) box.scrollIntoView({ block: "center" });
      guideFor(item, false, say("writeSome"));
      return;
    }
    if (!canComplete(item)) return;
    if (!E.isPlaceholder(item) && state.done.indexOf(item.n) === -1) state.done.push(item.n);
    var next = item.n + 1;
    state.place = next < items.length ? next : item.n;
    save();
    var endOfChapter = item.activityIndex + 1 === item.chapterSize;
    paintProgress();
    paintOutline();
    if (next >= items.length) {
      showFinish();
      return;
    }
    if (endOfChapter) {
      showCelebrate(item);
      return;
    }
    showStep(next);
  }

  function bind() {
    root.querySelectorAll(".step-avatar").forEach(function (slot) {
      if (!slot.firstChild) slot.innerHTML = avatar();
    });
    root.querySelectorAll(".step-guide-dismiss").forEach(function (dismiss) {
      dismiss.textContent = state.guideClosed ? (copy.showGuide || "Show the guide") : (copy.dismiss || "Dismiss");
      dismiss.addEventListener("click", function () {
        state.guideClosed = !state.guideClosed;
        save();
        dismiss.textContent = state.guideClosed ? (copy.showGuide || "Show the guide") : (copy.dismiss || "Dismiss");
        if (mode === "step") showStep(openIndex);
        else showHome();
      });
    });
    upgradeOutline();
    root.querySelectorAll("[data-step]").forEach(function (button) {
      button.addEventListener("click", function () {
        showStep(Number(button.getAttribute("data-step")));
      });
    });
    var toggle = document.getElementById("step-outline-toggle");
    if (toggle) {
      toggle.textContent = copy.outline;
      toggle.addEventListener("click", function () {
        var stage = document.getElementById("step-stage");
        var open = stage ? stage.classList.toggle("is-outline") : false;
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
        var label = toggle.querySelector("span");
        if (label) label.textContent = open ? (copy.closeOutline || "Close outline") : (copy.outline || "Outline");
      });
    }
    function openPlayer(event) {
      if (event) event.preventDefault();
      var current = E.currentLiveIndex(E.doneSet(state.done), items);
      if (current < 0) showFinish();
      else showStep(current);
    }
    var start = document.getElementById("step-start");
    if (start) start.addEventListener("click", openPlayer);
    root.querySelectorAll(".course-launch .start-course, .dmd-actions .start-course").forEach(function (link) {
      if (link === start) return;
      link.addEventListener("click", openPlayer);
    });
    var exit = document.getElementById("step-exit");
    if (exit) exit.addEventListener("click", showHome);
    var certExit = document.getElementById("cert-exit");
    if (certExit) certExit.addEventListener("click", showHome);
    var closeOutlineBtn = document.getElementById("step-outline-close");
    if (closeOutlineBtn) closeOutlineBtn.addEventListener("click", closeOutline);
    document.getElementById("step-primary").addEventListener("click", function () {
      if (mode === "preview") return;
      if (mode === "celebrate") {
        var next = openIndex + 1;
        if (next < items.length) showStep(next);
        else showFinish();
        return;
      }
      if (mode === "step") {
        var item = items[openIndex];
        if (item && quizPick && quizPick.n === item.n && quizPick.phase === "feedback") {
          advanceQuiz(item);
          return;
        }
        completeCurrent();
      }
    });
    var back = document.getElementById("step-back");
    if (back) {
      back.textContent = copy.back;
      back.addEventListener("click", function () {
        if (openIndex > 0) showStep(openIndex - 1);
        else showHome();
      });
    }
  }

  function start(data, guidePack) {
    course = data;
    items = E.flatten(course);
    var params = new URLSearchParams(location.search);
    if (PLAYER_LANGS.indexOf(playerLang) === -1) playerLang = "en";
    var pack = (guidePack && (guidePack[playerLang] || guidePack.en)) || {};
    copy = Object.assign({}, EN, guidePack && guidePack.en, pack);
    state = E.courseState(E.readStore(), course.id);
    try { localStorage.setItem(cacheKey, JSON.stringify(course)); } catch (err) {}
    bind();
    paintOutline();
    document.documentElement.lang = playerLang;
    document.documentElement.dir = playerLang === "ur" || playerLang === "ar" ? "rtl" : "ltr";
    var weekParam = Number(params.get("week") || "");
    var weekItem = null;
    if (weekParam >= 1 && weekParam <= 6) {
      items.forEach(function (item) {
        if (weekItem) return;
        if (new RegExp("^Week\\s+" + weekParam + "\\b").test(item.chapterTitle || "")) weekItem = item;
      });
    }
    if (weekItem) {
      deepChapter = weekItem.chapterTitle;
      showStep(weekItem.n);
    } else {
      var hash = location.hash.match(/^#step-(\d+)$/);
      if (hash) showStep(Number(hash[1]));
      else showHome();
    }
    document.documentElement.setAttribute("data-step-ready", "1");
    var sw = mount.getAttribute("data-sw") || (location.pathname.indexOf("/minister-studies/") === 0 ? "/minister-studies/sw.js" : "/sw.js");
    if (sw && "serviceWorker" in navigator) {
      navigator.serviceWorker.register(sw).catch(function () {});
    }
    ensureJournal();
    if (window.ptcInstallCourseTools) window.ptcInstallCourseTools({ title: course.title });
  }

  function ensureJournal() {
    var footer = document.querySelector(".step-footer");
    if (!footer || document.getElementById("step-journal")) return;
    var row = document.createElement("p");
    row.className = "step-foot-tools";
    var button = document.createElement("button");
    button.type = "button";
    button.id = "step-journal";
    button.className = "button secondary";
    button.textContent = copy.journal || "My journal";
    button.addEventListener("click", showJournal);
    row.appendChild(button);
    footer.appendChild(row);
  }

  function showJournal() {
    var screen = document.getElementById("journal-screen");
    if (!screen) {
      screen = document.createElement("div");
      screen.id = "journal-screen";
      screen.className = "cert-screen";
      screen.hidden = true;
      mount.appendChild(screen);
    }
    var rows = E.journalEntries(items, state.answers);
    var body = rows.length ? rows.map(function (row) {
      return "<section class=\"journal-entry\"><h3>" + E.esc(row.chapter) + "</h3><p>" + E.esc(row.prompt) + "</p><p>" + E.esc(row.text) + "</p></section>";
    }).join("") : "<p>" + E.esc(copy.journalEmpty || "Your reflections for this course will gather here.") + "</p>";
    screen.innerHTML =
      "<p class=\"cert-tools\"><button type=\"button\" id=\"journal-exit\">" + E.esc(copy.back || "Back") + "</button>" +
      "<button type=\"button\" class=\"button\" id=\"journal-print\">" + E.esc(copy.printAnswer || "Print") + "</button>" +
      "<button type=\"button\" class=\"button secondary\" id=\"journal-download\">" + E.esc(copy.downloadAnswer || "Download") + "</button></p>" +
      "<div class=\"journal-sheet\"><h2>" + E.esc(copy.journal || "My journal") + "</h2><p>" + E.esc(course.title || "") + "</p>" + body + "</div>";
    screen.hidden = false;
    document.getElementById("journal-exit").addEventListener("click", function () { screen.hidden = true; });
    document.getElementById("journal-print").addEventListener("click", function () {
      document.body.classList.add("step-printing-journal");
      window.print();
      window.setTimeout(function () { document.body.classList.remove("step-printing-journal"); }, 500);
    });
    document.getElementById("journal-download").addEventListener("click", function () {
      var lines = [course.title || "", ""];
      rows.forEach(function (row) {
        lines.push(row.chapter, row.prompt, row.text, "");
      });
      var blob = new Blob([lines.join("\n")], { type: "text/plain" });
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      link.href = url;
      link.download = (course.id || "course") + "-journal.txt";
      document.body.appendChild(link);
      link.click();
      link.remove();
      URL.revokeObjectURL(url);
    });
  }

  function fromCache() {
    try { return JSON.parse(localStorage.getItem(cacheKey)); } catch (err) { return null; }
  }

  Promise.all([
    fetch(mount.getAttribute("data-src"), { cache: "force-cache" }).then(function (response) { return response.json(); }),
    fetch(mount.getAttribute("data-guide"), { cache: "force-cache" }).then(function (response) { return response.json(); })
  ]).then(function (pair) {
    start(pair[0], pair[1]);
  }).catch(function () {
    var cached = fromCache();
    if (cached) start(cached, { en: {} });
    else document.documentElement.setAttribute("data-step-ready", "1");
  });
})();
