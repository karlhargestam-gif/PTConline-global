"""English draft of the PCG Minister's Study Series.

Facts are the public pages at pcg.org/multiply/minister-studies and
pcg.org/about/credentials. Course lessons stay empty until PCG supplies them.
"""

import html
import json
import os

from languages import FONT, MENU_CODES, NAMES, RTL_CODES
from minister_copy import all_packs

HOST = "https://ptconline.global"
NAM_LANGS = ("nv", "cro", "lkt")
TALENT_STUDIES = "https://pcg.talentlms.com/"
SERIES = "PCG Minister's Study Series on PTC"
SOURCE_STUDIES = "https://www.pcg.org/multiply/minister-studies"
SOURCE_CREDENTIALS = "https://www.pcg.org/about/credentials"
OG_IMAGE = f"{HOST}/assets/og/church-baptism-1200x630.jpg"
OG_ALT = "Hundreds of believers gathered in the sea for a mass baptism"

STEPS = [
    ("watch", "Watch"),
    ("read", "Read"),
    ("reflect", "Reflect"),
    ("check", "Check"),
    ("mentor", "Be mentored"),
    ("next", "What next"),
]

LEVELS = [
    {
        "id": "exhorter",
        "name": "Exhorter",
        "mark": "Locate the Target",
        "summary": (
            "Exhorter studies help learners engage in a process of discovering their callings, "
            "engaging their spiritual gifts, and understanding the narrative of Scripture."
        ),
        "public_note": (
            "On pcg.org this is Level 1. Ministers, whether in full-time vocational ministry or not, "
            "serve the local church while exploring their gifts and calling. After one year and continued study, "
            "an exhorter may apply for promotion."
        ),
        "courses": [
            ("nearer-to-god", "Nearer to God", "open", False),
            ("radical-christianity", "Radical Christianity", "open", False),
            ("bible-holy-spirit", "The Bible Says & the Holy Spirit", "open", False),
            ("ot-survey-1", "Old Testament Survey Pt 1", "open", True),
            ("ot-survey-2", "Old Testament Survey Pt 2", "open", True),
            ("nt-survey", "New Testament Survey", "open", False),
            ("basic-bible-truth", "Basic Bible Truth", "open", False),
            ("pcg-101", "PCG 101", "open", False),
            ("this-we-believe", "This We Believe", "coming", False),
        ],
    },
    {
        "id": "licensed",
        "name": "Licensed",
        "mark": "Lock Eyes with Mission",
        "summary": (
            "The Licensed Study Series is intended for those who have identified their spiritual gifts "
            "and have recognized a call to vocational ministry."
        ),
        "public_note": (
            "On pcg.org this is Level 2. Licensed ministers pursue vocational ministry and may apply "
            "for promotion after two years and continued study."
        ),
        "courses": [
            ("spiritual-leadership", "Spiritual Leadership", "open", False),
            ("celebration-of-discipline", "Celebration of Discipline", "open", True),
            ("our-story", "Our Story", "open", False),
            ("preaching-101", "Preaching 101", "open", False),
            ("apologetics", "Apologetics", "open", False),
            ("the-gospels", "The Gospels", "open", False),
            ("truth-about-the-family", "Truth about the Family", "open", False),
        ],
    },
    {
        "id": "ordained",
        "name": "Ordained",
        "mark": "Launch into the Deep",
        "summary": (
            "Designed for experienced church leaders, the Ordained Study Series dives deeper "
            "into issues concerning ministerial leadership and ethics."
        ),
        "public_note": (
            "On pcg.org this is Level 3, the highest credential. Ordained ministers are commissioned "
            "with the support and authority of the Pentecostal Church of God. Full-time vocational service "
            "is not required."
        ),
        "courses": [
            ("21-laws-of-leadership", "21 Laws of Leadership", "open", True),
            ("ministerial-ethics", "Ministerial Ethics", "open", False),
            ("pentateuch", "Pentateuch", "open", False),
            ("teams-that-thrive", "Teams that Thrive", "open", False),
            ("emotionally-healthy-leaders", "Emotionally Healthy Leaders", "open", True),
            ("christian-worldview", "Christian Worldview", "open", False),
            ("church-story", "Church Story", "coming", False),
        ],
    },
    {
        "id": "world-missions",
        "name": "World Missions",
        "mark": "Missionary Development Path",
        "summary": (
            "An introduction to missionary life with PCG Global Missions: cultural assimilation, "
            "spiritual formation, and a field practicum."
        ),
        "public_note": (
            "Enrollment requires an interview and approval by Global Missions. "
            "Vaccination, travel guidelines, and a background check are required. "
            "Coursework is followed by a 7 to 10 day on-site missions field experience."
        ),
        "courses": [
            ("missionary-development-path", "Missionary Development Path", "open", False),
        ],
    },
    {
        "id": "forerunner",
        "name": "Forerunner",
        "mark": "Going First",
        "summary": (
            "Twelve weeks into ministry: spiritual formation, basic doctrine, Pentecostal uniqueness, "
            "and reviews of Radical by David Platt."
        ),
        "public_note": (
            "The path is four courses in order: Weeks 1-5, Weeks 6-9, Weeks 10-12, and Book Reviews. "
            "An optional journal may be prepared for Messenger College. Exhorter credentials are a separate application."
        ),
        "courses": [
            ("forerunner-weeks-1-5", "Forerunner: Weeks 1-5", "open", True),
            ("forerunner-weeks-6-9", "Forerunner: Weeks 6-9", "open", True),
            ("forerunner-weeks-10-12", "Forerunner: Weeks 10-12", "open", True),
            ("forerunner-book-reviews", "Forerunner: Book Reviews", "open", True),
        ],
    },
]


