(function () {
  var node = document.getElementById("ms-course");
  if (!node) return;
  var data = JSON.parse(node.textContent);
  var buttons = document.querySelectorAll("[data-step]");
  var slot = document.getElementById("slot-body");
  var guide = document.getElementById("guide-line");
  if (!buttons.length || !slot) return;
  var key = "ms-step:" + location.pathname;

  function show(step) {
    buttons.forEach(function (button) {
      if (button.getAttribute("data-step") === step) button.setAttribute("aria-current", "step");
      else button.removeAttribute("aria-current");
    });
    slot.textContent = "";
    var label = document.createElement("p");
    label.className = "ms-slot";
    label.textContent = data.slot;
    slot.appendChild(label);
    if (step === "next" && data.nextHref) {
      var link = document.createElement("a");
      link.className = "ms-go";
      link.href = data.nextHref;
      link.textContent = data.nextLabel || "Next";
      slot.appendChild(link);
    }
    if (guide) guide.textContent = (data.guide && data.guide[step]) || "";
    try { localStorage.setItem(key, step); } catch (err) {}
  }

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      show(button.getAttribute("data-step"));
    });
  });
  var saved = "watch";
  try { saved = localStorage.getItem(key) || "watch"; } catch (err) {}
  if (!data.steps[saved]) saved = "watch";
  show(saved);
})();
