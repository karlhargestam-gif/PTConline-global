"""Church gateway pages. One address per church. Cebuano is the page that loads."""

import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
LANGS = ("ceb", "fil", "en")

COPY = {
    "skip": {
        "ceb": "Laktaw ngadto sa sulod",
        "fil": "Laktawan papunta sa nilalaman",
        "en": "Skip to content",
    },
    "language": {
        "ceb": "Pinulongan",
        "fil": "Wika",
        "en": "Language",
    },
    "product": {
        "ceb": "Mission Cells & PTC Mission School",
        "fil": "Mission Cells & PTC Mission School",
        "en": "Mission Cells & PTC Mission School",
    },
    "umbrella": {
        "ceb": "Mga Tinun-an Hangtod sa Kinatumyan sa Yuta",
        "fil": "Mga Alagad Hanggang sa Dulo ng Daigdig",
        "en": "Disciples to the Ends of the Earth",
    },
    "headline": {
        "ceb": "Pagpadaghan og mga Tinun-an Diha sa Inyong Lugar. Pangandam Alang sa Tibuok Kalibutan.",
        "fil": "Magparami ng mga Alagad Kung Nasaan Ka. Maghanda Para sa Buong Mundo.",
        "en": "Multiply Disciples Where You Are. Train to Go Where the Gospel Isn't.",
    },
    "startLine": {
        "ceb": "Sugdi sa tulo ug sugdi ang pagtukod ug mga tinun-an.",
        "fil": "Magsimula sa tatlo at simulan ang pagbuo ng mga alagad.",
        "en": "Start with three and start building disciples.",
    },
    "enter": {
        "ceb": "Sulod sa Mission Cell Training",
        "fil": "Pumasok sa Mission Cell Training",
        "en": "Enter Mission Cell Training",
    },
    "cellsTitle": {
        "ceb": "Mission Cells",
        "fil": "Mission Cells",
        "en": "Mission Cells",
    },
    "forWhom": {
        "ceb": "Para kang kinsa",
        "fil": "Para kanino",
        "en": "For whom",
    },
    "cellsWho": {
        "ceb": "Mga membro sa iglesya, mga lider sa gamay nga grupo, ug mga bag-ong magtutuo.",
        "fil": "Mga miyembro ng iglesya, mga lider ng maliit na grupo, at mga bagong mananampalataya.",
        "en": "Church members, small-group leaders, and new believers.",
    },
    "inside": {
        "ceb": "Unsa ang anaa sa sulod",
        "fil": "Ano ang nasa loob",
        "en": "What's inside",
    },
    "cellsInside": {
        "ceb": "Libre nga self-paced nga mga leksyon ug praktikal nga mga giya sa pagsugod ug pagpadaghan og Mission Cell sa balay o sa komunidad.",
        "fil": "Libreng self-paced na mga aralin at praktikal na mga gabay para magsimula at magparami ng isang Mission Cell sa bahay o sa komunidad.",
        "en": "Free self-paced lessons and practical guides to start and multiply a Mission Cell at home or in the community.",
    },
    "schoolTitle": {
        "ceb": "PTC Mission School",
        "fil": "PTC Mission School",
        "en": "PTC Mission School",
    },
    "schoolWho": {
        "ceb": "Mga lider sa iglesya, mga church planter, ug kadtong gitawag sa misyon.",
        "fil": "Mga lider ng iglesya, mga church planter, at mga tinawag sa misyon.",
        "en": "Church leaders, church planters, those called to mission, bi-vocational ministers, and cross-cultural workers.",
    },
    "schoolInside": {
        "ceb": "Ang mga kurso ug ang pathway sa PTC.",
        "fil": "Ang mga kurso at ang pathway ng PTC.",
        "en": "The PTC courses and pathway.",
    },
    "programs": {
        "ceb": "Tan-awa ang mga Programa sa PTC",
        "fil": "Tingnan ang mga Programa ng PTC",
        "en": "Explore PTC Programs",
    },
    "ask": {
        "ceb": "Naa kay pangutana bahin sa mga kurso o Mission Cell? Pangutana sa Messenger",
        "fil": "May tanong ka ba tungkol sa mga kurso o Mission Cell? Magtanong sa Messenger",
        "en": "Questions about the courses or Mission Cells? Ask on Messenger",
    },
    "stepTell": {
        "ceb": "Sultihi sila ug usa ka istorya.",
        "fil": "Ikuwento sa kanila ang isang kuwento.",
        "en": "Tell them one story.",
    },
    "stepRepeat": {
        "ceb": "Ipabalik nila ang istorya.",
        "fil": "Ipasabi ito ulit sa kanila.",
        "en": "Have them repeat it back.",
    },
    "stepStay": {
        "ceb": "Pabilina kini hangtod mahinumdoman nila.",
        "fil": "Manatili rito hanggang maisaulo nila ito.",
        "en": "Stay with it until they have memorized it.",
    },
    "share": {
        "ceb": "Ipaambit sa group chat",
        "fil": "Ibahagi sa group chat",
        "en": "Share to group chat",
    },
    "copied": {
        "ceb": "Nakopya ang link.",
        "fil": "Nakopya ang link.",
        "en": "Link copied.",
    },
    "messengerShare": {
        "ceb": "Ipadala sa Messenger",
        "fil": "Ipadala sa Messenger",
        "en": "Send in Messenger",
    },
    "storiesTitle": {
        "ceb": "29 Ka Mga Sugilanon sa Ebanghelyo",
        "fil": "29 Kwento ng Ebanghelyo",
        "en": "29 Gospel Stories",
    },
    "footer": {
        "ceb": "Sa pakigtambayayong sa PCG Global Missions ug sa Pentecostal Theological Consortium.",
        "fil": "Sa pakikipagtulungan ng PCG Global Missions at ng Pentecostal Theological Consortium.",
        "en": "In partnership with PCG Global Missions and the Pentecostal Theological Consortium.",
    },
}