def _ms_prefix(level_id):
    return {
        "exhorter": "ex",
        "licensed": "li",
        "ordained": "or",
        "world-missions": "wm",
        "forerunner": "fx",
    }[level_id]


def esc(value):
    return html.escape(str(value), quote=True)


def _catalog():
    path = os.path.join(os.path.dirname(__file__), "data", "minister_catalog.json")
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


CATALOG = _catalog()


def _outline(course_id):
    row = CATALOG.get(course_id) or {}
    parts = []
    if row.get("description"):
        parts.append(
            f'<p class="ms-desc" data-cat-desc="{esc(course_id)}">{esc(row["description"])}</p>'
        )
    if row.get("book"):
        author = ""
        if row.get("author"):
            author = f', <span class="ms-book-author">{esc(row["author"])}</span>'
        parts.append(
            '<p class="ms-book"><span data-ms="requiredBook">Required book</span>: '
            f'<span class="ms-book-title">{esc(row["book"])}</span>{author}</p>'
        )
    lessons = row.get("lessons") or []
    if lessons:
        items = []
        for index, lesson in enumerate(lessons):
            activities = "".join(
                f'<li data-ol data-en="{esc(activity)}">{esc(activity)}</li>'
                for activity in lesson["activities"]
            )
            items.append(
                '<li class="map-card">'
                f'<span class="node" aria-hidden="true">{index + 1}</span>'
                f'<button type="button" class="ms-unit" data-lesson="{index}" data-ol data-en="{esc(lesson["title"])}">'
                f'{esc(lesson["title"])}</button>'
                f'<ol class="ms-activities">{activities}</ol>'
                "</li>"
            )
        parts.append('<ol class="timeline ms-outline">' + "".join(items) + "</ol>")
    return "\n".join(parts), lessons


def course_path(level_id, course_id):
    return f"minister-studies/{level_id}/{course_id}/"


def level_path(level_id):
    return f"minister-studies/{level_id}/"


def study_routes():
    routes = ["minister-studies"]
    for level in LEVELS:
        routes.append(level_path(level["id"]).strip("/"))
        for course_id, _title, _status, _textbook in level["courses"]:
            routes.append(course_path(level["id"], course_id).strip("/"))
    return routes


