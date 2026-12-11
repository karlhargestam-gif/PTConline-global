(function () {
  function testLink(form) {
    var lang = (form && form.getAttribute("data-lang")) || "en";
    var prefix = lang === "en" ? "" : "/" + lang;
    return prefix + "/start-a-mission-school/join/?mode=test";
  }

  function show(form, panel) {
    form.hidden = true;
    panel.hidden = false;
    panel.setAttribute("tabindex", "-1");
    if (panel.focus) panel.focus();
  }

  function storeCohort(record) {
    try {
      localStorage.setItem("ptc-cohort", JSON.stringify({
        id: record.cohortId || record.code || "",
        name: record.cohortName || record.name || "",
        course: record.course || "missiology",
      }));
    } catch (err) { /* private mode */ }
  }

  var register = document.getElementById("cohort-register");
  var created = document.getElementById("cohort-created");
  if (register && created) {
    var test = false;
    try { test = new URLSearchParams(window.location.search).get("mode") === "test"; } catch (err) { test = false; }
    if (test) {
      var link = document.getElementById("cohort-join-link");
      var code = document.getElementById("cohort-code");
      var note = document.getElementById("cohort-test-note");
      if (link) {
        var href = testLink(register);
        link.href = href;
        link.textContent = href;
      }
      if (code) code.textContent = "TEST";
      if (note) note.hidden = false;
      show(register, created);
      return;
    }
    register.addEventListener("submit", function (event) {
      event.preventDefault();
      var status = document.getElementById("cohort-status");
      if (status) status.textContent = "";
      var data = { action: "create", lang: register.getAttribute("data-lang") || "en" };
      register.querySelectorAll("input, select, textarea").forEach(function (field) {
        if (!field.name || field.disabled) return;
        if (field.type === "checkbox") data[field.name] = field.checked ? "yes" : "";
        else data[field.name] = field.value;
      });
      fetch("/api/cohort", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify(data),
      }).then(function (response) {
        return response.json().then(function (body) { return { ok: response.ok, body: body }; });
      }).then(function (result) {
        if (!result.ok || !result.body || !result.body.ok) {
          if (status) status.textContent = register.getAttribute("data-failed") || "";
          return;
        }
        var join = document.getElementById("cohort-join-link");
        var id = document.getElementById("cohort-code");
        if (join) {
          join.href = result.body.joinPath;
          join.textContent = result.body.joinPath;
        }
        if (id) id.textContent = result.body.code || "";
        if (result.body.mode === "dry-run" || result.body.mode === "test") {
          var flag = document.getElementById("cohort-test-note");
          if (flag) flag.hidden = false;
        }
        show(register, created);
      }).catch(function () {
        if (status) status.textContent = register.getAttribute("data-failed") || "";
      });
    });
  }

  var join = document.getElementById("cohort-join");
  if (!join) return;
  var joined = document.getElementById("cohort-joined");
  var testJoin = false;
  try { testJoin = new URLSearchParams(window.location.search).get("mode") === "test"; } catch (err) { testJoin = false; }
  if (testJoin) {
    var title = document.getElementById("cohort-join-name");
    if (title) title.textContent = join.getAttribute("data-test-name") || "";
    return;
  }
  var token = "";
  try { token = new URLSearchParams(window.location.search).get("c") || ""; } catch (err) { token = ""; }
  var payload = null;
  try {
    var body = token.split(".")[0].replace(/-/g, "+").replace(/_/g, "/");
    while (body.length % 4) body += "=";
    payload = JSON.parse(atob(body));
  } catch (err) { payload = null; }
  if (!payload || !payload.name) {
    join.hidden = true;
    var invalid = document.getElementById("cohort-invalid");
    if (invalid) invalid.hidden = false;
    return;
  }
  var heading = document.getElementById("cohort-join-name");
  if (heading) heading.textContent = payload.name;
  join.addEventListener("submit", function (event) {
    event.preventDefault();
    var status = document.getElementById("cohort-join-status");
    if (status) status.textContent = "";
    var data = { action: "join", code: token, lang: join.getAttribute("data-lang") || "en" };
    join.querySelectorAll("input").forEach(function (field) {
      if (!field.name || field.disabled) return;
      data[field.name] = field.value;
    });
    fetch("/api/cohort", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(data),
    }).then(function (response) {
      return response.json().then(function (body) { return { ok: response.ok, body: body }; });
    }).then(function (result) {
      if (!result.ok || !result.body || !result.body.ok) {
        if (status) status.textContent = join.getAttribute("data-failed") || "";
        return;
      }
      storeCohort(result.body);
      if (joined) show(join, joined);
      window.setTimeout(function () {
        window.location.href = result.body.courseStart || "/courses/missiology/semester/";
      }, 900);
    }).catch(function () {
      if (status) status.textContent = join.getAttribute("data-failed") || "";
    });
  });
})();