LEAD = {
    "ceb": "Libre nga self-paced discipleship, mga giya sa Mission Cell, ug pagbansay sa PTC—giandam alang sa pamilya sa {family}.",
    "fil": "Libreng self-paced discipleship, mga gabay sa Mission Cell, at pagsasanay sa PTC—inihanda para sa pamilya ng {family}.",
    "en": "Free self-paced discipleship, Mission Cell guides, and PTC training, prepared for the {family} family.",
}


# Titles and anchors from https://www.pcgmission.org/one-chance/29-stories/
# Filipino and Cebuano editions of that page are not published.
STORY_TITLES = [
    "God and the Spirits",
    "Creation of the World",
    "Fall of Man",
    "God\u2019s Punishment and Promise",
    "Cain and Abel",
    "Noah\u2019s Ark",
    "Sodom and Gomorrah and Abraham\u2019s promise",
    "Abraham\u2019s Sacrifice",
    "The Passover",
    "The Ten Commandments",
    "The Golden Calf",
    "The Tabernacle and the Sin Offerings",
    "The Snake on the Pole and Israel Into Canaan",
    "David and Solomon and Israel\u2019s Sin",
    "Prophesies about the Deliverer",
    "Jesus\u2019 Birth",
    "The Lamb of God, Jesus\u2019 Baptism and Temptation",
    "The Kingdom of God, the Men in the Temple and Nicodemus",
    "Jesus Forgives and Heals",
    "The Disciples and the Good Shepherd",
    "The Demon Possessed Man and Lazarus",
    "The Samaritan Woman and the Bread Miracle",
    "The Last Supper",
    "Jesus Arrested and Crucified",
    "Jesus\u2019 Death",
    "Jesus\u2019 Resurrection",
    "Looking Back into the Old Testament Part I",
    "Looking Back into the Old Testament Part II",
    "Your Decision",
]
STORY_PAGE = "https://www.pcgmission.org/one-chance/29-stories/"


def esc(value):
    return html.escape(str(value), quote=True)


def _church_og(site):
    image = f'{site.site["host"]}/assets/og/church-baptism-1200x630.jpg'
    alt = "Hundreds of believers gathered in the sea for a mass baptism"
    return [
        f'<meta property="og:image" content="{esc(image)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{esc(alt)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:image" content="{esc(image)}">',
    ]