def render(site):
    _publish_step_files(site)
    strings = {
        "title": SERIES,
        "steps": [label for _key, label in STEPS],
        "coming": "Content coming",
    }
    for level in LEVELS:
        site.emit(f"{level_path(level['id'])}index.html", _level_page(site, level))
        for index, (course_id, title, status, textbook) in enumerate(level["courses"]):
            site.emit(
                f"{course_path(level['id'], course_id)}index.html",
                _course_page(site, level, index, course_id, title, status, textbook),
            )
    site.emit("minister-studies/index.html", _landing(site))
    from minister_catalog_i18n import catalog_packs

    site.emit(
        "assets/data/minister-studies-i18n.json",
        json.dumps(all_packs(), ensure_ascii=False, separators=(",", ":")) + "\n",
    )
    site.emit(
        "assets/data/minister-catalog-i18n.json",
        json.dumps(catalog_packs(), ensure_ascii=False, separators=(",", ":")) + "\n",
    )
    site.emit(
        "assets/data/minister-studies.json",
        json.dumps({"levels": _public_index(), "strings": strings}, ensure_ascii=False, indent=2) + "\n",
    )


def _public_index():
    out = []
    for level in LEVELS:
        out.append({
            "id": level["id"],
            "name": level["name"],
            "mark": level["mark"],
            "summary": level["summary"],
            "courses": [
                {"id": course_id, "title": title, "status": status, "textbook": textbook}
                for course_id, title, status, textbook in level["courses"]
            ],
        })
    return out


def _head(site, title, description, canonical_path):
    canonical = f"{HOST}/{canonical_path}"
    return f"""<!doctype html>
<html lang="en" data-nam-langs="{','.join(NAM_LANGS)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<meta name="robots" content="noindex, follow">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_IMAGE}">
<link rel="alternate" hreflang="en" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/icon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/fonts.css">
{''.join(f'<link rel="stylesheet" href="/assets/css/fonts-{name}.css">' for name in sorted(set(FONT.values())))}
<link rel="stylesheet" href="/assets/css/base.css">
<link rel="stylesheet" href="/assets/css/lang-picker.css">
<link rel="stylesheet" href="/assets/css/course.css">
<link rel="stylesheet" href="/assets/css/rtl.css">
<link rel="stylesheet" href="/assets/sandbox/sandbox.css">
<link rel="stylesheet" href="/assets/css/minister-studies.css">
<script>
(function () {{
  var allowed = {json.dumps(list(MENU_CODES))};
  var rtl = {json.dumps(list(RTL_CODES))};
  var q = new URLSearchParams(location.search).get("lang");
  if (!q || allowed.indexOf(q) < 0) return;
  document.documentElement.lang = q;
  document.documentElement.dir = rtl.indexOf(q) >= 0 ? "rtl" : "ltr";
  document.documentElement.classList.add("ms-lang");
}})();
</script>
<link rel="stylesheet" href="/assets/css/lang-suggest.css">
<script>
(function () {{
  var match = document.cookie.match(/(?:^|; )ptc_country=([A-Za-z]{{2}})/);
  var lang = new URLSearchParams(location.search).get("lang") || "";
  var nam = (document.documentElement.getAttribute("data-nam-langs") || "").split(",");
  var nativeMinistry = nam.indexOf(lang) >= 0;
  if (match && match[1].toUpperCase() === "US" && !nativeMinistry) document.documentElement.setAttribute("data-ms-region", "US");
}})();
</script>
</head>
"""


def _picker(canonical_path):
    path = "/" + canonical_path
    from tribal import feedback

    tribal = NAM_LANGS
    items = []

    def add(code):
        href = path if code == "en" else path + "?lang=" + code
        current = ' aria-current="true"' if code == "en" else ""
        items.append(
            f'<a href="{href}" lang="{code}" hreflang="{code}" data-ms-lang="{code}"{current}>{esc(NAMES[code])}</a>'
        )

    add("en")
    items.append('<span class="ms-lang-group">Native American Ministries</span>')
    for code in tribal:
        add(code)
    items.append('<span class="ms-lang-break" aria-hidden="true"></span>')
    for code in MENU_CODES:
        if code in ("en",) + tribal:
            continue
        add(code)
    items.append(f'<p class="ms-tribal-note">{esc(feedback("en"))}</p>')
    nav = '<nav class="ms-langs" aria-label="Language">' + "".join(items) + "</nav>"
    return (
        '<details class="ms-lang-fold">'
        '<summary><span class="ms-lang-label" data-ms="language">Language</span> '
        '<span class="ms-lang-current" lang="en">English</span></summary>'
        + nav
        + "</details>"
    )


