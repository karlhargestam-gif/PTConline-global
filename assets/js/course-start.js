(function () {
  function started(key, courseId) {
    var raw;
    try { raw = localStorage.getItem(key); } catch (err) { return false; }
    if (!raw) return false;
    var state;
    try { state = JSON.parse(raw); } catch (err) { return false; }
    if (!state) return false;
    if (key === "ptc-sandbox-missiology-v1") {
      if (state.last) return true;
      return !!(state.done && Object.keys(state.done).length);
    }
    if (key === "ptc-step-player-v1") {
      var row = state.courses && state.courses[courseId];
      return !!(row && ((row.done && row.done.length) || row.place));
    }
    if (key === "ptc-minister-progress-v1") {
      var list = state.done && state.done[courseId];
      return !!(list && list.length);
    }
    return false;
  }

  function refresh(pack) {
    document.querySelectorAll(".start-course").forEach(function (button) {
      var key = button.getAttribute("data-progress-key");
      if (!key || !started(key, button.getAttribute("data-course-id") || "")) return;
      var label = (pack && pack.continueCourse) || button.getAttribute("data-continue");
      if (label) button.textContent = label;
    });
  }

  window.ptcRefreshStart = function (pack) {
    refresh(pack);
    refreshMissiologyLinks();
  };

  function readStore() {
    if (window.StepEngine) return window.StepEngine.readStore();
    try {
      var data = JSON.parse(localStorage.getItem("ptc-step-player-v1"));
      if (!data || typeof data !== "object") return { courses: {} };
      if (!data.courses) data.courses = {};
      return data;
    } catch (err) {
      return { courses: {} };
    }
  }

  function utf8ToB64(text) {
    var bytes = new TextEncoder().encode(String(text || ""));
    var bin = "";
    var i;
    for (i = 0; i < bytes.length; i += 1) bin += String.fromCharCode(bytes[i]);
    return btoa(bin);
  }

  function b64ToUtf8(b64) {
    var bin = atob(b64);
    var bytes = new Uint8Array(bin.length);
    var i;
    for (i = 0; i < bin.length; i += 1) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder().decode(bytes);
  }

  function exportCode(store) {
    if (window.StepEngine) return window.StepEngine.exportCode(store);
    return "PTC1." + utf8ToB64(JSON.stringify({ v: 1, courses: (store && store.courses) || {} })).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }

  function importCode(code) {
    if (window.StepEngine) return window.StepEngine.importCode(code);
    var raw = String(code || "").trim();
    if (raw.indexOf("PTC1.") === 0) raw = raw.slice(5);
    raw = raw.replace(/\s+/g, "").replace(/-/g, "+").replace(/_/g, "/");
    if (!raw) throw new Error("empty");
    while (raw.length % 4) raw += "=";
    var data = JSON.parse(b64ToUtf8(raw));
    if (!data || typeof data !== "object" || !data.courses) throw new Error("bad");
    return data;
  }

  function longerText(previous, next) {
    var left = String(previous || "");
    var right = String(next || "");
    if (!right.trim()) return left;
    if (!left.trim()) return right;
    if (right.trim().length > left.trim().length) return right;
    if (left.trim().length > right.trim().length) return left;
    return right;
  }

  function fallbackMerge(current, incoming) {
    var store = current && current.courses ? current : { courses: {} };
    var courses = (incoming && incoming.courses) || {};
    Object.keys(courses).forEach(function (id) {
      var next = courses[id] || {};
      var prev = store.courses[id] || {};
      var done = {};
      (prev.done || []).concat(next.done || []).forEach(function (n) {
        if (typeof n === "number") done[n] = true;
      });
      var answers = {};
      Object.keys(prev.answers || {}).concat(Object.keys(next.answers || {})).forEach(function (key) {
        answers[key] = longerText(prev.answers && prev.answers[key], next.answers && next.answers[key]);
      });
      var quizzes = {};
      Object.keys(prev.quizzes || {}).concat(Object.keys(next.quizzes || {})).forEach(function (key) {
        var a = (prev.quizzes && prev.quizzes[key]) || {};
        var b = (next.quizzes && next.quizzes[key]) || {};
        var best = Math.max(Number(a.best) || 0, Number(b.best) || 0);
        quizzes[key] = { best: best, passed: !!(a.passed || b.passed), attempts: (Number(a.attempts) || 0) + (Number(b.attempts) || 0) };
      });
      store.courses[id] = {
        done: Object.keys(done).map(function (n) { return Number(n); }),
        answers: answers,
        quizzes: quizzes,
        place: Math.max(Number(prev.place) || 0, Number(next.place) || 0),
        name: next.name || prev.name || "",
        title: next.title || prev.title || "",
        href: next.href || prev.href || "",
        complete: !!(prev.complete || next.complete),
        steps: Object.assign({}, prev.steps || {}, next.steps || {})
      };
    });
    return store;
  }

  function startLink() {
    var url = location.href.split("#")[0];
    return url + "#step-0";
  }

  function missiologyResumeHref(href) {
    var base = String(href || "").split("#")[0];
    var place = 0;
    try {
      var state = JSON.parse(localStorage.getItem("ptc-step-player-v1") || "null");
      var row = state && state.courses && state.courses.missiology;
      if (row && typeof row.place === "number" && row.place >= 0) place = row.place;
    } catch (err) {}
    return base + "#step-" + place;
  }

  function refreshMissiologyLinks() {
    document.querySelectorAll('a.start-course[href*="missiology/semester"]').forEach(function (link) {
      link.setAttribute("href", missiologyResumeHref(link.getAttribute("href")));
    });
  }

  function messengerHref(shareUrl) {
    var link = encodeURIComponent(shareUrl);
    var phone = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
    if (phone) return "fb-messenger://share?link=" + link;
    return "https://www.facebook.com/dialog/send?link=" + link + "&redirect_uri=" + encodeURIComponent(location.origin + "/");
  }

  function installCourseTools(options) {
    var labels = (options && options.copy) || {};
    var existing = document.querySelector("[data-step-share]");
    if (existing && labels.shareCourse) {
      var shareLabel = existing.querySelector(".step-share-label");
      if (shareLabel) shareLabel.textContent = labels.shareCourse;
      return;
    }
    if (existing) return;
    var host = document.querySelector(".masthead") || document.querySelector(".course-landing") || document.querySelector("main");
    if (!host) return;
    var shareUrl = startLink();
    var box = document.createElement("div");
    box.className = "step-share";
    box.setAttribute("data-step-share", "");
    box.innerHTML =
      "<p class=\"step-share-label\">" + (labels.shareCourse || "Share this course") + "</p>" +
      "<p class=\"step-share-row\">" +
      "<a class=\"step-share-link\" data-share=\"messenger\" href=\"" + messengerHref(shareUrl) + "\">Messenger</a>" +
      "<a class=\"step-share-link\" data-share=\"whatsapp\" href=\"https://wa.me/?text=" + encodeURIComponent(shareUrl) + "\">WhatsApp</a>" +
      "<button type=\"button\" class=\"step-share-link\" data-share=\"copy\">Copy link</button>" +
      "<button type=\"button\" class=\"step-share-link\" data-port=\"open\">" + (labels.myCourses || "My courses") + "</button>" +
      "</p>" +
      "<p class=\"step-share-note\" data-share-note hidden role=\"status\"></p>" +
      "<div class=\"step-port\" data-course-port hidden>" +
      "<h2>My courses</h2>" +
      "<ul data-course-list></ul>" +
      "<h2>" + (labels.saveProgress || "Save progress") + "</h2>" +
      "<p>" + (labels.progressHelp || "Copy this code and keep it. Paste it on another device to restore the courses on this device.") + "</p>" +
      "<label class=\"step-label\" for=\"ptc-progress-code\">" + (labels.progressCode || "Progress code") + "</label>" +
      "<textarea id=\"ptc-progress-code\" rows=\"4\" spellcheck=\"false\" placeholder=\"" + (labels.pasteCode || "Paste a progress code") + "\"></textarea>" +
      "<canvas id=\"ptc-sync-qr\" width=\"168\" height=\"168\" hidden></canvas>" +
      "<p id=\"ptc-sync-link\" class=\"step-note\"></p>" +
      "<p class=\"step-port-row\">" +
      "<button type=\"button\" class=\"button\" data-port=\"copy\">" + (labels.copyCode || "Copy code") + "</button>" +
      "<button type=\"button\" class=\"button secondary\" data-port=\"restore\">" + (labels.restoreProgress || "Restore progress") + "</button>" +
      "</p>" +
      "<p data-port-status role=\"status\"></p>" +
      "</div>";
    var start = document.querySelector(".course-start-row, .course-launch, .start-course");
    var usGates = document.querySelectorAll(".ms-us-gate");
    var anchor = null;
    if (document.documentElement.getAttribute("data-ms-region") === "US" && usGates.length) {
      anchor = usGates[usGates.length - 1];
    } else if (start) {
      anchor = start.classList.contains("start-course") ? (start.closest(".course-launch, .course-start-row") || start) : start;
    }
    if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(box, anchor.nextSibling);
    else {
      var heading = host.querySelector("h1");
      if (heading && heading.parentNode === host) host.insertBefore(box, heading.nextSibling);
      else host.insertBefore(box, host.firstChild);
    }

    var note = box.querySelector("[data-share-note]");
    box.querySelector("[data-share=\"copy\"]").addEventListener("click", function () {
      var text = startLink();
      var done = function () {
        note.hidden = false;
        note.textContent = "Link copied.";
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, done);
      else done();
    });

    var panel = box.querySelector("[data-course-port]");
    var list = box.querySelector("[data-course-list]");
    var field = box.querySelector("#ptc-progress-code");
    var status = box.querySelector("[data-port-status]");
    function escText(value) {
      return String(value || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }
    function paintList() {
      var store = readStore();
      var rows = window.StepEngine ? window.StepEngine.courseList(store) : Object.keys(store.courses || {}).map(function (id) {
        var row = store.courses[id] || {};
        return { id: id, title: row.title || id, href: row.href || "", complete: !!row.complete, started: !!((row.done && row.done.length) || row.place), done: row.done && row.done.length };
      });
      var visible = rows.filter(function (row) { return row.started || row.complete || row.done; });
      if (!visible.length) {
        list.innerHTML = "<li>No course has been started on this device.</li>";
        return;
      }
      list.innerHTML = visible.map(function (row) {
        var stateWord = row.complete ? "Completed" : "Started";
        var label = escText(row.title) + " · " + stateWord;
        var href = row.href && row.href.charAt(0) === "/" && row.href.indexOf(" ") === -1 && row.href.indexOf("\"") === -1 ? row.href : "";
        if (!href) return "<li>" + label + "</li>";
        return "<li><a href=\"" + escText(href) + "\">" + label + "</a></li>";
      }).join("");
    }
    box.querySelector("[data-port=\"open\"]").addEventListener("click", function () {
      panel.hidden = !panel.hidden;
      if (!panel.hidden) {
        var code = exportCode(readStore());
        field.value = code;
        paintList();
        drawSync(code);
      }
    });
    function drawSync(code) {
      var canvas = document.getElementById("ptc-sync-qr");
      var note = document.getElementById("ptc-sync-link");
      var href = location.origin + location.pathname + location.search + "#sync=" + encodeURIComponent(code);
      if (note) note.textContent = href;
      if (!canvas || typeof qrcode !== "function") return;
      try {
        var qr = qrcode(0, "M");
        qr.addData(href);
        qr.make();
        var count = qr.getModuleCount();
        var cell = Math.floor(168 / count);
        canvas.hidden = false;
        canvas.width = count * cell;
        canvas.height = count * cell;
        var ctx = canvas.getContext("2d");
        ctx.fillStyle = "#fff";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        ctx.fillStyle = "#111";
        var r;
        var c;
        for (r = 0; r < count; r += 1) {
          for (c = 0; c < count; c += 1) {
            if (qr.isDark(r, c)) ctx.fillRect(c * cell, r * cell, cell, cell);
          }
        }
      } catch (err) {
        canvas.hidden = true;
      }
    }
    box.querySelector("[data-port=\"copy\"]").addEventListener("click", function () {
      field.value = exportCode(readStore());
      drawSync(field.value);
      var done = function () {
        status.textContent = "The code is copied. Keep it. It restores the courses on this device.";
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(field.value).then(done, done);
      else done();
    });
    box.querySelector("[data-port=\"restore\"]").addEventListener("click", function () {
      try {
        var incoming = importCode(field.value);
        var merged = window.StepEngine ? window.StepEngine.mergeStore(readStore(), incoming) : fallbackMerge(readStore(), incoming);
        localStorage.setItem("ptc-step-player-v1", JSON.stringify(merged));
        status.textContent = "Progress restored on this device.";
        window.setTimeout(function () { location.reload(); }, 400);
      } catch (err) {
        status.textContent = "That code could not be read.";
      }
    });
  }

  window.ptcInstallCourseTools = installCourseTools;
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      refresh(null);
      refreshMissiologyLinks();
      installCourseTools();
    });
  } else {
    refresh(null);
    refreshMissiologyLinks();
    installCourseTools();
  }
})();
