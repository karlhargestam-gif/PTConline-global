"""Hub pages. The school lives here. The /c/<slug>/ website page is not changed."""

import html
import json
from pathlib import Path

from minister_copy import hub_fields
from national_hub_copy import COPY, PASTOR_STEPS, WEEK_TITLES

ROOT = Path(__file__).resolve().parent.parent

TITLES = {
    "fil": {
        "The Assignment": "Ang Takdang-Aralin",
        "Open Heaven": "Bukas na Langit",
        "Jesus Satisfied": "Nasapatan si Jesus",
        "Unfinished Assignment": "Hindi Tapos na Takdang-Aralin",
        "Gospel Basics": "Mga Batayan ng Ebanghelyo",
        "He Will Lead": "Siya ang Gagabay",
    },
    "ceb": {
        "The Assignment": "Ang Buluhaton",
        "Open Heaven": "Abli nga Langit",
        "Jesus Satisfied": "Natagbaw si Jesus",
        "Unfinished Assignment": "Wala pa mahuman nga buluhaton",
        "Gospel Basics": "Mga Sukaranan sa Ebanghelyo",
        "He Will Lead": "Siya ang Mogiya",
    },
}

UI = {
    "skip": {"ceb": "Laktaw ngadto sa sulod", "fil": "Laktawan papunta sa nilalaman", "en": "Skip to content"},
    "language": {"ceb": "Pinulongan", "fil": "Wika", "en": "Language"},
    "umbrella": {
        "ceb": "Mga Tinun-an Hangtod sa Kinatumyan sa Yuta",
        "fil": "Mga Alagad Hanggang sa Dulo ng Daigdig",
        "en": "Disciples to the Ends of the Earth",
    },
    "sub": {
        "ceb": "Mission Cells & Mission School",
        "fil": "Mission Cells & Mission School",
        "en": "Mission Cells & Mission School",
    },
    "fellowship": {
        "ceb": "Ekklesia is one of our fellowshipping churches",
        "fil": "Ekklesia is one of our fellowshipping churches",
        "en": "Ekklesia is one of our fellowshipping churches",
    },
    "welcome": {
        "ceb": "Maayong pag-abot! Sugdi dinhi ang training.",
        "fil": "Maligayang pagdating! Simulan dito ang training.",
        "en": "Welcome! Start the training here.",
    },
    "lessonBtn": {"ceb": "Sugdi ang Leksyon 1", "fil": "Simulan ang Leksyon 1", "en": "Start Lesson 1"},
    "startLine": {
        "ceb": "Sugdi sa tulo ug sugdi ang pagtukod ug mga tinun-an.",
        "fil": "Magsimula sa tatlo at simulan ang pagbuo ng mga alagad.",
        "en": "Start with three and start building disciples.",
    },
    "findChurch": {"ceb": "Pangitaa ang inyong iglesya", "fil": "Hanapin ang inyong iglesya", "en": "Find your church"},
    "shareHeading": {
        "ceb": "I-share sa group chat",
        "fil": "I-share sa group chat",
        "en": "Share to group chat",
    },
    "shareNote": {
        "ceb": "Kopyaha ang mensahe ug i-paste sa inyong group chat.",
        "fil": "Kopyahin ang mensahe at i-paste sa inyong group chat.",
        "en": "Copy the message and paste it into your group chat.",
    },
    "copyCeb": {"ceb": "Kopyaha ang Bisaya", "fil": "Kopyahin ang Bisaya", "en": "Copy the Bisaya message"},
    "copyFil": {"ceb": "Kopyaha ang Tagalog", "fil": "Kopyahin ang Tagalog", "en": "Copy the Tagalog message"},
    "copyEn": {"ceb": "Kopyaha ang English", "fil": "Kopyahin ang English", "en": "Copy the English message"},
    "copied": {"ceb": "Nakopya ang mensahe.", "fil": "Nakopya ang mensahe.", "en": "Message copied."},
    "storiesEyebrow": {
        "ceb": "29 Gospel Stories",
        "fil": "29 Gospel Stories",
        "en": "29 Gospel Stories",
    },
    "storiesHeading": {
        "ceb": "29 Ka Mga Sugilanon sa Ebanghelyo",
        "fil": "29 Kwento ng Ebanghelyo",
        "en": "29 Gospel Stories",
    },
    "viewAll": {"ceb": "Tan-awa ang 1–29", "fil": "Tingnan ang 1–29", "en": "Browse 1–29"},
    "readFull": {
        "ceb": "Basaha ang Tibuok Estorya",
        "fil": "Basahin ang Buong Kuwento",
        "en": "Read the full story",
    },
    "storyOf": {"ceb": "Estorya", "fil": "Kuwento", "en": "Story"},
    "of29": {"ceb": "sa 29", "fil": "ng 29", "en": "of 29"},
    "prev": {"ceb": "Nauna", "fil": "Nakaraan", "en": "Previous"},
    "next": {"ceb": "Sunod", "fil": "Susunod", "en": "Next"},
    "gridTitle": {"ceb": "Pilia ang estorya", "fil": "Piliin ang kuwento", "en": "Choose a story"},
    "close": {"ceb": "Sirado", "fil": "Isara", "en": "Close"},
    "cellBadge": {"ceb": "Mission Cell", "fil": "Mission Cell", "en": "Mission Cell"},
    "cellHeading": {
        "ceb": "Unsaon pagsugod",
        "fil": "Paano magsimula",
        "en": "How to start",
    },
    "cellSub": {
        "ceb": "I-tap ang matag lakang.",
        "fil": "I-tap ang bawat hakbang.",
        "en": "Tap each step.",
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
    "sequence": {"ceb": "Ang eskwelahan", "fil": "Ang paaralan", "en": "The school"},
    "sequenceLead": {
        "ceb": "Ang Mission Cell semester.",
        "fil": "Ang Mission Cell semester.",
        "en": "The Mission Cell semester.",
    },
    "week": {"ceb": "Semana", "fil": "Linggo", "en": "Week"},
    "learn": {
        "ceb": "Pagkat-on sa mga estorya",
        "fil": "Pag-aaral ng mga kuwento",
        "en": "Learning the stories",
    },
    "path": {"ceb": "Ang agianan", "fil": "Ang landas", "en": "The mission path"},
    "pathText": {
        "ceb": "Pag-amuma ug usa ka grupo nga wala pa maabot, ug unya 6 ka semana nga pagpangandam, usa ka 6 ka semana nga biyahe, ug usa ka pagrepaso.",
        "fil": "Mag-ampon ng isang grupong hindi pa naaabot, at pagkatapos ay 6 na linggo ng paghahanda, isang 6 na linggong biyahe, at isang pagbabalik-tanaw.",
        "en": "Adopt an unreached people group, then 6 weeks of prep, a 6-week trip and a debrief.",
    },
    "ecq": {
        "ceb": "Ang pagbisita ug ang mentoring moagi sa CQ journey.",
        "fil": "Ang pagbisita at ang mentoring ay dadaan sa CQ journey.",
        "en": "A visit or mentoring goes through the CQ journey.",
    },
    "ecqLink": {"ceb": "Sugdi ang CQ journey", "fil": "Simulan ang CQ journey", "en": "Begin the CQ journey"},
    "explore": {"ceb": "Operation 326", "fil": "Operation 326", "en": "Operation 326"},
    "survey": {"ceb": "Survey", "fil": "Survey", "en": "Survey"},
    "surveyLead": {
        "ceb": "Survey a people group. Sponsor one of the remaining people groups and reach the final frontier.",
        "fil": "Survey a people group. Sponsor one of the remaining people groups and reach the final frontier.",
        "en": "Survey a people group. Sponsor one of the remaining people groups and reach the final frontier.",
    },
    "blankPdf": {
        "ceb": "Blank field report",
        "fil": "Blank field report",
        "en": "Blank field report",
    },
    "samplePdf": {
        "ceb": "Sample report",
        "fil": "Sample report",
        "en": "Sample report",
    },
    "ptcEyebrow": {
        "ceb": "Sunod nga lakang · Alang sa mga lider",
        "fil": "Susunod na hakbang · Para sa mga lider",
        "en": "Next step for leaders",
    },
    "ptcHeading": {"ceb": "PTC Mission School", "fil": "PTC Mission School", "en": "PTC Mission School"},
    "ptcDesc": {
        "ceb": "Human sa Mission Cell training, ang mga kurso sa PTC mao ang pathway alang sa mga lider.",
        "fil": "Pagkatapos ng Mission Cell training, ang mga kurso ng PTC ang pathway para sa mga lider.",
        "en": "After the Mission Cell training, the PTC courses are the pathway for leaders.",
    },
    "pastorTag": {
        "ceb": "Para sa mga Pastor ug Lider",
        "fil": "Para sa mga Pastor at Lider",
        "en": "For Pastors & Leaders",
    },
    "pastorTitle": {
        "ceb": "Ang Imong Simbahan Mahimong Magka-Hub nga Sama Niini",
        "fil": "Maaaring Magkaroon ang Inyong Simbahan ng Sariling Hub na Ganito",
        "en": "Your Church Can Have Its Own Hub Like This One",
    },
    "pastorDesc": {
        "ceb": "Kung gusto sa imong simbahan ang kaugalingong hub sa samang porma — inyong ngalan, inyong pag-abiabi, ug inyong Messenger — yano ra ang dalan:",
        "fil": "Kung nais ng inyong simbahan ng sariling hub sa parehong anyo — inyong pangalan, inyong pagbati, at inyong Messenger — simple lang ang daan:",
        "en": "If your church would like its own hub in this same pattern — your church name, your welcome, and your Messenger — here is the simple path:",
    },
    "pastorCta": {
        "ceb": "Pangutana Unsaon Pagsugod — Chat sa Messenger",
        "fil": "Magtanong Paano Magsimula — Chat sa Messenger",
        "en": "Ask How to Start — Chat on Messenger",
    },
    "footer": {
        "ceb": "In partnership with PCG Global Missions and the Pentecostal Theological Consortium.",
        "fil": "In partnership with PCG Global Missions and the Pentecostal Theological Consortium.",
        "en": "In partnership with PCG Global Missions and the Pentecostal Theological Consortium.",
    },
    "pcgMissionApp": {
        "ceb": "Kuhaa ang PCG Mission app",
        "fil": "Kunin ang PCG Mission app",
        "en": "Get the PCG Mission app",
    },
    "siteLink": {"ceb": "ptconline.global", "fil": "ptconline.global", "en": "ptconline.global"},
    "ask": {
        "ceb": "Naa kay pangutana? Chat mi.",
        "fil": "May tanong? Mag-chat sa amin.",
        "en": "Questions? Chat with us.",
    },
    "faqTitle": {"ceb": "Mga pangutana", "fil": "Mga tanong", "en": "Questions"},
    "faqCell": {"ceb": "Pagsugod og cell", "fil": "Pagsisimula ng cell", "en": "Start a cell"},
    "faqLessons": {"ceb": "Mga leksyon", "fil": "Mga aralin", "en": "Lessons"},
    "faqPtc": {"ceb": "PTC alang sa mga lider", "fil": "PTC para sa mga lider", "en": "PTC for leaders"},
    "faqTalk": {"ceb": "Makigsulti sa usa", "fil": "Kausapin ang isang tao", "en": "Talk to someone"},
    "faqCellBody": {
        "ceb": "Sugdi sa tulo ug sugdi ang pagtukod ug mga tinun-an. Sultihi sila ug usa ka istorya. Ipabalik nila ang istorya. Pabilina kini hangtod mahinumdoman nila.",
        "fil": "Magsimula sa tatlo at simulan ang pagbuo ng mga alagad. Ikuwento sa kanila ang isang kuwento. Ipasabi ito ulit sa kanila. Manatili rito hanggang maisaulo nila ito.",
        "en": "Start with three and start building disciples. Tell them one story. Have them repeat it back. Stay with it until they have memorized it.",
    },
    "faqLessonsBody": {
        "ceb": "Ang Leksyon 1 mao ang The Assignment. Ang recording sa klase ug ang mga basahon sa Semana 1 anaa niini nga hub.",
        "fil": "Ang Aralin 1 ay ang The Assignment. Ang recording ng klase at ang mga babasahin ng Linggo 1 ay nasa hub na ito.",
        "en": "Lesson 1 is The Assignment. The class recording and the Week 1 readings are in this hub.",
    },
    "faqTalkBody": {
        "ceb": "Ipadala ang imong ngalan ug barangay ug adunay usa gikan sa iglesya nga mosunod.",
        "fil": "Ipadala ang iyong pangalan at barangay at may isang tao mula sa iglesya na susunod.",
        "en": "Send your name and barangay and someone from the church will follow up.",
    },
    "readings": {"ceb": "Basahon", "fil": "Babasahin", "en": "Readings"},
    "questions": {"ceb": "Mga pangutana", "fil": "Mga tanong", "en": "Questions"},
    "recording": {"ceb": "Recording", "fil": "Recording", "en": "Recording"},
    "storyQuiet": {
        "ceb": "Ang estorya sa pcgmission.org",
        "fil": "Ang kuwento sa pcgmission.org",
        "en": "This story on pcgmission.org",
    },
}


def esc(value):
    return html.escape(str(value), quote=True)


def _weeks():
    data = json.loads((ROOT / "assets/data/semester-weeks.json").read_text(encoding="utf-8"))
    weeks = []
    for week in data["weeks"]:
        titles = {"en": week["title"]}
        for lang in ("fil", "ceb"):
            titles[lang] = TITLES[lang].get(week["title"], week["title"])
        published = {key: value for key, value in week.items() if key != "videoSrc"}
        weeks.append({**published, "titles": titles})
    return weeks


def _welcome(church):
    raw = church.get("welcome") or {}
    out = {}
    for lang in ("ceb", "fil", "en"):
        text = raw.get(lang, "").strip() if isinstance(raw, dict) else ""
        out[lang] = text or UI["welcome"][lang]
    return out


def _place(church):
    subtitle = (church.get("subtitle") or "").strip()
    place = (church.get("place") or "").strip()
    if subtitle and place:
        return f"{subtitle}, {place}"
    return place or subtitle


def _avatar(name):
    rest = name.split(" ", 1)[-1] if name.startswith(("Pastor ", "Bishop ")) else name
    parts = rest.split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[-1][0]).upper()
    return (parts[0][:2] if parts else "").upper()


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