def _national():
    return (
        '<p data-ms="national">Complete the series, then apply through your national Pentecostal Church of God leadership.</p>'
        f'<p><a data-ms="about" href="{SOURCE_CREDENTIALS}">About PCG credentials</a></p>'
    )


def _shell(site, title, description, canonical_path, body):
    route = canonical_path.strip("/")
    head = _head(site, title, description, canonical_path)
    if "data-step-player" in body:
        head = head.replace(
            '<link rel="stylesheet" href="/assets/css/minister-studies.css">',
            '<link rel="stylesheet" href="/assets/css/minister-studies.css">\n'
            '<link rel="stylesheet" href="/assets/css/step-player.css">',
            1,
        )
    body_class = "step-course" if "data-step-player" in body else ""
    page = head + f"""<body{(' class="' + body_class + '"') if body_class else ''}>
<a class="skip-link" href="#main" data-chrome="skip">Skip to content</a>
{site.official_bar("en")}
{site.banner("en", route)}
<main id="main">
{_picker(canonical_path)}
{body}
</main>
{site.footer("en", route=route)}
<script type="application/json" id="ms-strings">{json.dumps({"lang": "en"})}</script>
<script src="/assets/sandbox/i18n.js"></script>
<script src="/assets/sandbox/packs-25.js"></script>
<script src="/assets/sandbox/vi-id.js"></script>
<script src="/assets/js/minister-studies.js"></script>
<script src="/assets/js/course-start.js"></script>
</body>
</html>
"""
    return site.install_lang_suggest(page if page.endswith("\n") else page + "\n")


def _first_open(level):
    for course_id, _title, status, _textbook in level["courses"]:
        if status == "open":
            return course_id
    return level["courses"][0][0]


def _launch(href, progress_key="", course_id=""):
    extra = ""
    if progress_key:
        extra += f' data-progress-key="{esc(progress_key)}"'
    if course_id:
        extra += f' data-course-id="{esc(course_id)}"'
    return (
        '<div class="course-launch">'
        '<img src="/assets/brand/guide.svg" width="72" height="88" alt="">'
        f'<a class="button start-course" href="{esc(href)}"{extra} '
        'data-ms="startCourse" data-continue="Continue where you left off">Start course</a>'
        "</div>"
    )


def _crumbs(parts):
    html_parts = ['<p class="ms-crumbs"><a href="/minister-studies/" data-ms="seriesCrumb">Minister\'s Study Series</a>']
    level_key = {
        "Exhorter": "exName",
        "Licensed": "liName",
        "Ordained": "orName",
        "World Missions": "wmName",
        "Forerunner": "fxName",
    }
    for href, label in parts:
        key = level_key.get(label, "")
        attr = f' data-ms="{key}"' if key else ""
        html_parts.append(f' · <a href="{esc(href)}"{attr}>{esc(label)}</a>')
    html_parts.append("</p>")
    return "".join(html_parts)


def _course_list(level):
    items = []
    for course_id, title, status, textbook in level["courses"]:
        href = "/" + course_path(level["id"], course_id)
        mark = "Content coming" if status == "coming" else "Open"
        mark_key = "coming" if status == "coming" else "open"
        book = (
            ' · <span data-ms="bookTag">Published textbook</span>' if textbook else ""
        )
        items.append(
            f'<li><a class="ms-card" href="{esc(href)}"><span data-ms-course="{esc(course_id)}">{esc(title)}</span>'
            f'<small><span data-ms="{mark_key}">{esc(mark)}</span>{book}</small></a></li>'
        )
    return "<ul class=\"ms-list\">" + "".join(items) + "</ul>"