def _stories():
    rows = {}
    for index, title in enumerate(STORY_TITLES, start=1):
        href = f"{STORY_PAGE}#story-{index}"
        rows[str(index)] = {"en": href, "fil": href, "ceb": href, "title": f"{index}. {title}"}
    return rows


def _messenger_web(page_url):
    link = quote(page_url, safe="")
    return f"https://www.facebook.com/dialog/send?link={link}&redirect_uri={link}"


def _story_cards(stories):
    cards = []
    for key in sorted(stories, key=int):
        row = stories[key]
        cards.append(
            f'<a class="story-card" data-story="{key}" href="{esc(row["ceb"])}" target="_blank" rel="noopener noreferrer">{esc(row["title"])}</a>'
        )
    return cards


def _page_url(host, slug):
    return f"{host}/c/{slug}/"


def render_church_gateways(site):
    """Write /c/<slug>/ only. Filipino and Cebuano share that address."""
    churches = json.loads((ROOT / "content" / "churches.json").read_text(encoding="utf-8"))["churches"]
    if not site.check:
        for code in ("fil", "ceb"):
            folder = ROOT / code / "c"
            if folder.is_dir():
                for path in sorted(folder.rglob("*"), reverse=True):
                    if path.is_file():
                        path.unlink()
                    elif path.is_dir():
                        path.rmdir()
                if folder.exists():
                    folder.rmdir()
    for church in churches:
        site.emit(f"c/{church['slug']}/index.html", _html(site, church))
        site.emit(f"c/{church['slug']}/hub/index.html", _hub_html(site, church))


def _family_copy(family):
    return {lang: LEAD[lang].format(family=family).replace("..", ".") for lang in LANGS}


def _pack(church):
    family = church.get("family") or church["displayName"]
    copy = {key: dict(value) for key, value in COPY.items()}
    copy["lead"] = _family_copy(family)
    return copy


