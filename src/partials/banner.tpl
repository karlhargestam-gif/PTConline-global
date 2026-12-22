    <header class="site-banner">
      <a class="banner-brand" href="{{home_href}}" aria-label="{{name}}">
        <span class="banner-name">Theological Consortium</span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="banner-nav" data-chrome="explore">{{explore_label}}</button>
      <nav class="banner-nav" id="banner-nav" aria-label="{{nav_label}}" data-chrome-aria="primary">
        <a href="{{home_href}}" data-chrome="home" data-chrome-href="homeHref">{{home_label}}</a>
        <a href="{{courses_href}}" data-chrome="courses" data-chrome-href="coursesHref">{{courses_label}}</a>
        <a class="studies-top" href="{{studies_href}}">{{studies_label}}</a>
        <a href="{{school_href}}" data-chrome="school" data-chrome-href="schoolHref">{{school_label}}</a>
        <a href="{{submit_href}}" data-chrome="submit">{{submit_label}}</a>
        <details class="resources-menu">
          <summary data-chrome="resources">{{resources_label}}</summary>
          <div class="resources-panel">
            <a href="{{studies_href}}">{{studies_label}}</a>
            <a class="nav-dmd" href="{{dmd_href}}" data-chrome="dmd" data-chrome-href="dmdHref">{{dmd_label}}</a>
            <a class="nav-gospel" href="{{gospel_href}}" data-chrome="gospel">{{gospel_label}}</a>
            <a class="nav-cq" href="{{cq_href}}" data-chrome="cq">{{cq_label}}</a>
            <a class="nav-story" href="{{story_href}}" data-chrome="story">{{story_label}}</a>
          </div>
        </details>
      </nav>
      {{lang_switch}}
      <a class="give-button" href="https://www.pcgmission.org/give/" target="_blank" rel="noopener noreferrer">GIVE</a>
      <script>
        (function () {
          var bar = document.currentScript.parentElement;
          if (!bar || !bar.classList.contains("site-banner")) return;
          var sync = function () { bar.classList.toggle("is-shrunk", window.scrollY > 8); };
          sync();
          window.addEventListener("scroll", sync, { passive: true });
          var toggle = bar.querySelector(".nav-toggle");
          var nav = bar.querySelector(".banner-nav");
          if (!toggle || !nav) return;
          toggle.addEventListener("click", function () {
            var open = toggle.getAttribute("aria-expanded") === "true";
            toggle.setAttribute("aria-expanded", open ? "false" : "true");
            nav.classList.toggle("is-open", !open);
          });
          var resources = nav.querySelector(".resources-menu");
          var mobileResources = window.matchMedia("(max-width: 819px)");
          var syncResources = function () {
            if (!resources) return;
            resources.open = mobileResources.matches;
          };
          syncResources();
          if (mobileResources.addEventListener) mobileResources.addEventListener("change", syncResources);
        })();
      </script>
      <script src="/assets/js/lang-picker.js" defer></script>
    </header>