def _landing(site):
    levels = []
    for level in LEVELS:
        prefix = _ms_prefix(level["id"])
        levels.append(
            f'<section class="ms-panel">'
            f'<p class="ms-kicker" data-ms="{prefix}Name">{esc(level["name"])}</p>'
            f'<h2><a href="/{level_path(level["id"])}" data-ms="{prefix}Mark">{esc(level["mark"])}</a></h2>'
            f'<p data-ms="{prefix}Sum">{esc(level["summary"])}</p>'
            f'{_course_list(level)}'
            f'</section>'
        )
    body = f"""
<header class="masthead">
<p class="ms-kicker">Pentecostal Church of God</p>
<h1 data-ms="series">PCG Minister's Study Series on PTC</h1>
<div class="course-launch"><img src="/assets/brand/guide.svg" width="72" height="88" alt=""><a class="button start-course" href="/minister-studies/exhorter/nearer-to-god/" data-progress-key="ptc-step-player-v1" data-course-id="nearer-to-god" data-ms="startCourse" data-continue="Continue where you left off">Start course</a></div>
<p data-ms="intro">Flexible studies according to your own unique schedule. Self-guided study for the three credential levels. Walk each course on your phone, at your own pace.</p>
<p><a class="ms-go" data-ms="start" href="#start-here">Start here</a></p>
<aside class="nam-callout" aria-labelledby="nam-callout-title">
<p class="nam-kicker">Native American Ministries</p>
<h2 id="nam-callout-title" data-ms="namTitle">Training in three tribal languages</h2>
<p data-ms="namLead">Courses and self-guided minister training are here in Diné Bizaad, Apsáalooke, and Lakȟótiyapi.</p>
<div class="nam-langs"><a href="/nv/" lang="nv" hreflang="nv">Diné Bizaad</a><a href="/cro/" lang="cro" hreflang="cro">Apsáalooke</a><a href="/lkt/" lang="lkt" hreflang="lkt">Lakȟótiyapi</a></div>
<p><a data-ms="series" href="/minister-studies/">PCG Minister's Study Series</a></p>
<p data-ms="namCred">Self-guided study for Exhorter, Licensed Minister, and Ordained Minister credentials.</p>
<div class="nam-levels"><a href="/minister-studies/exhorter/"><span data-ms="exName">Exhorter</span></a><a href="/minister-studies/licensed/"><span data-ms="liName">Licensed</span></a><a href="/minister-studies/ordained/"><span data-ms="orName">Ordained</span></a></div>
<p class="nam-note" data-ms="namCert">Graduates earn a printable completion certificate to submit to Brother David Alvarez, mission director for PCG Native American Ministries.</p>
<p><a class="nam-mission" data-ms="namMission" href="https://www.pcgmission.org/native-american/" target="_blank" rel="noopener noreferrer">Native American Ministries on PCG Global Missions</a></p>
</aside>
</header>
<section id="start-here" class="ms-panel">
<h2 data-ms="start">Start here</h2>
<ol class="ms-steps">
<li data-ms="s1">Choose Exhorter, Licensed, or Ordained.</li>
<li data-ms="s2">Open a course.</li>
<li data-ms="s3">The guide walks you through Watch, Read, Reflect, Check, Be mentored, and What next.</li>
<li data-ms="s4">Your place stays on this device.</li>
</ol>
<p data-ms="ages">Learners ages 17 and up may begin at any point in the year. The public catalogs are seven courses at each level, in Spiritual Formation, Biblical Studies, Practical Leadership, Doctrine &amp; Theology, and Pentecostal Heritage. The traditional book study series is still available through PCG Resource Development.</p>
<p data-ms="scripture">Ephesians 4:11-14 is the Scripture the credentials page cites: equip the saints for the work of ministry.</p>
</section>
{''.join(levels)}
<section class="ms-panel ms-us">
<h2>After the coursework</h2>
<p>Credentials with the Pentecostal Church of God are a separate approval: an application, a background check, and an interview. The district reviews the application. Final approval is at the International Mission Center. Ministers are also to know the current PCG bylaws.</p>
<p>The Forerunner Experience is a separate 12-week path for ages 17–30, with Exhorter equivalency. An undergraduate degree at Messenger College or another Spirit-filled Bible college may also count as equivalency.</p>
<p><a href="{SOURCE_STUDIES}">Minister's studies on pcg.org</a></p>
</section>
{_national()}
"""
    description = "Self-guided study for Exhorter, Licensed, and Ordained credentials with the Pentecostal Church of God."
    return _shell(site, SERIES, description, "minister-studies/", body)


