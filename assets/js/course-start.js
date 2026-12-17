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

  window.ptcRefreshStart = refresh;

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
    return "PTC1." + utf8ToB64(JSON.stringify({ v: 1, courses: (store && store.courses) || {} })).replace(/=+$/, "");
  }

  function importCode(code) {
    if (window.StepEngine) return window.StepEngine.importCode(code);
    var raw = String(code || "").trim();
    if (raw.indexOf("PTC1.") === 0) raw = raw.slice(5);
    raw = raw.replace(/\s+/g, "");
    if (!raw) throw new Error("empty");
    while (raw.length % 4) raw += "=";
    var data = JSON.parse(b64ToUtf8(raw));
    if (!data || typeof data !== "object" || !data.courses) throw new Error("bad");
    return data;
  }

  function startLink() {
    var url = location.href.split("#")[0];
    return url + "#step-0";
  }

  function messengerHref(shareUrl) {
    var link = encodeURIComponent(shareUrl);
    var phone = /Android|iPhone|iPad|iPod/i.test(navigator.userAgent);
    if (phone) return "fb-messenger://share?link=" + link;
    return "https://www.facebook.com/dialog/send?link=" + link + "&redirect_uri=" + encodeURIComponent(location.origin + "/");
  }

  function installCourseTools() {
    if (document.querySelector("[data-step-share]")) return;
    var host = document.querySelector(".masthead") || document.querySelector(".course-landing") || document.querySelector("main");
    if (!host) return;
    var shareUrl = startLink();
    var box = document.createElement("div");
    box.className = "step-share";
    box.setAttribute("data-step-share", "");
    box.innerHTML =
      "<p class=\"step-share-label\">Share this course</p>" +
      "<p class=\"step-share-row\">" +
      "<a class=\"button\" data-share=\"messenger\" href=\"" + messengerHref(shareUrl) + "\">Messenger</a>" +
      "<a class=\"button secondary\" data-share=\"whatsapp\" href=\"https://wa.me/?text=" + encodeURIComponent(shareUrl) + "\">WhatsApp</a>" +
      "<button type=\"button\" class=\"button secondary\" data-share=\"copy\">Copy link</button>" +
      "</p>" +
      "<p class=\"step-share-note\" data-share-note hidden role=\"status\"></p>" +
      "<p class=\"step-port-row\">" +
      "<button type=\"button\" class=\"button secondary\" data-port=\"open\">My courses</button>" +
      "</p>" +
      "<div class=\"step-port\" data-course-port hidden>" +
      "<h2>My courses</h2>" +
      "<ul data-course-list></ul>" +
      "<h2>Save progress</h2>" +
      "<p>Copy this code and keep it. Paste it on another device to restore the courses on this device.</p>" +
      "<label class=\"step-label\" for=\"ptc-progress-code\">Progress code</label>" +
      "<textarea id=\"ptc-progress-code\" rows=\"4\" spellcheck=\"false\" placeholder=\"Paste a progress code\"></textarea>" +
      "<p class=\"step-port-row\">" +
      "<button type=\"button\" class=\"button\" data-port=\"copy\">Copy code</button>" +
      "<button type=\"button\" class=\"button secondary\" data-port=\"restore\">Restore progress</button>" +
      "</p>" +
      "<p data-port-status role=\"status\"></p>" +
      "</div>";
    var heading = host.querySelector("h1");
    if (heading && heading.parentNode === host) host.insertBefore(box, heading.nextSibling);
    else host.insertBefore(box, host.firstChild);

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
        field.value = exportCode(readStore());
        paintList();
      }
    });
    box.querySelector("[data-port=\"copy\"]").addEventListener("click", function () {
      field.value = exportCode(readStore());
      var done = function () {
        status.textContent = "The code is copied. Keep it. It restores the courses on this device.";
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(field.value).then(done, done);
      else done();
    });
    box.querySelector("[data-port=\"restore\"]").addEventListener("click", function () {
      try {
        var incoming = importCode(field.value);
        var merged = window.StepEngine ? window.StepEngine.mergeStore(readStore(), incoming) : incoming;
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
      installCourseTools();
    });
  } else {
    refresh(null);
    installCourseTools();
  }
})();
