(function () {
  function start() {
    var picker = document.querySelector(".lang-picker");
    if (!picker || picker.dataset.ready === "true") return;
    picker.dataset.ready = "true";
    var button = picker.querySelector(".lang-picker-button");
    var menu = picker.querySelector(".lang-menu");
    if (!button || !menu) return;
    var links = Array.prototype.slice.call(menu.querySelectorAll("a"));
    var search = menu.querySelector(".lang-search");

    function visible() {
      return links.filter(function (link) {
        return link.parentElement && !link.parentElement.hidden;
      });
    }

    function filter() {
      if (!search) return;
      var query = search.value.trim().toLowerCase();
      links.forEach(function (link) {
        var name = link.textContent.trim().toLowerCase();
        link.parentElement.hidden = query !== "" && name.indexOf(query) === -1;
      });
    }

    function setOpen(open) {
      button.setAttribute("aria-expanded", open ? "true" : "false");
      if (open) menu.removeAttribute("hidden");
      else menu.setAttribute("hidden", "");
    }

    button.addEventListener("click", function () {
      var open = button.getAttribute("aria-expanded") === "true";
      setOpen(!open);
      if (!open && search) {
        search.value = "";
        filter();
        window.setTimeout(function () { search.focus(); }, 0);
      }
    });

    if (search) {
      search.addEventListener("input", filter);
      search.addEventListener("keydown", function (event) {
        var list = visible();
        if (event.key === "ArrowDown" && list[0]) {
          event.preventDefault();
          list[0].focus();
        } else if (event.key === "Escape") {
          event.preventDefault();
          setOpen(false);
          button.focus();
        }
      });
    }

    button.addEventListener("keydown", function (event) {
      if (event.key !== "ArrowDown" && event.key !== "ArrowUp") return;
      event.preventDefault();
      setOpen(true);
      var list = visible();
      var target = event.key === "ArrowUp" ? list[list.length - 1] : (search || list[0]);
      if (target) target.focus();
    });

    links.forEach(function (link) {
      link.addEventListener("keydown", function (event) {
        var list = visible();
        var index = list.indexOf(link);
        var next = null;
        if (event.key === "ArrowDown") next = list[(index + 1) % list.length];
        else if (event.key === "ArrowUp") next = index === 0 ? search : list[index - 1];
        else if (event.key === "Home") next = list[0];
        else if (event.key === "End") next = list[list.length - 1];
        else if (event.key === "Escape") {
          event.preventDefault();
          setOpen(false);
          button.focus();
          return;
        }
        if (next) {
          event.preventDefault();
          next.focus();
        }
      });
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && button.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        button.focus();
      }
    });

    document.addEventListener("click", function (event) {
      if (!picker.contains(event.target)) setOpen(false);
    });

    picker.addEventListener("focusout", function (event) {
      if (!picker.contains(event.relatedTarget)) setOpen(false);
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