def _level_page(site, level):
    body = f"""
<header class="masthead">
{_crumbs([])}
<p class="ms-kicker">{esc(level["name"])}</p>
<h1>{esc(level["mark"])}</h1>
{_launch("/" + course_path(level["id"], _first_open(level)), "ptc-step-player-v1" if _first_open(level) == "nearer-to-god" else "ptc-minister-progress-v1", _first_open(level))}
<p>{esc(level["summary"])}</p>
<p>{esc(level["public_note"])}</p>
</header>
<section class="ms-panel">
<h2>Courses</h2>
{_course_list(level)}
</section>
"""
    prefix = _ms_prefix(level["id"])
    body = body.replace(
        f'<p class="ms-kicker">{esc(level["name"])}</p>',
        f'<p class="ms-kicker" data-ms="{prefix}Name">{esc(level["name"])}</p>',
        1,
    ).replace(
        f"<h1>{esc(level['mark'])}</h1>",
        f'<h1 data-ms="{prefix}Mark">{esc(level["mark"])}</h1>',
        1,
    ).replace(
        f"<p>{esc(level['summary'])}</p>",
        f'<p data-ms="{prefix}Sum">{esc(level["summary"])}</p>',
        1,
    ).replace(
        f"<p>{esc(level['public_note'])}</p>",
        f'<p class="ms-us">{esc(level["public_note"])}</p>',
        1,
    ).replace(
        "<h2>Courses</h2>",
        '<h2 data-ms="coursesHeading">Courses</h2>',
        1,
    )
    body += _national()
    description = level["summary"]
    return _shell(site, f"{level['name']}: {level['mark']} | {SERIES}", description, level_path(level["id"]), body)


def _next_course(level, index):
    for course_id, title, status, _textbook in level["courses"][index + 1:]:
        if status == "open":
            return "/" + course_path(level["id"], course_id), title
    return "/" + level_path(level["id"]), level["name"]


def _us_gate():
    return (
        '<p class="ms-us-gate">In the United States, this course is taken on the Pentecostal Church of God site.</p>'
        f'<p class="ms-us-gate"><a class="button" href="{SOURCE_STUDIES}">Minister\'s studies on pcg.org</a></p>'
        f'<p class="ms-us-gate"><a class="button" href="{TALENT_STUDIES}">Pentecostal Church of God courses</a></p>'
    )


def _load_step_course(course_id):
    path = os.path.join(os.path.dirname(__file__), "data", "step-courses", course_id + ".json")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    data.pop("samples", None)
    return data


def _type_icon(kind):
    paths = {
        "Video": '<path d="M9 7v10l8-5z"/>',
        "Article": '<path d="M7 4h7l4 4v12H7z"/>',
        "Reflection Assignment": '<path d="M6 18h12M8 15l7-7 2 2-7 7H8z"/>',
        "Quiz": '<path d="M7 4h10v16H7zM10 8h4M10 12h4"/>',
        "True or false": '<path d="M7 4h10v16H7zM10 8h4M10 12h4"/>',
        "Matching": '<path d="M7 4h10v16H7zM10 8h4M10 12h4"/>',
        "Ordering": '<path d="M7 4h10v16H7zM10 8h4M10 12h4"/>',
        "Audio": '<path d="M9 7v10l8-5z"/>',
    }
    path = paths.get(kind, '<path d="M6 4h8a3 3 0 0 1 3 3v13H9a3 3 0 0 0-3 3z"/>')
    return f'<svg class="step-ico" viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'


def _step_outline(course):
    index = 0
    units = []
    for unit in course.get("units") or []:
        chapters = []
        for chapter in unit.get("chapters") or []:
            buttons = []
            for activity in chapter.get("activities") or []:
                disabled = "" if index == 0 else " disabled"
                kind = activity.get("type") or ""
                buttons.append(
                    f'<li><button type="button" data-step="{index}"{disabled}>'
                    f'{_type_icon(kind)}'
                    f'<span class="step-name">{esc(activity.get("title") or "")}</span>'
                    f'<span class="step-state"><span class="step-sr"></span></span></button></li>'
                )
                index += 1
            chapters.append(
                f'<li><h3>{esc(chapter.get("title") or "")}</h3><ol>{"".join(buttons)}</ol></li>'
            )
        units.append(f'<li><h2>{esc(unit.get("title") or "")}</h2><ol>{"".join(chapters)}</ol></li>')
    return '<ol class="step-units">' + "".join(units) + "</ol>"