def _html(site, church):
    slug = church["slug"]
    host = site.site["host"]
    canonical = _page_url(host, slug)
    copy = _pack(church)
    title = church["displayName"]
    description = copy["lead"]["ceb"]
    bits = [part for part in (church.get("subtitle"), church.get("place"), church.get("pastor")) if part]
    meta = " · ".join(bits)
    logo = (church.get("logo") or "").strip()
    messenger = (church.get("messenger_url") or church.get("messenger") or "").strip()
    stories = _stories()
    payload = {"title": title, "copy": copy, "messenger": messenger, "stories": stories}
    langs = []
    labels = (("ceb", "Bisaya"), ("fil", "Tagalog"), ("en", "English"))
    for index, (code, label) in enumerate(labels):
        if index:
            langs.append('<span class="church-dot" aria-hidden="true">•</span>')
        href = f"/c/{slug}/" if code == "ceb" else f"/c/{slug}/?lang={code}"
        current = ' aria-current="true"' if code == "ceb" else ""
        langs.append(
            f'<a href="{href}" hreflang="{code}" lang="{code}" data-set-lang="{code}"{current}>{esc(label)}</a>'
        )
    mark = ""
    if logo:
        mark = f'<img class="church-logo" src="{esc(logo)}" alt="">'
    hreflang = [
        f'<link rel="alternate" hreflang="{code}" href="{canonical}">'
        for code in ("en", "ceb", "fil")
    ]
    hreflang.append(f'<link rel="alternate" hreflang="x-default" href="{canonical}">')
    training = "/courses/missiology/semester/?lang=ceb"
    catalog = "/courses/?lang=ceb"
    ask = ""
    if messenger:
        ask = (
            f'<a class="church-ask" href="{esc(messenger)}" data-i18n="ask">{esc(copy["ask"]["ceb"])}</a>'
        )
    parts = [
        "<!doctype html>",
        '<html lang="ceb">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        '<meta name="color-scheme" content="light">',
        '<meta name="robots" content="noindex, follow">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(description)}">',
        f'<link rel="canonical" href="{canonical}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        *_church_og(site),
        *hreflang,
        '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">',
        '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">',
        '<link rel="stylesheet" href="/assets/css/fonts.css">',
        '<link rel="stylesheet" href="/assets/css/base.css">',
        '<link rel="stylesheet" href="/assets/css/church-gateway.css">',
        "</head>",
        "<body>",
        f'<a class="skip-link" href="#main" data-i18n="skip">{esc(copy["skip"]["ceb"])}</a>',
        f'<nav class="church-switch" aria-label="{esc(copy["language"]["ceb"])}">{"".join(langs)}</nav>',
        '<main id="main">',
        '<header class="masthead">',
        mark,
        f'<p class="church-brand">{esc(title)} × <span data-i18n="umbrella">{esc(copy["umbrella"]["ceb"])}</span></p>',
        f'<p class="church-product" data-i18n="product">{esc(copy["product"]["ceb"])}</p>',
    ]
    if meta:
        parts.append(f'<p class="church-meta">{esc(meta)}</p>')
    parts.extend(
        [
            f'<h1 data-i18n="headline">{esc(copy["headline"]["ceb"])}</h1>',
            f'<p class="church-lead" data-i18n="lead">{esc(copy["lead"]["ceb"])}</p>',
            f'<p><a class="button church-go" data-link="training" data-i18n="enter" href="{training}">{esc(copy["enter"]["ceb"])}</a></p>',
            '<ol class="church-start-list">',
            f'<li data-i18n="startLine">{esc(copy["startLine"]["ceb"])}</li>',
            f'<li data-i18n="stepTell">{esc(copy["stepTell"]["ceb"])}</li>',
            f'<li data-i18n="stepRepeat">{esc(copy["stepRepeat"]["ceb"])}</li>',
            f'<li data-i18n="stepStay">{esc(copy["stepStay"]["ceb"])}</li>',
            "</ol>",
            '<p class="church-share-row">',
            f'<button type="button" class="button secondary church-share" data-i18n="share">{esc(copy["share"]["ceb"])}</button>',
            "</p>",
            f'<p class="church-copied" data-i18n="copied" hidden>{esc(copy["copied"]["ceb"])}</p>',
            '<p class="church-messenger-share" hidden>',
            f'<a class="button secondary" data-messenger-share data-i18n="messengerShare" href="{esc(_messenger_web(canonical))}">{esc(copy["messengerShare"]["ceb"])}</a>',
            "</p>",
            "</header>",
            '<section class="church-block">',
            f'<h2 data-i18n="cellsTitle">{esc(copy["cellsTitle"]["ceb"])}</h2>',
            f'<h3 data-i18n="forWhom">{esc(copy["forWhom"]["ceb"])}</h3>',
            f'<p data-i18n="cellsWho">{esc(copy["cellsWho"]["ceb"])}</p>',
            f'<h3 data-i18n="inside">{esc(copy["inside"]["ceb"])}</h3>',
            f'<p data-i18n="cellsInside">{esc(copy["cellsInside"]["ceb"])}</p>',
            "</section>",
            '<section class="church-block" aria-labelledby="gospel-stories">',
            f'<h2 id="gospel-stories" data-i18n="storiesTitle">{esc(copy["storiesTitle"]["ceb"])}</h2>',
            '<div class="story-deck">',
            *_story_cards(stories),
            "</div>",
            "</section>",
            '<section class="church-block">',
            f'<h2 data-i18n="schoolTitle">{esc(copy["schoolTitle"]["ceb"])}</h2>',
            f'<h3 data-i18n="forWhom">{esc(copy["forWhom"]["ceb"])}</h3>',
            f'<p data-i18n="schoolWho">{esc(copy["schoolWho"]["ceb"])}</p>',
            f'<h3 data-i18n="inside">{esc(copy["inside"]["ceb"])}</h3>',
            f'<p data-i18n="schoolInside">{esc(copy["schoolInside"]["ceb"])}</p>',
            f'<p><a class="button" data-link="catalog" data-i18n="programs" href="{catalog}">{esc(copy["programs"]["ceb"])}</a></p>',
            "</section>",
            f'<p class="church-foot" data-i18n="footer">{esc(copy["footer"]["ceb"])}</p>',
            "</main>",
            ask,
            f'<script type="application/json" id="church-copy">{json.dumps(payload, ensure_ascii=False)}</script>',
            '<script src="/assets/js/church-gateway.js"></script>',
            "</body>",
            "</html>",
        ]
    )
    return site.install_lang_suggest("\n".join(part for part in parts if part is not None) + "\n")


