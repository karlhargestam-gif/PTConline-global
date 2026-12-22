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
    var coarse = window.matchMedia("(pointer: coarse)").matches;
    var highlighted = null;

    function visible() {
      return links.filter(function (link) {
        return link.parentElement && !link.parentElement.hidden;
      });
    }

    function highlight(link) {
      highlighted = link && visible().indexOf(link) !== -1 ? link : null;
      links.forEach(function (item) {
        item.classList.toggle("is-highlight", item === highlighted);
      });
    }

    function fold(value) {
      return String(value || "")
        .toLowerCase()
        .replace(/[ȟḥ]/g, "h")
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "");
    }

    function filter() {
      if (!search) return;
      var query = fold(search.value.trim());
      var group = menu.querySelector(".lang-group");
      var groupHit = !!(group && query && fold(group.textContent).indexOf(query) !== -1);
      links.forEach(function (link) {
        var blob = fold(link.textContent + " " + (link.getAttribute("data-search") || ""));
        var tribal = link.getAttribute("data-tribal") === "true";
        var show = query === "" || blob.indexOf(query) !== -1 || (tribal && groupHit);
        link.parentElement.hidden = !show;
      });
      if (group) {
        var anyTribal = links.some(function (link) {
          return link.getAttribute("data-tribal") === "true" && !link.parentElement.hidden;
        });
        group.hidden = query !== "" && !anyTribal;
      }
      var note = menu.querySelector(".lang-tribal-note");
      if (note) note.hidden = query !== "";
      var list = visible();
      highlight(list.indexOf(highlighted) === -1 ? list[0] || null : highlighted);
    }

    function follow(link) {
      if (!link || !link.href) return;
      window.location.href = link.href;
    }

    function placeMenu() {
      menu.style.transform = "";
      menu.style.maxWidth = "";
      var pad = 8;
      var limit = Math.min(280, Math.max(160, window.innerWidth - pad * 2));
      menu.style.maxWidth = limit + "px";
      var rect = menu.getBoundingClientRect();
      var dx = 0;
      if (rect.left < pad) dx = pad - rect.left;
      var right = rect.right + dx;
      if (right > window.innerWidth - pad) dx -= right - (window.innerWidth - pad);
      menu.style.transform = dx ? "translateX(" + Math.round(dx) + "px)" : "";
    }

    function setOpen(open) {
      button.setAttribute("aria-expanded", open ? "true" : "false");
      if (open) {
        menu.removeAttribute("hidden");
        placeMenu();
      } else {
        menu.setAttribute("hidden", "");
        menu.dataset.holding = "";
        menu.style.transform = "";
        menu.style.maxWidth = "";
        highlight(null);
      }
    }

    function closeIfLeft() {
      if (menu.dataset.holding === "true") return;
      if (picker.contains(document.activeElement)) return;
      setOpen(false);
    }

    // iOS blurs the search field before the tap becomes a click. Hiding the
    // menu in that blur drops the click, so hold the menu through the tap.
    function holdForLink(event) {
      var target = event.target;
      if (target && target.closest && target.closest("a")) menu.dataset.holding = "true";
    }
    menu.addEventListener("pointerdown", holdForLink);
    menu.addEventListener("touchstart", holdForLink, { passive: true });
    function releaseHold() {
      window.setTimeout(function () {
        menu.dataset.holding = "";
        closeIfLeft();
      }, 400);
    }
    menu.addEventListener("pointerup", releaseHold);
    menu.addEventListener("pointercancel", releaseHold);

    button.addEventListener("click", function () {
      var open = button.getAttribute("aria-expanded") === "true";
      setOpen(!open);
      if (!open && search) {
        search.value = "";
        filter();
        if (!coarse) window.setTimeout(function () { search.focus(); }, 0);
      }
    });

    if (search) {
      search.addEventListener("input", filter);
      search.addEventListener("keydown", function (event) {
        var list = visible();
        if (event.key === "ArrowDown" && list[0]) {
          event.preventDefault();
          highlight(list[0]);
          list[0].focus();
        } else if (event.key === "Enter") {
          var choice = highlighted && list.indexOf(highlighted) !== -1 ? highlighted : list[0];
          if (!choice) return;
          event.preventDefault();
          follow(choice);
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
      if (event.key === "ArrowUp" && target) highlight(target);
      if (target) target.focus();
    });

    links.forEach(function (link) {
      link.addEventListener("click", function () {
        setOpen(false);
      });
      link.addEventListener("keydown", function (event) {
        var list = visible();
        var index = list.indexOf(link);
        var next = null;
        if (event.key === "ArrowDown") next = list[(index + 1) % list.length];
        else if (event.key === "ArrowUp") next = index === 0 ? search : list[index - 1];
        else if (event.key === "Home") next = list[0];
        else if (event.key === "End") next = list[list.length - 1];
        else if (event.key === "Enter") {
          event.preventDefault();
          follow(link);
          return;
        } else if (event.key === "Escape") {
          event.preventDefault();
          setOpen(false);
          button.focus();
          return;
        }
        if (next) {
          event.preventDefault();
          if (next !== search) highlight(next);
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

    window.addEventListener("resize", function () {
      if (button.getAttribute("aria-expanded") === "true") placeMenu();
    });

    picker.addEventListener("focusout", function () {
      window.setTimeout(closeIfLeft, 0);
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
