/* Reusable course engine. A course file plus this script.
   Progress key: ptc-step-player-v1. Not the mission-school key. */
(function (root, factory) {
  var api = factory();
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.StepEngine = api;
})(typeof self !== "undefined" ? self : this, function () {
  var KEY = "ptc-step-player-v1";
  var ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";

  function flatten(course) {
    var items = [];
    (course.units || []).forEach(function (unit, unitIndex) {
      (unit.chapters || []).forEach(function (chapter, chapterIndex) {
        var activities = chapter.activities || [];
        activities.forEach(function (activity, activityIndex) {
          items.push({
            n: items.length,
            unitIndex: unitIndex,
            chapterIndex: chapterIndex,
            activityIndex: activityIndex,
            chapterSize: activities.length,
            unitTitle: unit.title || "",
            chapterTitle: chapter.title || "",
            titles: chapter.titles || null,
            type: activity.type || "",
            title: activity.title || "",
            body: activity.body || { kind: "coming" },
            assessment: activity.assessment || null
          });
        });
      });
    });
    return items;
  }

  function chapterLabel(title) {
    var match = String(title || "").match(/^Chapter\s+\d+/i);
    if (!match) return title || "";
    return match[0].replace(/^chapter/i, "Chapter");
  }

  function doneSet(list) {
    var set = {};
    (list || []).forEach(function (n) { set[n] = true; });
    return set;
  }

  var MENU_CODES = [
    "en", "es", "pt", "fil", "ceb", "vi", "id",
    "fr", "sw", "am", "ht", "hi", "bn", "ne", "ur", "my", "km", "lo", "th",
    "zh-Hans", "zh-Hant", "ja", "ko", "ms", "dz", "ar", "ru", "ro", "hu", "mk", "de", "sv",
    "nv", "cro", "lkt"
  ];

  function isLiveAssessment(item) {
    var assessment = item && item.assessment;
    if (!assessment || assessment.status !== "live") return false;
    if (assessment.kind === "quiz") return !!(assessment.questions && assessment.questions.length);
    if (assessment.kind === "assignment") return !!assessment.prompt;
    return false;
  }

  function isPlaceholder(item) {
    if (!item) return true;
    if (isLiveAssessment(item)) return false;
    var body = item.body || { kind: "coming" };
    var kind = body.kind || "coming";
    if (kind === "coming" || kind === "placeholder") return true;
    if (kind === "video") return !(body.src || body.youtube || body.vimeo);
    if (kind === "resource" || kind === "file" || kind === "slide" || kind === "chart" || kind === "download") {
      return !(body.href || body.src);
    }
    if (kind === "link") return !(body.source || body.href);
    if (kind === "audio") return !(body.src || body.title);
    if (kind === "true_false") return body.answer == null;
    if (kind === "matching") return !(body.pairs && body.pairs.length);
    if (kind === "ordering") return !(body.items && body.items.length);
    return false;
  }

  function isTrueFalsePair(choices) {
    if (!choices || choices.length !== 2) return false;
    var a = String(choices[0] || "").trim().toLowerCase();
    var b = String(choices[1] || "").trim().toLowerCase();
    return (a === "true" || a === "false") && (b === "true" || b === "false") && a !== b;
  }

  function mixSeed(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s + 0x6D2B79F5) >>> 0;
      var t = Math.imul(s ^ (s >>> 15), s | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function hashSeed(text) {
    var h = 2166136261;
    var s = String(text || "");
    var i;
    for (i = 0; i < s.length; i += 1) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return h >>> 0;
  }

  function choiceOrder(choices, seed) {
    var n = (choices || []).length;
    var order = [];
    var i;
    var j;
    var tmp;
    for (i = 0; i < n; i += 1) order.push(i);
    if (isTrueFalsePair(choices)) {
      var yes = 0;
      var no = 1;
      choices.forEach(function (choice, index) {
        var word = String(choice || "").trim().toLowerCase();
        if (word === "true") yes = index;
        if (word === "false") no = index;
      });
      return [yes, no];
    }
    var rand = mixSeed(typeof seed === "number" ? seed : hashSeed(seed));
    for (i = n - 1; i > 0; i -= 1) {
      j = Math.floor(rand() * (i + 1));
      tmp = order[i];
      order[i] = order[j];
      order[j] = tmp;
    }
    return order;
  }

  function isOpen(set, n, items) {
    var i;
    for (i = 0; i < n; i += 1) {
      if (items && isPlaceholder(items[i])) continue;
      if (!set[i]) return false;
    }
    return true;
  }

  function currentLiveIndex(set, items) {
    var i;
    var list = items || [];
    for (i = 0; i < list.length; i += 1) {
      if (isPlaceholder(list[i])) continue;
      if (!set[i]) return i;
    }
    return -1;
  }

  function progressPair(doneList, items) {
    var set = doneSet(doneList);
    var total = 0;
    var done = 0;
    (items || []).forEach(function (item) {
      if (isPlaceholder(item)) return;
      total += 1;
      if (set[item.n]) done += 1;
    });
    return { done: done, total: total, percent: percent(done, total) };
  }

  function chapterProgress(doneList, items) {
    var set = doneSet(doneList);
    var map = {};
    (items || []).forEach(function (item) {
      var key = item.unitIndex + ":" + item.chapterIndex;
      if (!map[key]) map[key] = { done: 0, total: 0 };
      if (isPlaceholder(item)) return;
      map[key].total += 1;
      if (set[item.n]) map[key].done += 1;
    });
    return map;
  }

  function currentIndex(set, total) {
    var i;
    for (i = 0; i < total; i += 1) if (!set[i]) return i;
    return -1;
  }

  function countDone(list, total) {
    var set = doneSet(list);
    var count = 0;
    var i;
    for (i = 0; i < total; i += 1) if (set[i]) count += 1;
    return count;
  }

  function percent(done, total) {
    if (!total) return 0;
    return Math.round((done / total) * 100);
  }

  function scoreQuiz(questions, picks, passMark) {
    var correct = 0;
    var mark = typeof passMark === "number" ? passMark : 80;
    (questions || []).forEach(function (question, index) {
      if (Number(picks[index]) === Number(question.answer)) correct += 1;
    });
    var total = (questions || []).length;
    var pct = total ? Math.round((correct / total) * 100) : 0;
    return { correct: correct, total: total, percent: pct, passed: pct >= mark };
  }

  function bestScore(previous, next) {
    var a = Number(previous) || 0;
    var b = Number(next) || 0;
    return a > b ? a : b;
  }

  function assignmentReady(text, minChars) {
    var value = String(text || "").trim();
    var min = typeof minChars === "number" && minChars > 0 ? minChars : 1;
    return value.length >= min;
  }

  function liveQuizzes(items) {
    return (items || []).filter(function (item) {
      var assessment = item.assessment;
      return assessment && assessment.kind === "quiz" && assessment.status === "live"
        && assessment.questions && assessment.questions.length;
    });
  }

  function certificateReady(items, state) {
    var pair = progressPair((state && state.done) || [], items || []);
    if (!pair.total || pair.done < pair.total) return false;
    var quizzes = liveQuizzes(items);
    if (!quizzes.length) return true;
    var bag = (state && state.quizzes) || {};
    return quizzes.every(function (item) {
      var row = bag[item.assessment.id];
      return !!(row && row.passed === true);
    });
  }

  function missedQuestions(questions, picks) {
    var rows = [];
    (questions || []).forEach(function (question, index) {
      if (Number(picks[index]) === Number(question.answer)) return;
      var choices = question.choices || [];
      rows.push({
        index: index,
        text: question.text || "",
        picked: choices[picks[index]] || "",
        correct: choices[question.answer] || "",
        explain: question.explain || ""
      });
    });
    return rows;
  }

  function journalEntries(items, answers) {
    var rows = [];
    (items || []).forEach(function (item) {
      if (!item.assessment || item.assessment.kind !== "assignment" || item.assessment.status !== "live") return;
      var text = answers && answers[item.assessment.id];
      if (!String(text || "").trim()) return;
      rows.push({
        id: item.assessment.id,
        chapter: item.chapterTitle || "",
        title: item.title || "",
        prompt: item.assessment.prompt || "",
        text: String(text)
      });
    });
    return rows;
  }

  function languageFromLocation(pathname, search) {
    var parts = String(pathname || "").split("/").filter(Boolean);
    var folder = parts[0] || "";
    if (MENU_CODES.indexOf(folder) !== -1) return folder;
    var query = "";
    try { query = new URLSearchParams(String(search || "")).get("lang") || ""; } catch (err) { query = ""; }
    if (MENU_CODES.indexOf(query) !== -1) return query;
    return "en";
  }

  function utf8ToB64(text) {
    var bytes = new TextEncoder().encode(String(text || ""));
    var bin = "";
    var i;
    for (i = 0; i < bytes.length; i += 1) bin += String.fromCharCode(bytes[i]);
    if (typeof btoa === "function") return btoa(bin);
    return Buffer.from(bytes).toString("base64");
  }

  function b64ToUtf8(b64) {
    var bin = typeof atob === "function" ? atob(b64) : Buffer.from(b64, "base64").toString("binary");
    var bytes = new Uint8Array(bin.length);
    var i;
    for (i = 0; i < bin.length; i += 1) bytes[i] = bin.charCodeAt(i);
    return new TextDecoder().decode(bytes);
  }

  function exportCode(store) {
    var payload = { v: 1, courses: (store && store.courses) || {} };
    return "PTC1." + utf8ToB64(JSON.stringify(payload)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }

  function importCode(code) {
    var raw = String(code || "").trim();
    if (raw.indexOf("PTC1.") === 0) raw = raw.slice(5);
    raw = raw.replace(/\s+/g, "").replace(/-/g, "+").replace(/_/g, "/");
    if (!raw) throw new Error("empty");
    while (raw.length % 4) raw += "=";
    var data = JSON.parse(b64ToUtf8(raw));
    if (!data || typeof data !== "object") throw new Error("bad");
    if (!data.courses || typeof data.courses !== "object") data = { v: 1, courses: data };
    return data;
  }

  function mergeQuizzes(prev, next) {
    var out = {};
    prev = prev || {};
    next = next || {};
    Object.keys(prev).concat(Object.keys(next)).forEach(function (key) {
      if (out[key]) return;
      var a = prev[key] || {};
      var b = next[key] || {};
      out[key] = {
        best: bestScore(a.best, b.best),
        attempts: (Number(a.attempts) || 0) + (Number(b.attempts) || 0),
        passed: !!(a.passed || b.passed)
      };
    });
    return out;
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

  function mergeAnswers(previous, next) {
    var out = {};
    var seen = {};
    Object.keys(previous || {}).concat(Object.keys(next || {})).forEach(function (key) { seen[key] = true; });
    Object.keys(seen).forEach(function (key) {
      out[key] = longerText(previous && previous[key], next && next[key]);
    });
    return out;
  }

  function mergeStore(current, incoming) {
    var store = current && typeof current === "object" ? current : { courses: {} };
    if (!store.courses) store.courses = {};
    var courses = (incoming && incoming.courses) || {};
    Object.keys(courses).forEach(function (id) {
      var next = courses[id] || {};
      var prev = store.courses[id] || {};
      var done = {};
      (prev.done || []).concat(next.done || []).forEach(function (n) {
        if (typeof n === "number") done[n] = true;
      });
      store.courses[id] = {
        done: Object.keys(done).map(function (n) { return Number(n); }),
        answers: mergeAnswers(prev.answers, next.answers),
        quizzes: mergeQuizzes(prev.quizzes, next.quizzes),
        place: Math.max(Number(prev.place) || 0, Number(next.place) || 0),
        name: next.name || prev.name || "",
        guideClosed: !!(prev.guideClosed || next.guideClosed),
        seenChapters: Object.assign({}, prev.seenChapters || {}, next.seenChapters || {}),
        welcomed: !!(prev.welcomed || next.welcomed),
        completedOn: prev.completedOn || next.completedOn || "",
        certificateNumber: prev.certificateNumber || next.certificateNumber || "",
        title: next.title || prev.title || "",
        href: next.href || prev.href || "",
        complete: !!(prev.complete || next.complete),
        steps: Object.assign({}, prev.steps || {}, next.steps || {})
      };
    });
    return store;
  }

  function courseList(store) {
    var courses = (store && store.courses) || {};
    return Object.keys(courses).map(function (id) {
      var row = courses[id] || {};
      var done = Array.isArray(row.done) ? row.done.length : 0;
      return {
        id: id,
        title: row.title || id,
        href: row.href || "",
        done: done,
        complete: !!row.complete,
        started: !!(done || row.place || row.welcomed)
      };
    });
  }

  function quizActivities(items) {
    return items.filter(function (item) {
      return item.assessment && item.assessment.kind === "quiz";
    });
  }

  function quizzesReady(items, quizzes) {
    var list = quizActivities(items);
    if (!list.length) return false;
    return list.every(function (item) {
      var row = quizzes && quizzes[item.assessment.id];
      return row && row.passed === true && item.assessment.status === "live";
    });
  }

  function averageScore(items, quizzes) {
    var scores = [];
    quizActivities(items).forEach(function (item) {
      var row = quizzes && quizzes[item.assessment.id];
      if (row && typeof row.best === "number") scores.push(row.best);
    });
    if (!scores.length) return 0;
    var sum = scores.reduce(function (a, b) { return a + b; }, 0);
    return Math.round(sum / scores.length);
  }

  function chapterScores(items, quizzes) {
    var rows = [];
    quizActivities(items).forEach(function (item) {
      var row = quizzes && quizzes[item.assessment.id];
      rows.push({
        chapter: chapterLabel(item.chapterTitle),
        title: item.title,
        score: row && typeof row.best === "number" ? row.best : null
      });
    });
    return rows;
  }

  function certificateNumber(date, random) {
    var day = String(date || "").replace(/-/g, "");
    var salt = String(random || "");
    return day + "-" + salt;
  }

  function randomSalt(length) {
    var size = length || 4;
    var chars = "";
    var values = [];
    var i;
    if (typeof crypto !== "undefined" && crypto.getRandomValues) {
      values = new Uint8Array(size);
      crypto.getRandomValues(values);
    } else {
      for (i = 0; i < size; i += 1) values.push(Math.floor(Math.random() * 256));
    }
    for (i = 0; i < size; i += 1) chars += ALPHABET[values[i] % ALPHABET.length];
    return chars;
  }

  function todayISO(date) {
    var d = date || new Date();
    var month = String(d.getMonth() + 1);
    var day = String(d.getDate());
    if (month.length < 2) month = "0" + month;
    if (day.length < 2) day = "0" + day;
    return d.getFullYear() + "-" + month + "-" + day;
  }

  function displayDate(iso) {
    var months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    var parts = String(iso || "").split("-");
    if (parts.length !== 3) return iso || "";
    return Number(parts[2]) + " " + months[Number(parts[1]) - 1] + " " + parts[0];
  }

  function readStore() {
    try {
      var data = JSON.parse(localStorage.getItem(KEY));
      if (!data || typeof data !== "object") return { courses: {} };
      if (!data.courses) data.courses = {};
      return data;
    } catch (err) {
      return { courses: {} };
    }
  }

  function courseState(store, id) {
    var row = (store.courses && store.courses[id]) || {};
    return {
      done: Array.isArray(row.done) ? row.done.filter(function (n) { return typeof n === "number"; }) : [],
      answers: row.answers || {},
      quizzes: row.quizzes || {},
      place: typeof row.place === "number" ? row.place : 0,
      name: row.name || "",
      guideClosed: !!row.guideClosed,
      seenChapters: row.seenChapters || {},
      welcomed: !!row.welcomed,
      completedOn: row.completedOn || "",
      certificateNumber: row.certificateNumber || "",
      title: row.title || "",
      href: row.href || "",
      complete: !!row.complete,
      steps: row.steps && typeof row.steps === "object" ? row.steps : {}
    };
  }

  function writeCourse(id, state) {
    var store = readStore();
    store.courses[id] = state;
    try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (err) {}
  }

  function esc(value) {
    return String(value || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function scoreCell(row) {
    if (!row) return "<td></td>";
    var value = row.score == null ? "—" : row.score + "%";
    return "<td><span>" + esc(row.chapter) + "</span> " + esc(value) + "</td>";
  }

  function markImg(id) {
    var mark = window.PTC_CERT_MARKS && window.PTC_CERT_MARKS[id];
    if (!mark) return "";
    return '<img src="' + mark.uri + '" alt="' + esc(mark.name) + '">';
  }

  function certificateHtml(record) {
    var scores = record.scores || [];
    var rows = "";
    var i;
    var partners = record.partners || [];
    var ids = record.logoIds && record.logoIds.length
      ? record.logoIds
      : partners.length
        ? ["pcg-global-missions", "ptc", "one-chance"].concat(partners.map(function (partner) { return partner.logo; }))
        : ["ptc"];
    for (i = 0; i < scores.length; i += 2) {
      rows += "<tr>" + scoreCell(scores[i]) + scoreCell(scores[i + 1]) + "</tr>";
    }
    return (
      '<article class="cert" id="step-record">' +
      '<header class="cert-logos' + (ids.length === 1? " is-single" : "") + '">' +
      ids.map(markImg).join("") +
      "</header>" +
      (record.oneChanceLine ? '<p class="cert-offer">' + esc(record.oneChanceLine) + "</p>" : "") +
      "<h2>Certificate of Completion</h2>" +
      "<p class=\"cert-series\">" + esc(record.completionLine) + "</p>" +
      "<p>This certifies that</p>" +
      "<p class=\"cert-name\">" + esc(record.name || "") + "</p>" +
      "<p>has completed</p>" +
      "<p class=\"cert-course\">" + esc(record.title) + " · " + esc(record.code) + "</p>" +
      "<p>" + esc(record.level) + "</p>" +
      "<p>Date · " + esc(record.dateLabel) + "</p>" +
      (record.hasQuizzes === false ? "" : "<p>Average quiz score · " + esc(String(record.average)) + "%</p>") +
      "<p>Certificate number · " + esc(record.number) + "</p>" +
      "<table class=\"cert-scores\"><tbody>" + rows + "</tbody></table>" +
      "<p class=\"cert-sign\">Pentecostal Theological Consortium</p>" +
      "<p class=\"cert-note\">" + esc(record.credentialLine) + "</p>" +
      "</article>"
    );
  }

  function pdfEscape(value) {
    return String(value || "").replace(/\\/g, "\\\\").replace(/\(/g, "\\(").replace(/\)/g, "\\)");
  }

  function pdfBytes(lines, image) {
    var encoder = new TextEncoder();
    var chunks = [];
    var length = 0;
    function push(part) {
      if (typeof part === "string") part = encoder.encode(part);
      chunks.push(part);
      length += part.length;
    }
    function join() {
      var out = new Uint8Array(length);
      var offset = 0;
      chunks.forEach(function (part) {
        out.set(part, offset);
        offset += part.length;
      });
      return out;
    }
    var commands = [];
    if (image && image.bytes && image.width && image.height) {
      var maxW = image.page ? 792 * 0.92 : (image.single ? 792 * 0.36 : 792 * 0.86);
      var scale = maxW / image.width;
      var drawW = image.width * scale;
      var drawH = image.height * scale;
      if (!image.page && drawH > 78) {
        scale = 78 / image.height;
        drawW = image.width * scale;
        drawH = image.height * scale;
      }
      if (image.page && drawH > 560) {
        scale = 560 / image.height;
        drawW = image.width * scale;
        drawH = image.height * scale;
      }
      var x = (792 - drawW) / 2;
      var y = image.page ? (612 - drawH) / 2 : 500;
      commands.push(
        "q",
        drawW.toFixed(2) + " 0 0 " + drawH.toFixed(2) + " " + x.toFixed(2) + " " + y.toFixed(2) + " cm",
        "/Im1 Do",
        "Q"
      );
    }
    if (!image || !image.page) {
      commands.push("BT", "/F1 16 Tf", "64 470 Td");
      (lines || []).forEach(function (line, index) {
        if (index) commands.push("0 -20 Td");
        commands.push("(" + pdfEscape(line) + ") Tj");
      });
      commands.push("ET");
    }
    var stream = encoder.encode(commands.join("\n"));
    var objects = [];
    function add(body) { objects.push(body); return objects.length; }
    add(encoder.encode("<< /Type /Catalog /Pages 2 0 R >>"));
    add(encoder.encode("<< /Type /Pages /Count 1 /Kids [3 0 R] >>"));
    var resources = image && image.bytes
      ? "<< /Font << /F1 5 0 R >> /XObject << /Im1 6 0 R >> >>"
      : "<< /Font << /F1 5 0 R >> >>";
    add(encoder.encode("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 792 612] /Contents 4 0 R /Resources " + resources + " >>"));
    add((function () {
      var head = encoder.encode("<< /Length " + stream.length + " >>\nstream\n");
      var tail = encoder.encode("\nendstream");
      var all = new Uint8Array(head.length + stream.length + tail.length);
      all.set(head, 0);
      all.set(stream, head.length);
      all.set(tail, head.length + stream.length);
      return all;
    })());
    add(encoder.encode("<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"));
    if (image && image.bytes) {
      var head = encoder.encode(
        "<< /Type /XObject /Subtype /Image /Width " + image.width +
        " /Height " + image.height +
        " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " +
        image.bytes.length + " >>\nstream\n"
      );
      var tail = encoder.encode("\nendstream");
      var all = new Uint8Array(head.length + image.bytes.length + tail.length);
      all.set(head, 0);
      all.set(image.bytes, head.length);
      all.set(tail, head.length + image.bytes.length);
      add(all);
    }
    push("%PDF-1.4\n");
    var offsets = [0];
    objects.forEach(function (object, index) {
      offsets.push(length);
      push((index + 1) + " 0 obj\n");
      push(object);
      push("\nendobj\n");
    });
    var xref = length;
    push("xref\n0 " + (objects.length + 1) + "\n");
    push("0000000000 65535 f \n");
    offsets.slice(1).forEach(function (offset) {
      push(String(offset).padStart(10, "0") + " 00000 n \n");
    });
    push("trailer << /Size " + (objects.length + 1) + " /Root 1 0 R >>\nstartxref\n" + xref + "\n%%EOF");
    return join();
  }

  return {
    KEY: KEY,
    flatten: flatten,
    chapterLabel: chapterLabel,
    doneSet: doneSet,
    isOpen: isOpen,
    currentIndex: currentIndex,
    countDone: countDone,
    percent: percent,
    scoreQuiz: scoreQuiz,
    bestScore: bestScore,
    assignmentReady: assignmentReady,
    quizzesReady: quizzesReady,
    averageScore: averageScore,
    chapterScores: chapterScores,
    certificateNumber: certificateNumber,
    randomSalt: randomSalt,
    todayISO: todayISO,
    displayDate: displayDate,
    readStore: readStore,
    courseState: courseState,
    writeCourse: writeCourse,
    writeStore: function (store) {
      try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (err) {}
    },
    esc: esc,
    MENU_CODES: MENU_CODES,
    isPlaceholder: isPlaceholder,
    choiceOrder: choiceOrder,
    hashSeed: hashSeed,
    isTrueFalsePair: isTrueFalsePair,
    longerText: longerText,
    currentLiveIndex: currentLiveIndex,
    progressPair: progressPair,
    chapterProgress: chapterProgress,
    liveQuizzes: liveQuizzes,
    certificateReady: certificateReady,
    missedQuestions: missedQuestions,
    journalEntries: journalEntries,
    languageFromLocation: languageFromLocation,
    exportCode: exportCode,
    importCode: importCode,
    mergeStore: mergeStore,
    courseList: courseList,
    certificateHtml: certificateHtml,
    pdfBytes: pdfBytes
  };
});
