#!/usr/bin/env python3
"""Build the static EN/ES/PT site from content/*.json and src/partials.

Usage (from the repository root):
  python3 scripts/build.py
  python3 scripts/build.py --check

--check exits 1 when a generated file would change. It does not write.
"""

import argparse
import html
import json
import math
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from church_gateways import render_church_gateways  # noqa: E402
from minister_studies import render as render_minister_studies  # noqa: E402
from minister_studies import study_routes as minister_study_routes  # noqa: E402
from minister_studies import _step_count, _step_outline  # noqa: E402
from minister_copy import bundle as minister_bundle  # noqa: E402
from course_pack import overview_strings  # noqa: E402
from catalog_extra import (  # noqa: E402
    CODES as CATALOG_CODES,
    EXTRA as CATALOG_EXTRA,
    SAME_OK as CATALOG_SAME_OK,
    catalog_lines,
)
from languages import (  # noqa: E402
    CHURCH,
    FONT,
    HOME_DESC,
    PATH_LABEL,
    LANG_LIST,
    LESSON_BACK,
    LESSON_NOTE,
    OPEN_COURSE,
    LOCALES,
    MENU_CODES,
    NAMES,
    NEW_CODES,
    RTL_CODES,
    SEARCH,
    SEMESTER_CODES,
)
PARTIALS = ROOT / "src" / "partials"
CONTENT = ROOT / "content"
LANGS = ("en", "es", "pt")
EDITION_LANGS = ("fil", "ceb", "vi", "id") + NEW_CODES
MENU_LANGS = MENU_CODES
SEMESTER_LANGS = SEMESTER_CODES
# Pages that exist as /fil/, /ceb/, /vi/ and /id/ editions. Other routes stay en/es/pt.
EDITION_ROUTES = {
    "",
    "disciples-making-disciples",
    "courses/missiology",
    "courses/missiology/group",
    "courses/orality",
    "courses/formation",
    "courses/acts",
    "courses/mentoring",
    "courses/practicum",
    "courses/level2",
    "courses/ethics",
    "courses/messenger",
    "apply",
    "start-a-mission-school",
    "start-a-mission-school/register",
    "start-a-mission-school/join",
}
# Labels the string tables leave in English, or that es/pt do not carry in a table.
FIXED_PHRASES = {
    "Explore": {
        "en": "Explore",
        "es": "Explorar",
        "pt": "Explorar",
        "fil": "Galugarin",
        "ceb": "Susiha",
        "vi": "Khám phá",
        "id": "Jelajahi",
    },
    "Missions": {"en": "Missions", "es": "Misiones", "pt": "Missões"},
    "Sign in": {"en": "Sign in", "es": "Entrar", "pt": "Entrar"},
}
ENGLISH_ONLY_ROUTES = {
    "resources/short-hand-gospel",
    "resources/gods-story",
    "ecq",
    "courses/missiology/semester",
    "verify",
}
# English pages that should link their locale editions in the body, not only in the hidden menu.
EDITION_LINK_ROUTES = {
    "courses/missiology",
    "courses/missiology/group",
    "start-a-mission-school/register",
    "start-a-mission-school/join",
}
MENU_NAMES = dict(NAMES)
MENU_HELP = {
    "en": "Choose your language",
    "es": "Elige tu idioma",
    "pt": "Escolha o seu idioma",
    "fil": "Piliin ang wika",
    "ceb": "Pilia ang pinulongan",
    "vi": "Chọn ngôn ngữ",
    "id": "Pilih bahasa",
}
MENU_WORD = {
    "en": "Language",
    "es": "Idioma",
    "pt": "Idioma",
    "fil": "Wika",
    "ceb": "Pinulongan",
    "vi": "Ngôn ngữ",
    "id": "Bahasa",
}
SITE_SUFFIX = {
    "en": "Pentecostal Theological Consortium",
    "es": "Pentecostal Theological Consortium",
    "pt": "Pentecostal Theological Consortium",
    "fil": "Pentecostal Theological Consortium",
    "ceb": "Pentecostal Theological Consortium",
    "vi": "Pentecostal Theological Consortium",
    "id": "Pentecostal Theological Consortium",
}
for _code in NEW_CODES:
    SITE_SUFFIX[_code] = "Pentecostal Theological Consortium"
ORIENTATION = "ocbeb795lqkazli"
ORIENTATION_TRACK = {
    "src": "/assets/orientation_pt.vtt",
    "srclang": "pt",
    "label": "Português",
}

