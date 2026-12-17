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

  function isOpen(set, n) {
    var i;
    for (i = 0; i < n; i += 1) if (!set[i]) return false;
    return true;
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

  function assignmentReady(text) {
    return String(text || "").trim().length > 0;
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
      certificateNumber: row.certificateNumber || ""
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
      "<p>Average quiz score · " + esc(String(record.average)) + "%</p>" +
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
      var maxW = image.single ? 792 * 0.36 : 792 * 0.86;
      var scale = maxW / image.width;
      var drawW = image.width * scale;
      var drawH = image.height * scale;
      if (drawH > 78) {
        scale = 78 / image.height;
        drawW = image.width * scale;
        drawH = image.height * scale;
      }
      var x = (792 - drawW) / 2;
      commands.push(
        "q",
        drawW.toFixed(2) + " 0 0 " + drawH.toFixed(2) + " " + x.toFixed(2) + " 500 cm",
        "/Im1 Do",
        "Q"
      );
    }
    commands.push("BT", "/F1 16 Tf", "64 470 Td");
    (lines || []).forEach(function (line, index) {
      if (index) commands.push("0 -20 Td");
      commands.push("(" + pdfEscape(line) + ") Tj");
    });
    commands.push("ET");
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
    esc: esc,
    certificateHtml: certificateHtml,
    pdfBytes: pdfBytes
  };
});
