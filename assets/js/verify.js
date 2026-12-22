(function () {
  function pad(value) {
    var text = String(value || "");
    while (text.length % 4) text += "=";
    return text;
  }

  function readPayload() {
    var raw = "";
    var hash = location.hash || "";
    var mark = hash.indexOf("c=");
    if (mark >= 0) raw = hash.slice(mark + 2).split("&")[0];
    if (!raw) {
      var params = new URLSearchParams(location.search);
      raw = params.get("c") || "";
    }
    raw = decodeURIComponent(raw).replace(/-/g, "+").replace(/_/g, "/");
    if (!raw) return null;
    var json = decodeURIComponent(escape(atob(pad(raw))));
    var data = JSON.parse(json);
    if (!data || typeof data !== "object") return null;
    return data;
  }

  function show(id, value) {
    var node = document.getElementById(id);
    if (node) node.textContent = value || "";
  }

  var status = document.getElementById("verify-status");
  try {
    var data = readPayload();
    if (!data) return;
    show("v-name", data.n || "");
    show("v-course", data.t || "");
    show("v-date", data.d || "");
    show("v-id", data.id || "");
    if (status) status.textContent = "This completion record is on this page.";
  } catch (err) {
    if (status) status.textContent = "This completion record could not be read.";
  }
})();