LENGTH_OVERRIDE = {
    "practicum": {
        "en": "Overseas practicum",
        "es": "Práctica en el extranjero",
        "pt": "Estágio no exterior",
    },
    "level2": {"en": "Level 2 track", "es": "Vía de nivel 2", "pt": "Trilha de nível 2"},
}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_edition_tables():
    import importlib.util
    path = ROOT / "scripts" / "edition_tables.py"
    spec = importlib.util.spec_from_file_location("edition_tables", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.TABLES


def _is_copy(node):
    return (
        isinstance(node, dict)
        and isinstance(node.get("en"), str)
        and set(node) <= set(MENU_LANGS)
    )


def stamp_edition(node, lang, table, gaps):
    """Fill one language on every {en, es, pt} string. Empty English uses from_es."""
    strings = table["strings"]
    from_es = table.get("from_es") or {}
    if _is_copy(node):
        if lang in node and node[lang] != "" and str(node[lang]).strip():
            return
        src = node["en"]
        if src in strings:
            node[lang] = strings[src]
        elif src == "" and node.get("es") in from_es:
            node[lang] = from_es[node["es"]]
        elif src == "":
            node[lang] = ""
        else:
            gaps.append(src)
        return
    if isinstance(node, dict):
        for value in node.values():
            stamp_edition(value, lang, table, gaps)
    elif isinstance(node, list):
        for value in node:
            stamp_edition(value, lang, table, gaps)


def esc(value):
    return html.escape(value or "", quote=True)


GOSPEL_STYLE = '''<style>
article.gospel { max-width: 860px; }
.gospel-chooser {
  display: grid;
  grid-template-columns: 1fr;
  gap: 12px;
  margin: 18px 0 16px;
}
.gospel-card {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
  min-height: 100%;
  margin: 0;
  padding: 16px;
  border: 2px solid #E5E5EA;
  border-radius: 6px;
  background: #ffffff;
  color: #1D1D1F;
  cursor: pointer;
}
.gospel-card input {
  position: absolute;
  width: 1px;
  height: 1px;
  margin: -1px;
  padding: 0;
  overflow: hidden;
  clip: rect(0 0 0 0);
  border: 0;
}
.gospel-card-title {
  font-family: var(--font-heading);
  font-size: var(--size-h3);
  line-height: var(--leading-heading);
  color: #1D1D1F;
}
.gospel-card-line { color: #55555A; font-size: var(--size-body); line-height: var(--leading-body); }
.gospel-card:has(input:checked) {
  border-color: var(--brand);
  background: #F5F5F7;
  box-shadow: inset 4px 0 0 var(--brand);
}
.gospel-card:has(input:checked) .gospel-card-title { color: var(--brand-text); }
.gospel-card:focus-within {
  outline: 3px solid #1D1D1F;
  outline-offset: 3px;
}
.gospel-path-guide { display: none; }
.gospel:has(#pick-guide:checked) .gospel-path-guide { display: block; }
.gospel:has(#pick-guide:checked) .gospel-path-mission { display: none; }
.gospel-why {
  margin: 0 0 16px;
  padding: 16px 16px 4px;
  background: #ffffff;
  border: 1px solid #E5E5EA;
  border-top: 4px solid var(--brand);
  border-radius: 6px;
}
.gospel-why h2 { margin-top: 0; }
.gospel .actions { margin-top: 0; margin-bottom: 16px; }
.gospel-steps { display: grid; gap: 10px; }
.gospel-step {
  min-width: 0;
  border: 1px solid #E5E5EA;
  border-radius: 6px;
  background: #ffffff;
  color: #1D1D1F;
  scroll-margin-top: 120px;
}
.gospel-step[open] { border-color: var(--brand); }
.gospel-step > summary {
  display: flex;
  align-items: center;
  gap: 12px;
  min-height: 64px;
  padding: 12px 14px;
  cursor: pointer;
  list-style: none;
}
.gospel-step > summary::-webkit-details-marker { display: none; }
.gospel-step > summary::marker { content: ""; }
.gospel-step > summary h2 {
  flex: 1 1 auto;
  min-width: 0;
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 0;
  font-family: "Open Sans", "Helvetica Neue", Helvetica, Arial, sans-serif;
  font-size: var(--size-body);
  font-weight: 700;
  line-height: 1.35;
  color: #1D1D1F;
}
.gospel-name { min-width: 0; }
.gospel-num {
  flex: 0 0 auto;
  width: 2rem;
  height: 2rem;
  display: grid;
  place-items: center;
  border-radius: 999px;
  background: var(--brand);
  color: #ffffff;
  font-size: 1rem;
  font-weight: 700;
  line-height: 1;
}
.gospel-step > summary::after {
  content: "";
  flex: 0 0 auto;
  width: 10px;
  height: 10px;
  margin-right: 2px;
  border-right: 2px solid currentColor;
  border-bottom: 2px solid currentColor;
  transform: translateY(-2px) rotate(45deg);
}
.gospel-step[open] > summary { border-bottom: 1px solid #E5E5EA; }
.gospel-step[open] > summary::after { transform: translateY(2px) rotate(225deg); }
.gospel-step > summary:focus-visible {
  outline: 3px solid #1D1D1F;
  outline-offset: 3px;
}
.gospel-step-body { padding: 4px 16px 16px; }
.gospel .gospel-pause { margin: 12px 0 0; }
.gospel .gospel-pause + .gospel-pause { margin-top: 4px; }
.gospel-fill { font-weight: 700; text-decoration: underline; text-underline-offset: 3px; }
.gospel-note {
  margin: 12px 0 0;
  padding: 12px 14px;
  background: #F5F5F7;
  border-left: 4px solid var(--brand-text);
}
.gospel .gospel-note p { margin: 0; }
.gospel .gospel-note .gospel-say-label { margin: 0 0 6px; }
.gospel-path-title { margin-top: 0; }
.gospel .gospel-publisher { margin-top: var(--space-block); }
@media (min-width: 820px) {
  .gospel-chooser { grid-template-columns: 1fr 1fr; align-items: stretch; }
}
</style>
'''

GOSPEL_SCRIPT = '''<script>
(function () {
  function bind(root) {
    var cards = Array.prototype.slice.call(root.querySelectorAll("details.gospel-step"));
    var summaries = cards.map(function (card) { return card.querySelector("summary"); });
    cards.forEach(function (card) {
      var summary = card.querySelector("summary");
      function sync() {
        summary.setAttribute("aria-expanded", card.open ? "true" : "false");
      }
      sync();
      card.addEventListener("toggle", function () {
        if (card.open) {
          cards.forEach(function (other) {
            if (other !== card && other.open) other.open = false;
          });
        }
        sync();
      });
    });
    summaries.forEach(function (summary, index) {
      summary.addEventListener("keydown", function (event) {
        var next = -1;
        if (event.key === "ArrowDown") next = (index + 1) % summaries.length;
        else if (event.key === "ArrowUp") next = (index - 1 + summaries.length) % summaries.length;
        else if (event.key === "Home") next = 0;
        else if (event.key === "End") next = summaries.length - 1;
        else return;
        event.preventDefault();
        summaries[next].focus();
      });
    });
  }
  document.querySelectorAll("[data-steps]").forEach(bind);
})();
</script>
'''


def fill(template, mapping):
    def replace(match):
        key = match.group(1)
        if key not in mapping:
            raise KeyError(key)
        return mapping[key]

    return re.sub(r"\{\{([a-z0-9_]+)\}\}", replace, template)


def prefix(lang):
    return "" if lang == "en" else f"/{lang}"


def href_for(lang, route):
    """Public link with a trailing slash. route has no leading or trailing slash."""
    base = prefix(lang)
    if not route:
        return base + "/" if base else "/"
    return f"{base}/{route}/"


def canonical_for(site, lang, route):
    base = prefix(lang)
    if not route:
        return site["host"] + (base or "") + ("/" if not base else "")
    return site["host"] + base + "/" + route


def file_size(href):
    if not href or not href.startswith("/assets/"):
        return ""
    path = ROOT / href.lstrip("/")
    if not path.is_file():
        raise SystemExit(f"missing asset {href}")
    size = path.stat().st_size
    if size < 1024 * 1024:
        return f"{max(1, round(size / 1024))} KB"
    mb = size / (1024 * 1024)
    return f"{mb:.0f} MB" if mb >= 10 else f"{mb:.1f} MB"


def external(href):
    return href.startswith("http://") or href.startswith("https://")


def anchor_attrs(href):
    if external(href) or href.lower().endswith(".pdf"):
        return ' target="_blank" rel="noopener noreferrer"'
    return ""


def link_phrase(raw, phrase, href):
    if not phrase or phrase not in raw:
        raise SystemExit(f"link phrase not in text: {phrase!r}")
    before, after = raw.split(phrase, 1)
    return (
        f'{esc(before)}<a href="{esc(href)}"{anchor_attrs(href)}>{esc(phrase)}</a>{esc(after)}'
    )


class Site:
    def __init__(self, check):
        self.check = check
        self.errors = []
        self.site = load_json(CONTENT / "site.json")
        self.pages = load_json(CONTENT / "pages.json")
        meta_file = load_json(CONTENT / "meta.json")
        self.meta = meta_file["routes"]
        self.meta_titles = meta_file.get("titles") or {}
        self.lastmod = load_json(CONTENT / "lastmod.json")
        self.courses = []
        for path in sorted((CONTENT / "courses").glob("*.json")):
            self.courses.append(load_json(path))
        self.courses.sort(key=lambda course: (course["provider"], course["order"]))
        self.head = (PARTIALS / "head.tpl").read_text(encoding="utf-8")
        self.banner_t = (PARTIALS / "banner.tpl").read_text(encoding="utf-8")
        self.banner_home_t = (PARTIALS / "banner-home.tpl").read_text(encoding="utf-8")
        self.footer_t = (PARTIALS / "footer.tpl").read_text(encoding="utf-8")
        self.footer_home_t = (PARTIALS / "footer-home.tpl").read_text(encoding="utf-8")
        self.official_bar_t = (PARTIALS / "official-bar.tpl").read_text(encoding="utf-8")
        self.lockup_t = (PARTIALS / "pcg-lockup.tpl").read_text(encoding="utf-8").strip()
        self.hero_affiliation_t = (PARTIALS / "hero-affiliation.tpl").read_text(encoding="utf-8")
        self.week_t = (PARTIALS / "week.tpl").read_text(encoding="utf-8")
        self.ui = self.site["ui"]
        self.edition_tables = load_edition_tables()
        self.site["locale"].update(LOCALES)
        en_title = self.site["homeSeo"]["title"]["en"]
        en_h1 = self.site["homeSeo"]["h1"]["en"]
        for code in NEW_CODES:
            self.site["homeSeo"]["title"][code] = en_title
            self.site["homeSeo"]["h1"][code] = en_h1
            self.site["homeSeo"]["description"][code] = HOME_DESC[code]
        gaps = []
        for lang in EDITION_LANGS:
            strings = self.edition_tables[lang]["strings"]
            for key, value in overview_strings(lang).items():
                strings.setdefault(key, value)
            stamp_edition(self.site, lang, self.edition_tables[lang], gaps)
            for course in self.courses:
                stamp_edition(course, lang, self.edition_tables[lang], gaps)
        if gaps:
            unique = list(dict.fromkeys(gaps))
            raise SystemExit("edition copy missing:\n" + "\n".join(unique))

    def visit_note(self, lang):
        """Edition pages ask for a visit. They do not offer coaching."""
        visit = self.edition_tables[lang]["visit"]
        training = self.published_href(lang, "courses/missiology")
        return (
            f'<p>{esc(visit["before"])}'
            f'<a href="{esc(training)}">{esc(visit["here"])}</a>'
            f'{esc(visit["after"])}</p>'
        )

    def langs_for(self, route):
        if route in EDITION_ROUTES:
            return MENU_LANGS
        if route in ENGLISH_ONLY_ROUTES:
            return ("en",)
        return LANGS

    def published_href(self, lang, route):
        """Link to the translation when it exists. Otherwise the English page, which does exist."""
        if lang in self.langs_for(route):
            return href_for(lang, route)
        return href_for("en", route)

    def catalog_phrase(self, lang, english):
        """A catalog or shell line. The shared list is one English page until?lang= is set."""
        if lang == "en":
            return english
        extra = CATALOG_EXTRA.get(english, {}).get(lang)
        if extra:
            return extra
        if english in ("6 weeks", "16 weeks"):
            eleven = self.phrase(lang, "11 weeks")
            number = "6" if english == "6 weeks" else "16"
            if eleven and "11" in eleven:
                return eleven.replace("11", number, 1)
        return self.phrase(lang, english)

    def course_link(self, lang, href):
        """Keep a course link in the visitor's language. English pages stay unprefixed."""
        if lang == "en" or not href.startswith("/"):
            return href
        path, _, query = href.partition("?")
        if f"lang={lang}" in query.split("&") or path.startswith(f"/{lang}/"):
            return href
        route = path.strip("/")
        if route == "courses":
            return self.catalog_href(lang)
        if lang in self.langs_for(route):
            return href_for(lang, route)
        base = path if path.endswith("/") else path + "/"
        if query:
            return f"{base}?{query}&lang={lang}"
        return f"{base}?lang={lang}"

    def localize_course_links(self, text, lang):
        if lang == "en":
            return text

        def repl(match):
            return f'href="{self.course_link(lang, match.group(1))}"'

        return re.sub(r'href="(/(?:courses|apply)[^"]*)"', repl, text)

    def catalog_href(self, lang):
        """Spanish and Portuguese have a catalog. Every other language keeps the choice on the English catalog."""
        if lang in LANGS:
            return href_for(lang, "courses")
        return f"/courses/?lang={lang}"

    def phrase(self, lang, english, ui_key=None):
        table = self.edition_tables.get(lang, {}).get("strings", {})
        translated = table.get(english)
        if translated and translated != english:
            return translated
        node = self.ui.get(ui_key) if ui_key else None
        if isinstance(node, dict) and node.get(lang):
            return node[lang]
        fixed = FIXED_PHRASES.get(english, {}).get(lang)
        if fixed:
            return fixed
        if translated:
            return translated
        if isinstance(node, dict) and node.get("en"):
            return node["en"]
        return english

    def english_names(self, text, lang):
        """Keep PTC, PCG Global Missions, and Pentecostal Church of God in English."""
        local = CHURCH.get(lang)
        if local and local != "Pentecostal Church of God":
            text = text.replace(local, "Pentecostal Church of God")
        return text

    def semester_href(self, lang, query=False):
        """Edition languages, and the semester menu, open the shared page in that language."""
        if query or lang in EDITION_LANGS:
            return f"/courses/missiology/semester/?lang={lang}"
        return "/courses/missiology/semester/"

    def emit(self, rel, text):
        if not text.endswith("\n"):
            text += "\n"
        path = ROOT / rel
        if self.check:
            current = path.read_text(encoding="utf-8") if path.exists() else None
            if current != text:
                self.errors.append(rel)
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def t(self, node, lang):
        if isinstance(node, dict) and lang in node:
            return node[lang]
        return node

    def provider_name(self, provider, lang):
        if provider == "moe":
            key = "moeName"
        elif provider == "ptc":
            key = "ptcName"
        else:
            key = "messengerName"
        return self.ui[key][lang]

    def menu_href(self, code, route):
        """A page without that language goes to its homepage, never a 404."""
        if route == "courses/missiology/semester":
            return self.semester_href(code, query=True), f' data-header-lang="{code}"'
        if route == "courses":
            return self.catalog_href(code), ""
        if code in self.langs_for(route):
            return href_for(code, route), ""
        return href_for(code, ""), ""

    def menu_item(self, code, lang, route):
        href, extra = self.menu_href(code, route)
        current = ' aria-current="true"' if code == lang else ""
        tribal = code in ("nv", "cro", "lkt")
        tribal_attr = ' data-tribal="true"' if tribal else ""
        alias = {
            "nv": "dine bizaad navajo",
            "cro": "apsaalooke crow",
            "lkt": "lakhotiyapi lakota",
        }.get(code, "")
        alias_attr = f' data-search="{alias}"' if alias else ""
        return (
            f'<li><a href="{href}" hreflang="{code}" lang="{code}"{extra}{tribal_attr}{alias_attr}{current}>'
            f"{esc(MENU_NAMES[code])}</a></li>"
        )

    def menu_codes(self):
        """English, then Native American Ministries, then the other languages."""
        tribal = ("nv", "cro", "lkt")
        return ("en",) + tribal + tuple(code for code in MENU_LANGS if code not in ("en",) + tribal)

    def lang_links(self, lang, route, english_only=False):
        """Language names. A page without that language goes to its homepage, never a 404."""
        del english_only  # the menu follows langs_for, including the semester query pages
        globe = (
            '<svg class="lang-globe" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
            '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/>'
            '<ellipse cx="12" cy="12" rx="4.2" ry="9" fill="none" stroke="currentColor" stroke-width="1.8"/>'
            '<path d="M3 12h18M4.6 8.1h14.8M4.6 15.9h14.8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'
            "</svg>"
        )
        items = []
        for code in self.menu_codes():
            if code == "nv":
                items.append(
                    '<li class="lang-group" role="presentation"><span>Native American Ministries</span></li>'
                )
            items.append(self.menu_item(code, lang, route))
        word = MENU_WORD.get(lang) or LANG_LIST.get(lang, "Language")
        help_text = MENU_HELP.get(lang) or LANG_LIST.get(lang, "Languages")
        from tribal import feedback

        return (
            '<div class="lang-picker">'
            '<button type="button" class="lang-picker-button" aria-expanded="false" aria-controls="lang-menu">'
            f"{globe}"
            f'<span class="lang-picker-sr">{esc(word)}: </span>'
            f'<span class="lang-current">{esc(MENU_NAMES[lang])}</span>'
            "</button>"
            '<div class="lang-menu" id="lang-menu" hidden>'
            f'<p class="lang-menu-help" id="lang-menu-help">{esc(help_text)}</p>'
            f'<input class="lang-search" type="search" autocomplete="off" aria-label="{esc(SEARCH.get(lang, "Search languages"))}">'
            f'<ul aria-labelledby="lang-menu-help">{"".join(items)}</ul>'
            f'<p class="lang-tribal-note">{esc(feedback(lang))}</p>'
            "</div></div>"
        )

    def flame_src(self, lang, home):
        if home and lang == "en":
            return "assets/pcg-flame-96.webp"
        return "/assets/pcg-flame-96.webp"

    def banner(self, lang, route, home=False, english_only=False):
        mapping = {
            "home_href": self.published_href(lang, ""),
            "name": esc(self.ui["bannerName"][lang]),
            "flame_src": self.flame_src(lang, home),
            "flame_alt": esc(self.ui["flameAlt"][lang]),
            "nav_label": esc(self.ui["navLabel"][lang]),
            "courses_href": self.catalog_href(lang),
            "courses_label": esc(self.ui["courses"][lang]),
            "studies_href": "/minister-studies/" if lang == "en" else f"/minister-studies/?lang={lang}",
            "studies_label": esc(minister_bundle(lang)["series"]),
            "explore_label": esc(self.phrase(lang, "Explore")),
            "school_href": self.published_href(lang, "start-a-mission-school"),
            "school_label": esc(self.ui["startSchool"][lang]),
            "submit_href": self.published_href(lang, "submit"),
            "submit_label": esc(self.ui["submit"][lang]),
            "home_label": esc(self.ui["home"][lang]),
            "pcg_url": esc(self.site["pcgUrl"]),
            "pcg_label": esc(self.ui["pcg"][lang]),
            "resources_label": esc(self.ui["resources"][lang]),
            "gospel_label": esc(self.ui["gospelMenu"][lang]),
            "gospel_href": "/resources/short-hand-gospel/",
            "cq_label": esc(self.ui["cqMenu"][lang]),
            "cq_href": "/ecq/",
            "story_label": esc(self.ui["storyMenu"][lang]),
            "story_href": "/resources/gods-story/",
            "dmd_label": esc(self.ui["dmdMenu"][lang]),
            "dmd_href": self.published_href(lang, "disciples-making-disciples"),
            "lang_switch": self.lang_links(lang, route, english_only=english_only),
        }
        template = self.banner_home_t if home else self.banner_t
        return fill(template, mapping).rstrip("\n")

    def indented(self, block, indent):
        return "\n".join(indent + line if line else line for line in block.split("\n"))

    def official_bar(self, lang, indent=""):
        """Shared PCG bar. This site is PTC, so that link is current."""
        block = fill(
            self.official_bar_t,
            {
                "pcg_lockup": self.lockup_t,
                "us_home_url": esc(self.site["usHomeUrl"]),
                "global_missions_url": esc(self.site["globalMissionsUrl"]),
                "ptc_url": href_for(lang, ""),
                "portal_sign_in_url": esc(self.site["portalSignInUrl"]),
                "missions_full": esc(self.phrase(lang, "Global Missions", "globalMissions")),
                "missions_short": esc(self.phrase(lang, "Missions")),
                "sign_in_full": esc(self.phrase(lang, "Portal sign-in", "portalSignIn")),
                "sign_in_short": esc(self.phrase(lang, "Sign in")),
                "official_label": esc(self.catalog_phrase(lang, "Official PCG sites")),
            },
        ).rstrip("\n")
        return self.indented(block, indent) if indent else block

    def hero_affiliation(self, lang):
        name = CHURCH.get(lang, "Pentecostal Church of God")
        sentence = self.ui["schoolOf"][lang]
        if sentence.count(name) != 1:
            raise SystemExit(f"schoolOf[{lang}] must contain {name} once")
        before, after = sentence.split(name, 1)
        return fill(
            self.hero_affiliation_t,
            {
                "before": esc(before),
                "after": esc(after),
                "church": esc(name),
                "us_home_url": esc(self.site["usHomeUrl"]),
            },
        ).strip()

    def install_official_bar(self, text, lang, anchor_pattern, where):
        text = re.sub(
            r"[ \t]*<nav class=\"official-bar\"[^>]*>.*?</nav>\n?",
            "",
            text,
            count=1,
            flags=re.S,
        )
        match = re.search(anchor_pattern, text, flags=re.M)
        if not match:
            raise SystemExit(f"{where}: official bar anchor missing")
        bar = self.official_bar(lang, match.group(1))
        return text[: match.start()] + bar + "\n" + text[match.start() :]

    def install_hero_affiliation(self, text, lang, where):
        text = re.sub(
            r"\n[ \t]*<p class=\"hero-affiliation\">.*?</p>",
            "",
            text,
            count=1,
            flags=re.S,
        )
        match = re.search(r"([ \t]*)<div class=\"hero-end\"></div>", text)
        if not match:
            match = re.search(r"([ \t]*)<div class=\"hero-actions\">.*?</div>", text, flags=re.S)
        if not match:
            raise SystemExit(f"{where}: hero actions missing")
        line = match.group(1) + self.hero_affiliation(lang)
        return text[: match.end()] + "\n" + line + text[match.end() :]

    def footer_lang_link(self, code, route):
        href, _extra = self.menu_href(code, route)
        return f'<a href="{esc(href)}" hreflang="{code}" lang="{code}">{esc(MENU_NAMES[code])}</a>'

    def footer_langs(self, lang, route):
        tribal = ("nv", "cro", "lkt")
        english = self.footer_lang_link("en", route)
        native = "".join(self.footer_lang_link(code, route) for code in tribal)
        rest = "".join(
            self.footer_lang_link(code, route)
            for code in MENU_LANGS
            if code not in ("en",) + tribal
        )
        label = LANG_LIST.get(lang, "Languages")
        return (
            f'<nav class="footer-langs" aria-label="{esc(label)}" data-chrome-aria="langsLabel">'
            f"{english}"
            '<div class="footer-lang-set">'
            '<p class="footer-lang-group">Native American Ministries</p>'
            f"{native}</div>{rest}</nav>"
        )

    def footer(self, lang, home=False, route=""):
        note_key = "homeFooterNote" if home else "courseFooterNote"
        label_key = "homeFooterLabel" if home else "courseFooterLabel"
        template = self.footer_home_t if home else self.footer_t
        block = fill(
            template,
            {
                "note": esc(self.ui[note_key][lang]),
                "label": esc(self.ui[label_key][lang]),
                "world_missions_url": esc(self.site["worldMissionsUrl"]),
                "pcg_mission_app_url": esc(self.site["pcgMissionAppUrl"]),
                "pcg_url": esc(self.site["pcgUrl"]),
                "pcg": esc(self.ui["pcg"][lang]),
                "pcg_mission_app": esc(self.ui["pcgMissionApp"][lang]),
                "courses_href": self.catalog_href(lang),
                "courses_label": esc(self.ui["courses"][lang]),
                "school_href": self.published_href(lang, "start-a-mission-school"),
                "school_label": esc(self.ui["startSchool"][lang]),
                "dmd_href": self.published_href(lang, "disciples-making-disciples"),
                "dmd_label": esc(self.ui["dmdMenu"][lang]),
                "cq_href": self.published_href(lang, "ecq"),
                "cq_label": esc(self.ui["cqMenu"][lang]),
                "story_href": self.published_href(lang, "resources/gods-story"),
                "story_label": esc(self.ui["storyMenu"][lang]),
                "submit_href": self.published_href(lang, "submit"),
                "submit_label": esc(self.ui["submit"][lang]),
                "official_sites": esc(self.ui["officialSites"][lang]),
                "us_home_url": esc(self.site["usHomeUrl"]),
                "us_home": esc(self.ui["usHome"][lang]),
                "global_missions_url": esc(self.site["globalMissionsUrl"]),
                "global_missions": esc(self.ui["globalMissions"][lang]),
                "official_label": esc(self.catalog_phrase(lang, "Official PCG sites")),
            },
        ).rstrip("\n")
        if home and lang == "en":
            block = block.replace("        </footer>", self.discovery_nav() + "\n </footer>", 1)
        return block.replace("</footer>", self.footer_langs(lang, "" if home else route) + "\n</footer>", 1)

    def application_gate(self, lang):
        """PTC's own application. Not a missionary application."""
        return (
            f'<div class="actions">\n'
            f'  <a class="button" href="{self.published_href(lang, "apply")}">{esc(self.ui["applyToPtc"][lang])}</a>\n'
            f'</div>'
        )

    def hreflang(self, route, english_only=False):
        if english_only or route in ENGLISH_ONLY_ROUTES:
            url = canonical_for(self.site, "en", route)
            if route == "courses/missiology/semester":
                return self.semester_hreflang()
            return (
                f'<link rel="alternate" hreflang="en" href="{url}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{url}">'
            )
        lines = []
        for lang in self.langs_for(route):
            lines.append(
                f'<link rel="alternate" hreflang="{lang}" href="{canonical_for(self.site, lang, route)}">'
            )
        lines.append(
            f'<link rel="alternate" hreflang="x-default" href="{canonical_for(self.site, "en", route)}">'
        )
        return "\n".join(lines)

    def semester_hreflang(self):
        base = canonical_for(self.site, "en", "courses/missiology/semester")
        lines = [f'<link rel="alternate" hreflang="en" href="{base}">']
        for lang in SEMESTER_LANGS:
            if lang == "en":
                continue
            lines.append(
                f'<link rel="alternate" hreflang="{lang}" href="{base}?lang={lang}">'
            )
        lines.append(f'<link rel="alternate" hreflang="x-default" href="{base}">')
        return "\n".join(lines)

    def home_hreflang_tags(self):
        lines = [
            f'<link rel="alternate" hreflang="{lang}" href="{canonical_for(self.site, lang, "")}">'
            for lang in MENU_LANGS
        ]
        lines.append(
            f'<link rel="alternate" hreflang="x-default" href="{canonical_for(self.site, "en", "")}">'
        )
        return "".join(lines)

    def org_and_website(self):
        """One organization, named exactly as the site already states it."""
        host = self.site["host"]
        name = self.site["name"]["en"]
        alternate = []
        for item in (
            "PTC",
            "PTC Online",
            "ptconline",
            "Pentecostal Theological Consortium",
        ):
            if item not in alternate:
                alternate.append(item)
        org = {
            "@type": ["Organization", "EducationalOrganization"],
            "@id": host + "/#organization",
            "name": name,
            "alternateName": alternate,
            "url": host + "/",
            "logo": host + "/assets/pcg-flame.png",
            "parentOrganization": {
                "@type": "Organization",
                "@id": "https://www.pcgmission.org/#organization",
                "name": "Pentecostal Church of God Global Missions",
                "url": "https://www.pcgmission.org/",
            },
        }
        website = {
            "@type": "WebSite",
            "@id": host + "/#website",
            "name": name,
            "alternateName": ["PTC Online", "PTC", "ptconline"],
            "url": host + "/",
            "publisher": {"@id": host + "/#organization"},
            "inLanguage": list(MENU_LANGS),
        }
        return org, website

    def identity_script(self):
        org, website = self.org_and_website()
        data = {"@context": "https://schema.org", "@graph": [org, website]}
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

    def ensure_identity(self, text):
        if '"@type": "WebSite"' in text:
            return text
        return text.replace("</head>", self.identity_script() + "\n</head>", 1)

    def head_title(self, lang, route, title):
        custom = self.meta_titles.get(route, {}).get(lang)
        if custom:
            return custom
        suffix = SITE_SUFFIX[lang]
        if title.endswith(suffix):
            return title
        return f"{title} | {suffix}"

    def jsonld(self, kind, lang, route, title, description, extra=None):
        url = canonical_for(self.site, lang, route)
        org, website = self.org_and_website()
        seo_title = self.head_title(lang, route, title)
        seo_desc = self.meta_description(lang, route, description)
        if kind == "course":
            page = dict(extra)
            page.pop("@context", None)
            graph = [org, website, page]
        else:
            graph = [
                org,
                website,
                {
                    "@type": "WebPage",
                    "@id": url + "#webpage",
                    "url": url,
                    "name": seo_title,
                    "description": seo_desc,
                    "inLanguage": lang,
                    "isPartOf": {"@id": self.site["host"] + "/#website"},
                    "publisher": {"@id": self.site["host"] + "/#organization"},
                },
            ]
        data = {"@context": "https://schema.org", "@graph": graph}
        out = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
        crumbs = self.breadcrumbs(lang, route, title)
        if crumbs:
            out += '\n<script type="application/ld+json">' + json.dumps(crumbs, ensure_ascii=False) + "</script>"
        return out

    def breadcrumbs(self, lang, route, title):
        """BreadcrumbList for every page below the home page."""
        if not route:
            return None
        if route in ("resources/short-hand-gospel", "resources/gods-story"):
            trail = [
                (self.ui["home"][lang], canonical_for(self.site, "en", "")),
                (title, canonical_for(self.site, "en", route)),
            ]
            return {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i, "name": name, "item": url}
                    for i, (name, url) in enumerate(trail, 1)
                ],
            }
        trail = [(self.ui["home"][lang], canonical_for(self.site, lang if lang in self.langs_for("") else "en", ""))]
        parts = route.split("/")
        for i in range(1, len(parts)):
            parent = "/".join(parts[:i])
            label = self.ui["courses"][lang] if parent == "courses" else self.ui["about"][lang] if parent == "about" else parent
            parent_lang = lang if lang in self.langs_for(parent) else "en"
            trail.append((label, canonical_for(self.site, parent_lang, parent)))
        trail.append((title, canonical_for(self.site, lang, route)))
        return {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": name, "item": url}
                for i, (name, url) in enumerate(trail, 1)
            ],
        }

    def meta_description(self, lang, route, description):
        """Search snippet for the head tags. Visible text keeps the full description."""
        return self.meta.get(route, {}).get(lang) or description

    def search_blurb(self, lead, extra):
        """Join two existing sentences when they fit a search snippet."""
        both = f"{lead} {extra}".strip()
        if len(both) <= 160:
            return both
        return lead

    def edition_nav(self, lang, route):
        """Visible links to locale pages the language menu keeps hidden until clicked."""
        if lang != "en" or route not in EDITION_LINK_ROUTES:
            return ""
        others = [code for code in ("es", "pt", "fil", "ceb", "vi", "id") if code in self.langs_for(route)]
        if not others:
            return ""
        parts = [
            f'<a href="{href_for(code, route)}" hreflang="{code}" lang="{code}">{esc(MENU_NAMES[code])}</a>'
            for code in others
        ]
        return f'<nav class="edition-links" aria-label="Other languages"><p>{" · ".join(parts)}</p></nav>'

    def discovery_nav(self):
        """Crawlable links to the locale pages Search Console has not seen."""
        links = [
            ('/vi/courses/missiology/', "vi", "Missiology về các nhóm người chưa được tiếp cận"),
            ('/vi/courses/missiology/group/', "vi", "Bắt đầu trường hoặc nhóm riêng với một giáo viên"),
            ('/es/start-a-mission-school/register/', "es", "Empiece su escuela de misión"),
            ('/ceb/start-a-mission-school/join/', "ceb", "Apil sa inyong eskwelahan"),
        ]
        items = "\n".join(
            f'            <a href="{href}" hreflang="{code}" lang="{code}">{esc(label)}</a>'
            for href, code, label in links
        )
        return (
            '          <nav class="footer-links" aria-label="Other languages">\n'
            f"{items}\n"
            "          </nav>"
        )

    def with_face(self, text, lang):
        face = FONT.get(lang)
        if face and f"fonts-{face}.css" not in text:
            text = text.replace(
                "</head>",
                f'<link rel="stylesheet" href="/assets/css/fonts-{face}.css">\n</head>',
                1,
            )
        if lang in RTL_CODES and 'href="/assets/css/rtl.css"' not in text:
            text = text.replace("</head>", '<link rel="stylesheet" href="/assets/css/rtl.css">\n</head>', 1)
        return text

    def install_lang_suggest(self, text):
        """Suggestion bar assets. The bar itself is added in the browser, never as page text."""
        if 'href="/assets/css/lang-suggest.css"' not in text:
            text = text.replace(
                "</head>",
                '<link rel="stylesheet" href="/assets/css/lang-suggest.css">\n</head>',
                1,
            )
        if 'src="/assets/js/lang-suggest.js"' not in text:
            text = text.replace(
                "</body>",
                '<script src="/assets/js/lang-hold.js"></script>\n<script src="/assets/js/lang-suggest.js"></script>\n</body>',
                1,
            )
        elif 'src="/assets/js/lang-hold.js"' not in text:
            text = text.replace(
                '<script src="/assets/js/lang-suggest.js"></script>',
                '<script src="/assets/js/lang-hold.js"></script>\n<script src="/assets/js/lang-suggest.js"></script>',
                1,
            )
        return text

    def document(self, lang, route, title, description, body, jsonld, main_class, english_only=False, og_image=None, og_alt=None, extra_css=""):
        full_title = self.head_title(lang, route, title)
        description = self.meta_description(lang, route, description)
        head = fill(
            self.head,
            {
                "title": esc(full_title),
                "description": esc(description),
                "canonical": canonical_for(self.site, lang, route),
                "og_image": og_image or self.site["ogImage"],
                "og_alt": esc(og_alt if og_alt else self.site["ogAlt"][lang]),
                "og_locale": self.site["locale"][lang],
                "hreflang": self.hreflang(route, english_only=english_only),
                "jsonld": jsonld,
            },
        )
        if extra_css:
            head += f'\n<link rel="stylesheet" href="{esc(extra_css)}">'
        face = FONT.get(lang)
        if face:
            head += f'\n<link rel="stylesheet" href="/assets/css/fonts-{face}.css">'
        if lang in RTL_CODES:
            head += '\n<link rel="stylesheet" href="/assets/css/rtl.css">'
        rtl = ' dir="rtl"' if lang in RTL_CODES else ""
        return self.install_lang_suggest(
            f'<!doctype html>\n<html lang="{lang}"{rtl}>\n<head>\n{head}\n</head>\n<body>\n'
            f'<a class="skip-link" href="#main" data-chrome="skip">{esc(self.ui["skip"][lang])}</a>\n'
            f"{self.official_bar(lang, ' ')}\n"
            f"{self.banner(lang, route, english_only=english_only)}\n"
            f'<main id="main" class="{main_class}">\n{body}\n</main>\n'
            f"{self.footer(lang, route=route)}\n</body>\n</html>\n"
        )

    def out_path(self, lang, route):
        parts = [] if lang == "en" else [lang]
        if route:
            parts.extend(route.split("/"))
        parts.append("index.html")
        return "/".join(parts)

    def label_for(self, item, lang, size):
        name = self.ui["labels"][item["kind"]][lang]
        extra = []
        fmt = item.get("format") or ""
        if fmt:
            extra.append(fmt)
        if size:
            extra.append(size)
        if extra:
            return f"{name} ({', '.join(extra)})"
        return name

    def block_anchor(self, block, index):
        if block["kind"] == "week":
            return f"week-{block['n']}"
        return f"section-{index}"

    def block_short(self, block, lang):
        if block["kind"] == "week":
            return f'{self.ui["week"][lang]} {block["n"]}'
        return block["title"][lang]

    def start_anchor(self, course):
        """Week 1 when the course has one; otherwise the first block."""
        for index, block in enumerate(course["blocks"]):
            if block["kind"] == "week" and block.get("n") == 1:
                return self.block_anchor(block, index)
        for index, block in enumerate(course["blocks"]):
            if block["kind"] == "week":
                return self.block_anchor(block, index)
        if course["blocks"]:
            return self.block_anchor(course["blocks"][0], 0)
        return ""

    def index_targets(self, course):
        targets = []
        for index, block in enumerate(course["blocks"]):
            anchor = self.block_anchor(block, index)
            for n, item in enumerate(block["items"]):
                targets.append({
                    "id": f"{anchor}-item-{n}",
                    "item": item,
                    "block_index": index,
                    "href": item.get("href") or "",
                    "src": item.get("src") or "",
                    "anchor": anchor,
                })
        return targets

    def item_role(self, item):
        en = (item.get("title") or {}).get("en", "").lower()
        if item["kind"] == "discussion" or en.startswith("discussion"):
            return "discussion"
        if "workbook" in en:
            return "workbook"
        if any(word in en for word in ("stories", "story", "gospel")):
            return "stories"
        if "reading" in en:
            return "reading"
        if item["kind"] == "quiz":
            return "quiz"
        return "task"

    def is_textbook(self, target):
        href = target["href"]
        if not href.startswith("/assets/") or target["item"]["kind"] != "reading":
            return False
        en = target["item"]["title"]["en"].lower()
        if "textbook" in en:
            return True
        return href.endswith((
            "acts-of-the-holy-spirit.pdf",
            "following-jesus.pdf",
            "the-core.pdf",
            "the-assignment.pdf",
            "building-on-firm-foundations.pdf",
        ))

    def is_story(self, target):
        href = target["href"]
        return href.startswith("/assets/") and ("gospel" in href or "shorthand" in href)

    def is_watchable(self, target):
        return target["item"]["kind"] == "video" and bool(target["src"] or target["href"])

    def resolve_on_site(self, ref, targets):
        ref = str(ref).strip()
        if ref.startswith("#"):
            key = ref[1:]
            for target in targets:
                if target["id"] == key:
                    return target
            return {
                "id": key,
                "href": "",
                "src": "",
                "item": {"title": {"en": key, "es": key, "pt": key}, "kind": "note"},
                "block_index": -1,
            }
        for target in targets:
            if target["href"] == ref or target["src"] == ref:
                return target
        name = ref.rsplit("/", 1)[-1] or ref
        return {
            "id": "",
            "href": ref,
            "src": "",
            "item": {"title": {"en": name, "es": name, "pt": name}, "kind": "reading"},
            "block_index": -1,
        }

    def links_for(self, item, block_index, targets):
        """On-site readings or videos that belong with a Canvas cohort item.

        An item may set onSite (or siteHref) to a list of hrefs or #anchors.
        Otherwise readings and quizzes point at posted textbooks, workbook
        tasks at the workbook, story tasks at the gospel files, discussions
        at videos in the same week, and other tasks at a class recording in
        the same week.
        """
        explicit = item.get("onSite") or item.get("siteHref") or []
        if isinstance(explicit, str):
            explicit = [explicit]
        if explicit:
            return [self.resolve_on_site(ref, targets) for ref in explicit if str(ref).strip()]
        role = self.item_role(item)
        if role == "workbook":
            return [
                target for target in targets
                if target["item"]["kind"] == "workbook" and target["href"].startswith("/assets/")
            ]
        if role == "stories":
            return [target for target in targets if self.is_story(target)]
        if role in ("reading", "quiz"):
            books = [target for target in targets if self.is_textbook(target)]
            if books:
                return books
        if role == "discussion":
            videos = [
                target for target in targets
                if target["block_index"] == block_index
                and target["item"] is not item
                and self.is_watchable(target)
            ]
            if videos:
                return videos
        same = []
        for target in targets:
            if target["block_index"] != block_index or target["item"] is item:
                continue
            if self.is_watchable(target):
                same.append(target)
            elif role != "task" and target["href"].startswith("/assets/") and target["item"]["kind"] in ("reading", "workbook"):
                same.append(target)
        if role == "task":
            return [target for target in same if self.is_watchable(target)]
        return same

    def cohort_item_note(self, item, lang, links):
        label = self.ui["inCanvas"][lang]
        if self.item_role(item) == "discussion":
            action = f'{label}: {self.ui["discussWithCohort"][lang]}'
        else:
            action = f'{label}: {self.ui["submitWithCohort"][lang]}'
        anchors = []
        for target in links:
            titles = target["item"]["title"]
            title = titles.get(lang) or titles.get("en") or target.get("href") or ""
            if target.get("id"):
                href = f'#{target["id"]}'
                attrs = ""
            else:
                href = target.get("href") or target.get("src") or ""
                attrs = anchor_attrs(href) if href else ""
            if not href or not title:
                continue
            anchors.append(f'<a href="{esc(href)}"{attrs}>{esc(title)}</a>')
        if anchors:
            joined = ", ".join(anchors)
            return f'<p class="cohort-note">{esc(self.ui["onThisPage"][lang])}: {joined}. {esc(action)}</p>'
        if self.item_role(item) == "discussion":
            return f'<p class="cohort-note">{esc(action)}</p>'
        return f'<p class="cohort-note">{esc(action)} {esc(self.ui["notOnThisPage"][lang])}</p>'

    def render_item(self, item, lang, item_id, block_index, targets, skip_cohort_note=False):
        title = item["title"][lang]
        href = item.get("href") or ""
        src = item.get("src") or ""
        if src and ORIENTATION in src:
            tracks = list(item.get("tracks") or [])
            if not any(track["src"] == ORIENTATION_TRACK["src"] for track in tracks):
                tracks.append(ORIENTATION_TRACK)
        else:
            tracks = item.get("tracks") or []
        size = file_size(href) if href.startswith("/assets/") else ""
        label = self.label_for(item, lang, size)
        bits = [f"<strong>{esc(label)}:</strong> "]
        if item.get("status") == "unavailable":
            bits.append(f'<span class="unavailable">{esc(self.ui["unavailable"][lang])}</span>')
            body = f"<p>{''.join(bits)}</p>"
        elif src:
            # The track in the page's own language is shown by default.
            default_src = next((t["src"] for t in tracks if t["srclang"] == lang), None)
            track_html = "".join(
                f'<track kind="subtitles" src="{esc(track["src"])}" srclang="{esc(track["srclang"])}" label="{esc(track["label"])}"'
                + (" default" if track["src"] == default_src else "")
                + ">"
                for track in tracks
            )
            body = (
                f"<p>{''.join(bits)}{esc(title)}</p>"
                f'<video src="{esc(src)}" controls preload="none">{track_html}</video>'
            )
        elif href:
            bits.append(f'<a href="{esc(href)}"{anchor_attrs(href)}>{esc(title)}</a>')
            body = f"<p>{''.join(bits)}</p>"
        else:
            bits.append(esc(title))
            note = ""
            if item["kind"] in ("assignment", "discussion", "quiz") and not skip_cohort_note:
                note = "\n" + self.cohort_item_note(
                    item, lang, self.links_for(item, block_index, targets)
                )
            elif item["kind"] != "note":
                bits.append(f' <span class="where">{esc(self.ui["notPosted"][lang])}</span>')
            body = f"<p>{''.join(bits)}</p>{note}"
        text = (item.get("text") or {}).get(lang)
        if text:
            body += f'\n<p class="note-text">{esc(text)}</p>'
        return f'<li id="{esc(item_id)}">\n{body}\n</li>'

    def content_nav(self, course, lang):
        links = []
        for index, block in enumerate(course["blocks"]):
            anchor = self.block_anchor(block, index)
            links.append(f'<a href="#{anchor}">{esc(self.block_short(block, lang))}</a>')
        return (
            f'<nav class="week-nav" aria-label="{esc(self.ui["weekNav"][lang])}">'
            + "".join(links)
            + "</nav>"
        )

    def week_jump(self, course, lang, index):
        blocks = course["blocks"]
        parts = []
        if index > 0:
            anchor = self.block_anchor(blocks[index - 1], index - 1)
            short = self.block_short(blocks[index - 1], lang)
            parts.append(
                f'<a href="#{anchor}">{esc(self.ui["previous"][lang])}: {esc(short)}</a>'
            )
        if index + 1 < len(blocks):
            anchor = self.block_anchor(blocks[index + 1], index + 1)
            short = self.block_short(blocks[index + 1], lang)
            parts.append(
                f'<a href="#{anchor}">{esc(self.ui["next"][lang])}: {esc(short)}</a>'
            )
        if not parts:
            return ""
        return (
            f'<nav class="week-jump" aria-label="{esc(self.ui["weekJump"][lang])}">'
            + "".join(parts)
            + "</nav>"
        )

    def render_block(self, block, lang, index, course, targets):
        anchor = self.block_anchor(block, index)
        if block["kind"] == "week":
            word = self.ui["week"][lang]
            title = block["title"][lang]
            heading = f"{word} {block['n']}: {title}" if title else f"{word} {block['n']}"
            kicker = f'<p class="kicker">{esc(word)} {block["n"]}</p>'
        else:
            heading = block["title"][lang]
            kicker = ""
        jump = self.week_jump(course, lang, index)
        if block["items"]:
            items = "\n".join(
                self.render_item(
                    item,
                    lang,
                    f"{anchor}-item-{n}",
                    index,
                    targets,
                    course.get("id") == "missiology",
                )
                for n, item in enumerate(block["items"])
            )
            body = f'<ul class="resources">\n{items}\n</ul>'
        else:
            body = f'<p class="hint">{esc(self.ui["emptySection"][lang])}</p>'
        if jump:
            body += "\n" + jump
        return fill(
            self.week_t,
            {"anchor": anchor, "kicker": kicker, "heading": esc(heading), "body": body},
        )

    def canvas_target(self, course):
        """Cohort button URL, visible join code, and the existing Canvas course URL.

        canvasJoin may be a URL, a bare join code, or {"href", "code"}.
        A bare code becomes https://<canvas host>/enroll/<code>.
        When canvasJoin is empty, the button uses the course canvas URL.
        """
        course_href = (course.get("canvas") or "").strip()
        raw = course.get("canvasJoin")
        href = ""
        code = ""
        if isinstance(raw, dict):
            href = str(raw.get("href") or "").strip()
            code = str(raw.get("code") or "").strip()
        elif isinstance(raw, str):
            raw = raw.strip()
            if raw.startswith("http://") or raw.startswith("https://"):
                href = raw
            elif raw:
                code = raw
        if code and not href and course_href:
            parts = urlsplit(course_href)
            if parts.scheme and parts.netloc:
                href = f"{parts.scheme}://{parts.netloc}/enroll/{quote(code, safe='')}"
        return href or course_href, code, course_href

    def course_actions(self, course, lang):
        button, code, course_href = self.canvas_target(course)
        start = self.start_anchor(course)
        start_href = f"#{start}" if start else href_for(lang, "enroll")
        if course.get("id") == "missiology":
            start_href = self.semester_href(lang) + "#step-0"
        parts = [
            f'<a class="button" href="{esc(start_href)}">{esc(self.ui["startCourse"][lang])}</a>'
        ]
        if course.get("groupLink"):
            parts.append(
                f'<a class="button secondary" href="{href_for(lang, "courses/missiology/group")}">{esc(course["groupLink"][lang])}</a>'
            )
        if course.get("id") == "missiology":
            leader = self.published_href(lang, "start-a-mission-school/register")
            own = (
                '<div id="ways">'
                f'<p class="kicker">{esc(self.tx(course["pathsTitle"], lang))}</p>'
                f'<p><strong>{esc(self.tx(course["pathOwnTitle"], lang))}</strong></p>'
                f'<p>{esc(self.tx(course["pathOwn"], lang))}</p>'
                f'<div class="actions">\n    {parts[0]}\n  </div>'
                f'<p><strong>{esc(self.tx(course["groupLink"], lang))}</strong></p>'
                f'<p>{esc(self.tx(course["pathGroup"], lang))}</p>'
                f'<p>{esc(self.ui["leaderShares"][lang])}</p>'
                f'<div class="actions">\n    <a class="button" href="{esc(leader)}">{esc(self.ui["signUpLeader"][lang])}</a>\n  </div>'
                f'<p class="hint"><a href="{href_for(lang, "courses/missiology/group")}">{esc(self.ui["groupGuide"][lang])}</a></p>'
                "</div>"
            )
            return own + "\n  " + self.application_gate(lang)
        if button:
            parts.append(
                f'<a class="button secondary" href="{esc(button)}" target="_blank" rel="noopener noreferrer">{esc(self.ui["joinCohort"][lang])}</a>'
            )
        parts.append(
            f'<a class="button secondary" href="{self.published_href(lang, "enroll")}">{esc(self.ui["howEnroll"][lang])}</a>'
        )
        how = (
            f'{esc(self.ui["cohortHowBefore"][lang])}'
            f'<a href="{self.published_href(lang, "enroll")}">{esc(self.ui["moeName"][lang])}</a>'
            f'{esc(self.ui["cohortHowAfter"][lang])}'
        )
        if code:
            how += f' <span class="join-code">{esc(self.ui["joinCode"][lang])}: {esc(code)}</span>'
        if course_href:
            how += (
                f' <a href="{esc(course_href)}" target="_blank" rel="noopener noreferrer">{esc(self.ui["openCanvas"][lang])}</a>'
            )
        minimum = (
            f'{esc(self.ui["cohortMinimumBefore"][lang])}'
            f'<a href="{self.published_href(lang, "enroll")}">{esc(self.ui["interestList"][lang])}</a>'
            f'{esc(self.ui["cohortMinimumAfter"][lang])}'
        )
        return (
            self.application_gate(lang)
            + '\n  <div class="actions">\n    '
            + "\n    ".join(parts)
            + "\n </div>\n"
            + f'  <p class="hint cohort-how">{how}</p>\n'
            + f'  <p class="hint cohort-minimum">{minimum}</p>'
        )

    def course_schema(self, course, lang, route):
        url = canonical_for(self.site, lang, route)
        if course["provider"] == "moe":
            provider = "Mission One Eleven"
            provider_url = self.site["moeUrl"]
        elif course["provider"] == "ptc":
            provider = "Pentecostal Theological Consortium"
            provider_url = self.site["host"] + "/"
        else:
            provider = "Messenger College"
            provider_url = self.site["messengerUrl"]
        data = {
            "@context": "https://schema.org",
            "@type": "Course",
            "@id": url + "#course",
            "url": url,
            "name": course["title"][lang],
            "description": course["description"][lang],
            "inLanguage": "en",
            "provider": {"@type": "Organization", "name": provider, "url": provider_url},
            "publisher": {"@id": self.site["host"] + "/#organization"},
        }
        return self.jsonld("course", lang, route, course["title"][lang], course["description"][lang], data)

    def with_step_player(self, page, course_id, title, start_label="", continue_label=""):
        path = ROOT / "scripts" / "data" / "step-courses" / f"{course_id}.json"
        if not path.is_file():
            return page
        course = json.loads(path.read_text(encoding="utf-8"))
        total = 0
        units = []
        for unit in course.get("units") or []:
            chapters = []
            for chapter in unit.get("chapters") or []:
                buttons = []
                for activity in chapter.get("activities") or []:
                    disabled = "" if total == 0 else " disabled"
                    buttons.append(
                        f'<li><button type="button" data-step="{total}"{disabled}>'
                        f'<span class="step-name">{esc(activity.get("title") or "")}</span>'
                        f'<span class="step-state"><span class="step-sr"></span></span></button></li>'
                    )
                    total += 1
                chapters.append(
                    f'<li><h3>{esc(chapter.get("title") or "")}</h3><ol>{"".join(buttons)}</ol></li>'
                )
            units.append(f'<li><h2>{esc(unit.get("title") or "")}</h2><ol>{"".join(chapters)}</ol></li>')
        outline = '<ol class="step-units">' + "".join(units) + "</ol>"
        launch = ""
        if start_label:
            launch = (
                '<div class="course-launch">'
                f'<button type="button" class="button start-course" id="step-start" data-progress-key="ptc-step-player-v1" '
                f'data-course-id="{esc(course_id)}" data-continue="{esc(continue_label)}">{esc(start_label)}</button></div>'
            )
        shell = f'''
<div data-step-player data-course="{esc(course_id)}" data-src="/assets/data/step-courses/{esc(course_id)}.json" data-guide="/assets/data/step-guide.json">
{launch}
<div class="step-stage" id="step-stage" hidden>
<header class="step-bar">
<button type="button" id="step-exit">Exit</button>
<button type="button" class="step-outline-toggle" id="step-outline-toggle" aria-expanded="false"><span>Outline</span></button>
<strong>{esc(title)}</strong>
<span class="step-countline"><span data-progress-label>0%</span><span data-step-count>0/{total}</span></span>
<div class="step-progress" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-label="Course progress"><span class="step-progress-bar"></span></div>
</header>
<div class="step-workspace">
<aside class="step-side" id="step-outline"><p><button type="button" class="step-outline-close" id="step-outline-close">Close outline</button></p>{outline}</aside>
<div class="step-main">
<div class="step-read">
<div class="guide-row guide-compact">
<div class="step-avatar"><img src="/assets/brand/guide.svg" width="72" height="88" alt=""></div>
<div class="speech"><p class="step-guide-line" aria-live="polite"></p></div>
</div>
<div class="step-pane" id="step-pane"></div>
</div>
<footer class="step-footer"><button type="button" class="button secondary" id="step-back">Back</button><button type="button" class="button" id="step-primary">Complete &amp; continue</button></footer>
</div>
</div>
</div>
<div class="cert-screen" id="cert-screen" hidden>
<p class="cert-tools"><button type="button" id="cert-exit">Exit</button><button type="button" class="button" id="step-print-cert">Print</button><button type="button" class="button secondary" id="step-download-cert">Download PDF</button></p>
<label class="step-label" for="step-learner">Your name</label>
<input id="step-learner" autocomplete="name">
<div id="cert-sheet"></div>
</div>
</div>
<script src="/assets/js/cert-marks.js"></script>
<script src="/assets/js/qrcode.js"></script>
<script src="/assets/js/step-engine.js"></script>
<script src="/assets/js/step-player.js"></script>
'''
        if 'href="/assets/css/step-player.css"' not in page:
            page = page.replace(
                "</head>",
                '<link rel="stylesheet" href="/assets/css/step-player.css">\n</head>',
                1,
            )
        if 'src="/assets/js/course-start.js"' not in page:
            shell = '<script src="/assets/js/course-start.js"></script>\n' + shell
        if start_label:
            sub = page.find('<p class="dmd-hero-sub">')
            if sub >= 0:
                end = page.find("</p>", sub)
                if end >= 0:
                    page = page[: end + 4] + "\n" + launch + page[end + 4 :]
                elif "</h1>" in page:
                    page = page.replace("</h1>", "</h1>\n" + launch, 1)
            elif "</h1>" in page:
                page = page.replace("</h1>", "</h1>\n" + launch, 1)
            shell = shell.replace(launch, "", 1)
        return page.replace("</main>", shell + "\n</main>", 1)

    def course_launch(self, course, lang):
        if course.get("locked"):
            return ""
        if course["id"] == "missiology":
            href = self.semester_href(lang, query=lang not in ("en",)) + "#step-0"
            key = "ptc-step-player-v1"
        elif course["id"] in {"acts", "formation", "orality"}:
            href = "#section-0"
            key = "ptc-step-player-v1"
        else:
            href = "#section-0"
            key = ""
        start = self.ui["startCourseBtn"][lang]
        cont = self.ui["continueCourse"][lang]
        return (
            '<div class="course-launch">'
            f'<a class="button start-course" href="{esc(href)}" data-progress-key="{esc(key)}" '
            f'data-course-id="{esc(course["id"])}" '
            f'data-continue="{esc(cont)}">{esc(start)}</a>'
            "</div>"
        )

    def one_chance_line(self, course, lang):
        if course.get("provider") != "moe":
            return ""
        return f'\n  <p class="one-chance-line">{esc(self.ui["oneChanceLine"][lang])}</p>'

    def length_text(self, course, lang):
        if course["id"] in LENGTH_OVERRIDE:
            table = LENGTH_OVERRIDE[course["id"]]
            if lang in table:
                return table[lang]
            return self.phrase(lang, table["en"])
        if course.get("weeks"):
            return f'{course["weeks"]} {self.ui["weeks"][lang]}'
        return course["level"][lang]

    def render_course(self, course, lang):
        route = f"courses/{course['id']}"
        title = course["title"][lang]
        description = course["description"][lang]
        if course.get("locked"):
            body = f'''<header class="masthead">
  <p class="kicker">{esc(self.provider_name(course["provider"], lang))}</p>
  <h1>{esc(title)}</h1>
  <p class="teachers">{esc(course.get("teachers", ""))}</p>
  <p class="lead">{esc(description)}</p>
  <dl class="course-meta">
    <div><dt>{esc(self.ui["provider"][lang])}</dt><dd>{esc(self.provider_name(course["provider"], lang))}</dd></div>
    <div><dt>{esc(self.ui["level"][lang])}</dt><dd>{esc(course["level"][lang])}</dd></div>
    <div><dt>{esc(self.ui["language"][lang])}</dt><dd>{esc(course["teachingLanguage"][lang])}</dd></div>
  </dl>
  <div class="notice" role="note"><p>{esc(self.site["lockNotice"][lang])}</p></div>
  {self.application_gate(lang)}
  <div class="actions">
    <a class="button secondary" href="{esc(self.site["messengerApplyUrl"])}" target="_blank" rel="noopener noreferrer">{esc(self.ui["applyMessenger"][lang])}</a>
  </div>
</header>'''
        else:
            banner = ""
            if course["provider"] == "moe":
                banner = (
                    '<div class="banner">\n'
                    f"  {self.lockup_t}\n"
                    '  <img class="provider-logo" src="/assets/moe/MOE_logo_white_official.png" alt="Mission One Eleven">\n'
                    "</div>"
                )
            targets = self.index_targets(course)
            blocks = "\n".join(
                self.render_block(block, lang, index, course, targets)
                for index, block in enumerate(course["blocks"])
            )
            nav = self.content_nav(course, lang) if course["blocks"] else ""
            body = f'''{banner}
<header class="masthead">
  <p class="kicker">{esc(self.provider_name(course["provider"], lang))}</p>
  <h1>{esc(title)}</h1>
  <p class="lead">{esc(description)}</p>
  {self.course_launch(course, lang)}{self.one_chance_line(course, lang)}
  <dl class="course-meta">
    <div><dt>{esc(self.ui["provider"][lang])}</dt><dd>{esc(self.provider_name(course["provider"], lang))}</dd></div>
    <div><dt>{esc(self.ui["length"][lang])}</dt><dd>{esc(self.length_text(course, lang))}</dd></div>
    <div><dt>{esc(self.ui["language"][lang])}</dt><dd>{esc(course["teachingLanguage"][lang])}</dd></div>
    <div><dt>{esc(self.ui["level"][lang])}</dt><dd>{esc(course["level"][lang])}</dd></div>{self.credit_meta(course, lang)}
  </dl>
  <p class="open-course-lead">{esc(self.tx(course["selfPacedExplain"], lang) if course.get("selfPacedExplain") else self.ui["openCourseLead"][lang])}</p>
  {self.course_actions(course, lang)}
</header>
{self.edition_nav(lang, route)}
<div class="course">
{nav}
{blocks}
</div>'''
        page = self.document(
            lang,
            route,
            title,
            description,
            self.with_figure(route, body, course.get("provider")),
            self.course_schema(course, lang, route),
            "course-page",
        )
        page = page.replace(
            '<script src="/assets/js/lang-hold.js"></script>',
            '<script src="/assets/js/course-start.js"></script>\n<script src="/assets/js/lang-hold.js"></script>',
            1,
        )
        if course["id"] in {"acts", "formation", "orality"}:
            page = self.with_step_player(page, course["id"], title)
        self.emit(self.out_path(lang, route), page)

    def credit_meta(self, course, lang):
        """Attribution for a course that came through the Submit a course form."""
        contributor = (course.get("contributor") or "").strip()
        if not contributor:
            return ""
        if course.get("licence") == "cc-by-nc-sa-4.0":
            licence = '<a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank" rel="noopener noreferrer license">CC BY-NC-SA 4.0</a>'
        else:
            licence = esc(self.ui["licencePtc"][lang])
        return (
            f'\n    <div><dt>{esc(self.ui["contributedBy"][lang])}</dt><dd>{esc(contributor)}</dd></div>'
            f'\n    <div><dt>{esc(self.ui["licence"][lang])}</dt><dd>{licence}</dd></div>'
        )

    def card(self, course, lang, level=3):
        route = f"courses/{course['id']}"
        bits = []
        if course.get("locked"):
            bits.append(f'<span class="lock-badge">{esc(self.ui["locked"][lang])}</span>')
        bits.append(f'<h{level}>{esc(course["title"][lang])}</h{level}>')
        if course.get("teachers"):
            bits.append(f'<p class="teachers">{esc(course["teachers"])}</p>')
        bits.append(f'<p>{esc(course["description"][lang])}</p>')
        meta = [
            self.provider_name(course["provider"], lang),
            self.length_text(course, lang),
            course["teachingLanguage"][lang],
            course["level"][lang],
        ]
        bits.append("<ul class=\"card-meta\">" + "".join(f"<li>{esc(item)}</li>" for item in meta) + "</ul>")
        if not course.get("locked"):
            bits.append(f'<p class="card-open">{esc(self.ui["cardOpen"][lang])}</p>')
        return f'<a class="catalog-card" href="{href_for(lang, route)}">\n' + "\n".join(bits) + "\n</a>"

    def render_catalog(self, lang):
        moe = [course for course in self.courses if course["provider"] == "moe"]
        messenger = [course for course in self.courses if course["provider"] == "messenger"]
        moe_cards = "\n".join(self.card(course, lang) for course in moe)
        semester = next((course for course in moe if course.get("semesterLink")), None)
        semester_line = ""
        if semester:
            semester_href = self.semester_href(lang, query=lang in ("es", "pt"))
            semester_line = f'\n    <p><a href="{semester_href}">{esc(semester["semesterLink"][lang])}</a></p>'
        messenger_cards = "\n".join(self.card(course, lang) for course in messenger)
        missions_href = "/minister-studies/world-missions/missionary-development-path/"
        if lang != "en":
            missions_href += "?lang=" + lang
        fx_cards = []
        for slug, label, code in (
            ("forerunner-weeks-1-5", "Forerunner: Weeks 1-5", "FXP-26b-INT1"),
            ("forerunner-weeks-6-9", "Forerunner: Weeks 6-9", "FXP-26b-INT2"),
            ("forerunner-weeks-10-12", "Forerunner: Weeks 10-12", "FXP-26b-INT3"),
            ("forerunner-book-reviews", "Forerunner: Book Reviews", "FXP-26b-INT4"),
        ):
            href = "/minister-studies/forerunner/" + slug + "/"
            if lang != "en":
                href += "?lang=" + lang
            fx_cards.append(
                f'<a class="catalog-card" href="{esc(href)}">\n'
                f"<h3>{label}</h3>\n"
                f'<ul class="card-meta"><li>Forerunner</li><li>{code}</li><li>English</li></ul>\n'
                f'<p class="card-open">{esc(self.ui["cardOpen"][lang])}</p>\n</a>'
            )
        forerunner_cards = "\n".join(fx_cards)
        ptc = [course for course in self.courses if course["provider"] == "ptc"]
        ptc_block = ""
        if ptc:
            ptc_cards = "\n".join(self.card(course, lang) for course in ptc)
            ptc_block = f'''
  <section class="provider-block" aria-labelledby="ptc-heading">
    <h2 id="ptc-heading">{esc(self.ui["ptcCoursesName"][lang])}</h2>
    <p class="lead">{esc(self.ui["ptcCoursesLead"][lang])}</p>
    <div class="catalog-grid">
      {ptc_cards}
    </div>
  </section>'''
        body = f'''<header class="masthead">
  <p class="kicker">PTC</p>
  <h1>{esc(self.ui["catalogTitle"][lang])}</h1>
  <p class="lead">{esc(self.ui["catalogLead"][lang])}</p>
</header>
<div class="catalog">
  <section class="provider-block" aria-labelledby="moe-heading">
    <img class="provider-logo" src="/assets/moe/MOE_logo_red_official.png" alt="Mission One Eleven">
    <h2 id="moe-heading">{esc(self.ui["moeName"][lang])}</h2>
    <p class="lead">{esc(self.ui["moeLead"][lang])}</p>
    <div class="catalog-grid">
      {moe_cards}
    </div>{semester_line}
    {self.application_gate(lang)}
    <div class="actions">
      <a class="button secondary" href="{esc(self.site["moeEnrollUrl"])}" target="_blank" rel="noopener noreferrer">{esc(self.ui["applyMoe"][lang])}</a>
    </div>
    <p class="hint">{esc(self.ui["moePanel"][lang])}</p>
  </section>
  <section class="provider-block" aria-labelledby="world-missions-heading">
    <h2 id="world-missions-heading">World Missions</h2>
    <div class="catalog-grid">
      <a class="catalog-card" href="{esc(missions_href)}">
        <h3>Missionary Development Path</h3>
        <ul class="card-meta"><li>PCG Global Missions</li><li>MDP101</li><li>16 {esc(self.ui["weeks"][lang])}</li><li>English</li></ul>
        <p class="card-open">{esc(self.ui["cardOpen"][lang])}</p>
      </a>
    </div>
  </section>
  <section class="provider-block" aria-labelledby="forerunner-heading">
    <h2 id="forerunner-heading">Forerunner</h2>
    <div class="catalog-grid">
      {forerunner_cards}
    </div>
  </section>
  <section class="provider-block" aria-labelledby="messenger-heading">
    <h2 id="messenger-heading">{esc(self.ui["messengerName"][lang])}</h2>
    <p class="lead">{esc(self.ui["messengerLead"][lang])}</p>
    <div class="catalog-grid">
      {messenger_cards}
    </div>
    {self.application_gate(lang)}
    <div class="actions">
      <a class="button secondary" href="{href_for(lang, "courses/messenger")}">{esc(self.ui["messengerCatalogTitle"][lang])}</a>
      <a class="button secondary" href="{esc(self.site["messengerApplyUrl"])}" target="_blank" rel="noopener noreferrer">{esc(self.ui["applyMessenger"][lang])}</a>
    </div>
  </section>{ptc_block}
</div>'''
        title = self.ui["catalogTitle"][lang]
        description = self.ui["catalogLead"][lang]
        page = self.document(
            lang, "courses", title, description, self.with_figure("courses", body),
            self.jsonld("page", lang, "courses", title, description),
            "catalog-page",
        )
        page = page.replace(
            '<script src="/assets/js/lang-hold.js"></script>',
            '<script src="/assets/js/course-chrome.js"></script>\n'
            '<script src="/assets/js/catalog-phrases.js"></script>\n'
            '<script src="/assets/js/catalog-lang.js"></script>\n'
            '<script src="/assets/js/lang-hold.js"></script>',
            1,
        )
        self.emit(self.out_path(lang, "courses"), page)

    def render_messenger(self, lang):
        messenger = [course for course in self.courses if course["provider"] == "messenger"]
        cards = "\n".join(self.card(course, lang, level=2) for course in messenger)
        title = self.ui["messengerCatalogTitle"][lang]
        description = self.ui["messengerCatalogLead"][lang]
        body = f'''<header class="masthead">
  <p class="kicker">{esc(self.ui["locked"][lang])}</p>
  <h1>{esc(title)}</h1>
  <p class="lead">{esc(description)}</p>
  <div class="notice" role="note"><p>{esc(self.site["lockNotice"][lang])}</p></div>
  {self.application_gate(lang)}
  <div class="actions">
    <a class="button secondary" href="{esc(self.site["messengerApplyUrl"])}" target="_blank" rel="noopener noreferrer">{esc(self.ui["applyMessenger"][lang])}</a>
  </div>
</header>
<div class="catalog">
  <div class="catalog-grid">
    {cards}
  </div>
</div>'''
        page = self.document(
            lang, "courses/messenger", title, description, self.with_figure("courses/messenger", body),
            self.jsonld("page", lang, "courses/messenger", title, description),
            "catalog-page",
        )
        self.emit(self.out_path(lang, "courses/messenger"), page)

    def person_portraits(self):
        host = self.site["host"]
        return {
            "portrait": {
                "src": "/assets/karl-hargestam-portrait-warm.jpg",
                "url": host + "/assets/karl-hargestam-portrait-warm.jpg",
                "width": 1000,
                "height": 775,
                "alt": {
                    "en": "Karl Hargestam, Global Missions Director of the Pentecostal Church of God",
                    "es": "Karl Hargestam, director de Misiones Globales de la Pentecostal Church of God",
                    "pt": "Karl Hargestam, diretor de Missões Globais da Pentecostal Church of God",
                },
            },
            "speaking": {
                "src": "/assets/karl-hargestam-speaking.jpg",
                "url": host + "/assets/karl-hargestam-speaking.jpg",
                "width": 1170,
                "height": 780,
                "alt": {
                    "en": "Karl Hargestam speaking at a podium",
                    "es": "Karl Hargestam hablando en un podio",
                    "pt": "Karl Hargestam falando em um púlpito",
                },
            },
            "podium": {
                "src": "/assets/karl-hargestam-podium.jpg",
                "url": host + "/assets/karl-hargestam-podium.jpg",
                "width": 1179,
                "height": 787,
                "alt": {
                    "en": "Karl Hargestam speaking at a podium in a tuxedo",
                    "es": "Karl Hargestam hablando en un podio con esmoquin",
                    "pt": "Karl Hargestam falando em um púlpito de smoking",
                },
            },
        }

    def person_image_object(self, photo, representative=False):
        image = {
            "@type": "ImageObject",
            "@id": photo["url"] + "#image",
            "url": photo["url"],
            "contentUrl": photo["url"],
            "width": photo["width"],
            "height": photo["height"],
            "caption": photo["alt"]["en"],
        }
        if representative:
            image["representativeOfPage"] = True
        return image

    def person_node(self, description):
        host = self.site["host"]
        photos = self.person_portraits()
        portrait = photos["portrait"]
        speaking = photos["speaking"]
        podium = photos["podium"]
        return {
            "@type": "Person",
            "@id": host + "/about/karl-hargestam#person",
            "name": "Karl Hargestam",
            "jobTitle": "Global Missions Director, Pentecostal Church of God",
            "description": description,
            "image": [
                self.person_image_object(portrait, representative=True),
                self.person_image_object(speaking),
                self.person_image_object(podium),
            ],
            "worksFor": {
                "@type": "Organization",
                "name": "Pentecostal Church of God",
                "alternateName": "PCG",
                "url": "https://www.pcg.org/",
            },
            "affiliation": {
                "@type": "EducationalOrganization",
                "name": "Pentecostal Theological Consortium",
                "alternateName": "PTC",
                "url": host + "/",
            },
            "url": "https://karlhargestam.com",
            "sameAs": [
                "https://www.pcgmission.org",
                "https://pcgmission.org",
                "https://www.pcg.org/about/leadership",
                "https://about.me/hargestam",
                "https://www.wikidata.org/wiki/Q48471442",
                "https://karlhargestam.com",
                "https://www.karlhargestam.com/",
            ],
        }

    def with_figure(self, route, body, provider=None, lang="en"):
        figures = {
            "about": "/assets/hero/02-nations-1280.webp",
            "contact": "/assets/ptc-worship-hero.jpg",
            "enroll": "/assets/mission-one-eleven-pioneer.jpg",
            "apply": "/assets/hero/01-conference-arena-1280.webp",
            "courses": "/assets/messenger-college-classroom.jpg",
            "courses/messenger": "/assets/messenger-college-classroom.jpg",
            "submit": "/assets/messenger-college-classroom.jpg",
        }
        src = figures.get(route)
        alt = ""
        figure_class = "page-figure"
        width_attr = ""
        if route == "about/karl-hargestam":
            portrait = self.person_portraits()["portrait"]
            src = portrait["src"]
            alt = portrait["alt"].get(lang) or portrait["alt"]["en"]
            figure_class = "page-figure is-portrait"
            width_attr = f' width="{portrait["width"]}" height="{portrait["height"]}"'
        elif src is None and str(route).startswith("courses/"):
            if provider == "messenger":
                src = "/assets/messenger-college-classroom.jpg"
            elif provider == "moe":
                src = "/assets/mission-one-eleven-pioneer.jpg"
        if src:
            figure = (
                f'<figure class="{figure_class}">'
                f'<img src="{esc(src)}" alt="{esc(alt)}"{width_attr}>'
                f"</figure>"
            )
        else:
            figure = '<figure class="page-figure is-placeholder" aria-hidden="true"></figure>'
        return f'<div class="page-split">{figure}<div class="page-copy">{body}</div></div>'

    def render_prose(self, page_id, lang):
        page = self.pages[page_id]
        title = page["title"][lang]
        description = page["description"][lang]
        sections = []
        for section in page["sections"]:
            paras = "".join(f"<p>{esc(paragraph)}</p>" for paragraph in section["paragraphs"][lang])
            links = ""
            if section.get("links"):
                rendered = []
                buttons = []
                for link in section["links"]:
                    if link.get("enOnly") and lang != "en":
                        continue
                    href = link["href"]
                    if link.get("internal") and not link.get("enOnly"):
                        route = href.strip("/")
                        if lang != "en":
                            href = f"/{lang}/{route}/"
                        else:
                            href = f"/{route}/"
                    anchor = f'<a class="button" href="{esc(href)}"{anchor_attrs(href)}>{esc(link["label"][lang])}</a>' if link.get("button") else f'<li><a href="{esc(href)}"{anchor_attrs(href)}>{esc(link["label"][lang])}</a></li>'
                    if link.get("button"):
                        buttons.append(anchor)
                    else:
                        rendered.append(anchor)
                links = ("<ul>" + "".join(rendered) + "</ul>" if rendered else "") + (
                    '<div class="actions">' + "".join(buttons) + "</div>" if buttons else ""
                )
            extra = ""
            if page_id == "copyright" and section["heading"]["en"] == "Course files":
                extra = self.hosted_files(lang)
            gate = ""
            if section["heading"]["en"] in {"Enrollment", "4. Apply to PTC"}:
                gate = self.application_gate(lang)
            sections.append(f"<h2>{esc(section['heading'][lang])}</h2>{paras}{gate}{links}{extra}")
        lead = "" if page.get("lead") is False else f"<p class=\"lead\">{esc(description)}</p>"
        opening = ""
        speaking = ""
        og_image = None
        og_alt = None
        if page.get("schema") == "person":
            photos = self.person_portraits()
            portrait = photos["portrait"]
            figures = []
            for key in ("speaking", "podium"):
                photo = photos[key]
                photo_alt = photo["alt"].get(lang) or photo["alt"]["en"]
                figures.append(
                    f'<figure class="bio-speaking">'
                    f'<img src="{esc(photo["src"])}" alt="{esc(photo_alt)}" '
                    f'width="{photo["width"]}" height="{photo["height"]}">'
                    f"</figure>"
                )
            speaking = "".join(figures)
            og_image = portrait["url"]
            og_alt = portrait["alt"].get(lang) or portrait["alt"]["en"]
        article_tail = f"\n{speaking}" if speaking else ""
        body = f'''<header class="masthead"><p class="kicker">PTC</p><h1>{esc(title)}</h1>{lead}</header>
<article class="prose catalog">
{opening}
{''.join(sections)}{article_tail}
</article>'''
        if page.get("schema") == "person":
            url = canonical_for(self.site, lang, page_id)
            person = self.person_node(description)
            org, website = self.org_and_website()
            seo_title = self.head_title(lang, page_id, title)
            seo_desc = self.meta_description(lang, page_id, description)
            portrait = self.person_portraits()["portrait"]
            data = {
                "@context": "https://schema.org",
                "@graph": [
                    org,
                    website,
                    person,
                    {
                        "@type": "ProfilePage",
                        "@id": url + "#webpage",
                        "url": url,
                        "name": seo_title,
                        "description": seo_desc,
                        "inLanguage": lang,
                        "isPartOf": {"@id": self.site["host"] + "/#website"},
                        "mainEntity": {"@id": person["@id"]},
                        "primaryImageOfPage": {"@id": portrait["url"] + "#image"},
                    },
                ],
            }
            linked_data = '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
            crumbs = self.breadcrumbs(lang, page_id, title)
            if crumbs:
                linked_data += '\n<script type="application/ld+json">' + json.dumps(crumbs, ensure_ascii=False) + "</script>"
        else:
            linked_data = self.jsonld("page", lang, page_id, title, description)
        html_page = self.document(
            lang, page_id, title, description, self.with_figure(page_id, body, lang=lang),
            linked_data,
            "prose-page",
            og_image=og_image,
            og_alt=og_alt,
        )
        self.emit(self.out_path(lang, page_id), html_page)

    def hosted_files(self, lang):
        seen = []
        for course in self.courses:
            if course.get("locked"):
                continue
            for block in course["blocks"]:
                for item in block["items"]:
                    href = item.get("href") or ""
                    if href.startswith("/assets/") and href not in [row[0] for row in seen]:
                        seen.append((href, item["title"]["en"], file_size(href)))
        items = "".join(
            f"<li><a href=\"{esc(href)}\"{anchor_attrs(href)}>{esc(title)}</a> <span class=\"file-size\">({esc(size)})</span></li>"
            for href, title, size in seen
        )
        return f'<ul class="file-list">{items}</ul>'

    def render_apply(self, lang):
        tables = {
            "en": {
                "title": "Apply to PTC",
                "lead": "PTC is a global training portal for pastors, countries, and schools. Apply as a college, a country, a school, or a student.",
                "type": "I am applying as",
                "college": "College",
                "church": "Church",
                "countryType": "Country",
                "school": "School",
                "student": "Student",
                "orgCollege": "College, church or institution name",
                "orgCountry": "National church or movement",
                "orgSchool": "School name",
                "orgStudent": "School or church, if any",
                "country": "Country",
                "city": "City",
                "contact": "Contact name",
                "role": "Role",
                "email": "Email",
                "phone": "Phone or WhatsApp",
                "language": "Language",
                "heard": "How did you hear about PTC?",
                "heardOptions": [
                    ("church", "A church or pastor"),
                    ("site", "The PTC website"),
                    ("messenger", "Messenger College"),
                    ("moe", "Mission One Eleven"),
                    ("person", "Another person"),
                    ("other", "Other"),
                ],
                "training": "What training do you want?",
                "message": "Message",
                "consent": "I agree that PTC may email me about this application and keep this record for review.",
                "submit": "Apply to PTC",
                "thanksTitle": "Thank you",
                "thanks": "Your application is in. The PTC team will review it.",
                "failedTitle": "Application not sent",
                "dryRun": "Thank you. Email is not turned on yet, so nothing was sent to PCG. Use Email my application to send the same copy from your email app.",
                "test": "Thank you. This was a test copy only. It did not go to the office. Use Email my application to send the same copy from your email app.",
                "sendFailed": "We could not send it automatically. Use Email my application to send the same copy from your email app.",
                "emailMine": "Email my application",
                "invalid": "Check the fields marked * and the consent box.",
                "busy": "Too many applications from this connection. Please wait a few minutes and try again.",
                "failed": "The application could not be delivered. Please try again later.",
                "select": "Select",
            },
            "es": {
                "title": "Postular a PTC",
                "lead": "PTC es un portal mundial de formación para pastores, países y escuelas. Postule como universidad, país, escuela o estudiante.",
                "type": "Postulo como",
                "college": "Universidad",
                "church": "Iglesia",
                "countryType": "País",
                "school": "Escuela",
                "student": "Estudiante",
                "orgCollege": "Nombre de la universidad, iglesia o institución",
                "orgCountry": "Iglesia nacional o movimiento",
                "orgSchool": "Nombre de la escuela",
                "orgStudent": "Escuela o iglesia, si corresponde",
                "country": "País",
                "city": "Ciudad",
                "contact": "Nombre de contacto",
                "role": "Función",
                "email": "Correo",
                "phone": "Teléfono o WhatsApp",
                "language": "Idioma",
                "heard": "¿Cómo conoció PTC?",
                "heardOptions": [
                    ("church", "Una iglesia o un pastor"),
                    ("site", "El sitio de PTC"),
                    ("messenger", "Messenger College"),
                    ("moe", "Mission One Eleven"),
                    ("person", "Otra persona"),
                    ("other", "Otro"),
                ],
                "training": "¿Qué formación busca?",
                "message": "Mensaje",
                "consent": "Acepto que PTC me escriba sobre esta solicitud y conserve este registro para su revisión.",
                "submit": "Postular a PTC",
                "thanksTitle": "Gracias",
                "thanks": "Recibimos su solicitud. El equipo de PTC la revisará.",
                "failedTitle": "Solicitud no enviada",
                "dryRun": "Gracias. El correo aún no está activado, así que no se envió nada a PCG. Use Enviar mi solicitud para enviar la misma copia desde su aplicación de correo.",
                "test": "Gracias. Esta fue solo una copia de prueba. No llegó a la oficina. Use Enviar mi solicitud para enviar la misma copia desde su aplicación de correo.",
                "sendFailed": "No pudimos enviarla de forma automática. Use Enviar mi solicitud para enviar la misma copia desde su aplicación de correo.",
                "emailMine": "Enviar mi solicitud",
                "invalid": "Revise los campos marcados con * y la casilla de consentimiento.",
                "busy": "Demasiadas solicitudes desde esta conexión. Espere unos minutos e inténtelo de nuevo.",
                "failed": "No se pudo entregar la solicitud. Inténtelo más tarde.",
                "select": "Seleccione",
            },
            "pt": {
                "title": "Candidatar-se ao PTC",
                "lead": "O PTC é um portal mundial de formação para pastores, países e escolas. Candidate-se como faculdade, país, escola ou estudante.",
                "type": "Candidato-me como",
                "college": "Faculdade",
                "church": "Igreja",
                "countryType": "País",
                "school": "Escola",
                "student": "Estudante",
                "orgCollege": "Nome da faculdade, igreja ou instituição",
                "orgCountry": "Igreja nacional ou movimento",
                "orgSchool": "Nome da escola",
                "orgStudent": "Escola ou igreja, se houver",
                "country": "País",
                "city": "Cidade",
                "contact": "Nome do contato",
                "role": "Função",
                "email": "E-mail",
                "phone": "Telefone ou WhatsApp",
                "language": "Idioma",
                "heard": "Como conheceu o PTC?",
                "heardOptions": [
                    ("church", "Uma igreja ou um pastor"),
                    ("site", "O site do PTC"),
                    ("messenger", "Messenger College"),
                    ("moe", "Mission One Eleven"),
                    ("person", "Outra pessoa"),
                    ("other", "Outro"),
                ],
                "training": "Que formação você busca?",
                "message": "Mensagem",
                "consent": "Concordo que o PTC me escreva sobre esta candidatura e guarde este registro para revisão.",
                "submit": "Candidatar-se ao PTC",
                "thanksTitle": "Obrigado",
                "thanks": "Recebemos sua candidatura. A equipe do PTC vai analisá-la.",
                "failedTitle": "Candidatura não enviada",
                "dryRun": "Obrigado. O e-mail ainda não está ativado, então nada foi enviado à PCG. Use Enviar minha candidatura para enviar a mesma cópia pelo seu aplicativo de e-mail.",
                "test": "Obrigado. Esta foi apenas uma cópia de teste. Ela não foi para o escritório. Use Enviar minha candidatura para enviar a mesma cópia pelo seu aplicativo de e-mail.",
                "sendFailed": "Não conseguimos enviá-la automaticamente. Use Enviar minha candidatura para enviar a mesma cópia pelo seu aplicativo de e-mail.",
                "emailMine": "Enviar minha candidatura",
                "invalid": "Confira os campos marcados com * e a caixa de consentimento.",
                "busy": "Muitas candidaturas desta conexão. Aguarde alguns minutos e tente de novo.",
                "failed": "Não foi possível entregar a candidatura. Tente mais tarde.",
                "select": "Selecione",
            },
        }
        if lang in tables:
            copy = tables[lang]
        else:
            source = tables["en"]
            copy = {}
            for key, value in source.items():
                if key == "heardOptions":
                    copy[key] = [(code, self.phrase(lang, label)) for code, label in value]
                else:
                    copy[key] = self.phrase(lang, value)
        heard = "".join(
            f'<option value="{esc(value)}">{esc(label)}</option>'
            for value, label in copy["heardOptions"]
        )
        req = '<span class="req" aria-hidden="true">*</span>'
        body = f'''<header class="masthead"><p class="kicker">PTC</p><h1>{esc(copy["title"])}</h1><p class="lead">{esc(copy["lead"])}</p></header>
<article class="prose catalog">
<form id="ptc-apply" class="submit-form" action="/api/apply" method="post" data-lang="{lang}" data-invalid="{esc(copy["invalid"])}" data-busy="{esc(copy["busy"])}" data-failed="{esc(copy["failed"])}">
<p class="hp" aria-hidden="true"><label>Company <input type="text" name="company" tabindex="-1" autocomplete="off"></label></p>
<input type="hidden" name="lang" value="{lang}">
<fieldset>
<legend class="field-label">{esc(copy["type"])} {req}</legend>
<div class="type-choices">
<label><input type="radio" name="applicantType" value="college" required> {esc(copy["college"])}</label>
<label><input type="radio" name="applicantType" value="church"> {esc(copy["church"])}</label>
<label><input type="radio" name="applicantType" value="country"> {esc(copy["countryType"])}</label>
<label><input type="radio" name="applicantType" value="school"> {esc(copy["school"])}</label>
<label><input type="radio" name="applicantType" value="student"> {esc(copy["student"])}</label>
</div>
</fieldset>
<label id="apply-org-label" for="apply-organization" data-college="{esc(copy["orgCollege"])}" data-church="{esc(copy["orgCollege"])}" data-country="{esc(copy["orgCountry"])}" data-school="{esc(copy["orgSchool"])}" data-student="{esc(copy["orgStudent"])}">{esc(copy["orgCollege"])} {req}</label>
<input id="apply-organization" name="organization" type="text" required maxlength="200" autocomplete="organization">
<label for="apply-country">{esc(copy["country"])} {req}</label>
<input id="apply-country" name="country" type="text" required maxlength="80" autocomplete="country-name">
<label for="apply-city">{esc(copy["city"])} {req}</label>
<input id="apply-city" name="city" type="text" required maxlength="80" autocomplete="address-level2">
<label for="apply-contact">{esc(copy["contact"])} {req}</label>
<input id="apply-contact" name="contactName" type="text" required maxlength="120" autocomplete="name">
<label id="apply-role-label" for="apply-role">{esc(copy["role"])} {req}</label>
<input id="apply-role" name="role" type="text" required maxlength="120">
<label for="apply-email">{esc(copy["email"])} {req}</label>
<input id="apply-email" name="email" type="email" required maxlength="200" autocomplete="email" inputmode="email">
<label for="apply-phone">{esc(copy["phone"])} {req}</label>
<input id="apply-phone" name="phone" type="tel" required maxlength="40" autocomplete="tel" inputmode="tel">
<label for="apply-language">{esc(copy["language"])} {req}</label>
<input id="apply-language" name="language" type="text" required maxlength="80">
<label for="apply-heard">{esc(copy["heard"])} {req}</label>
<select id="apply-heard" name="heard" required>
<option value="">{esc(copy["select"])}</option>
{heard}
</select>
<label for="apply-training">{esc(copy["training"])} {req}</label>
<input id="apply-training" name="training" type="text" required maxlength="300">
<label for="apply-message">{esc(copy["message"])}</label>
<textarea id="apply-message" name="message" maxlength="1000"></textarea>
<ul class="checks"><li><label><input type="checkbox" name="consent" value="yes" required> {esc(copy["consent"])}</label></li></ul>
<button type="submit">{esc(copy["submit"])}</button>
<p id="apply-status" role="status"></p>
</form>
<div id="apply-thanks" class="apply-thanks" hidden data-thanks-title="{esc(copy["thanksTitle"])}" data-failed-title="{esc(copy["failedTitle"])}" data-office="{esc(copy["thanks"])}" data-dry-run="{esc(copy["dryRun"])}" data-test="{esc(copy["test"])}" data-send-failed="{esc(copy["sendFailed"])}">
<h2 id="apply-thanks-title">{esc(copy["thanksTitle"])}</h2>
<p id="apply-thanks-detail">{esc(copy["thanks"])}</p>
<p id="apply-email-row" hidden><a class="button" id="apply-email-link" href="mailto:globalmissions.ea@pcg.org,wm@pcg.org?cc=khargestam%40pcg.org">{esc(copy["emailMine"])}</a></p>
</div>
</article>
<script src="/assets/js/apply.js"></script>'''
        page = self.document(
            lang,
            "apply",
            copy["title"],
            copy["lead"],
            self.with_figure("apply", body),
            self.jsonld("page", lang, "apply", copy["title"], copy["lead"]),
            "prose-page",
        )
        self.emit(self.out_path(lang, "apply"), page)

    def tx(self, node, lang):
        if isinstance(node, str):
            return node
        if not isinstance(node, dict) or lang not in node or (not str(node.get(lang) or "").strip() and node.get(lang) != ""):
            shown = node.get("en") if isinstance(node, dict) else node
            raise SystemExit(f"copy missing {lang}: {shown!r}"[:500])
        return node[lang]

    def dmd_picture(self, name, alt, width, height, lazy=True):
        extra = ' loading="lazy"' if lazy else ' fetchpriority="high"'
        return (
            "<picture>"
            f'<source type="image/webp" srcset="/assets/disciples/{name}.webp">'
            f'<img src="/assets/disciples/{name}.jpg" alt="{esc(alt)}" width="{width}" height="{height}"{extra} decoding="async">'
            "</picture>"
        )

    def dmd_diagram(self, block, lang):
        dots = []
        for i in range(12):
            angle = -math.pi / 2 + i * (2 * math.pi / 12)
            x = 70 + 46 * math.cos(angle)
            y = 70 + 46 * math.sin(angle)
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#d42a1b"/>')
        you = (
            '<svg class="dmd-mark" viewBox="0 0 140 140" aria-hidden="true">'
            + "".join(dots)
            + '<circle cx="70" cy="70" r="20" fill="#111111"/>'
            + '<text x="70" y="75" text-anchor="middle" fill="#F5F5F7" font-size="14" font-family="Open Sans, sans-serif">12</text>'
            + "</svg>"
        )
        field = []
        for row in range(12):
            for col in range(12):
                field.append(f'<rect x="{4+col*8}" y="{4+row*8}" width="4.5" height="4.5" rx="1" fill="#111111"/>')
        many = (
            '<svg class="dmd-mark dmd-mark-grid" viewBox="0 0 104 104" aria-hidden="true">'
            + "".join(field)
            + "</svg>"
        )
        again = (
            '<svg class="dmd-mark" viewBox="0 0 140 72" aria-hidden="true">'
            '<path d="M6 40c14-18 22-18 36 0s22 18 36 0 22-18 36 0" fill="none" stroke="#d42a1b" stroke-width="4" stroke-linecap="round"/>'
            '<circle cx="118" cy="22" r="12" fill="#111111"/>'
            "</svg>"
        )
        marks = (you, many, again)
        items = []
        for mark, node in zip(marks, block["nodes"]):
            items.append(
                "<li>"
                f"{mark}"
                f'<span class="dmd-node-title">{esc(self.tx(node["title"], lang))}</span>'
                f'<p>{esc(self.tx(node["text"], lang))}</p>'
                "</li>"
            )
        return (
            '<figure class="dmd-wide">'
            f'<figcaption>{esc(self.tx(block["caption"], lang))}</figcaption>'
            f'<ol class="dmd-flow">{"".join(items)}</ol>'
            "</figure>"
        )

    def dmd_timeline(self, data, lang):
        items = data.get("timeline") or []
        if not items:
            return ""
        rows = []
        for item in items:
            rows.append(
                "<li>"
                f'<span class="dmd-when">{esc(self.tx(item["when"], lang))}</span>'
                f'<p>{esc(self.tx(item["text"], lang))}</p>'
                "</li>"
            )
        return f'<ol class="dmd-timeline">{"".join(rows)}</ol>'

    def dmd_block(self, block, lang, data):
        kind = block["type"]
        if kind == "p":
            raw = self.tx(block["text"], lang)
            if block.get("linkPhrase"):
                phrase = self.tx(block["linkPhrase"], lang)
                href = block.get("href") or self.published_href(lang, "apply")
                return f'<p>{link_phrase(raw, phrase, href)}</p>'
            return f'<p>{esc(raw)}</p>'
        if kind == "callout":
            return f'<aside class="dmd-callout"><p>{esc(self.tx(block["text"], lang))}</p></aside>'
        if kind == "h3":
            return f'<h3 class="dmd-h3">{esc(self.tx(block["text"], lang))}</h3>'
        if kind == "questions":
            items = "".join(
                f'<li><span class="dmd-q">{i}</span>{esc(self.tx(item, lang))}</li>'
                for i, item in enumerate(block["items"], 1)
            )
            return f'<ol class="dmd-questions">{items}</ol>'
        if kind == "steps":
            items = "".join(
                f'<li><span class="dmd-step-name">{esc(self.tx(item, lang))}</span></li>'
                for item in block["items"]
            )
            return f'<ol class="dmd-steps">{items}</ol>'
        if kind == "stats":
            items = "".join(
                "<li>"
                f'<span class="dmd-stat-num">{esc(self.tx(item["num"], lang))}</span>'
                f'<p>{esc(self.tx(item["label"], lang))}</p>'
                "</li>"
                for item in block["items"]
            )
            return f'<ul class="dmd-stats">{items}</ul>'
        if kind == "tools":
            items = "".join(
                "<li>"
                f'<span class="dmd-tool-name">{esc(self.tx(item["title"], lang))}</span>'
                f'<p>{esc(self.tx(item["text"], lang))}</p>'
                "</li>"
                for item in block["items"]
            )
            return f'<ul class="dmd-tools">{items}</ul>'
        if kind == "list":
            items = "".join(f'<li>{esc(self.tx(item, lang))}</li>' for item in block["items"])
            return f'<ul class="dmd-list">{items}</ul>'
        if kind == "link":
            note = ""
            if block.get("note"):
                note_text = str(self.tx(block["note"], lang) or "").strip()
                if note_text:
                    note = f'<p class="dmd-lang-note">{esc(note_text)}</p>'
            return (
                f'<p><a href="{esc(block["href"])}">{esc(self.tx(block["text"], lang))}</a></p>'
                f"{note}"
            )
        if kind == "slide":
            return (
                '<figure class="dmd-slide">'
                + self.dmd_picture(block["name"], self.tx(block["alt"], lang), 1400, 787)
                + f'<figcaption>{esc(self.tx(block["credit"], lang))}</figcaption>'
                + "</figure>"
            )
        if kind == "diagram":
            return self.dmd_diagram(block, lang)
        if kind == "quote":
            return (
                '<blockquote class="dmd-quote">'
                f'<p>{esc(block["text"])}</p>'
                f'<cite>{esc(block["cite"])}</cite>'
                "</blockquote>"
            )
        if kind == "fast":
            items = "".join(
                "<li>"
                f'<span class="dmd-fast-when">{esc(self.tx(item["when"], lang))}</span>'
                f'<span class="dmd-fast-title">{esc(self.tx(item["title"], lang))}</span>'
                f'<p>{esc(self.tx(item["text"], lang))}</p>'
                "</li>"
                for item in block["items"]
            )
            note = f'<aside class="dmd-note" role="note"><p>{esc(self.tx(block["note"], lang))}</p></aside>'
            return f'<ul class="dmd-fast">{items}</ul>{note}'
        if kind == "rhythm":
            chunks = []
            for week in block["weeks"]:
                days = []
                for day in week["days"]:
                    text = self.tx(day, lang)
                    if " — " in text:
                        when, rest = text.split(" — ", 1)
                        days.append(
                            "<li>"
                            f'<span class="dmd-when">{esc(when)}</span>'
                            f'<span class="dmd-do"> — {esc(rest)}</span>'
                            "</li>"
                        )
                    else:
                        days.append(f"<li>{esc(text)}</li>")
                chunks.append(f'<p class="dmd-week">{esc(self.tx(week["label"], lang))}</p>')
                chunks.append(f'<ol class="dmd-rhythm">{"".join(days)}</ol>')
            return "".join(chunks)
        if kind == "sheet":
            fields = []
            for i, prompt in enumerate(block["prompts"], 1):
                field_id = f"dmd-note-{i}"
                fields.append(
                    f'<label for="{field_id}">{esc(self.tx(prompt, lang))}</label>'
                    f'<textarea id="{field_id}" rows="4" autocomplete="off"></textarea>'
                )
            return (
                f'<div class="dmd-sheet">{"".join(fields)}</div>'
                f'<p>{esc(self.tx(block["stay"], lang))}</p>'
            )
        if kind == "downloads":
            files = data["files"]
            specs = (
                ("/assets/trio12/trio-12-booklet.pdf", "bookletTitle", "bookletMeta", "bookletButton"),
                ("/assets/trio12/trio-12-slides.pdf", "slidesTitle", "slidesMeta", "slidesButton"),
            )
            pdf = self.tx(data["downloadPdf"], lang)
            thumbs = (
                ("booklet-cover", 720, 1454, self.tx(data["heroAlt"], lang).replace("Title slide:", "Booklet cover:")),
                ("hero", 1600, 900, self.tx(data["heroAlt"], lang)),
            )
            items = []
            for (href, title_key, meta_key, button_key), (thumb, tw, th, alt) in zip(specs, thumbs):
                size = file_size(href)
                label = f'{self.tx(files[button_key], lang)} ({pdf}, {size})'
                cover_alt = alt
                if thumb == "booklet-cover":
                    cover_alt = {
                        "en": "Cover of Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, by Noel E. Galvez.",
                        "es": "Portada de Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, de Noel E. Galvez.",
                        "pt": "Capa de Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, de Noel E. Galvez.",
                        "fil": "Pabalat ng Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, ni Noel E. Galvez.",
                        "ceb": "Hapin sa Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, ni Noel E. Galvez.",
                        "vi": "Bìa của Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, của Noel E. Galvez.",
                        "id": "Sampul Build – Multiply – Scatter through TRIO 12: A Conquest Strategy, oleh Noel E. Galvez.",
                    }.get(lang, alt)
                items.append(
                    "<li class=\"dmd-file\">"
                    + self.dmd_picture(thumb, cover_alt, tw, th)
                    + "<div>"
                    f'<p class="dmd-file-meta">{esc(self.tx(files[meta_key], lang))}</p>'
                    f'<p class="dmd-file-title">{esc(self.tx(files[title_key], lang))}</p>'
                    f'<a class="button" href="{esc(href)}" download>{esc(label)}</a>'
                    "</div></li>"
                )
            return f'<ul class="dmd-files">{"".join(items)}</ul>'
        if kind == "credit":
            credit = data["credit"]
            local = str(self.tx(credit["local"], lang) or "").strip()
            local_html = f"<p>{esc(local)}</p>" if local else ""
            return (
                '<aside class="dmd-credit">'
                f'<p>{esc(credit["line"])}</p>'
                f"{local_html}"
                f'<p>{esc(self.tx(credit["also"], lang))}</p>'
                "</aside>"
            )
        if kind == "cta":
            return (
                '<p class="dmd-cta"><a class="button" href="/ecq/">'
                f'{esc(self.tx(block["button"], lang))}</a></p>'
            )
        raise SystemExit(f"unknown disciples block {kind}")

    def dmd_render_sequence(self, blocks, lang, data):
        """Pair paragraphs with a neighbouring slide. DOM order stays the source order."""
        html = []
        index = 0
        total = len(blocks)

        def paras_html(items):
            return "".join(self.dmd_block(item, lang, data) for item in items)

        while index < total:
            if blocks[index]["type"] == "p":
                start = index
                while index < total and blocks[index]["type"] == "p":
                    index += 1
                before = blocks[start:index]
                if index < total and blocks[index]["type"] == "slide":
                    slide = blocks[index]
                    index += 1
                    after = []
                    while index < total and blocks[index]["type"] == "p":
                        after.append(blocks[index])
                        index += 1
                    html.append(
                        '<div class="dmd-split dmd-split-around">'
                        f'<div class="dmd-before">{paras_html(before)}</div>'
                        + self.dmd_block(slide, lang, data)
                        + f'<div class="dmd-after">{paras_html(after)}</div>'
                        + "</div>"
                    )
                    continue
                html.append(paras_html(before))
                continue
            if blocks[index]["type"] == "slide":
                slide = blocks[index]
                index += 1
                after = []
                while index < total and blocks[index]["type"] == "p":
                    after.append(blocks[index])
                    index += 1
                if after:
                    html.append(
                        '<div class="dmd-split">'
                        + self.dmd_block(slide, lang, data)
                        + f'<div class="dmd-split-copy">{paras_html(after)}</div>'
                        + "</div>"
                    )
                else:
                    html.append(self.dmd_block(slide, lang, data))
                continue
            html.append(self.dmd_block(blocks[index], lang, data))
            index += 1
        return "".join(html)

    def dmd_blocks_for(self, section):
        blocks = section["blocks"]
        if section["id"] == "working":
            return [block for block in blocks if block["type"] != "stats"]
        if section["id"] == "coach":
            return [block for block in blocks if block["type"] != "cta"]
        return blocks

    def dmd_section_body(self, section, lang, data):
        blocks = self.dmd_blocks_for(section)
        if section["id"] == "intro":
            paras = [block for block in blocks if block["type"] == "p"]
            rest = [block for block in blocks if block["type"] != "p"]
            return (
                '<div class="dmd-aside">'
                '<div class="dmd-split-copy">'
                + "".join(self.dmd_block(block, lang, data) for block in paras)
                + "</div>"
                + "".join(self.dmd_block(block, lang, data) for block in rest)
                + "</div>"
            )
        if section["id"] == "adapt":
            return '<div class="dmd-aside dmd-aside-form">' + self.dmd_render_sequence(blocks, lang, data) + "</div>"
        if section["id"] != "plan":
            return self.dmd_render_sequence(blocks, lang, data)
        groups = []
        current = []
        for block in blocks:
            if block["type"] == "h3" and current:
                groups.append(current)
                current = []
            current.append(block)
        if current:
            groups.append(current)
        parts = []
        for index, group in enumerate(groups):
            tone = "dmd-panel dmd-panel-dark" if index % 2 else "dmd-panel"
            parts.append(f'<div class="{tone}">{self.dmd_render_sequence(group, lang, data)}</div>')
        return "".join(parts)

    def render_disciples(self):
        data = json.loads((ROOT / "content/disciples-making-disciples.json").read_text(encoding="utf-8"))
        mission = json.loads((ROOT / "content/mission-disciples.json").read_text(encoding="utf-8"))
        gaps = []
        for lang in EDITION_LANGS:
            stamp_edition(data, lang, self.edition_tables[lang], gaps)
            stamp_edition(mission, lang, self.edition_tables[lang], gaps)
        if gaps:
            raise SystemExit("edition copy missing:\n" + "\n".join(dict.fromkeys(gaps)))
        route = "disciples-making-disciples"
        for lang in self.langs_for(route):
            sections = []
            for section in data["sections"]:
                sid = section["id"]
                inner = self.dmd_section_body(section, lang, data)
                sections.append(
                    f'<section class="dmd-section" id="{esc(sid)}" aria-labelledby="{esc(sid)}-title">'
                    f'<h2 id="{esc(sid)}-title">{esc(self.tx(section["heading"], lang))}</h2>'
                    f"{inner}</section>"
                )
            toc = "".join(
                f'<a href="#{esc(item["id"])}">{esc(self.tx(item["label"], lang))}</a>'
                for item in data["toc"]
            )
            title = self.tx(data["title"], lang)
            description = self.tx(data["description"], lang)
            stats = next(
                block for section in data["sections"] if section["id"] == "working"
                for block in section["blocks"] if block["type"] == "stats"
            )
            cq = next(
                block for section in data["sections"] if section["id"] == "look"
                for block in section["blocks"] if block["type"] == "link"
            )
            visit_heading = next(
                section["heading"] for section in data["sections"] if section["id"] == "coach"
            )
            hero = (
                '<section class="dmd-hero">'
                '<div class="dmd-hero-grid">'
                "<div>"
                f'<p class="kicker">{esc(self.tx(data["kicker"], lang))}</p>'
                f'<h1>{esc(self.tx(data["headline"], lang))}</h1>'
                '<div class="dmd-actions">'
                f'<a class="button" href="{esc(cq["href"])}">{esc(self.tx(cq["text"], lang))}</a>'
                f'<a class="button dmd-button-outline" href="/ecq/">{esc(self.tx(visit_heading, lang))}</a>'
                "</div>"
                f'<p class="dmd-hero-credit">{esc(self.tx(data["heroCredit"], lang))}</p>'
                "</div>"
                + self.dmd_block(stats, lang, data)
                + "</div>"
                f'<p class="lead dmd-frame">{esc(self.tx(data["lead"], lang))}</p>'
                + self.dmd_timeline(data, lang)
                + "</section>"
            )
            card = mission["dmdCard"]
            mission_href = self.published_href(lang, "mission-disciples-making-mission-disciples")
            story_note = str(self.tx(card["storyNote"], lang) or "").strip()
            story_note_html = f'<p class="dmd-lang-note">{esc(story_note)}</p>' if story_note else ""
            path_card = (
                '<aside class="dmd-path-card">'
                f'<h2>{esc(self.tx(card["heading"], lang))}</h2>'
                f'<p>{esc(self.tx(card["text"], lang))}</p>'
                f'<a class="button" href="{esc(mission_href)}">{esc(self.tx(card["link"], lang))}</a>'
                f'<p><a href="/resources/gods-story/">{esc(self.tx(card["storyLink"], lang))}</a></p>'
                f"{story_note_html}"
                "</aside>"
            )
            ways = mission["pathways"]
            drive = mission["unengaged"]
            story_href = "/resources/gods-story/"
            story_note = str(self.tx(mission["englishNote"], lang) or "").strip()
            story_note_html = f'<p class="dmd-lang-note">{esc(story_note)}</p>' if story_note else ""
            story_link = (
                f'<p><a href="{story_href}">{esc(self.tx(mission["weeks"]["storyLink"], lang))}</a></p>'
                f"{story_note_html}"
            )
            survey_href = "https://pcgmission.org/o326/survey/"
            pcg_path = "https://pcgmission.org/disciples-making-disciples/"
            pcg_path_label = {
                "en": "See the mission path on PCG Global Missions",
                "es": "Vea la vía misionera en PCG Global Missions",
                "pt": "Veja a via missionária no PCG Global Missions",
                "fil": "Tingnan ang landas ng misyon sa PCG Global Missions",
                "ceb": "Tan-awa ang dalan sa misyon sa PCG Global Missions",
                "vi": "Xem lối sứ mạng trên PCG Global Missions",
                "id": "Lihat jalur misi di PCG Global Missions",
            }.get(lang) or PATH_LABEL[lang]

            def drive_item(item):
                body = esc(self.tx(item["text"], lang))
                if item.get("survey"):
                    body += (
                        f' <a href="{esc(survey_href)}"{anchor_attrs(survey_href)}>'
                        f'{esc(self.tx(mission["home"]["reportLink"], lang))}</a>'
                    )
                story = story_link if item.get("stories") else ""
                return (
                    "<li>"
                    f'<span class="dmd-step-name">{esc(self.tx(item["title"], lang))}</span>'
                    f'<p>{body}</p>'
                    f"{story}"
                    "</li>"
                )

            drive_steps = "".join(drive_item(item) for item in drive["steps"])
            pathways = (
                '<section class="dmd-section" id="pathways" aria-labelledby="pathways-title">'
                f'<p class="kicker">{esc(self.tx(ways["acts"], lang))}</p>'
                f'<h2 id="pathways-title">{esc(self.tx(ways["heading"], lang))}</h2>'
                f'<p>{esc(self.tx(ways["distinction"], lang))}</p>'
                f'<h3 class="dmd-h3">{esc(self.tx(ways["localTitle"], lang))}</h3>'
                f'<p>{esc(self.tx(ways["local"], lang))}</p>'
                f'<h3 class="dmd-h3">{esc(self.tx(ways["earthTitle"], lang))}</h3>'
                f'<p>{esc(self.tx(ways["earth"], lang))}</p>'
                f"{story_link}"
                f'<p>{esc(self.tx(ways["samaria"], lang))}</p>'
                f'<h2>{esc(self.tx(drive["heading"], lang))}</h2>'
                f'<ol class="dmd-steps">{drive_steps}</ol>'
                f'<p><a href="{esc(pcg_path)}"{anchor_attrs(pcg_path)}>{esc(pcg_path_label)}</a></p>'
                "</section>"
            )
            body = (
                '<header class="masthead dmd-masthead">'
                f"{hero}"
                f"{path_card}"
                f'<nav class="dmd-toc" aria-label="{esc(self.ui["onThisPage"][lang])}">{toc}</nav>'
                '<article class="prose dmd">'
                f"{pathways}"
                f'{"".join(sections)}'
                "</article></header>\n"
            )
            page = self.document(
                lang,
                route,
                title,
                description,
                body,
                self.jsonld("page", lang, route, title, description),
                "prose-page",
                og_image=f'{self.site["host"]}/assets/og/disciples-making-disciples-{"en" if lang in EDITION_LANGS else lang}.jpg',
                og_alt=self.tx(data["ogAlt"], lang),
                extra_css="/assets/css/disciples.css",
            )
            self.emit(self.out_path(lang, route), page)

    def render_mission(self):
        data = json.loads((ROOT / "content/mission-disciples.json").read_text(encoding="utf-8"))
        route = "mission-disciples-making-mission-disciples"
        search = "https://www.pcgmission.org/o326/"
        survey = "https://www.pcgmission.org/o326/survey/"
        for lang in LANGS:
            def text(node, lang=lang):
                return esc(self.tx(node, lang))

            def steps(items):
                lis = []
                for item in items:
                    if item.get("visit"):
                        body = link_phrase(
                            self.tx(item["text"], lang),
                            self.tx(data["coach"]["link"], lang),
                            "/ecq/",
                        )
                    else:
                        body = text(item["text"])
                    lis.append(
                        "<li>"
                        f'<span class="dmd-step-name">{text(item["title"])}</span>'
                        f'<p>{body}</p>'
                        "</li>"
                    )
                return f'<ol class="dmd-steps">{"".join(lis)}</ol>'

            def linked(href, label, with_note=False):
                note = str(self.tx(data["englishNote"], lang) or "").strip()
                note_html = f'<p class="dmd-lang-note">{esc(note)}</p>' if with_note and note else ""
                return (
                    f'<p><a href="{esc(href)}"{anchor_attrs(href)}>{text(label)}</a></p>'
                    f"{note_html}"
                )

            weeks = data["weeks"]
            week_items = "".join(
                f'<li class="mdmd-go">{n}</li>' if n > 6 else f"<li>{n}</li>"
                for n in range(1, 13)
            )
            visit_href = "/ecq/"
            dmd_href = href_for(lang, "disciples-making-disciples")
            courses_href = href_for(lang, "courses")
            missiology_href = href_for(lang, "courses/missiology")
            stats = self.dmd_block({"type": "stats", "items": data["stats"]}, lang, data)
            toc = "".join(
                f'<a href="#{esc(item["id"])}">{text(item["label"])}</a>'
                for item in data["toc"]
            )
            hero = (
                '<section class="dmd-hero">'
                '<div class="dmd-hero-grid">'
                "<div>"
                f'<p class="kicker">{text(data["kicker"])}</p>'
                f'<h1>{text(data["headline"])}</h1>'
                f'<p class="dmd-hero-sub">{text(data["subline"])}</p>'
                '<div class="dmd-actions">'
                f'<a class="button" href="{esc(href_for(lang, "start-a-mission-school"))}">{text(data["startSchool"])}</a>'
                f'<a class="button" href="{esc(search)}"{anchor_attrs(search)}>{text(data["findGroup"])}</a>'
                f'<a class="button dmd-button-outline" href="/ecq/">{text(data["askCoach"])}</a>'
                "</div>"
                f'<p class="dmd-hero-credit">{text(data["heroCredit"])}</p>'
                "</div>"
                f"{stats}"
                "</div>"
                f'<p class="lead dmd-frame">{text(data["lead"])}</p>'
                "</section>"
            )
            cell = data["cell"]
            beside = data["alongside"]
            home = data["home"]
            mapped = data["map"]
            sections = (
                '<section class="dmd-section" id="cell" aria-labelledby="cell-title">'
                f'<h2 id="cell-title">{text(cell["heading"])}</h2>'
                '<div class="dmd-aside">'
                "<div>"
                f'<p>{text(cell["adopt"])}</p>'
                f'<p>{text(cell["pray"])}</p>'
                f'{linked(search, weeks["searchLink"], with_note=True)}'
                "</div>"
                '<aside class="dmd-path-card">'
                f'<h3>{text(beside["heading"])}</h3>'
                f'<p>{text(beside["text"])}</p>'
                f'<a class="button" href="{esc(dmd_href)}">{text(beside["link"])}</a>'
                "</aside></div></section>"
                '<section class="dmd-section" id="weeks" aria-labelledby="weeks-title">'
                f'<h2 id="weeks-title">{text(weeks["heading"])}</h2>'
                f'<p>{text(weeks["intro"])}</p>'
                f'<ol class="mdmd-weeks" aria-label="{text(weeks["listLabel"])}">{week_items}</ol>'
                '<p class="mdmd-legend">'
                f'<span><i></i>{text(weeks["legendPrep"])}</span>'
                f'<span class="mdmd-go"><i></i>{text(weeks["legendTrip"])}</span>'
                "</p>"
                '<div class="dmd-aside">'
                '<div class="mdmd-band">'
                f'<h3>{text(weeks["prepTitle"])}</h3>'
                f'<p>{text(weeks["prep"])}</p>'
                f'{linked(missiology_href, weeks["startLink"])}'
                f'{linked(courses_href, weeks["allCourses"])}'
                "</div>"
                '<div class="mdmd-band mdmd-go">'
                f'<h3>{text(weeks["tripTitle"])}</h3>'
                f'<p>{text(weeks["trip"])}</p>'
                f'{linked("/resources/gods-story/", weeks["storyLink"], with_note=True)}'
                "</div></div>"
                f'<aside class="dmd-note mdmd-stretch" role="note"><p>{text(weeks["stretch"])}</p></aside>'
                "</section>"
                '<section class="dmd-section" id="map" aria-labelledby="map-title">'
                f'<h2 id="map-title">{text(mapped["heading"])}</h2>'
                f'<p>{text(mapped["intro"])}</p>'
                f'{steps(mapped["steps"])}'
                f'<aside class="dmd-credit"><p>{text(data["credit"])}</p></aside>'
                "</section>"
                '<section class="dmd-section" id="home" aria-labelledby="home-title">'
                f'<h2 id="home-title">{text(home["heading"])}</h2>'
                f'<p>{text(home["intro"])}</p>'
                f'{steps(home["steps"])}'
                f'{linked(survey, home["reportLink"], with_note=True)}'
                "</section>"
                '<section class="dmd-section" id="coach" aria-labelledby="coach-title">'
                f'<h2 id="coach-title">{text(data["coach"]["heading"])}</h2>'
                f'<p>{link_phrase(self.tx(data["coach"]["text"], lang), self.tx(data["coach"]["link"], lang), visit_href)}</p>'
                "</section>"
            )
            title = self.tx(data["title"], lang)
            description = self.tx(data["description"], lang)
            body = (
                '<header class="masthead dmd-masthead">'
                f"{hero}"
                f'<nav class="dmd-toc" aria-label="{esc(self.ui["onThisPage"][lang])}">{toc}</nav>'
                '<article class="prose dmd">'
                f"{sections}"
                "</article></header>\n"
            )
            page = self.document(
                lang,
                route,
                title,
                description,
                body,
                self.jsonld("page", lang, route, title, description),
                "prose-page",
                og_image=f'{self.site["host"]}/assets/og/mission-disciples-making-mission-disciples-{lang}.jpg',
                og_alt=self.tx(data["ogAlt"], lang),
                extra_css="/assets/css/disciples.css",
            )
            page = self.with_step_player(page, "trip-path", title, start_label=self.ui["startCourseBtn"][lang], continue_label=self.ui["continueCourse"][lang])
            self.emit(self.out_path(lang, route), page)

    def render_start_school(self):
        route = "start-a-mission-school"
        copy = {
            "en": {
                "title": "Start a Mission School",
                "lead": "The school leader signs up, shares a join link, and students start the course on their own.",
                "take": "Take the course",
                "partnership": "Offered through the PCG Global Missions partnership with Mission One Eleven.",
                "step1": "The school leader signs up",
                "step1body": "A church that wants to start a school begins here. This is not an application to PTC.",
                "step2": "Share the join link and code",
                "step2body": "As soon as you sign up, the next page shows your school's join link and code. Share them with your students.",
                "register": "Sign up as school leader",
                "step3": "Students start the course",
                "step3body": "Students open the join link, enter their name and email, and start the course on their own.",
            },
            "es": {
                "title": "Empiece una escuela de misión",
                "lead": "El líder de la escuela se inscribe, comparte un enlace y los estudiantes empiezan el curso por su cuenta.",
                "take": "Tome el curso",
                "partnership": "Se ofrece mediante la colaboración de PCG Global Missions con Mission One Eleven.",
                "step1": "El líder de la escuela se inscribe",
                "step1body": "Una iglesia que quiere empezar una escuela comienza aquí. Esto no es una postulación a PTC.",
                "step2": "Comparta el enlace y el código",
                "step2body": "En cuanto se inscribe, la página siguiente muestra el enlace y el código de su escuela. Compártalos con sus estudiantes.",
                "register": "Regístrese como líder de la escuela",
                "step3": "Los estudiantes empiezan el curso",
                "step3body": "Los estudiantes abren el enlace, escriben su nombre y correo, y empiezan el curso por su cuenta.",
            },
            "pt": {
                "title": "Comece uma escola de missão",
                "lead": "O líder da escola se inscreve, compartilha um link e os alunos começam o curso por conta própria.",
                "take": "Faça o curso",
                "partnership": "Oferecida pela parceria do PCG Global Missions com a Mission One Eleven.",
                "step1": "O líder da escola se inscreve",
                "step1body": "Uma igreja que quer começar uma escola começa aqui. Isto não é uma candidatura ao PTC.",
                "step2": "Compartilhe o link e o código",
                "step2body": "Assim que você se inscreve, a página seguinte mostra o link e o código da sua escola. Compartilhe-os com os alunos.",
                "register": "Inscreva-se como líder da escola",
                "step3": "Os alunos começam o curso",
                "step3body": "Os alunos abrem o link, escrevem o nome e o e-mail, e começam o curso por conta própria.",
            },
            "fil": {
                "title": "Magsimula ng Mission School",
                "lead": "Ang lider ng paaralan ang mag-sign up, magbabahagi ng join link, at ang mga estudyante ang magsisimula ng kurso sa sarili nilang bilis.",
                "take": "Kunin ang kurso",
                "partnership": "Iniaalok sa pamamagitan ng pakikipagtulungan ng PCG Global Missions at Mission One Eleven.",
                "step1": "Mag-sign up ang lider ng paaralan",
                "step1body": "Ang iglesyang gustong magsimula ng paaralan ay nagsisimula rito. Hindi ito aplikasyon sa PTC.",
                "step2": "Ibahagi ang join link at code",
                "step2body": "Pagka-sign up, ipinapakita ng susunod na pahina ang join link at code ng inyong paaralan. Ibahagi ang mga ito sa mga estudyante.",
                "register": "Mag-sign up bilang lider ng paaralan",
                "step3": "Sinisimulan ng mga estudyante ang kurso",
                "step3body": "Binubuksan ng mga estudyante ang join link, inilalagay ang pangalan at email, at sinisimulan ang kurso sa sarili nilang bilis.",
            },
            "ceb": {
                "title": "Sugdi ang Mission School",
                "lead": "Ang lider sa eskwelahan mag-sign up, mopaambit sa join link, ug ang mga estudyante magsugod sa kurso sa ilang kaugalingon.",
                "take": "Kuhaa ang kurso",
                "partnership": "Gitanyag pinaagi sa pakigtambayayong sa PCG Global Missions ug Mission One Eleven.",
                "step1": "Mag-sign up ang lider sa eskwelahan",
                "step1body": "Ang iglesya nga buot magsugod ug eskwelahan nagsugod dinhi. Dili kini aplikasyon sa PTC.",
                "step2": "Ipaambit ang join link ug code",
                "step2body": "Human sa sign up, ang sunod nga panid nagpakita sa join link ug code sa inyong eskwelahan. Ipaambit kini sa mga estudyante.",
                "register": "Mag-sign up isip lider sa eskwelahan",
                "step3": "Ang mga estudyante magsugod sa kurso",
                "step3body": "Ablihan sa mga estudyante ang join link, isulat ang ngalan ug email, ug sugdan ang kurso sa ilang kaugalingon.",
            },
            "vi": {
                "title": "Bắt đầu một Mission School",
                "lead": "Người dẫn trường ghi danh, chia sẻ liên kết tham gia, và học viên tự bắt đầu khóa học.",
                "take": "Học khóa này",
                "partnership": "Được dâng qua sự hợp tác của PCG Global Missions với Mission One Eleven.",
                "step1": "Người dẫn trường ghi danh",
                "step1body": "Hội thánh muốn bắt đầu một trường thì bắt đầu tại đây. Đây không phải đơn xin vào PTC.",
                "step2": "Chia sẻ liên kết và mã",
                "step2body": "Ngay khi ghi danh, trang kế tiếp hiện liên kết và mã của trường. Hãy chia sẻ với học viên.",
                "register": "Ghi danh với tư cách người dẫn trường",
                "step3": "Học viên bắt đầu khóa học",
                "step3body": "Học viên mở liên kết, nhập tên và email, rồi tự bắt đầu khóa học.",
            },
            "id": {
                "title": "Mulai Mission School",
                "lead": "Pemimpin sekolah mendaftar, membagikan tautan bergabung, dan siswa memulai kursus sendiri.",
                "take": "Ikuti kursus",
                "partnership": "Ditawarkan melalui kerja sama PCG Global Missions dengan Mission One Eleven.",
                "step1": "Pemimpin sekolah mendaftar",
                "step1body": "Gereja yang ingin memulai sekolah mulai di sini. Ini bukan lamaran ke PTC.",
                "step2": "Bagikan tautan dan kode",
                "step2body": "Begitu Anda mendaftar, halaman berikutnya menampilkan tautan dan kode sekolah Anda. Bagikan kepada siswa.",
                "register": "Daftar sebagai pemimpin sekolah",
                "step3": "Siswa memulai kursus",
                "step3body": "Siswa membuka tautan, mengisi nama dan email, lalu memulai kursus sendiri.",
            },
        }
        for lang in self.langs_for(route):
            if lang in copy:
                text = copy[lang]
            else:
                strings = self.edition_tables[lang]["strings"]
                text = {key: strings.get(english, english) for key, english in copy["en"].items()}
            apply_href = self.published_href(lang, "start-a-mission-school/register")
            body = (
                '<header class="masthead">'
                '<p class="kicker">PCG Global Missions</p>'
                f'<h1>{esc(text["title"])}</h1>'
                f'<p class="lead">{esc(text["lead"])}</p>'
                f'<div class="course-launch">'
                f'<a class="button start-course" href="{esc(self.semester_href(lang, query=lang not in ("en",)))}#step-0">{esc(text.get("take") or "Take the course")}</a></div>'
                f'<p>{esc(text["partnership"])}</p>'
                "</header>"
                '<article class="prose">'
                "<ol>"
                "<li>"
                f'<h2>{esc(text["step1"])}</h2>'
                f'<p>{esc(text["step1body"])}</p>'
                f'<p><a class="button secondary" href="{esc(apply_href)}">{esc(text["register"])}</a></p>'
                "</li>"
                "<li>"
                f'<h2>{esc(text["step2"])}</h2>'
                f'<p>{esc(text["step2body"])}</p>'
                "</li>"
                "<li>"
                f'<h2>{esc(text["step3"])}</h2>'
                f'<p>{esc(text["step3body"])}</p>'
                "</li>"
                "</ol>"
                "</article>"
            )
            self.emit(
                self.out_path(lang, route),
                self.document(
                    lang,
                    route,
                    text["title"],
                    self.search_blurb(text["lead"], text["partnership"]),
                    self.with_figure("courses/missiology", body, provider="moe"),
                    self.jsonld("page", lang, route, text["title"], self.search_blurb(text["lead"], text["partnership"])),
                    "course-page",
                ),
            )

    def render_cohort_pages(self):
        courses = [
            ("missiology", {
                "en": "Missiology of Unreached People Groups (6 weeks, Mission One Eleven)",
                "es": "Misiología de los grupos étnicos no alcanzados (6 semanas, Mission One Eleven)",
                "pt": "Missiologia dos povos não alcançados (6 semanas, Mission One Eleven)",
            }),
            ("acts", {"en": "Book of Acts", "es": "Libro de los Hechos", "pt": "Livro de Atos"}),
            ("ethics", {"en": "Church and Contemporary Moral Issues", "es": "La iglesia y los dilemas morales contemporáneos", "pt": "A igreja e as questões morais contemporâneas"}),
            ("formation", {"en": "Spiritual Formation in a Missional Context", "es": "Formación espiritual en un contexto misional", "pt": "Formação espiritual em um contexto missional"}),
            ("orality", {"en": "Methods of Orality", "es": "Métodos de oralidad", "pt": "Métodos de oralidade"}),
            ("mentoring", {"en": "Mentoring", "es": "Mentoreo", "pt": "Mentoria"}),
            ("practicum", {"en": "Mission One Eleven Practicum", "es": "Práctica de Mission One Eleven", "pt": "Estágio do Mission One Eleven"}),
            ("level2", {"en": "Level 2 Track", "es": "Nivel 2", "pt": "Nível 2"}),
        ]
        copy = {
            "en": {
                "title": "Start your mission school",
                "lead": "The school leader signs up here. This is not an application to PTC. You get a join link and code to share with students.",
                "partnership": "Offered through the PCG Global Missions partnership with Mission One Eleven.",
                "leader": "Leader name",
                "email": "Email",
                "phone": "Phone or WhatsApp (optional)",
                "church": "Church or ministry",
                "city": "City",
                "country": "Country",
                "course": "Course",
                "start": "Planned start date",
                "consent": "I agree that PTC may email me about this school and keep this record for review.",
                "submit": "Sign up as school leader",
                "failed": "The sign-up could not be sent. Please try again later.",
                "created": "Your school is signed up. Share this join link and code with your students.",
                "codeLabel": "Join code",
                "test": "Test mode. No email was sent.",
                "joinTitle": "Join your school",
                "joinLead": "Enter your name and email to start the course.",
                "member": "Your name",
                "joinSubmit": "Join and start the course",
                "joined": "You are in. The course is opening.",
                "invalid": "This join link is not valid.",
                "testName": "Test school",
                "device": "Course progress stays on this device.",
            },
            "es": {
                "title": "Empiece su escuela de misión",
                "lead": "El líder de la escuela se inscribe aquí. Esto no es una postulación a PTC. Recibe un enlace y un código para compartir con los estudiantes.",
                "partnership": "Se ofrece mediante la colaboración de PCG Global Missions con Mission One Eleven.",
                "leader": "Nombre del líder",
                "email": "Correo",
                "phone": "Teléfono o WhatsApp (opcional)",
                "church": "Iglesia o ministerio",
                "city": "Ciudad",
                "country": "País",
                "course": "Curso",
                "start": "Fecha prevista de inicio",
                "consent": "Acepto que PTC me escriba sobre esta escuela y conserve este registro para su revisión.",
                "submit": "Regístrese como líder de la escuela",
                "failed": "No se pudo enviar la inscripción. Intente más tarde.",
                "created": "Su escuela está inscrita. Comparta este enlace y este código con sus estudiantes.",
                "codeLabel": "Código para unirse",
                "test": "Modo de prueba. No se envió ningún correo.",
                "joinTitle": "Únase a su escuela",
                "joinLead": "Escriba su nombre y correo para empezar el curso.",
                "member": "Su nombre",
                "joinSubmit": "Unirse y empezar el curso",
                "joined": "Usted ya está. El curso se está abriendo.",
                "invalid": "Este enlace para unirse no es válido.",
                "testName": "Escuela de prueba",
                "device": "El avance del curso queda en este dispositivo.",
            },
            "pt": {
                "title": "Comece a sua escola de missão",
                "lead": "O líder da escola se inscreve aqui. Isto não é uma candidatura ao PTC. Você recebe um link e um código para compartilhar com os alunos.",
                "partnership": "Oferecida pela parceria do PCG Global Missions com a Mission One Eleven.",
                "leader": "Nome do líder",
                "email": "E-mail",
                "phone": "Telefone ou WhatsApp (opcional)",
                "church": "Igreja ou ministério",
                "city": "Cidade",
                "country": "País",
                "course": "Curso",
                "start": "Data prevista de início",
                "consent": "Concordo que o PTC me escreva sobre esta escola e guarde este registro para revisão.",
                "submit": "Inscreva-se como líder da escola",
                "failed": "Não foi possível enviar a inscrição. Tente mais tarde.",
                "created": "A sua escola está inscrita. Compartilhe este link e este código com os alunos.",
                "codeLabel": "Código para entrar",
                "test": "Modo de teste. Nenhum e-mail foi enviado.",
                "joinTitle": "Entre na sua escola",
                "joinLead": "Escreva o seu nome e e-mail para começar o curso.",
                "member": "O seu nome",
                "joinSubmit": "Entrar e começar o curso",
                "joined": "Você já entrou. O curso está abrindo.",
                "invalid": "Este link para entrar não é válido.",
                "testName": "Escola de teste",
                "device": "O progresso do curso fica neste dispositivo.",
            },
            "fil": {
                "title": "Simulan ang inyong mission school",
                "lead": "Dito nag-sign up ang lider ng paaralan. Hindi ito aplikasyon sa PTC. Makakakuha kayo ng join link at code na ibabahagi sa mga estudyante.",
                "partnership": "Iniaalok sa pamamagitan ng pakikipagtulungan ng PCG Global Missions at Mission One Eleven.",
                "leader": "Pangalan ng lider",
                "email": "Email",
                "phone": "Telepono o WhatsApp (opsyonal)",
                "church": "Iglesya o ministeryo",
                "city": "Lungsod",
                "country": "Bansa",
                "course": "Kurso",
                "start": "Planong petsa ng simula",
                "consent": "Sumasang-ayon ako na maaari akong i-email ng PTC tungkol sa paaralang ito at itago ang tala na ito para sa pagsusuri.",
                "submit": "Mag-sign up bilang lider ng paaralan",
                "failed": "Hindi naipadala ang sign-up. Subukan muli mamaya.",
                "created": "Naka-sign up na ang inyong paaralan. Ibahagi ang join link at code na ito sa mga estudyante.",
                "codeLabel": "Join code",
                "test": "Test mode. Walang email na ipinadala.",
                "joinTitle": "Sumali sa inyong paaralan",
                "joinLead": "Ilagay ang pangalan at email para simulan ang kurso.",
                "member": "Ang iyong pangalan",
                "joinSubmit": "Sumali at simulan ang kurso",
                "joined": "Kasali ka na. Binubuksan ang kurso.",
                "invalid": "Hindi wasto ang join link na ito.",
                "testName": "Paaralan ng pagsubok",
                "device": "Nasa aparatong ito ang progreso ng kurso.",
            },
            "ceb": {
                "title": "Sugdi ang inyong mission school",
                "lead": "Dinhi mag-sign up ang lider sa eskwelahan. Dili kini aplikasyon sa PTC. Makadawat kamo ug join link ug code nga ipaambit sa mga estudyante.",
                "partnership": "Gitanyag pinaagi sa pakigtambayayong sa PCG Global Missions ug Mission One Eleven.",
                "leader": "Ngalan sa lider",
                "email": "Email",
                "phone": "Telepono o WhatsApp (opsyonal)",
                "church": "Iglesya o ministeryo",
                "city": "Siyudad",
                "country": "Nasud",
                "course": "Kurso",
                "start": "Planong petsa sa pagsugod",
                "consent": "Uyon ako nga mahimong i-email ako sa PTC bahin niini nga eskwelahan ug tipigan kini nga tala alang sa pagsusi.",
                "submit": "Mag-sign up isip lider sa eskwelahan",
                "failed": "Wala mapadala ang sign-up. Sulayi pag-usab unya.",
                "created": "Naka-sign up na ang inyong eskwelahan. Ipaambit kini nga join link ug code sa mga estudyante.",
                "codeLabel": "Join code",
                "test": "Test mode. Walay email nga gipadala.",
                "joinTitle": "Apil sa inyong eskwelahan",
                "joinLead": "Isulat ang ngalan ug email aron sugdan ang kurso.",
                "member": "Ang imong ngalan",
                "joinSubmit": "Apil ug sugdi ang kurso",
                "joined": "Apil na ka. Giablihan ang kurso.",
                "invalid": "Dili balido kini nga join link.",
                "testName": "Eskwelahan sa pagsulay",
                "device": "Ang pag-uswag sa kurso anaa niini nga device.",
            },
            "vi": {
                "title": "Bắt đầu mission school của bạn",
                "lead": "Người dẫn trường ghi danh tại đây. Đây không phải đơn xin vào PTC. Bạn nhận liên kết và mã để chia sẻ với học viên.",
                "partnership": "Được dâng qua sự hợp tác của PCG Global Missions với Mission One Eleven.",
                "leader": "Tên người dẫn",
                "email": "Email",
                "phone": "Điện thoại hoặc WhatsApp (không bắt buộc)",
                "church": "Hội thánh hoặc mục vụ",
                "city": "Thành phố",
                "country": "Quốc gia",
                "course": "Khóa học",
                "start": "Ngày dự kiến bắt đầu",
                "consent": "Tôi đồng ý để PTC gửi email cho tôi về trường này và giữ bản ghi này để xem xét.",
                "submit": "Ghi danh với tư cách người dẫn trường",
                "failed": "Không gửi được bản ghi danh. Hãy thử lại sau.",
                "created": "Trường của bạn đã được ghi danh. Hãy chia sẻ liên kết và mã này với học viên.",
                "codeLabel": "Mã tham gia",
                "test": "Chế độ thử. Không có email nào được gửi.",
                "joinTitle": "Tham gia trường của bạn",
                "joinLead": "Nhập tên và email để bắt đầu khóa học.",
                "member": "Tên của bạn",
                "joinSubmit": "Tham gia và bắt đầu khóa học",
                "joined": "Bạn đã vào. Khóa học đang mở.",
                "invalid": "Liên kết tham gia này không hợp lệ.",
                "testName": "Trường thử",
                "device": "Tiến độ khóa học ở trên thiết bị này.",
            },
            "id": {
                "title": "Mulai mission school Anda",
                "lead": "Pemimpin sekolah mendaftar di sini. Ini bukan lamaran ke PTC. Anda mendapat tautan dan kode untuk dibagikan kepada siswa.",
                "partnership": "Ditawarkan melalui kerja sama PCG Global Missions dengan Mission One Eleven.",
                "leader": "Nama pemimpin",
                "email": "Email",
                "phone": "Telepon atau WhatsApp (opsional)",
                "church": "Gereja atau pelayanan",
                "city": "Kota",
                "country": "Negara",
                "course": "Kursus",
                "start": "Tanggal mulai yang direncanakan",
                "consent": "Saya setuju PTC boleh mengirim email kepada saya tentang sekolah ini dan menyimpan catatan ini untuk ditinjau.",
                "submit": "Daftar sebagai pemimpin sekolah",
                "failed": "Pendaftaran tidak terkirim. Coba lagi nanti.",
                "created": "Sekolah Anda sudah terdaftar. Bagikan tautan dan kode ini kepada siswa.",
                "codeLabel": "Kode bergabung",
                "test": "Mode uji. Tidak ada email yang dikirim.",
                "joinTitle": "Bergabung dengan sekolah Anda",
                "joinLead": "Isi nama dan email untuk memulai kursus.",
                "member": "Nama Anda",
                "joinSubmit": "Bergabung dan mulai kursus",
                "joined": "Anda sudah masuk. Kursus sedang dibuka.",
                "invalid": "Tautan bergabung ini tidak valid.",
                "testName": "Sekolah uji",
                "device": "Kemajuan kursus tetap di perangkat ini.",
            },
        }
        req = '<span class="req" aria-hidden="true">*</span>'
        for lang in MENU_LANGS:
            if lang in copy:
                text = copy[lang]
            else:
                strings = self.edition_tables[lang]["strings"]
                text = {key: strings.get(english, english) for key, english in copy["en"].items()}
            options = "".join(
                f'<option value="{esc(key)}"{" selected" if key == "missiology" else ""}>'
                f'{esc(label.get(lang) or self.edition_tables.get(lang, {}).get("strings", {}).get(label["en"]) or label["en"])}'
                f"</option>"
                for key, label in courses
            )
            register = f'''<header class="masthead"><p class="kicker">PCG Global Missions</p><h1>{esc(text["title"])}</h1><p class="lead">{esc(text["lead"])}</p><p>{esc(text["partnership"])}</p></header>
{self.edition_nav(lang, "start-a-mission-school/register")}
<article class="prose catalog">
<form id="cohort-register" class="submit-form" action="/api/cohort" method="post" data-lang="{lang}" data-failed="{esc(text["failed"])}">
<p class="hp" aria-hidden="true"><label>Company <input type="text" name="company" tabindex="-1" autocomplete="off"></label></p>
<label for="cohort-leader">{esc(text["leader"])} {req}</label>
<input id="cohort-leader" name="leader" type="text" required maxlength="120" autocomplete="name">
<label for="cohort-email">{esc(text["email"])} {req}</label>
<input id="cohort-email" name="email" type="email" required maxlength="200" autocomplete="email" inputmode="email">
<label for="cohort-phone">{esc(text["phone"])}</label>
<input id="cohort-phone" name="phone" type="tel" maxlength="40" autocomplete="tel" inputmode="tel">
<label for="cohort-church">{esc(text["church"])} {req}</label>
<input id="cohort-church" name="church" type="text" required maxlength="200" autocomplete="organization">
<label for="cohort-city">{esc(text["city"])} {req}</label>
<input id="cohort-city" name="city" type="text" required maxlength="80" autocomplete="address-level2">
<label for="cohort-country">{esc(text["country"])} {req}</label>
<input id="cohort-country" name="country" type="text" required maxlength="80" autocomplete="country-name">
<label for="cohort-course">{esc(text["course"])} {req}</label>
<select id="cohort-course" name="course" required>{options}</select>
<label for="cohort-start">{esc(text["start"])} {req}</label>
<input id="cohort-start" name="start" type="date" required>
<ul class="checks"><li><label><input type="checkbox" name="consent" value="yes" required> {esc(text["consent"])}</label></li></ul>
<button type="submit">{esc(text["submit"])}</button>
<p id="cohort-status" role="status"></p>
</form>
<div id="cohort-created" class="apply-thanks" hidden>
<h2>{esc(text["created"])}</h2>
<p><a id="cohort-join-link" href="{href_for(lang, "start-a-mission-school/join")}"></a></p>
<p>{esc(text["codeLabel"])}: <strong id="cohort-code"></strong></p>
<p>{esc(text["device"])}</p>
<p id="cohort-test-note" hidden>{esc(text["test"])}</p>
</div>
</article>
<script src="/assets/js/cohort.js"></script>'''
            self.emit(
                self.out_path(lang, "start-a-mission-school/register"),
                self.document(
                    lang,
                    "start-a-mission-school/register",
                    text["title"],
                    text["lead"],
                    register,
                    self.jsonld("page", lang, "start-a-mission-school/register", text["title"], text["lead"]),
                    "course-page",
                ),
            )
            join = f'''<header class="masthead"><p class="kicker">PCG Global Missions</p><h1>{esc(text["joinTitle"])}</h1><p class="lead">{esc(text["joinLead"])}</p><p>{esc(text["partnership"])}</p></header>
{self.edition_nav(lang, "start-a-mission-school/join")}
<article class="prose catalog">
<p id="cohort-invalid" hidden>{esc(text["invalid"])}</p>
<form id="cohort-join" class="submit-form" action="/api/cohort" method="post" data-lang="{lang}" data-failed="{esc(text["failed"])}" data-test-name="{esc(text["testName"])}">
<p class="hp" aria-hidden="true"><label>Company <input type="text" name="company" tabindex="-1" autocomplete="off"></label></p>
<h2 id="cohort-join-name"></h2>
<label for="member-name">{esc(text["member"])} {req}</label>
<input id="member-name" name="memberName" type="text" required maxlength="120" autocomplete="name">
<label for="member-email">{esc(text["email"])} {req}</label>
<input id="member-email" name="memberEmail" type="email" required maxlength="200" autocomplete="email" inputmode="email">
<button type="submit">{esc(text["joinSubmit"])}</button>
<p id="cohort-join-status" role="status"></p>
</form>
<div id="cohort-joined" class="apply-thanks" hidden>
<h2>{esc(text["joined"])}</h2>
<p>{esc(text["device"])}</p>
</div>
</article>
<script src="/assets/js/cohort.js"></script>'''
            self.emit(
                self.out_path(lang, "start-a-mission-school/join"),
                self.document(
                    lang,
                    "start-a-mission-school/join",
                    text["joinTitle"],
                    self.search_blurb(text["joinLead"], text["partnership"]),
                    join,
                    self.jsonld("page", lang, "start-a-mission-school/join", text["joinTitle"], self.search_blurb(text["joinLead"], text["partnership"])),
                    "course-page",
                ),
            )

    def render_verify(self):
        lang = "en"
        title = "Certificate record"
        description = "This page shows the name, course, date, and certificate number carried in a completion record."
        body = '''<header class="masthead"><p class="kicker">PTC</p><h1>Certificate record</h1>
<p class="lead">Open this page from the code on a completion record.</p></header>
<article class="prose" id="verify-card">
<p id="verify-status">Waiting for a completion record.</p>
<dl class="verify-fields">
<div><dt>Name</dt><dd id="v-name"></dd></div>
<div><dt>Course</dt><dd id="v-course"></dd></div>
<div><dt>Date</dt><dd id="v-date"></dd></div>
<div><dt>Certificate number</dt><dd id="v-id"></dd></div>
</dl>
</article>
<script src="/assets/js/verify.js"></script>'''
        html = self.document(
            lang,
            "verify",
            title,
            description,
            body,
            self.jsonld("page", lang, "verify", title, description),
            "course-page",
            english_only=True,
        )
        html = html.replace('content="index, follow"', 'content="noindex, nofollow"', 1)
        self.emit(self.out_path(lang, "verify"), html)

    def sitemap(self):
        routes = ["", "courses", "courses/messenger", "about", "about/karl-hargestam", "contact", "enroll", "apply", "privacy", "terms", "copyright", "submit", "resources/short-hand-gospel", "resources/gods-story", "disciples-making-disciples", "mission-disciples-making-mission-disciples", "start-a-mission-school", "start-a-mission-school/register", "start-a-mission-school/join", "ecq", "courses/missiology/semester", "courses/missiology/group"]
        routes.extend(f"courses/{course['id']}" for course in self.courses)
        urls = []
        for route in routes:
            if route == "courses/missiology/semester":
                codes = ("en",)
            else:
                codes = self.langs_for(route)
            for lang in codes:
                loc = canonical_for(self.site, lang, route)
                if route == "courses/missiology/semester":
                    base = loc
                    alternates = f'<xhtml:link rel="alternate" hreflang="en" href="{base}"/>'
                    alternates += "".join(
                        f'<xhtml:link rel="alternate" hreflang="{code}" href="{base}?lang={code}"/>'
                        for code in SEMESTER_LANGS
                        if code != "en"
                    )
                else:
                    alternates = "".join(
                        f'<xhtml:link rel="alternate" hreflang="{code}" href="{canonical_for(self.site, code, route)}"/>'
                        for code in codes
                    )
                alternates += f'<xhtml:link rel="alternate" hreflang="x-default" href="{canonical_for(self.site, "en", route)}"/>'
                urls.append(
                    f"  <url><loc>{loc}</loc><lastmod>{self.lastmod_for(route)}</lastmod>{alternates}</url>"
                )
        xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(urls)
            + "\n</urlset>\n"
        )
        self.emit("sitemap.xml", xml)

    def lastmod_for(self, route):
        """Content-modified date for this route, not the deploy date."""
        found = self.lastmod.get(route)
        if not found:
            raise SystemExit(f"sitemap lastmod missing for {route}")
        return found

    def home_jsonld(self, lang, title, description):
        org, website = self.org_and_website()
        url = canonical_for(self.site, lang, "")
        page = {
            "@type": "WebPage",
            "@id": url + "#webpage",
            "url": url,
            "name": title,
            "description": description,
            "inLanguage": lang,
            "isPartOf": {"@id": self.site["host"] + "/#website"},
            "publisher": {"@id": self.site["host"] + "/#organization"},
            "about": {"@id": self.site["host"] + "/#organization"},
        }
        data = {"@context": "https://schema.org", "@graph": [org, website, page]}
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

    def apply_home_seo(self, text, lang):
        seo = self.site["homeSeo"]
        title = seo["title"][lang]
        description = seo["description"][lang]
        heading = seo["h1"][lang]
        text = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", text, count=1, flags=re.S)
        for attr in ('property="og:title"', 'name="twitter:title"'):
            text = re.sub(rf'(<meta {attr} content=")[^"]*"', rf'\1{esc(title)}"', text, count=1)
        for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            text = re.sub(rf'(<meta {attr} content=")[^"]*"', rf'\1{esc(description)}"', text, count=1)
        text = re.sub(
            r'(<h1 id="consortium-name">).*?(</h1>)',
            rf'\1{esc(heading)}\2',
            text,
            count=1,
            flags=re.S,
        )
        canon = canonical_for(self.site, lang, "")
        text = re.sub(r'(<link rel="canonical" href=")[^"]*"', rf'\1{canon}"', text, count=1)
        text = re.sub(r'(<meta property="og:url" content=")[^"]*"', rf'\1{canon}"', text, count=1)
        script = self.home_jsonld(lang, title, description)
        text = re.sub(
            r'<script type="application/ld\+json">.*?</script>',
            script,
            text,
            count=1,
            flags=re.S,
        )

        def add_keywords(match):
            content = match.group(1)
            if "PTC Online" in content:
                return match.group(0)
            return f'<meta name="keywords" content="PTC Online, ptconline, {content}"'

        text = re.sub(r'<meta name="keywords" content="([^"]*)"', add_keywords, text, count=1)
        return text
        xml = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(urls)
            + "\n</urlset>\n"
        )
        self.emit("sitemap.xml", xml)

    def translate_fragment(self, fragment, table):
        def text_node(match):
            raw = match.group(1)
            key = re.sub(r"\s+", " ", raw).strip()
            if key not in table:
                return match.group(0)
            lead = raw[: len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()) :]
            return ">" + lead + esc(table[key]) + trail + "<"

        fragment = re.sub(r">([^<]*)<", text_node, fragment)

        def attr(match):
            name, value = match.group(1), match.group(2)
            key = re.sub(r"\s+", " ", html.unescape(value)).strip()
            if key not in table:
                return match.group(0)
            return f'{name}="{esc(table[key])}"'

        return re.sub(r'\b(aria-label|alt|content)="([^"]*)"', attr, fragment)

    def translate_markup(self, text, table):
        parts = re.split(r"(<script\b[^>]*>.*?</script>)", text, flags=re.S | re.I)
        return "".join(
            part if part.lower().startswith("<script") else self.translate_fragment(part, table)
            for part in parts
        )

    def edition_home(self, lang):
        """Filipino, Cebuano, Vietnamese and Indonesian homepages, from the English page."""
        text = (ROOT / "index.html").read_text(encoding="utf-8")
        text = text.replace('src="assets/', 'src="/assets/')
        rtl = ' dir="rtl"' if lang in RTL_CODES else ""
        text = text.replace('<html lang="en">', f'<html lang="{lang}"{rtl}>', 1)
        text = text.replace('content="en_US"', f'content="{self.site["locale"][lang]}"', 1)
        home = canonical_for(self.site, lang, "")
        text = text.replace('rel="canonical" href="https://ptconline.global"', f'rel="canonical" href="{home}"', 1)
        text = text.replace('property="og:url" content="https://ptconline.global"', f'property="og:url" content="{home}"', 1)
        text = text.replace('"inLanguage": "en"', f'"inLanguage": "{lang}"', 1)
        text = text.replace('"url": "https://ptconline.global/"', f'"url": "https://ptconline.global/{lang}/"', 1)
        text = text.replace('"url": "https://ptconline.global"', f'"url": "https://ptconline.global/{lang}"', 1)
        text = text.replace('https://ptconline.global/#webpage', f'https://ptconline.global/{lang}#webpage')
        text = text.replace('https://ptconline.global/#organization', f'https://ptconline.global/{lang}#organization')
        swaps = (
            ('href="/start-a-mission-school/"', f'href="/{lang}/start-a-mission-school/"'),
            ('href="/disciples-making-disciples/"', f'href="/{lang}/disciples-making-disciples/"'),
            ('href="/courses/missiology/#ways"', f'href="/{lang}/courses/missiology/#ways"'),
            ('href="/courses/missiology/group/"', f'href="/{lang}/courses/missiology/group/"'),
            ('href="/courses/missiology/semester/"', f'href="{self.semester_href(lang)}"'),
            ('href="/courses/missiology/"', f'href="/{lang}/courses/missiology/"'),
        )
        for old, new in swaps:
            text = text.replace(old, new)
        return self.translate_markup(text, self.edition_tables[lang]["strings"])

    def native_ministries_block(self, lang, indent):
        """A quiet band under the hero. It does not sit inside the hero."""
        pack = minister_bundle(lang)
        query = "" if lang == "en" else f"?lang={lang}"

        def chip(code, href):
            current = ' aria-current="true"' if code == lang else ""
            return (
                f'<a href="{href}" lang="{code}" hreflang="{code}"{current}>'
                f"{esc(MENU_NAMES[code])}</a>"
            )

        langs = (
            chip("nv", "/nv/")
            + chip("cro", "/cro/")
            + chip("lkt", "/lkt/")
        )
        levels = (
            f'<a href="/minister-studies/exhorter/{query}">{esc(pack["exName"])}</a>'
            f'<a href="/minister-studies/licensed/{query}">{esc(pack["liName"])}</a>'
            f'<a href="/minister-studies/ordained/{query}">{esc(pack["orName"])}</a>'
            f'<a href="/minister-studies/world-missions/{query}">World Missions</a>'
            f'<a href="/minister-studies/forerunner/{query}">Forerunner</a>'
        )
        inner = indent + "  "
        lines = [
            f'{indent}<section class="nam-band" aria-labelledby="nam-heading">',
            f'{inner}<div class="nam-band-inner">',
            f'{inner}  <p class="nam-kicker">Native American Ministries</p>',
            f'{inner}  <h2 id="nam-heading">{esc(pack["namTitle"])}</h2>',
            f'{inner}  <p>{esc(pack["namLead"])}</p>',
            f'{inner}  <div class="nam-langs">{langs}</div>',
            f'{inner}  <p><a href="/minister-studies/{query}">{esc(pack["series"])}</a></p>',
            f'{inner}  <p>{esc(pack["namCred"])}</p>',
            f'{inner}  <div class="nam-levels">{levels}</div>',
            f'{inner}  <p class="nam-note">{esc(pack["namCert"])}</p>',
            (
                f'{inner}  <p><a class="nam-mission" href="https://www.pcgmission.org/native-american/" '
                f'target="_blank" rel="noopener noreferrer">{esc(pack["namMission"])}</a></p>'
            ),
            f'{inner}</div>',
            f'{indent}</section>',
        ]
        return "\n".join(lines) + "\n"

    def install_native_ministries(self, text, lang):
        text = re.sub(
            r"[ \t]*<section class=\"nam-band\"[\s\S]*?</section>[ \t]*\n",
            "",
            text,
            count=1,
        )
        text = re.sub(
            r"\n[ \t]*\n([ \t]*<section class=\"leader-training\")",
            r"\n\1",
            text,
            count=1,
        )
        match = re.search(r"^([ \t]*)<section class=\"leader-training\"", text, re.M)
        if not match:
            raise SystemExit(f"home {lang}: leader training missing")
        block = self.native_ministries_block(lang, match.group(1))
        return text[: match.start()] + block + text[match.start() :]

    def install_leader_training(self, text, lang):
        """A short leader-training block on every home page. The hero stays as it is."""
        pack = minister_bundle(lang)
        query = "" if lang == "en" else f"?lang={lang}"
        def card(level, name, mark):
            return (
                f'<a class="leader-card" href="/minister-studies/{level}/{query}">'
                f"<strong>{esc(name)}</strong><span>{esc(mark)}</span></a>"
            )
        block = (
            '        <section class="leader-training" aria-labelledby="leader-training-heading">\n'
            f'          <p class="section-label">{esc(pack["series"])}</p>\n'
            f'          <h2 id="leader-training-heading">{esc(pack["next"])}</h2>\n'
            f'          <p>{esc(pack["line"])}</p>\n'
            '          <div class="leader-cards">\n'
            f'            {card("exhorter", pack["exName"], pack["exMark"])}\n'
            f'            {card("licensed", pack["liName"], pack["liMark"])}\n'
            f'            {card("ordained", pack["orName"], pack["orMark"])}\n'
            f'            {card("world-missions", "World Missions", "Missionary Development Path")}\n'
            f'            {card("forerunner", "Forerunner", "Going First")}\n'
            "          </div>\n"
            f'          <p>{esc(pack["national"])}</p>\n'
            "        </section>\n"
        )
        needle = '<section class="vision-section"'
        if needle not in text:
            raise SystemExit(f"home {lang}: vision section missing")
        text = re.sub(
            r"(?:[ \t]*\n)*[ \t]*<section class=\"leader-training\"[\s\S]*?</section>\n",
            "",
            text,
            count=1,
        )
        replacement = "\n" + block + "        " + needle
        if replacement in text:
            return text
        return text.replace(needle, replacement, 1)

    def mission_app_card(self, lang):
        """Small home card. The official gateway is pcgmission.org/app/."""
        lead = self.ui["pcgMissionLead"].get(lang) or self.phrase(
            lang, self.ui["pcgMissionLead"]["en"], "pcgMissionLead"
        )
        label = self.ui["pcgMissionApp"].get(lang) or self.phrase(
            lang, self.ui["pcgMissionApp"]["en"], "pcgMissionApp"
        )
        href = esc(self.site["pcgMissionAppUrl"])
        return (
            '        <aside class="mission-app-card" aria-labelledby="mission-app-title">\n'
            '          <div class="mission-app-card-inner">\n'
            '            <p class="mission-app-kicker">PCG Global Missions</p>\n'
            '            <p class="mission-app-title" id="mission-app-title">PCG Mission</p>\n'
            f"            <p class=\"mission-app-lead\">{esc(lead)}</p>\n"
            f'            <a href="{href}" target="_blank" rel="noopener noreferrer">{esc(label)}'
            ' <span aria-hidden="true">↗</span></a>\n'
            "          </div>\n"
            "        </aside>"
        )

    def install_mission_app_card(self, text, lang, rel):
        card = self.mission_app_card(lang)
        if 'class="mission-app-card"' in text:
            updated, count = re.subn(
                r"[ \t]*<aside class=\"mission-app-card\".*?</aside>",
                card,
                text,
                count=1,
                flags=re.S,
            )
            if count != 1:
                raise SystemExit(f"{rel}: PCG Mission card could not be refreshed")
            return updated
        needle = '<section class="collaboration-section"'
        if needle not in text:
            raise SystemExit(f"{rel}: collaboration section missing")
        return text.replace(needle, card + "\n\n        " + needle, 1)

    def patch_home(self, lang):
        rel = "index.html" if lang == "en" else f"{lang}/index.html"
        text = self.edition_home(lang) if lang in EDITION_LANGS else (ROOT / rel).read_text(encoding="utf-8")
        text = re.sub(
            r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\s*)+',
            self.home_hreflang_tags() + "\n",
            text,
            count=1,
        )
        text = re.sub(
            r'\s*<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*'
            r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*'
            r'<link href="https://fonts\.googleapis\.com/css2\?[^"]+" rel="stylesheet">',
            '\n    <link rel="stylesheet" href="/assets/css/fonts.css">\n    <link rel="stylesheet" href="/assets/css/home.css">',
            text,
            count=1,
        )
        text = re.sub(r"\s*<style>.*?</style>", "", text, count=1, flags=re.S)
        if 'rel="stylesheet" href="/assets/css/fonts.css"' not in text:
            raise SystemExit(f"{rel}: font stylesheet missing")
        if "hreflang=\"x-default\"" not in text:
            text = text.replace(
                '<link rel="alternate" hreflang="pt" href="https://ptconline.global/pt">',
                '<link rel="alternate" hreflang="pt" href="https://ptconline.global/pt">'
                '<link rel="alternate" hreflang="x-default" href="https://ptconline.global/">',
                1,
            )
        if 'property="og:locale"' not in text:
            locale = self.site["locale"][lang]
            text = text.replace(
                '<meta property="og:type" content="website">',
                f'<meta property="og:type" content="website">\n    <meta property="og:locale" content="{locale}">',
                1,
            )
        if 'class="skip-link"' not in text:
            text = text.replace(
                "<body>\n",
                f'<body>\n    <a class="skip-link" href="#content">{esc(self.ui["skip"][lang])}</a>\n',
                1,
            )
        if 'id="content"' not in text:
            text = text.replace('<div class="content"', '<div class="content" id="content"', 1)
        text = self.install_leader_training(text, lang)
        text = self.install_native_ministries(text, lang)
        banner = self.banner(lang, "", home=True)
        if not re.search(r'<header class="site-banner">', text):
            raise SystemExit(f"{rel}: site banner missing")
        text = re.sub(
            r"[ \t]*<header class=\"site-banner\">.*?</header>",
            banner,
            text,
            count=1,
            flags=re.S,
        )
        footer = self.footer(lang, home=True, route="")
        text = re.sub(
            r"[ \t]*<footer class=\"footer\">.*?</footer>",
            footer,
            text,
            count=1,
            flags=re.S,
        )
        text = self.install_official_bar(text, lang, r'^([ \t]*)<div class="page">', rel)
        text = self.install_hero_affiliation(text, lang, rel)
        text = self.apply_home_seo(text, lang)
        text = self.localize_course_links(text, lang)
        text = self.install_mission_app_card(text, lang, rel)
        self.emit(rel, self.with_face(self.install_lang_suggest(text), lang))

    def install_banner(self, text, lang, route, home=False, english_only=False):
        if "lang-picker.css" not in text and "/assets/css/base.css" in text:
            text = text.replace(
                '<link rel="stylesheet" href="/assets/css/base.css">',
                '<link rel="stylesheet" href="/assets/css/base.css">\n<link rel="stylesheet" href="/assets/css/lang-picker.css">',
                1,
            )
        banner = self.banner(lang, route, home=home, english_only=english_only)
        if not re.search(r'<header class="site-banner">', text):
            raise SystemExit(f"{route}: site banner missing")
        return re.sub(
            r"[ \t]*<header class=\"site-banner\">.*?</header>",
            banner,
            text,
            count=1,
            flags=re.S,
        )

    def patch_ecq(self):
        rel = "ecq/index.html"
        text = (ROOT / rel).read_text(encoding="utf-8")
        text = self.install_banner(text, "en", "ecq", english_only=True)
        text = self.install_official_bar(text, "en", r'^([ \t]*)<header class="site-banner">', rel)
        self.emit(rel, self.install_lang_suggest(self.ensure_identity(text)))

    def patch_submit(self, lang):
        """Submit pages are kept by hand, outside head.tpl. Refresh the shared chrome only."""
        rel = "submit/index.html" if lang == "en" else f"{lang}/submit/index.html"
        text = (ROOT / rel).read_text(encoding="utf-8")
        if 'class="page-split"' not in text:
            text = text.replace(
                '<main id="main" class="prose-page">',
                '<main id="main" class="prose-page">\n<div class="page-split">'
                '<figure class="page-figure"><img src="/assets/messenger-college-classroom.jpg" alt=""></figure>'
                '<div class="page-copy">',
                1,
            )
            text = text.replace("</main>", "</div></div>\n</main>", 1)
        text = self.install_banner(text, lang, "submit")
        text = self.install_official_bar(text, lang, r'^([ \t]*)<header class="site-banner">', rel)
        if not re.search(r'<footer class="site-footer">', text):
            raise SystemExit(f"{rel}: site footer missing")
        text = re.sub(
            r"[ \t]*<footer class=\"site-footer\">.*?</footer>",
            self.footer(lang, route="submit"),
            text,
            count=1,
            flags=re.S,
        )
        self.emit(rel, self.install_lang_suggest(self.ensure_identity(text)))

    def patch_semester(self):
        rel = "courses/missiology/semester/index.html"
        text = (ROOT / rel).read_text(encoding="utf-8")
        course = json.loads((ROOT / "scripts" / "data" / "step-courses" / "missiology.json").read_text(encoding="utf-8"))
        outline = _step_outline(course)
        total = _step_count(course)
        start = text.find('<ol class="step-units">')
        end = text.find("</aside>", start)
        if start < 0 or end < 0:
            raise SystemExit("semester outline missing")
        text = text[:start] + outline + text[end:]
        text = re.sub(r"(data-step-count>)0/\d+", rf"\g<1>0/{total}", text)
        if 'src="/assets/js/course-start.js"' not in text:
            text = text.replace(
                '<script src="/assets/js/cert-marks.js"></script>',
                '<script src="/assets/js/course-start.js"></script>\n<script src="/assets/js/cert-marks.js"></script>',
                1,
            )
        text = re.sub(
            r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\s*)+',
            self.semester_hreflang() + "\n",
            text,
            count=1,
        )
        if "course-chrome.js" not in text:
            text = text.replace(
                '<script src="/assets/sandbox/app.js"></script>',
                '<script src="/assets/js/course-chrome.js"></script>\n<script src="/assets/sandbox/app.js"></script>',
                1,
            )
        if "ur.js" not in text:
            text = text.replace(
                '<script src="/assets/sandbox/ne.js"></script>',
                '<script src="/assets/sandbox/ne.js"></script>\n<script src="/assets/sandbox/ur.js"></script>',
                1,
            )
        if "ne.js" not in text:
            text = text.replace(
                '<script src="/assets/sandbox/packs-25.js"></script>',
                '<script src="/assets/sandbox/packs-25.js"></script>\n<script src="/assets/sandbox/ne.js"></script>',
                1,
            )
        if "packs-25.js" not in text:
            text = text.replace(
                '<script src="/assets/sandbox/vi-id.js"></script>',
                '<script src="/assets/sandbox/vi-id.js"></script>\n<script src="/assets/sandbox/packs-25.js"></script>',
                1,
            )
        if "vi-id.js" not in text:
            text = text.replace(
                '<script src="/assets/sandbox/fil-ceb.js"></script>',
                '<script src="/assets/sandbox/fil-ceb.js"></script>\n<script src="/assets/sandbox/vi-id.js"></script>',
                1,
            )
        title = "Missiology semester, self-paced | Pentecostal Theological Consortium"
        description = "Walk the six published weeks of Missiology on this site, self-paced. Your place stays on this device. It is not academic credit."
        text = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", text, count=1, flags=re.S)
        for attr in ('property="og:title"', 'name="twitter:title"'):
            text = re.sub(rf'(<meta {attr} content=")[^"]*"', rf'\1{esc(title)}"', text, count=1)
        for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            text = re.sub(rf'(<meta {attr} content=")[^"]*"', rf'\1{esc(description)}"', text, count=1)
        text = self.install_banner(text, "en", "courses/missiology/semester")
        text = self.install_official_bar(text, "en", r'^([ \t]*)<header class="site-banner">', rel)
        text = re.sub(
            r"[ \t]*<footer class=\"site-footer\">.*?</footer>",
            self.footer("en", route="courses/missiology/semester"),
            text,
            count=1,
            flags=re.S,
        )
        text = self.ensure_identity(text)
        if "BreadcrumbList" not in text:
            host = self.site["host"]
            url = canonical_for(self.site, "en", "courses/missiology/semester")
            page = {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "@id": url + "#webpage",
                "url": url,
                "name": title,
                "description": description,
                "inLanguage": "en",
                "isPartOf": {"@id": host + "/#website"},
                "publisher": {"@id": host + "/#organization"},
            }
            crumbs = {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": host + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Courses", "item": canonical_for(self.site, "en", "courses")},
                    {"@type": "ListItem", "position": 3, "name": "Missiology of Unreached People Groups", "item": canonical_for(self.site, "en", "courses/missiology")},
                    {"@type": "ListItem", "position": 4, "name": "Missiology semester, self-paced", "item": url},
                ],
            }
            extra = (
                '<script type="application/ld+json">' + json.dumps(page, ensure_ascii=False) + "</script>\n"
                '<script type="application/ld+json">' + json.dumps(crumbs, ensure_ascii=False) + "</script>\n"
            )
            text = text.replace("</head>", extra + "</head>", 1)
        self.emit(rel, self.install_lang_suggest(text))

    def gospel_cards(self, data, steps, group, pause_after=(), closing=()):
        pause_after = set(pause_after or ())
        last = len(steps)
        chunks = []
        for n, step in enumerate(steps, 1):
            open_attr = " open" if n == 1 else ""
            cues = []
            if n in pause_after:
                cues.append(f'<p class="gospel-pause">{esc(data["pause"])}</p>')
            if n == last:
                for line in closing or ():
                    cues.append(f'<p class="gospel-pause">{esc(line)}</p>')
            note = ""
            if step.get("note"):
                note = (
                    '<aside class="gospel-note">'
                    f'<p class="gospel-say-label">{esc(data["noteLabel"])}</p>'
                    f'<p>{esc(step["note"])}</p>'
                    "</aside>"
                )
            say = esc(step["say"]).replace(
                "( FILL IN NAME )",
                '<span class="gospel-fill">( FILL IN NAME )</span>',
            )
            chunks.append(
                f'<details class="gospel-step" id="{group}-{n}" name="{group}-steps"{open_attr}>'
                f'<summary aria-controls="{group}-{n}-panel">'
                f'<h2><span class="gospel-num">{n}</span><span class="gospel-name">{esc(step["title"])}</span></h2>'
                "</summary>"
                f'<div class="gospel-step-body" id="{group}-{n}-panel">'
                f'<p class="gospel-say-label">{esc(data["sayLabel"])}</p>'
                f'<blockquote class="gospel-say">{say}</blockquote>'
                f'{"".join(cues)}{note}'
                "</div></details>"
            )
        return "".join(chunks)

    def gospel_choice(self, path, input_id, checked=False):
        checked_attr = " checked" if checked else ""
        return (
            '<label class="gospel-card">'
            f'<input type="radio" name="gospel-path" id="{input_id}"{checked_attr}>'
            f'<span class="gospel-card-title">{esc(path["title"])}</span>'
            f'<span class="gospel-card-line">{esc(path["line"])}</span>'
            "</label>"
        )

    def render_short_hand_gospel(self):
        route = "resources/short-hand-gospel"
        data = json.loads((ROOT / "content/short-hand-gospel.json").read_text(encoding="utf-8"))
        mission = data["mission"]
        guide = data["guide"]
        mission_cards = self.gospel_cards(
            data, mission["steps"], "step", mission["pauseAfter"], mission["closing"]
        )
        guide_cards = self.gospel_cards(data, guide["steps"], "guide")
        body = f'''<header class="masthead">
<p class="kicker">PTC</p>
<h1>{esc(data["title"])}</h1>
<p class="gospel-subtitle">{esc(data["subtitle"])}</p>
<article class="prose gospel">
<div class="gospel-chooser" role="radiogroup" aria-label="{esc(data["chooserLabel"])}">
{self.gospel_choice(mission, "pick-mission", True)}
{self.gospel_choice(guide, "pick-guide")}
</div>
<section class="gospel-path gospel-path-mission" id="short-hand-path" aria-label="{esc(mission["label"])}">
<section class="gospel-why" aria-labelledby="why-title">
<h2 id="why-title">{esc(data["whyTitle"])}</h2>
<p>{esc(data["why"])}</p>
</section>
<div class="actions"><a class="button" href="/assets/short-hand-gospel.pdf" download>{esc(data["downloadLabel"])}</a></div>
<div class="gospel-steps" data-steps>
{mission_cards}
</div>
</section>
<section class="gospel-path gospel-path-guide" id="personal-guide" aria-label="{esc(guide["label"])}">
<h2 class="gospel-path-title">{esc(guide["title"])}</h2>
<div class="gospel-steps" data-steps>
{guide_cards}
</div>
</section>
<p class="gospel-publisher">{esc(data["publisher"])}</p>
</article>
</header>
''' + GOSPEL_STYLE + GOSPEL_SCRIPT
        html_page = self.document(
            "en", route, data["title"], data["description"], body,
            self.jsonld("page", "en", route, data["title"], data["description"]),
            "prose-page",
            english_only=True,
        )
        self.emit(self.out_path("en", route), html_page)

    def render_gods_story(self):
        route = "resources/gods-story"
        data = json.loads((ROOT / "content/gods-story.json").read_text(encoding="utf-8"))
        steps = []
        for step in data["steps"]:
            action = ""
            if step["n"] == "2":
                action = (
                    f'<a class="button" href="{esc(data["surveyHref"])}"{anchor_attrs(data["surveyHref"])}>{esc(data["surveyLabel"])}</a>'
                )
                note = (data.get("surveyNote") or "").strip()
                if note:
                    action += f'<p class="hint">{esc(note)}</p>'
            elif step["n"] == "3":
                action = (
                    f'<a class="button" href="{esc(data["rhythmHref"])}"{anchor_attrs(data["rhythmHref"])}>{esc(data["rhythmLabel"])}</a>'
                )
            elif step["n"] == "4":
                action = (
                    f'<a class="button" href="{esc(data["storiesHref"])}"{anchor_attrs(data["storiesHref"])}>{esc(data["storiesLabel"])}</a>'
                )
            elif step["n"] == "5":
                action = (
                    f'<a class="button" href="{esc(data["reportHref"])}"{anchor_attrs(data["reportHref"])}>{esc(data["reportLabel"])}</a>'
                    f'<p><a href="{esc(data["coachHref"])}">{esc(data["coachLabel"])}</a></p>'
                )
            steps.append(
                '<li class="path-step">'
                f'<span class="path-num">{esc(step["n"])}</span>'
                f'<h2>{esc(step["title"])}</h2>'
                f'<p>{esc(step["text"])}</p>'
                f"{action}"
                "</li>"
            )
        rhythm = "".join(
            f'<li><strong>{esc(item["title"])}.</strong> {esc(item["text"])}</li>'
            for item in data["rhythm"]
        )
        after = "".join(f'<p>{esc(paragraph)}</p>' for paragraph in data["after"])
        notes = "".join(f"<li>{esc(item)}</li>" for item in data["notes"])
        stories_link = (
            f'<a href="{esc(data["storiesHref"])}"{anchor_attrs(data["storiesHref"])}>Open the 29 Gospel Stories</a>'
            " on PCG Global Missions."
        )
        body = f'''<header class="masthead">
<p class="kicker">{esc(data["kicker"])}</p>
<h1>{esc(data["title"])}</h1>
<p class="lead">{esc(data["lead"])}</p>
<article class="prose gods-story">
<p>{esc(data["intro"])}</p>
<ol class="path-steps" aria-label="{esc(data["pathLabel"])}">
{"".join(steps)}
</ol>
<h2>{esc(data["rhythmTitle"])}</h2>
<p>{esc(data["rhythmIntro"])}</p>
<ol class="rhythm">
{rhythm}
</ol>
<p>{esc(data["coach"])}</p>
<h2>{esc(data["afterTitle"])}</h2>
{after}
<p>{stories_link}</p>
<h2>{esc(data["notesTitle"])}</h2>
<ul class="story-notes">
{notes}
</ul>
</article>
</header>
'''
        html_page = self.document(
            "en",
            route,
            data["title"],
            data["description"],
            body,
            self.jsonld("page", "en", route, data["title"], data["description"]),
            "prose-page",
            english_only=True,
        )
        self.emit(self.out_path("en", route), html_page)

    def render_missiology_group(self):
        data = json.loads((ROOT / "content/missiology-group.json").read_text(encoding="utf-8"))
        gaps = []
        for lang in EDITION_LANGS:
            stamp_edition(data, lang, self.edition_tables[lang], gaps)
        if gaps:
            raise SystemExit("edition copy missing:\n" + "\n".join(dict.fromkeys(gaps)))
        route = "courses/missiology/group"
        for lang in self.langs_for(route):
            def text(node, lang=lang):
                return esc(self.tx(node, lang))

            order = "".join(f"<li>{text(item)}</li>" for item in data["order"])
            weeks = []
            for week in data["weeks"]:
                readings = self.tx(week["readings"], lang)
                topic = self.tx(week["topic"], lang)
                q1 = esc(self.tx(data["q1"], lang).replace("{topic}", topic))
                q2 = esc(self.tx(data["q2"], lang).replace("{readings}", readings))
                q3 = text(data["q3"])
                weeks.append(
                    "<section>"
                    f'<h3>{esc(self.ui["week"][lang])} {week["n"]}: {text(week["title"])}</h3>'
                    "<ol>"
                    f"<li>{q1}</li><li>{q2}</li><li>{q3}</li>"
                    "</ol></section>"
                )
            body = (
                '<header class="masthead">'
                f'<p class="kicker">{text(data["kicker"])}</p>'
                f'<h1>{text(data["title"])}</h1>'
                f'<p class="lead">{text(data["intro"])}</p>'
                f'<p>{text(data["honest"])}</p>'
                "</header>"
                f"{self.edition_nav(lang, route)}"
                '<article class="prose">'
                f'<h2>{text(data["orderTitle"])}</h2>'
                f"<ol>{order}</ol>"
                f'<h2>{text(data["weeksTitle"])}</h2>'
                + "".join(weeks)
                + f'<p>{text(data["member"])} <a href="{self.semester_href(lang)}">{text(data["memberLink"])}</a></p>'
                + f'<p>{esc(self.ui["leaderShares"][lang])}</p>'
                + f'<p><a class="button" href="{esc(self.published_href(lang, "start-a-mission-school/register"))}">{esc(self.ui["signUpLeader"][lang])}</a></p>'
                "</article>"
            )
            self.emit(
                self.out_path(lang, route),
                self.document(
                    lang,
                    route,
                    self.tx(data["title"], lang),
                    self.tx(data["description"], lang),
                    body,
                    self.jsonld("page", lang, route, self.tx(data["title"], lang), self.tx(data["description"], lang)),
                    "course-page",
                ),
            )

    def write_course_chrome(self):
        """Banner words for the shared course player, which is one English file."""
        packs = {}
        for lang in MENU_LANGS:
            table = self.edition_tables.get(lang, {}).get("strings", {})

            def pick(english, ui_key=None, lang=lang, table=table):
                node = self.ui.get(ui_key) if ui_key else None
                if isinstance(node, dict) and node.get(lang):
                    return node[lang]
                if english in table and table[english]:
                    return table[english]
                return english

            font = FONT.get(lang) or ""
            packs[lang] = {
                "name": NAMES[lang],
                "home": pick("Home", "home"),
                "courses": pick("Courses", "courses"),
                "school": pick("Start a Mission School", "startSchool"),
                "submit": pick("Submit a course", "submit"),
                "resources": pick("Resources", "resources"),
                "dmd": pick("Disciples Making Disciples", "dmdMenu"),
                "gospel": pick("Short-hand Gospel", "gospelMenu"),
                "cq": pick("CQ journey", "cqMenu"),
                "story": pick("God's Story", "storyMenu"),
                "pcgMissionApp": pick("Get the PCG Mission app", "pcgMissionApp"),
                "explore": self.phrase(lang, "Explore"),
                "skip": pick("Skip to content", "skip"),
                "primary": self.phrase(lang, "Primary", "navLabel"),
                "langsLabel": LANG_LIST.get(lang, "Languages"),
                "officialBar": self.catalog_phrase(lang, "Official PCG sites"),
                "guide": self.catalog_phrase(lang, "Guide"),
                "semesterMap": self.catalog_phrase(lang, "Semester map"),
                "word": MENU_WORD.get(lang) or LANG_LIST.get(lang, "Language"),
                "search": SEARCH.get(lang, "Search languages"),
                "help": MENU_HELP.get(lang) or LANG_LIST.get(lang, "Languages"),
                "lessonNote": LESSON_NOTE.get(lang, ""),
                "lessonBack": LESSON_BACK.get(lang, ""),
                "missionsFull": self.phrase(lang, "Global Missions", "globalMissions"),
                "missionsShort": self.phrase(lang, "Missions"),
                "signInFull": self.phrase(lang, "Portal sign-in", "portalSignIn"),
                "signInShort": self.phrase(lang, "Sign in"),
                "officialSites": self.english_names(
                    self.phrase(lang, "Official sites of the Pentecostal Church of God", "officialSites"),
                    lang,
                ),
                "usHome": self.phrase(lang, "US Home", "usHome"),
                "globalMissions": self.phrase(lang, "Global Missions", "globalMissions"),
                "footerNote": self.english_names(
                    self.phrase(
                        lang,
                        "Pentecostal Theological Consortium (PTC) is an initiative of PCG Global Missions, Pentecostal Church of God.",
                        "courseFooterNote",
                    ),
                    lang,
                ),
                "openCourse": OPEN_COURSE.get(lang, OPEN_COURSE["en"]),
                "coursesHref": self.catalog_href(lang),
                "homeHref": href_for(lang, ""),
                "schoolHref": self.published_href(lang, "start-a-mission-school"),
                "dmdHref": self.published_href(lang, "disciples-making-disciples"),
                "font": f"/assets/css/fonts-{font}.css" if font else "",
                "dir": "rtl" if lang in RTL_CODES else "ltr",
            }
        body = "window.PTC_CHROME = " + json.dumps(packs, ensure_ascii=False, separators=(",", ":")) + ";\n"
        self.emit("assets/js/course-chrome.js", body)

    def write_catalog_pack(self):
        """Translations for the one shared catalog.?lang= applies them in the browser."""
        html = (ROOT / "courses" / "index.html").read_text(encoding="utf-8")
        lines = catalog_lines(html)
        if not lines:
            raise SystemExit("courses/index.html has no catalog body")
        hrefs = []
        main = re.search(r"<main\b[^>]*>(.*)</main>", html, flags=re.S)
        for href in re.findall(r'href="(/(?:courses|apply|minister-studies)[^"]*)"', main.group(1)):
            if href not in hrefs:
                hrefs.append(href)
        packs = {}
        missing = []
        catalog_langs = list(CATALOG_CODES) + [code for code in ("nv", "cro", "lkt") if code not in CATALOG_CODES]
        for lang in catalog_langs:
            text = {}
            for line in lines:
                translated = self.catalog_phrase(lang, line)
                if translated == line and line not in CATALOG_SAME_OK:
                    missing.append(f"{lang}: {line[:120]}")
                text[line] = translated
            packs[lang] = {
                "text": text,
                "href": {href: self.course_link(lang, href) for href in hrefs},
                "title": self.catalog_phrase(lang, "Courses") + " | Pentecostal Theological Consortium",
                "description": self.catalog_phrase(
                    lang,
                    "Mission One Eleven courses are open to watch and study. Messenger College courses are listed as overviews until an agreement is in place.",
                ),
            }
        if missing:
            raise SystemExit("catalog copy still in English:\n" + "\n".join(missing[:12]))
        body = "window.PTC_CATALOG = " + json.dumps(packs, ensure_ascii=False, separators=(",", ":")) + ";\n"
        self.emit("assets/js/catalog-phrases.js", body)

    def write_player_packs(self):
        """Lesson packs for the 25 newer languages. The player reads packs-25.js."""
        folder = ROOT / "content" / "player"
        codes = [code for code in NEW_CODES if (folder / f"{code}.json").is_file()]
        if len(codes) != len(NEW_CODES):
            return
        packs = {}
        phrases = {}
        for code in NEW_CODES:
            data = json.loads((folder / f"{code}.json").read_text(encoding="utf-8"))
            packs[code] = data["ui"]
            phrases[code] = data["phrases"]
        body = (
            "(function () {\n"
            "  function mix(base, extra) {\n"
            "    var out = {};\n"
            "    var key;\n"
            "    for (key in base) out[key] = base[key];\n"
            "    for (key in extra) out[key] = extra[key];\n"
            "    return out;\n"
            "  }\n"
            f"  var packs = {json.dumps(packs, ensure_ascii=False, separators=(',', ':'))};\n"
            f"  var phrases = {json.dumps(phrases, ensure_ascii=False, separators=(',', ':'))};\n"
            "  var en = window.SANDBOX_I18N.en.t;\n"
            "  var code;\n"
            "  for (code in packs) {\n"
            "    window.SANDBOX_I18N[code] = { draft: false, code: code, label: code, t: mix(en, packs[code]) };\n"
            "  }\n"
            "  window.MOE_PHRASES = phrases;\n"
            "})();\n"
        )
        self.emit("assets/sandbox/packs-25.js", body)

    def build(self):
        self.write_player_packs()
        self.write_course_chrome()
        for course in self.courses:
            for lang in LANGS:
                self.render_course(course, lang)
        for lang in LANGS:
            self.render_catalog(lang)
            self.render_messenger(lang)
            for page_id in self.pages:
                self.render_prose(page_id, lang)
            self.render_apply(lang)
            self.patch_home(lang)
            self.patch_submit(lang)
        self.patch_ecq()
        self.render_short_hand_gospel()
        self.render_gods_story()
        self.render_disciples()
        self.render_mission()
        self.render_missiology_group()
        self.render_start_school()
        self.render_cohort_pages()
        self.write_catalog_pack()
        missiology = next(course for course in self.courses if course["id"] == "missiology")
        for lang in EDITION_LANGS:
            self.render_course(missiology, lang)
            for course in self.courses:
                if course["id"] != "missiology":
                    self.render_course(course, lang)
            self.render_messenger(lang)
            self.render_apply(lang)
            self.patch_home(lang)
        self.patch_semester()
        render_church_gateways(self)
        ENGLISH_ONLY_ROUTES.update(minister_study_routes())
        render_minister_studies(self)
        self.render_verify()
        self.sitemap()
        if self.errors:
            print("Generated files differ from the working tree:")
            for rel in self.errors:
                print(f"  {rel}")
            raise SystemExit(1)
        if not self.check:
            print(f"Built {len(self.courses)} courses × {len(LANGS)} languages, plus catalog, messenger, prose and home pages.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    Site(check=args.check).build()


if __name__ == "__main__":
    main()