HUB = {
    "welcome": {
        "ceb": "Maayong pag-abot! Sugdi dinhi ang libre nga training.",
        "fil": "Maligayang pagdating! Simulan dito ang libreng training.",
        "en": "Welcome! Start the free training here.",
    },
    "findChurch": {
        "ceb": "Pangitaa ang inyong iglesya",
        "fil": "Hanapin ang inyong iglesya",
        "en": "Find your church",
    },
    "lesson1": {
        "ceb": "Sugdi ang Leksyon 1",
        "fil": "Simulan ang Leksyon 1",
        "en": "Start Lesson 1",
    },
    "more": {
        "ceb": "Dugang bahin sa among eskwelahan",
        "fil": "Higit pa tungkol sa aming paaralan",
        "en": "More about our school",
    },
    "ask": {
        "ceb": "Naa kay pangutana? Chat mi.",
        "fil": "May tanong? Mag-chat sa amin.",
        "en": "Questions? Chat with us.",
    },
}


def _person_initials(name):
    title = name.split(" ", 1)[-1] if name.startswith(("Pastor ", "Bishop ")) else name
    parts = [part for part in title.split() if part]
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    if parts:
        return parts[0][:2].upper()
    return ""


def _place_line(church):
    subtitle = (church.get("subtitle") or "").strip()
    place = (church.get("place") or "").strip()
    if subtitle and place:
        return f"{subtitle}, {place}"
    return place or subtitle


def _hub_welcome(church):
    raw = church.get("welcome") or {}
    out = {}
    for lang in LANGS:
        text = raw.get(lang, "").strip() if isinstance(raw, dict) else ""
        out[lang] = text or HUB["welcome"][lang]
    return out