def render_hub(site, church):
    if church.get("national"):
        return _render_national(site, church)
    slug = church["slug"]
    host = site.site["host"]
    canonical = f"{host}/c/{slug}/hub/"
    title = church["displayName"]
    place = _place(church)
    pastor = church.get("pastor") or ""
    welcome = _welcome(church)
    messenger = (church.get("messenger_url") or "").strip()
    weeks = _weeks()
    stories = json.loads((ROOT / "content/gods-story.json").read_text(encoding="utf-8"))
    gospel = json.loads((ROOT / "assets/data/gospel-stories-29.json").read_text(encoding="utf-8"))
    ui = {key: dict(value) for key, value in UI.items()}
    ui["welcome"] = welcome
    for code in ("ceb", "fil", "en"):
        for key, value in hub_fields(code).items():
            ui.setdefault(key, {})[code] = value
    payload = {
        "slug": slug,
        "title": title,
        "initials": church.get("initials") or "",
        "avatar": _avatar(pastor),
        "pastor": pastor,
        "place": place,
        "fellowship": slug == "ekklesia",
        "messenger": messenger,
        "hub": {
            "ceb": canonical,
            "fil": canonical + "?lang=fil",
            "en": canonical + "?lang=en",
        },
        "directory": [
            {
                "slug": item["slug"],
                "label": item["label"],
                "initials": {"ekklesia": "EK", "lagat": "BC", "pcgami": "PC"}.get(item["slug"], ""),
            }
            for item in (church.get("directory") or [])
        ],
        "copy": ui,
        "weeks": weeks,
        "weekCount": len(weeks),
        "howTo": gospel.get("howTo") or {},
        "rhythm": stories["rhythm"],
        "rhythmIntro": stories["rhythmIntro"],
        "pastorSteps": {
            "ceb": [
                {"t": "1. Ipadala ang ngalan sa inyong simbahan", "d": "Uban sa ngalan sa pastor ug sa inyong siyudad o barangay, aron husto ang makita sa inyong hub."},
                {"t": "2. Isulat ang inyong pag-abiabi", "d": "Usa ka mubo nga mensahe sa inyong kaugalingong pulong — mao kini ang unang mabasa sa inyong mga miyembro."},
                {"t": "3. Ikonektar ang Messenger sa inyong simbahan", "d": "Ang Messenger sa inyong simbahan maoy tubaganan sa mga pangutana ug sa pag-apil sa Mission Cell."},
                {"t": "4. Dawata ug i-share ang inyong link", "d": "Madawat ninyo ang inyong kaugalingong link aron i-paste sa inyong group chat — andam na sulod niini ang training ug ang 29 ka Estorya."},
            ],
            "fil": [
                {"t": "1. Ipadala ang pangalan ng inyong simbahan", "d": "Kasama ang pangalan ng pastor at ang inyong lungsod o barangay, upang tama ang makita sa inyong hub."},
                {"t": "2. Isulat ang inyong pagbati", "d": "Isang maikling mensahe sa inyong sariling salita — ito ang unang mababasa ng inyong mga miyembro."},
                {"t": "3. Ikonekta ang Messenger ng inyong simbahan", "d": "Ang Messenger ng inyong simbahan ang sasagot sa mga tanong at sa pagsali sa Mission Cell."},
                {"t": "4. Tanggapin at i-share ang inyong link", "d": "Matatanggap ninyo ang inyong sariling link upang i-paste sa inyong group chat — handa na sa loob nito ang training at ang 29 na Kuwento."},
            ],
            "en": [
                {"t": "1. Send your church name", "d": "Together with the pastor’s name and your city or barangay, so your hub shows the right church."},
                {"t": "2. Write your welcome", "d": "A short message in your own words — this is the first thing your members will read."},
                {"t": "3. Connect your church Messenger", "d": "Your church’s Messenger is where questions are answered and people join a Mission Cell."},
                {"t": "4. Receive and share your link", "d": "You will receive your own link to paste into your group chat — with the training and the 29 Stories ready inside it."},
            ],
        },
    }
    langs = []
    for index, (code, label) in enumerate((("ceb", "Bisaya"), ("fil", "Tagalog"), ("en", "English"))):
        if index:
            langs.append('<span class="hub-dot" aria-hidden="true">•</span>')
        href = f"/c/{slug}/hub/" if code == "ceb" else f"/c/{slug}/hub/?lang={code}"
        current = ' aria-current="true"' if code == "ceb" else ""
        langs.append(
            f'<a href="{href}" data-set-lang="{code}" hreflang="{code}" lang="{code}"{current}>{label}</a>'
        )
    hreflang = "".join(
        f'<link rel="alternate" hreflang="{code}" href="{canonical}">' for code in ("en", "ceb", "fil")
    )
    hreflang += f'<link rel="alternate" hreflang="x-default" href="{canonical}">'
    directory = ""
    if payload["directory"]:
        cards = []
        for item in payload["directory"]:
            cards.append(
                f'<a class="hub-dir" data-hub="{esc(item["slug"])}" href="/c/{esc(item["slug"])}/hub/">'
                f'<span class="hub-badge">{esc(item["initials"])}</span>'
                f'<span>{esc(item["label"])}</span></a>'
            )
        directory = (
            '<section class="hub-card" id="directory">'
            f'<h2 data-i18n="findChurch">{esc(ui["findChurch"]["ceb"])}</h2>'
            + "".join(cards)
            + f'<a class="hub-red" data-player="1" href="/courses/missiology/semester/?lang=ceb&amp;week=1">{esc(ui["lessonBtn"]["ceb"])}</a>'
            "</section>"
        )
    week_buttons = []
    for week in weeks:
        week_buttons.append(
            f'<a class="hub-week" data-player="{week["n"]}" href="/courses/missiology/semester/?lang=ceb&amp;week={week["n"]}">'
            f'<span data-i18n="week">{esc(ui["week"]["ceb"])}</span> {week["n"]}'
            f'<strong data-week-title="{week["n"]}">{esc(week["titles"]["ceb"])}</strong>'
            "</a>"
        )
    pills = []
    for n in range(1, 30):
        pills.append(f'<button type="button" data-read="{n}">{n}</button>')
    how_items = "".join(f"<li>{esc(step)}</li>" for step in (gospel.get("howTo") or {}).get("steps") or [])
    rhythm_items = "".join(
        f'<li><strong>{esc(item["title"])}.</strong> {esc(item["text"])}</li>' for item in stories["rhythm"]
    )
    fellowship = ""
    if slug == "ekklesia":
        fellowship = f'<p class="hub-fellow" data-i18n="fellowship">{esc(ui["fellowship"]["ceb"])}</p>'
    parts = f"""<!doctype html>
<html lang="ceb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<meta name="robots" content="noindex, follow">
<title>{esc(title)}</title>
<meta name="description" content="{esc(welcome["ceb"])}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(welcome["ceb"])}">
{"".join(_church_og(site))}
{hreflang}
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/base.css">
<link rel="stylesheet" href="/assets/css/church-hub.css">
</head>
<body>
<a class="skip-link" href="#main" data-i18n="skip">{esc(ui["skip"]["ceb"])}</a>
<div class="hub-frame">
<header class="hub-bar">
<div class="hub-brand"><span class="hub-badge">{esc(church.get("initials") or "")}</span><span class="hub-brand-name">{esc(title)}</span></div>
<nav class="hub-langs" aria-label="{esc(ui["language"]["ceb"])}">{"".join(langs)}</nav>
</header>
<main id="main" class="hub-main">
<section class="hub-hero">
<p class="hub-pill"><span class="hub-dot-gold" aria-hidden="true"></span><span data-i18n="umbrella">{esc(ui["umbrella"]["ceb"])}</span></p>
<h1>{esc(title)}</h1>
<p class="hub-sub"><span data-i18n="sub">{esc(ui["sub"]["ceb"])}</span> · {esc(place)}</p>
{fellowship}
<div class="hub-pastor">
<span class="hub-avatar" aria-hidden="true">{esc(_avatar(pastor))}</span>
<div>
<p class="hub-pastor-name">{esc(pastor)}</p>
<p class="hub-pastor-place">{esc(place)}</p>
</div>
<p class="hub-welcome" data-i18n="welcome">{esc(welcome["ceb"])}</p>
</div>
<a class="hub-red" data-player="1" href="/courses/missiology/semester/?lang=ceb&amp;week=1" data-i18n="lessonBtn">{esc(ui["lessonBtn"]["ceb"])}</a>
<p class="hub-note" data-i18n="startLine">{esc(ui["startLine"]["ceb"])}</p>
</section>
<section class="hub-block" id="stories">
<p class="hub-kicker" data-i18n="storiesEyebrow">{esc(ui["storiesEyebrow"]["ceb"])}</p>
<div class="hub-row">
<h2 data-i18n="storiesHeading">{esc(ui["storiesHeading"]["ceb"])}</h2>
<button type="button" class="hub-text" data-open="reader" data-i18n="viewAll">{esc(ui["viewAll"]["ceb"])}</button>
</div>
<div class="hub-pills" id="story-pills">{"".join(pills)}</div>
<article class="hub-story">
<div class="hub-story-bar">
<span class="hub-story-badge" id="story-badge">1. {esc(gospel["stories"][0]["title"])}</span>
<div class="hub-story-nav">
<button type="button" class="hub-icon" data-story="prev">{esc(ui["prev"]["ceb"])}</button>
<button type="button" class="hub-icon" data-story="next">{esc(ui["next"]["ceb"])}</button>
</div>
</div>
<h3 id="story-title">1. {esc(gospel["stories"][0]["title"])}</h3>
<p class="hub-story-actions"><button type="button" class="hub-text" data-open="reader" data-i18n="readFull">{esc(ui["readFull"]["ceb"])}</button></p>
</article>
</section>
{directory}
<section class="hub-card hub-share">
<h2 data-i18n="shareHeading">{esc(ui["shareHeading"]["ceb"])}</h2>
<p data-i18n="shareNote">{esc(ui["shareNote"]["ceb"])}</p>
<p class="hub-label">Bisaya</p>
<p class="hub-copy" id="share-ceb"></p>
<button type="button" class="hub-navy" data-copy="ceb" data-i18n="copyCeb">{esc(ui["copyCeb"]["ceb"])}</button>
<p class="hub-label">English</p>
<p class="hub-copy" id="share-en"></p>
<button type="button" class="hub-line" data-copy="en" data-i18n="copyEn">{esc(ui["copyEn"]["ceb"])}</button>
<p class="hub-label">Tagalog</p>
<p class="hub-copy" id="share-fil"></p>
<button type="button" class="hub-line" data-copy="fil" data-i18n="copyFil">{esc(ui["copyFil"]["ceb"])}</button>
<p class="hub-copied" data-i18n="copied" hidden>{esc(ui["copied"]["ceb"])}</p>
</section>
<section class="hub-card" id="steps">
<div class="hub-row">
<div>
<p class="hub-kicker" data-i18n="cellBadge">{esc(ui["cellBadge"]["ceb"])}</p>
<h2 data-i18n="cellHeading">{esc(ui["cellHeading"]["ceb"])}</h2>
<p data-i18n="cellSub">{esc(ui["cellSub"]["ceb"])}</p>
</div>
<span class="hub-count" id="step-count">0/4</span>
</div>
<ol class="hub-steps" id="step-list"></ol>
<a class="hub-red" data-player="1" href="/courses/missiology/semester/?lang=ceb&amp;week=1" data-i18n="lessonBtn">{esc(ui["lessonBtn"]["ceb"])}</a>
<button type="button" class="hub-msg" data-open="faq" data-i18n="ask">{esc(ui["ask"]["ceb"])}</button>
</section>
<section class="hub-card" id="sequence">
<h2 data-i18n="sequence">{esc(ui["sequence"]["ceb"])}</h2>
<p data-i18n="sequenceLead">{esc(ui["sequenceLead"]["ceb"])}</p>
<p class="hub-count">{len(weeks)}</p>
<div class="hub-weeks">{"".join(week_buttons)}</div>
</section>
{_study_section("ceb")}
<section class="hub-card" id="learn">
<h2 data-i18n="learn">{esc(ui["learn"]["ceb"])}</h2>
<ol class="hub-guide">{how_items}</ol>
<h3>{esc(stories["rhythmTitle"])}</h3>
<p>{esc(stories["rhythmIntro"])}</p>
<ol class="hub-guide">{rhythm_items}</ol>
</section>
<section class="hub-card" id="path">
<h2 data-i18n="path">{esc(ui["path"]["ceb"])}</h2>
<p data-i18n="pathText">{esc(ui["pathText"]["ceb"])}</p>
<p data-i18n="ecq">{esc(ui["ecq"]["ceb"])}</p>
<p><a class="hub-tool" data-ecq href="/ecq/?lang=ceb" data-i18n="ecqLink">{esc(ui["ecqLink"]["ceb"])}</a></p>
</section>
<section class="hub-card" id="o326">
<h2 data-i18n="explore">{esc(ui["explore"]["ceb"])}</h2>
<a class="hub-tool" href="https://www.pcgmission.org/o326-people-kumzari/">Kumzari</a>
<p>Oman · Iran</p>
<p>Kumzari · zum</p>
<p>Unreached</p>
<p><a class="hub-tool" href="https://www.pcgmission.org/o326/">Operation 326</a></p>
<p><a class="hub-tool" href="https://ocfep.com/operation-326/research/">Regions 1–3</a></p>
</section>
<section class="hub-card" id="survey">
<h2 data-i18n="survey">{esc(ui["survey"]["ceb"])}</h2>
<p data-i18n="surveyLead">{esc(ui["surveyLead"]["ceb"])}</p>
<p><a class="hub-tool" href="https://www.pcgmission.org/o326/survey/">Operation 326 survey</a></p>
<p><a class="hub-tool" href="https://www.pcgmission.org/assets/o326-field-report-blank.pdf" data-i18n="blankPdf">{esc(ui["blankPdf"]["ceb"])}</a></p>
<p><a class="hub-tool" href="https://www.pcgmission.org/assets/o326-field-report-sample.pdf" data-i18n="samplePdf">{esc(ui["samplePdf"]["ceb"])}</a></p>
</section>
<section class="hub-card hub-ptc" id="ptc">
<p class="hub-kicker" data-i18n="ptcEyebrow">{esc(ui["ptcEyebrow"]["ceb"])}</p>
<h2 data-i18n="ptcHeading">{esc(ui["ptcHeading"]["ceb"])}</h2>
<p data-i18n="ptcDesc">{esc(ui["ptcDesc"]["ceb"])}</p>
</section>
<section class="hub-card" id="pastors">
<p class="hub-kicker" data-i18n="pastorTag">{esc(ui["pastorTag"]["ceb"])}</p>
<h2 data-i18n="pastorTitle">{esc(ui["pastorTitle"]["ceb"])}</h2>
<p data-i18n="pastorDesc">{esc(ui["pastorDesc"]["ceb"])}</p>
<ol class="hub-pastor-steps" id="pastor-steps"></ol>
<button type="button" class="hub-msg" data-open="faq" data-i18n="pastorCta">{esc(ui["pastorCta"]["ceb"])}</button>
</section>
<p class="hub-foot" data-i18n="footer">{esc(ui["footer"]["ceb"])}</p>
<p class="hub-quiet"><a href="https://pcgmission.org/app/" target="_blank" rel="noopener noreferrer" data-i18n="pcgMissionApp">{esc(ui["pcgMissionApp"]["ceb"])}</a></p>
<p class="hub-quiet"><a href="{host}/">ptconline.global</a></p>
</main>
<button type="button" class="hub-bar-msg" data-open="faq">
<span data-i18n="ask">{esc(ui["ask"]["ceb"])}</span>
</button>
</div>
<div class="hub-sheet" id="sheet-reader" hidden>
<div class="hub-sheet-card" role="dialog" aria-modal="true">
<div class="hub-story-nav">
<button type="button" class="hub-icon" data-story="prev" data-i18n="prev">{esc(ui["prev"]["ceb"])}</button>
<button type="button" class="hub-icon" data-story="next" data-i18n="next">{esc(ui["next"]["ceb"])}</button>
<button type="button" class="hub-icon" data-close="sheet-reader" data-i18n="close">{esc(ui["close"]["ceb"])}</button>
</div>
<div id="reader-body"></div>
</div>
</div>
<div class="hub-sheet" id="sheet-faq" hidden>
<div class="hub-sheet-card" role="dialog" aria-modal="true">
<button type="button" class="hub-icon" data-close="sheet-faq" data-i18n="close">{esc(ui["close"]["ceb"])}</button>
<h2 data-i18n="faqTitle">{esc(ui["faqTitle"]["ceb"])}</h2>
<div id="faq-list"></div>
</div>
</div>
<script type="application/json" id="hub-data">{json.dumps(payload, ensure_ascii=False)}</script>
<script src="/assets/js/church-hub.js"></script>
</body>
</html>
"""
    return site.install_lang_suggest(parts if parts.endswith("\n") else parts + "\n")


