(function () {
  var node = document.getElementById("hub-data");
  if (!node) return;
  var data = JSON.parse(node.textContent);
  var stories = (window.GOSPEL_STORIES && window.GOSPEL_STORIES.stories) || [];
  var lang = "ceb";
  var storyIndex = 0;
  var checks = [false, false, false, false];

  function text(key) {
    var table = data.copy[key];
    return table && table[lang] ? table[lang] : "";
  }

  function apply(next) {
    lang = next === "fil" || next === "en" ? next : "ceb";
    document.documentElement.lang = lang;
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var table = data.copy[el.getAttribute("data-i18n")];
      if (table && table[lang]) el.textContent = table[lang];
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      var table = data.copy[el.getAttribute("data-i18n-aria")];
      if (table && table[lang]) el.setAttribute("aria-label", table[lang]);
    });
    document.querySelectorAll("[data-set-lang]").forEach(function (el) {
      if (el.getAttribute("data-set-lang") === lang) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    document.querySelectorAll("[data-week-title]").forEach(function (el) {
      var week = data.weeks.filter(function (item) { return String(item.n) === el.getAttribute("data-week-title"); })[0];
      if (week) el.textContent = week.titles[lang] || week.titles.en;
    });
    document.querySelectorAll("[data-hub]").forEach(function (el) {
      var slug = el.getAttribute("data-hub");
      el.href = lang === "ceb" ? "/c/" + slug + "/hub/" : "/c/" + slug + "/hub/?lang=" + lang;
    });
    var ecq = document.querySelector("[data-ecq]");
    if (ecq) ecq.href = lang === "en" ? "/ecq/" : "/ecq/?lang=" + lang;
    document.querySelectorAll("[data-player]").forEach(function (el) {
      var n = el.getAttribute("data-player");
      el.href = lang === "en"
        ? "/courses/missiology/semester/?week=" + n
        : "/courses/missiology/semester/?lang=" + lang + "&week=" + n;
    });
    document.querySelectorAll("[data-story-link]").forEach(function (el) {
      var n = el.getAttribute("data-story-link");
      var base = "https://www.pcgmission.org/one-chance/29-stories/";
      if (n === "0") el.href = lang === "fil" ? base + "?lang=fil" : base;
      else el.href = (lang === "fil" ? base + "?lang=fil" : base) + "#story-" + n;
    });
    renderShares();
    renderSteps();
    renderPastorSteps();
    renderStory();
    renderPills();
  }

  function renderShares() {
    ["ceb", "fil", "en"].forEach(function (code) {
      var el = document.getElementById("share-" + code);
      if (!el) return;
      el.textContent = data.title + ". " + data.copy.startLine[code] + "\n" + data.hub[code];
    });
  }

  function renderPastorSteps() {
    var list = document.getElementById("pastor-steps");
    if (!list) return;
    list.innerHTML = "";
    (data.pastorSteps[lang] || []).forEach(function (step) {
      var item = document.createElement("li");
      var title = document.createElement("strong");
      title.textContent = step.t;
      var detail = document.createElement("span");
      detail.textContent = step.d;
      item.appendChild(title);
      item.appendChild(detail);
      list.appendChild(item);
    });
  }

  function renderSteps() {
    var list = document.getElementById("step-list");
    var count = document.getElementById("step-count");
    if (!list) return;
    var lines = [text("startLine"), text("stepTell"), text("stepRepeat"), text("stepStay")];
    list.innerHTML = "";
    lines.forEach(function (line, index) {
      var item = document.createElement("li");
      var button = document.createElement("button");
      button.type = "button";
      button.className = checks[index] ? "is-on" : "";
      button.textContent = line;
      button.addEventListener("click", function () {
        checks[index] = !checks[index];
        renderSteps();
      });
      item.appendChild(button);
      list.appendChild(item);
    });
    if (count) {
      var done = checks.filter(Boolean).length;
      count.textContent = done + "/4";
    }
  }

  function storyAt(index) {
    return stories[index] || stories[0];
  }

  function storyHref(story) {
    var base = "https://www.pcgmission.org/one-chance/29-stories/#story-" + story.n;
    if (lang === "fil") return "https://www.pcgmission.org/one-chance/29-stories/?lang=fil#story-" + story.n;
    return base;
  }

  function renderStory() {
    var story = storyAt(storyIndex);
    var title = document.getElementById("story-title");
    var badge = document.getElementById("story-badge");
    if (title) title.textContent = story.n + ". " + story.title;
    if (badge) badge.textContent = text("storyOf") + " " + story.n + " " + text("of29");
    renderPills();
  }

  function renderPills() {
    var row = document.getElementById("story-pills");
    if (!row) return;
    if (row.childElementCount === stories.length) {
      row.querySelectorAll("button").forEach(function (button, index) {
        button.className = index === storyIndex ? "is-on" : "";
      });
      return;
    }
    row.innerHTML = "";
    stories.forEach(function (story, index) {
      var button = document.createElement("button");
      button.type = "button";
      button.textContent = String(story.n);
      button.addEventListener("click", function () {
        storyIndex = index;
        renderStory();
      });
      row.appendChild(button);
    });
    renderPills();
  }

  function openSheet(id) {
    var sheet = document.getElementById(id);
    if (sheet) sheet.hidden = false;
  }

  function closeSheet(id) {
    var sheet = document.getElementById(id);
    if (sheet) sheet.hidden = true;
  }

  function fillLesson(number) {
    var week = data.weeks.filter(function (item) { return item.n === number; })[0] || data.weeks[0];
    var body = document.getElementById("lesson-body");
    if (!body || !week) return;
    body.innerHTML = "";
    var heading = document.createElement("h2");
    heading.textContent = text("week") + " " + week.n + ". " + (week.titles[lang] || week.titles.en);
    body.appendChild(heading);
    var recording = document.createElement("p");
    recording.textContent = week.videoTitle + " (" + week.duration + ")";
    body.appendChild(recording);
    var video = document.createElement("video");
    video.controls = true;
    video.preload = "none";
    video.src = week.videoSrc;
    body.appendChild(video);
    var read = document.createElement("h3");
    read.textContent = text("readings");
    body.appendChild(read);
    var list = document.createElement("ul");
    week.readings.forEach(function (line) {
      var item = document.createElement("li");
      item.textContent = line;
      list.appendChild(item);
    });
    body.appendChild(list);
    if (week.questions && week.questions.length) {
      var qh = document.createElement("h3");
      qh.textContent = text("questions");
      body.appendChild(qh);
      var questions = document.createElement("ol");
      week.questions.forEach(function (line) {
        var item = document.createElement("li");
        item.textContent = line;
        questions.appendChild(item);
      });
      body.appendChild(questions);
    }
  }

  function fillReader() {
    var story = storyAt(storyIndex);
    var body = document.getElementById("reader-body");
    if (!body) return;
    body.innerHTML = "";
    var heading = document.createElement("h2");
    heading.textContent = story.n + ". " + story.title;
    body.appendChild(heading);
    story.paragraphs.forEach(function (paragraph) {
      var p = document.createElement("p");
      p.textContent = paragraph;
      body.appendChild(p);
    });
    var link = document.createElement("a");
    link.className = "hub-quiet-link";
    link.href = storyHref(story);
    link.textContent = text("storyQuiet");
    body.appendChild(link);
  }

  function fillPicker() {
    var grid = document.getElementById("story-grid");
    if (!grid || grid.childElementCount) return;
    stories.forEach(function (story, index) {
      var button = document.createElement("button");
      button.type = "button";
      button.textContent = String(story.n);
      button.addEventListener("click", function () {
        storyIndex = index;
        renderStory();
        closeSheet("sheet-picker");
        fillReader();
        openSheet("sheet-reader");
      });
      grid.appendChild(button);
    });
  }

  function fillFaq() {
    var list = document.getElementById("faq-list");
    if (!list) return;
    var items = [
      ["faqCell", "faqCellBody"],
      ["faqLessons", "faqLessonsBody"],
      ["faqPtc", "ptcDesc"],
      ["faqTalk", "faqTalkBody"]
    ];
    list.innerHTML = "";
    items.forEach(function (pair) {
      var button = document.createElement("button");
      button.type = "button";
      button.textContent = text(pair[0]);
      var answer = document.createElement("p");
      answer.hidden = true;
      answer.textContent = text(pair[1]);
      button.addEventListener("click", function () {
        answer.hidden = !answer.hidden;
      });
      list.appendChild(button);
      list.appendChild(answer);
    });
  }

  function openChat() {
    if (data.messenger) {
      window.location.href = data.messenger;
      return;
    }
    fillFaq();
    openSheet("sheet-faq");
  }

  document.querySelectorAll("[data-set-lang]").forEach(function (el) {
    el.addEventListener("click", function (event) {
      var next = el.getAttribute("data-set-lang");
      event.preventDefault();
      var path = next === "ceb" ? location.pathname : location.pathname + "?lang=" + next;
      history.pushState({ lang: next }, "", path);
      apply(next);
    });
  });

  document.querySelectorAll("[data-lesson]").forEach(function (el) {
    el.addEventListener("click", function () {
      fillLesson(Number(el.getAttribute("data-lesson")));
      openSheet("sheet-lesson");
    });
  });

  document.querySelectorAll("[data-story]").forEach(function (el) {
    el.addEventListener("click", function () {
      storyIndex = el.getAttribute("data-story") === "next"
        ? (storyIndex + 1) % stories.length
        : (storyIndex + stories.length - 1) % stories.length;
      renderStory();
    });
  });

  document.querySelectorAll("[data-open]").forEach(function (el) {
    el.addEventListener("click", function () {
      var name = el.getAttribute("data-open");
      if (name === "faq") openChat();
      if (name === "reader") {
        fillReader();
        openSheet("sheet-reader");
      }
      if (name === "picker") {
        fillPicker();
        openSheet("sheet-picker");
      }
    });
  });

  document.querySelectorAll("[data-close]").forEach(function (el) {
    el.addEventListener("click", function () {
      closeSheet(el.getAttribute("data-close"));
    });
  });

  document.querySelectorAll("[data-copy]").forEach(function (el) {
    el.addEventListener("click", function () {
      var code = el.getAttribute("data-copy");
      var message = data.title + ". " + data.copy.startLine[code] + "\n" + data.hub[code];
      var note = document.querySelector(".hub-copied");
      function show() {
        if (note) note.hidden = false;
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(message).then(show, show);
      } else show();
    });
  });

  window.addEventListener("popstate", function () {
    var value = new URLSearchParams(location.search).get("lang");
    apply(value);
  });

  var start = new URLSearchParams(location.search).get("lang");
  apply(start);
})();
