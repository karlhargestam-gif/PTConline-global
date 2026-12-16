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
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { refresh(null); });
  } else {
    refresh(null);
  }
})();