def _publish_step_files(site):
    base = os.path.join(os.path.dirname(__file__), "data")
    folder = os.path.join(base, "step-courses")
    names = ["step-guide.json"]
    for name in sorted(os.listdir(folder)):
        if name.endswith(".json") and "samples" not in name:
            names.append("step-courses/" + name)
    for name in names:
        with open(os.path.join(base, name), encoding="utf-8") as handle:
            payload = json.load(handle)
        payload.pop("samples", None)
        site.emit("assets/data/" + name, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


def _step_count(step):
    total = 0
    for unit in step.get("units") or []:
        for chapter in unit.get("chapters") or []:
            total += len(chapter.get("activities") or [])
    return total


def _step_course_page(site, level, course_id, title, textbook, step):
    row = CATALOG.get(course_id) or {}
    book = ""
    if textbook or row.get("book"):
        book = "<p>This course uses a published textbook. The book text is not on this page.</p>"
    desc = ""
    if row.get("description"):
        desc = f'<p class="ms-desc" data-cat-desc="{esc(course_id)}">{esc(row["description"])}</p>'
    book_line = ""
    if row.get("book"):
        author = f', <span class="ms-book-author">{esc(row["author"])}</span>' if row.get("author") else ""
        book_line = (
            '<p class="ms-book"><span data-ms="requiredBook">Required book</span>: '
            f'<span class="ms-book-title">{esc(row["book"])}</span>{author}</p>'
        )
    prefix = _ms_prefix(level["id"])
    body = f"""
<article class="course-landing" id="course-landing" data-step-player data-course="{esc(course_id)}" data-src="/assets/data/step-courses/{esc(course_id)}.json" data-guide="/assets/data/step-guide.json">
{_crumbs([("/" + level_path(level["id"]), level["name"])])}
<p class="course-level" data-ms="{prefix}Name">{esc(level["name"])}</p>
<h1>{esc(title)}</h1>
<div class="guide-row">
<div class="step-avatar"><img src="/assets/brand/guide.svg" width="72" height="88" alt=""></div>
<div class="speech"><p class="step-guide-line" aria-live="polite"></p><button type="button" class="step-guide-dismiss">Dismiss</button></div>
</div>
<div class="step-progress" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-label="Course progress"><span class="step-progress-bar"></span></div>
<p class="step-progress-label"><span data-progress-label>0%</span> <span data-step-count></span></p>
<p class="course-start-row"><button type="button" class="button start-course" id="step-start" data-progress-key="ptc-step-player-v1" data-course-id="{esc(course_id)}" data-continue="Continue where you left off">Start course</button></p>
<a href="#unit-1" hidden></a>
<div class="course-facts">
{desc}
{book_line}
{book}
<p data-ms="completionRules">Completion rules. {esc(step.get("rule") or "Complete all units.")}</p>
{_national()}
{_us_gate()}
</div>
</article>
<div class="step-stage" id="step-stage" hidden>
<header class="step-bar">
<button type="button" id="step-exit">Exit</button>
<button type="button" class="step-outline-toggle" id="step-outline-toggle" aria-expanded="false"><svg class="step-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>Outline</span></button>
<strong>{esc(title)}</strong>
<span class="step-countline"><span data-progress-label>0%</span><span data-step-count>0/{_step_count(step)}</span></span>
<div class="step-progress" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-label="Course progress"><span class="step-progress-bar"></span></div>
</header>
<div class="step-workspace">
<aside class="step-side" id="step-outline"><p><button type="button" class="step-outline-close" id="step-outline-close">Close outline</button></p>{_step_outline(step)}</aside>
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
<script src="/assets/js/course-start.js"></script>
<script src="/assets/js/cert-marks.js"></script>
<script src="/assets/js/qrcode.js"></script>
<script src="/assets/js/step-engine.js"></script>
<script src="/assets/js/step-player.js"></script>
"""
    body = body.replace(
        f"<h1>{esc(title)}</h1>",
        f'<h1 data-ms-course="{esc(course_id)}">{esc(title)}</h1>',
        1,
    ).replace(
        "<p>This course uses a published textbook. The book text is not on this page.</p>",
        '<p data-ms="textbook">This course uses a published textbook. The book text is not on this page.</p>',
        1,
    )
    return _shell(site, f"{title} | {SERIES}", level["summary"], course_path(level["id"], course_id), body)


def _course_page(site, level, index, course_id, title, status, textbook):
    step = _load_step_course(course_id)
    if step:
        return _step_course_page(site, level, course_id, title, textbook, step)
    outline, lessons = _outline(course_id)
    book = ""
    if textbook or (CATALOG.get(course_id) or {}).get("book"):
        book = "<p>This course uses a published textbook. The book text is not on this page.</p>"
    lesson_title = lessons[0]["title"] if lessons else "Lesson"
    lesson_attr = ' data-ol data-en="' + esc(lesson_title) + '"' if lessons else ' data-ms="lesson"'
    first_acts = ""
    if lessons:
        first_acts = "".join(
            f'<li data-ol data-en="{esc(activity)}">{esc(activity)}</li>'
            for activity in lessons[0]["activities"]
        )
    main = ""
    kicker = '<p class="kicker" data-ms="lesson">Lesson</p>' if lessons else ""
    player = f"""
<section class="ms-panel" id="lesson" aria-labelledby="lesson-title">
<div class="guide-row guide-compact"><div class="step-avatar"><img src="/assets/brand/guide.svg" width="72" height="88" alt=""></div><p class="ms-guide" id="guide-line"></p></div>
{kicker}
<h2 id="lesson-title"{lesson_attr}>{esc(lesson_title)}</h2>
<div id="slot-body"></div>
<ol class="ms-activities" id="lesson-activities">{first_acts}</ol>
<div class="ms-stepper" role="tablist">
{''.join(f'<button type="button" data-step="{key}">{esc(label)}</button>' for key, label in STEPS)}
</div>
</section>
"""
    payload = {
        "title": title,
        "status": status,
        "steps": {key: label for key, label in STEPS},
        "slot": "Content coming",
        "guide": {
            "watch": "Content coming. The class recording is not on this page.",
            "read": "Content coming. The reading list is not on this page.",
            "reflect": "Content coming. The reflection is not on this page.",
            "check": "Content coming. The review questions are not on this page.",
            "mentor": "Be mentored. Do this step now with someone you trust. A mentoring offer will come later.",
            "next": "What next.",
        },
        "nextHref": _next_course(level, index)[0],
        "nextLabel": _next_course(level, index)[1],
    }
    body = f"""
<header class="masthead">
{_crumbs([("/" + level_path(level["id"]), level["name"])])}
<p class="ms-kicker">{esc(level["mark"])}</p>
<h1>{esc(title)}</h1>
{_launch("#unit-1", "ptc-minister-progress-v1", course_id)}
<p>{esc(level["summary"])}</p>
{book}
</header>
<div class="ms-body">
{outline}
{_us_gate()}
</div>
{player}
<script type="application/json" id="ms-course">{json.dumps(payload, ensure_ascii=False)}</script>
"""
    prefix = _ms_prefix(level["id"])
    body = body.replace(
        f'<p class="ms-kicker">{esc(level["mark"])}</p>',
        f'<p class="ms-kicker" data-ms="{prefix}Mark">{esc(level["mark"])}</p>',
        1,
    ).replace(
        f"<h1>{esc(title)}</h1>",
        f'<h1 data-ms-course="{esc(course_id)}">{esc(title)}</h1>',
        1,
    ).replace(
        f"<p>{esc(level['summary'])}</p>",
        f'<p data-ms="{prefix}Sum">{esc(level["summary"])}</p>',
        1,
    ).replace(
        "<p>This course uses a published textbook. The book text is not on this page.</p>",
        '<p data-ms="textbook">This course uses a published textbook. The book text is not on this page.</p>',
        1,
    )
    body += _national()
    return _shell(site, f"{title} | {SERIES}", level["summary"], course_path(level["id"], course_id), body)