def _hub_html(site, church):
    """App-style screen. The /c/<slug>/ page is unchanged."""
    slug = church["slug"]
    host = site.site["host"]
    canonical = f"{host}/c/{slug}/hub/"
    title = church["displayName"]
    place = _place_line(church)
    pastor = church.get("pastor") or ""
    welcome = _hub_welcome(church)
    copy = {
        "skip": COPY["skip"],
        "language": COPY["language"],
        "umbrella": COPY["umbrella"],
        "enter": COPY["enter"],
        "storiesTitle": COPY["storiesTitle"],
        "schoolTitle": COPY["schoolTitle"],
        "share": COPY["share"],
        "copied": COPY["copied"],
        "messengerShare": COPY["messengerShare"],
        "startLine": COPY["startLine"],
        "welcome": welcome,
        "findChurch": HUB["findChurch"],
        "lesson1": HUB["lesson1"],
        "more": HUB["more"],
        "ask": HUB["ask"],
    }
    messenger = (church.get("messenger_url") or church.get("messenger") or "").strip()
    payload = {"title": title, "copy": copy, "messenger": messenger, "stories": _stories()}
    langs = []
    for index, (code, label) in enumerate((("ceb", "Bisaya"), ("fil", "Tagalog"), ("en", "English"))):
        if index:
            langs.append('<span class="hub-dot" aria-hidden="true">•</span>')
        href = f"/c/{slug}/hub/" if code == "ceb" else f"/c/{slug}/hub/?lang={code}"
        current = ' aria-current="true"' if code == "ceb" else ""
        langs.append(
            f'<a href="{href}" hreflang="{code}" lang="{code}" data-set-lang="{code}"{current}>{esc(label)}</a>'
        )
    hreflang = [
        f'<link rel="alternate" hreflang="{code}" href="{canonical}">'
        for code in ("en", "ceb", "fil")
    ]
    hreflang.append(f'<link rel="alternate" hreflang="x-default" href="{canonical}">')
    training = "/courses/missiology/semester/?lang=ceb"
    catalog = "/courses/?lang=ceb"
    stories = "https://www.pcgmission.org/one-chance/29-stories/"
    about = f"/c/{slug}/"
    directory = []
    for item in church.get("directory") or []:
        directory.append(
            f'<a class="hub-dir" data-link="hub" data-path="/c/{esc(item["slug"])}/hub/" href="/c/{esc(item["slug"])}/hub/">{esc(item["label"])}</a>'
        )
    finder = ""
    if directory:
        finder = (
            '<section class="hub-directory">'
            f'<h2 data-i18n="findChurch">{esc(copy["findChurch"]["ceb"])}</h2>'
            + "".join(directory)
            + f'<a class="hub-lesson" data-link="training" data-i18n="lesson1" href="{training}">{esc(copy["lesson1"]["ceb"])}</a>'
            "</section>"
        )
    parts = [
        "<!doctype html>",
        '<html lang="ceb">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        '<meta name="color-scheme" content="light">',
        '<meta name="robots" content="noindex, follow">',
        f"<title>{esc(title)}</title>",
        f'<meta name="description" content="{esc(welcome["ceb"])}">',
        f'<link rel="canonical" href="{canonical}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(welcome["ceb"])}">',
        *_church_og(site),
        *hreflang,
        '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">',
        '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">',
        '<link rel="stylesheet" href="/assets/css/fonts.css">',
        '<link rel="stylesheet" href="/assets/css/base.css">',
        '<link rel="stylesheet" href="/assets/css/church-hub.css">',
        "</head>",
        "<body>",
        f'<a class="skip-link" href="#main" data-i18n="skip">{esc(copy["skip"]["ceb"])}</a>',
        f'<nav class="hub-switch" aria-label="{esc(copy["language"]["ceb"])}">{"".join(langs)}</nav>',
        '<main id="main" class="hub">',
        '<header class="hub-top">',
        '<div class="hub-id">',
        f'<span class="hub-badge" aria-hidden="true">{esc(church.get("initials") or "")}</span>',
        "<div>",
        f'<h1 class="hub-name">{esc(title)}</h1>',
        f'<p class="hub-place">{esc(place)}</p>',
        "</div>",
        "</div>",
        f'<p class="hub-umbrella" data-i18n="umbrella">{esc(copy["umbrella"]["ceb"])}</p>',
        "</header>",
        '<section class="hub-panel">',
        '<div class="hub-pastor">',
        f'<span class="hub-avatar" aria-hidden="true">{esc(_person_initials(pastor))}</span>',
        f'<p class="hub-pastor-name">{esc(pastor)}</p>',
        "</div>",
        f'<p class="hub-welcome" data-i18n="welcome">{esc(welcome["ceb"])}</p>',
        f'<p class="hub-action"><a class="button hub-go" data-link="training" data-i18n="enter" href="{training}">{esc(copy["enter"]["ceb"])}</a></p>',
        finder,
        f'<a class="hub-tile" data-link="stories" href="{esc(stories)}"><span data-i18n="storiesTitle">{esc(copy["storiesTitle"]["ceb"])}</span></a>',
        f'<a class="hub-tile hub-tile-school" data-link="catalog" href="{catalog}"><span data-i18n="schoolTitle">{esc(copy["schoolTitle"]["ceb"])}</span></a>',
        '<p class="hub-share-row">',
        f'<button type="button" class="button church-share" data-i18n="share">{esc(copy["share"]["ceb"])}</button>',
        "</p>",
        f'<p class="church-copied" data-i18n="copied" hidden>{esc(copy["copied"]["ceb"])}</p>',
        '<p class="church-messenger-share" hidden>',
        f'<a class="hub-lesson" data-messenger-share data-i18n="messengerShare" href="{esc(_messenger_web(canonical))}">{esc(copy["messengerShare"]["ceb"])}</a>',
        "</p>",
        f'<p class="hub-more"><a data-link="about" data-path="{about}" href="{about}" data-i18n="more">{esc(copy["more"]["ceb"])}</a></p>',
        "</section>",
        "</main>",
        f'<a class="hub-ask" data-link="ask" data-path="{about}" href="{about}" data-i18n="ask">{esc(copy["ask"]["ceb"])}</a>',
        f'<script type="application/json" id="church-copy">{json.dumps(payload, ensure_ascii=False)}</script>',
        '<script src="/assets/js/church-gateway.js"></script>',
        "</body>",
        "</html>",
    ]
    return site.install_lang_suggest("\n".join(part for part in parts if part) + "\n")