def _t(key, lang):
    return COPY[key][lang]


def _study_section(lang):
    fields = hub_fields(lang)

    def card(level, name_key, mark_key):
        return (
            f'<a class="hub-study" data-study="{level}" href="/minister-studies/{level}/?lang={esc(lang)}">'
            f'<span data-i18n="{name_key}">{esc(fields[name_key])}</span>'
            f'<small data-i18n="{mark_key}">{esc(fields[mark_key])}</small></a>'
        )

    return (
        '<section class="hub-card" id="leader-training">'
        f'<p class="hub-kicker" data-i18n="studySeries">{esc(fields["studySeries"])}</p>'
        f'<h2 data-i18n="studyNext">{esc(fields["studyNext"])}</h2>'
        f'<p data-i18n="studyLine">{esc(fields["studyLine"])}</p>'
        + card("exhorter", "levelExhorter", "markExhorter")
        + card("licensed", "levelLicensed", "markLicensed")
        + card("ordained", "levelOrdained", "markOrdained")
        + f'<p data-i18n="studyApply">{esc(fields["studyApply"])}</p>'
        + "</section>"
    )


def _render_national(site, church):
    slug = church["slug"]
    host = site.site["host"]
    canonical = f"{host}/c/{slug}/hub/"
    title = church["displayName"]
    code = church["defaultLang"]
    pairs = church["langs"]
    player = church["player"]
    place = (church.get("place") or "").strip()
    welcome = _t("welcome", code)
    sub_key = church.get("subKey") or "sub"
    sub = _t(sub_key, code)
    place_html = f" · {esc(place)}" if place else ""
    weeks = []
    raw = json.loads((ROOT / "assets/data/semester-weeks.json").read_text(encoding="utf-8"))
    for week in raw["weeks"]:
        published = {key: value for key, value in week.items() if key != "videoSrc"}
        titles = {"en": WEEK_TITLES["en"][week["n"] - 1]}
        if code != "en":
            titles[code] = WEEK_TITLES[code][week["n"] - 1]
        weeks.append({**published, "titles": titles})
    stories = json.loads((ROOT / "content/gods-story.json").read_text(encoding="utf-8"))
    gospel = json.loads((ROOT / "assets/data/gospel-stories-29.json").read_text(encoding="utf-8"))
    ui = {key: {lang: table[lang] for lang in ("en", code)} for key, table in COPY.items()}
    for tongue in ("en", code):
        for key, value in hub_fields(tongue).items():
            ui.setdefault(key, {})[tongue] = value
    share_langs = [code, "en"] if code != "en" else ["en"]
    payload = {
        "slug": slug,
        "title": title,
        "initials": church.get("initials") or "",
        "avatar": "",
        "pastor": "",
        "place": place,
        "fellowship": False,
        "messenger": "",
        "defaultLang": code,
        "langs": [item[0] for item in pairs],
        "player": player,
        "forceEnQuery": True,
        "shareLangs": share_langs,
        "hub": {lang: canonical if lang == code else canonical + "?lang=" + lang for lang, _label in pairs},
        "directory": [],
        "copy": ui,
        "weeks": weeks,
        "weekCount": len(weeks),
        "howTo": gospel.get("howTo") or {},
        "rhythm": stories["rhythm"],
        "rhythmIntro": stories["rhythmIntro"],
        "pastorSteps": {"en": PASTOR_STEPS["en"], code: PASTOR_STEPS[code]},
    }
    langs = []
    for index, (lang, label) in enumerate(pairs):
        if index:
            langs.append('<span class="hub-dot" aria-hidden="true">•</span>')
        href = f"/c/{slug}/hub/" if lang == code else f"/c/{slug}/hub/?lang={lang}"
        current = ' aria-current="true"' if lang == code else ""
        langs.append(
            f'<a href="{href}" data-set-lang="{lang}" hreflang="{lang}" lang="{lang}"{current}>{esc(label)}</a>'
        )
    hreflang = "".join(
        f'<link rel="alternate" hreflang="{lang}" href="{canonical}">' for lang in ("en", code)
    )
    hreflang += f'<link rel="alternate" hreflang="x-default" href="{canonical}">'
    font = ""
    if code == "am" or any(lang == "am" for lang, _label in pairs):
        font = '<link rel="stylesheet" href="/assets/css/fonts-ethiopic.css">'
    elif code == "ne" or any(lang == "ne" for lang, _label in pairs):
        font = '<link rel="stylesheet" href="/assets/css/fonts-devanagari.css">'
    elif code == "ur" or any(lang == "ur" for lang, _label in pairs):
        font = '<link rel="stylesheet" href="/assets/css/fonts-nastaliq.css">'
    player_code = player[code]
    lesson_href = (
        f"/courses/missiology/semester/?lang={player_code}&amp;week=1"
    )
    week_buttons = []
    for week in weeks:
        shown = week["titles"].get(code) or week["titles"]["en"]
        target = player[code]
        href = f"/courses/missiology/semester/?lang={target}&amp;week={week['n']}"
        week_buttons.append(
            f'<a class="hub-week" data-player="{week["n"]}" href="{href}">'
            f'<span data-i18n="week">{esc(_t("week", code))}</span> {week["n"]}'
            f'<strong data-week-title="{week["n"]}">{esc(shown)}</strong>'
            "</a>"
        )
    pills = "".join(f'<button type="button" data-read="{n}">{n}</button>' for n in range(1, 30))
    how_steps = (gospel.get("howTo") or {}).get("steps") or []
    rhythm_rows = stories["rhythm"]
    rhythm_title = stories["rhythmTitle"]
    rhythm_intro = stories["rhythmIntro"]
    learn_title = _t("learn", code)
    if code in ("nv", "cro", "lkt"):
        from tribal_hub import LEARN

        lesson = LEARN[code]
        how_steps = lesson["steps"]
        rhythm_title = lesson["rhythmTitle"]
        rhythm_intro = lesson["rhythmIntro"]
        rhythm_rows = [{"title": title, "text": text} for title, text in lesson["rhythm"]]
        learn_title = lesson["title"]
    how_items = "".join(f"<li>{esc(step)}</li>" for step in how_steps)
    rhythm_items = "".join(
        f'<li><strong>{esc(item["title"])}.</strong> {esc(item["text"])}</li>' for item in rhythm_rows
    )
    if church.get("logo"):
        mark = f'<img class="hub-logo" src="{esc(church["logo"])}" alt="">'
    else:
        mark = f'<span class="hub-badge">{esc(church.get("initials") or "")}</span>'
    own_label = pairs[0][1]
    extra = ""
    if church.get("tribal") or church.get("links"):
        from tribal import feedback

        bits = []
        if church.get("tribal"):
            bits.append(f'<p class="hub-note">{esc(feedback(code))}</p>')
        if church.get("links"):
            anchors = "".join(
                f'<a class="hub-tool" href="{esc(item["href"])}" lang="{esc(item.get("lang") or "")}">{esc(item["label"])}</a>'
                for item in church["links"]
            )
            bits.append(f'<p class="hub-links">{anchors}</p>')
        extra = "".join(bits)
    parts = f"""<!doctype html>
<html lang="{esc(code)}"{' dir="rtl"' if code == "ur" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#ffffff">
<meta name="robots" content="noindex, follow">
<title>{esc(title)}</title>
<meta name="description" content="{esc(welcome)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(welcome)}">
{"".join(_church_og(site))}
{hreflang}
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/fonts.css">
{font}
<link rel="stylesheet" href="/assets/css/base.css">
<link rel="stylesheet" href="/assets/css/church-hub.css">
</head>
<body>
<a class="skip-link" href="#main" data-i18n="skip">{esc(_t("skip", code))}</a>
<div class="hub-frame">
<header class="hub-bar">
<div class="hub-brand">{mark}<span class="hub-brand-name">{esc(title)}</span></div>
<nav class="hub-langs" aria-label="{esc(_t("language", code))}">{"".join(langs)}</nav>
</header>
<main id="main" class="hub-main">
<section class="hub-hero">
<p class="hub-pill"><span class="hub-dot-gold" aria-hidden="true"></span><span data-i18n="umbrella">{esc(_t("umbrella", code))}</span></p>
<h1>{esc(title)}</h1>
<p class="hub-sub"><span data-i18n="{esc(sub_key)}">{esc(sub)}</span>{place_html}</p>
<p class="hub-welcome" data-i18n="welcome">{esc(welcome)}</p>{extra}
<a class="hub-red" data-player="1" href="{lesson_href}" data-i18n="lessonBtn">{esc(_t("lessonBtn", code))}</a>
<p class="hub-note" data-i18n="startLine">{esc(_t("startLine", code))}</p>
</section>
<section class="hub-block" id="stories">
<p class="hub-kicker" data-i18n="storiesEyebrow">{esc(_t("storiesEyebrow", code))}</p>
<div class="hub-row">
<h2 data-i18n="storiesHeading">{esc(_t("storiesHeading", code))}</h2>
<button type="button" class="hub-text" data-open="reader" data-i18n="viewAll">{esc(_t("viewAll", code))}</button>
</div>
<div class="hub-pills" id="story-pills">{pills}</div>
<article class="hub-story">
<div class="hub-story-bar">
<span class="hub-story-badge" id="story-badge">1. {esc(gospel["stories"][0]["title"])}</span>
<div class="hub-story-nav">
<button type="button" class="hub-icon" data-story="prev">{esc(_t("prev", code))}</button>
<button type="button" class="hub-icon" data-story="next">{esc(_t("next", code))}</button>
</div>
</div>
<h3 id="story-title">1. {esc(gospel["stories"][0]["title"])}</h3>
<p class="hub-story-actions"><button type="button" class="hub-text" data-open="reader" data-i18n="readFull">{esc(_t("readFull", code))}</button></p>
</article>
</section>
<section class="hub-card hub-share">
<h2 data-i18n="shareHeading">{esc(_t("shareHeading", code))}</h2>
<p data-i18n="shareNote">{esc(_t("shareNote", code))}</p>
<p class="hub-label">{esc(own_label)}</p>
<p class="hub-copy" id="share-{esc(code)}"></p>
<button type="button" class="hub-navy" data-copy="{esc(code)}">{esc(_t("copyOwn", code))}</button>
<p class="hub-label">English</p>
<p class="hub-copy" id="share-en"></p>
<button type="button" class="hub-line" data-copy="en" data-i18n="copyEn">{esc(_t("copyEn", code))}</button>
<p class="hub-copied" data-i18n="copied" hidden>{esc(_t("copied", code))}</p>
</section>
<section class="hub-card" id="steps">
<div class="hub-row">
<div>
<p class="hub-kicker" data-i18n="cellBadge">{esc(_t("cellBadge", code))}</p>
<h2 data-i18n="cellHeading">{esc(_t("cellHeading", code))}</h2>
<p data-i18n="cellSub">{esc(_t("cellSub", code))}</p>
</div>
<span class="hub-count" id="step-count">0/4</span>
</div>
<ol class="hub-steps" id="step-list"></ol>
<a class="hub-red" data-player="1" href="{lesson_href}" data-i18n="lessonBtn">{esc(_t("lessonBtn", code))}</a>
<button type="button" class="hub-msg" data-open="faq" data-i18n="ask">{esc(_t("ask", code))}</button>
</section>
<section class="hub-card" id="sequence">
<h2 data-i18n="sequence">{esc(_t("sequence", code))}</h2>
<p data-i18n="sequenceLead">{esc(_t("sequenceLead", code))}</p>
<p class="hub-count">{len(weeks)}</p>
<div class="hub-weeks">{"".join(week_buttons)}</div>
</section>
{_study_section(code)}
<section class="hub-card" id="learn">
<h2 data-i18n="learn">{esc(learn_title)}</h2>
<ol class="hub-guide">{how_items}</ol>
<h3>{esc(rhythm_title)}</h3>
<p>{esc(rhythm_intro)}</p>
<ol class="hub-guide">{rhythm_items}</ol>
</section>
<section class="hub-card" id="path">
<h2 data-i18n="path">{esc(_t("path", code))}</h2>
<p data-i18n="pathText">{esc(_t("pathText", code))}</p>
<p data-i18n="ecq">{esc(_t("ecq", code))}</p>
<p><a class="hub-tool" data-ecq href="/ecq/?lang={esc(code)}" data-i18n="ecqLink">{esc(_t("ecqLink", code))}</a></p>
</section>
<section class="hub-card" id="o326">
<h2 data-i18n="explore">{esc(_t("explore", code))}</h2>
<a class="hub-tool" href="https://www.pcgmission.org/o326-people-kumzari/">Kumzari</a>
<p>Oman · Iran</p>
<p>Kumzari · zum</p>
<p>Unreached</p>
<p><a class="hub-tool" href="https://www.pcgmission.org/o326/">Operation 326</a></p>
<p><a class="hub-tool" href="https://ocfep.com/operation-326/research/">Regions 1–3</a></p>
</section>
<section class="hub-card" id="survey">
<h2 data-i18n="survey">{esc(_t("survey", code))}</h2>
<p data-i18n="surveyLead">{esc(_t("surveyLead", code))}</p>
<p><a class="hub-tool" href="https://www.pcgmission.org/o326/survey/">Operation 326 survey</a></p>
<p><a class="hub-tool" href="https://www.pcgmission.org/assets/o326-field-report-blank.pdf" data-i18n="blankPdf">{esc(_t("blankPdf", code))}</a></p>
<p><a class="hub-tool" href="https://www.pcgmission.org/assets/o326-field-report-sample.pdf" data-i18n="samplePdf">{esc(_t("samplePdf", code))}</a></p>
</section>
<section class="hub-card hub-ptc" id="ptc">
<p class="hub-kicker" data-i18n="ptcEyebrow">{esc(_t("ptcEyebrow", code))}</p>
<h2 data-i18n="ptcHeading">{esc(_t("ptcHeading", code))}</h2>
<p data-i18n="ptcDesc">{esc(_t("ptcDesc", code))}</p>
</section>
<section class="hub-card" id="pastors">
<p class="hub-kicker" data-i18n="pastorTag">{esc(_t("pastorTag", code))}</p>
<h2 data-i18n="pastorTitle">{esc(_t("pastorTitle", code))}</h2>
<p data-i18n="pastorDesc">{esc(_t("pastorDesc", code))}</p>
<ol class="hub-pastor-steps" id="pastor-steps"></ol>
<button type="button" class="hub-msg" data-open="faq" data-i18n="pastorCta">{esc(_t("pastorCta", code))}</button>
</section>
<p class="hub-foot" data-i18n="footer">{esc(_t("footer", code))}</p>
<p class="hub-quiet"><a href="https://pcgmission.org/app/" target="_blank" rel="noopener noreferrer" data-i18n="pcgMissionApp">{esc(_t("pcgMissionApp", code))}</a></p>
<p class="hub-quiet"><a href="{host}/">ptconline.global</a></p>
</main>
<button type="button" class="hub-bar-msg" data-open="faq">
<span data-i18n="ask">{esc(_t("ask", code))}</span>
</button>
</div>
<div class="hub-sheet" id="sheet-reader" hidden>
<div class="hub-sheet-card" role="dialog" aria-modal="true">
<div class="hub-story-nav">
<button type="button" class="hub-icon" data-story="prev" data-i18n="prev">{esc(_t("prev", code))}</button>
<button type="button" class="hub-icon" data-story="next" data-i18n="next">{esc(_t("next", code))}</button>
<button type="button" class="hub-icon" data-close="sheet-reader" data-i18n="close">{esc(_t("close", code))}</button>
</div>
<div id="reader-body"></div>
</div>
</div>
<div class="hub-sheet" id="sheet-faq" hidden>
<div class="hub-sheet-card" role="dialog" aria-modal="true">
<button type="button" class="hub-icon" data-close="sheet-faq" data-i18n="close">{esc(_t("close", code))}</button>
<h2 data-i18n="faqTitle">{esc(_t("faqTitle", code))}</h2>
<div id="faq-list"></div>
</div>
</div>
<script type="application/json" id="hub-data">{json.dumps(payload, ensure_ascii=False)}</script>
<script src="/assets/js/church-hub.js"></script>
</body>
</html>
"""
    return site.install_lang_suggest(parts if parts.endswith("\n") else parts + "\n")
