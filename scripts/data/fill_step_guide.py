#!/usr/bin/env python3
"""Fill player chrome strings for every menu language. Existing Navajo, Crow, and Lakota lines stay."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parents[2]
GUIDE = Path(__file__).resolve().parent / "step-guide.json"

# Keys added on top of the original English guide. setdefault so nv/cro/lkt keep their voice.
EXTRA = {
    "en": {
        "exit": "Exit",
        "downloadPdf": "Download PDF",
        "yourName": "Your name",
        "saveOffline": "Save course offline",
        "savedOffline": "Saved for offline",
        "sharePastor": "Share my journal with my pastor",
        "whatsapp": "WhatsApp",
        "messenger": "Messenger",
        "copyLink": "Copy text",
        "certificateHeading": "Certificate of Completion",
        "averageScore": "Average quiz score",
        "shareCourse": "Share this course",
        "myCourses": "My courses",
        "saveProgress": "Save progress",
        "progressHelp": "Copy this code and keep it. Paste it on another device to restore the courses on this device.",
        "progressCode": "Progress code",
        "pasteCode": "Paste a progress code",
        "copyCode": "Copy code",
        "restoreProgress": "Restore progress",
        "journal": "My journal",
        "journalEmpty": "Your reflections for this course will gather here.",
        "quizRetry": "Pass each quiz to open the completion record. You can try again. Your best score is kept.",
        "stepsLeft": "Finish the earlier steps to open the completion record.",
        "lockedPreview": "This step opens after the earlier steps.",
        "preview": "Preview",
        "charsLeft": "{n} more characters",
        "resource": "This step is a file. Open it, then continue.",
        "openHere": "Open here",
        "missedTitle": "Review the questions you missed",
        "correctAnswer": "The line to remember",
        "trueWord": "True",
        "falseWord": "False",
        "matchPrompt": "Match each pair.",
        "orderPrompt": "Put these in order.",
        "up": "Up",
        "down": "Down",
        "audioPlay": "Play",
        "audioPause": "Pause",
        "transcript": "Transcript",
        "scrub": "Position",
    },
    "nv": {
        "exit": "Chʼéʼétiin",
        "downloadPdf": "PDF nahidiiłtsooz",
        "yourName": "Niʼzhį́",
        "saveOffline": "Óhooʼaah tʼáá bééhózinígi",
        "savedOffline": "Bikʼi háá",
        "sharePastor": "Shí journal pastor bił ałchʼįʼ",
        "whatsapp": "WhatsApp",
        "messenger": "Messenger",
        "copyLink": "Saad ałchʼįʼ",
        "certificateHeading": "Naaltsoos ałtso",
        "averageScore": "Naʼídíkid yáʼátʼééh",
        "shareCourse": "Óhooʼaah ałchʼįʼ",
        "myCourses": "Shí óhooʼaah",
        "saveProgress": "Ałkééʼ bikʼi háá",
        "progressHelp": "Díí code bikʼi ádííłʼį. Nááná bee naalnishí biiʼ náádííłʼį.",
        "progressCode": "Ałkééʼ code",
        "pasteCode": "Code bikʼi ádííłʼį",
        "copyCode": "Code ałchʼįʼ",
        "restoreProgress": "Ałkééʼ nááná",
        "journal": "Shí journal",
        "journalEmpty": "Ni baa ntsékees díí óhooʼaah biiʼ háá.",
        "quizRetry": "Naʼídíkid ałtso. Nááná bee. Ni yáʼátʼééhígíí biiʼ háá.",
        "stepsLeft": "Ké áłtsé ałtso.",
        "lockedPreview": "Díí ké áłtsé ké yíníyáago.",
        "preview": "Yínííłʼį́",
        "charsLeft": "{n} saad",
        "resource": "Díí ké naaltsoos. Ńdiiʼná, áádóó nááná.",
        "openHere": "Kweʼé",
        "missedTitle": "Naʼídíkid doo aooʼ da",
        "correctAnswer": "Saad bikʼi",
        "trueWord": "Aooʼ",
        "falseWord": "Dooda",
        "matchPrompt": "Ałchʼįʼ ałkééʼ.",
        "orderPrompt": "Ałkééʼ bił.",
        "up": "Dah",
        "down": "Yaago",
        "audioPlay": "Bee",
        "audioPause": "Tʼáá",
        "transcript": "Saad",
        "scrub": "Háájí",
    },
    "cro": {
        "exit": "Dée",
        "downloadPdf": "PDF nahidiiłtsooz",
        "yourName": "Díilook íiláak",
        "saveOffline": "Baailáau tʼáá bee",
        "savedOffline": "Bikʼi háá",
        "sharePastor": "Shí journal pastor bił",
        "whatsapp": "WhatsApp",
        "messenger": "Messenger",
        "copyLink": "Saad ałchʼįʼ",
        "certificateHeading": "Baleí ałtso",
        "averageScore": "Naʼídíkid yáʼátʼééh",
        "shareCourse": "Baailáau ałchʼįʼ",
        "myCourses": "Shí baailáau",
        "saveProgress": "Ałkééʼ bikʼi háá",
        "progressHelp": "Díí code bikʼi. Nááná bee biiʼ náádííłʼį.",
        "progressCode": "Ałkééʼ code",
        "pasteCode": "Code bikʼi",
        "copyCode": "Code ałchʼįʼ",
        "restoreProgress": "Ałkééʼ nááná",
        "journal": "Shí journal",
        "journalEmpty": "Díilook baa ntsékees díí baailáau biiʼ.",
        "quizRetry": "Naʼídíkid ałtso. Nááná. Diiláak best biiʼ.",
        "stepsLeft": "Ké áłtsé ałtso.",
        "lockedPreview": "Hinne ké áłtsé yíníyáago.",
        "preview": "Díssee",
        "charsLeft": "{n} saad",
        "resource": "Hinne ké baleí. Yužáŋ, koón nááná.",
        "openHere": "Hílee",
        "missedTitle": "Naʼídíkid báalee",
        "correctAnswer": "Saad bikʼi",
        "trueWord": "Aooʼ",
        "falseWord": "Báalee",
        "matchPrompt": "Ałchʼįʼ ałkééʼ.",
        "orderPrompt": "Ałkééʼ bił.",
        "up": "Dah",
        "down": "Yaago",
        "audioPlay": "Bee",
        "audioPause": "Tʼáá",
        "transcript": "Saad",
        "scrub": "Háájí",
    },
    "lkt": {
        "exit": "Glí",
        "downloadPdf": "PDF yuğáŋ",
        "yourName": "Ničháže",
        "saveOffline": "Wóuŋspe tʼáá él",
        "savedOffline": "Yuha",
        "sharePastor": "Mitȟáwa journal pastor kiŋ kičhí",
        "whatsapp": "WhatsApp",
        "messenger": "Messenger",
        "copyLink": "Wóyakapi yuğáŋ",
        "certificateHeading": "Wówapi ožúla",
        "averageScore": "Wóyake wašté",
        "shareCourse": "Wóuŋspe kičhí",
        "myCourses": "Mitȟáwa wóuŋspe",
        "saveProgress": "Oíyokhe yuha",
        "progressHelp": "Lé code yuha. Máza waŋží él nážiŋ yo.",
        "progressCode": "Oíyokhe code",
        "pasteCode": "Code owá",
        "copyCode": "Code yuğáŋ",
        "restoreProgress": "Oíyokhe glí",
        "journal": "Mitȟáwa journal",
        "journalEmpty": "Nitȟáwa wóksape lé wóuŋspe él yuha.",
        "quizRetry": "Wóyake ožúla. Ožíb. Nitȟáwa wašté yuha.",
        "stepsLeft": "Oíyokhe áłtsé ožúla.",
        "lockedPreview": "Lé oíyokhe áłtsé yahí kiŋ.",
        "preview": "Wanyáŋg",
        "charsLeft": "{n} wóyakapi",
        "resource": "Lé oíyokhe wówapi. Yuğáŋ, na ožíb.",
        "openHere": "Lél",
        "missedTitle": "Wóyake hiyá",
        "correctAnswer": "Wóyakapi kiksúya",
        "trueWord": "Háŋ",
        "falseWord": "Hiyá",
        "matchPrompt": "Ałchʼįʼ ałkééʼ.",
        "orderPrompt": "Íyokheya yuha.",
        "up": "Waŋkátuya",
        "down": "Khúta",
        "audioPlay": "Ówaŋyaŋke",
        "audioPause": "Ayúštaŋ",
        "transcript": "Wóyakapi",
        "scrub": "Tukté",
    },
}

# Full packs for every other menu language. The English guide is the key set.
from guide_locale import PACKS  # noqa: E402


BANNED = re.compile(
    r"(\bfree\b|gratis|gratuito|gratuit|grátis|kostenlos|бесплат|مجان|免费|無料|무료|miễn phí|percuma|ücretsiz|मुफ़्त|मुफ्त|\bcoach\b|coaching|boot camp|bootcamp|castellanos|\bg12\b|one harvest|one world|adopt not adapt|groups of twelve|machine translation|artificial intelligence)",
    re.I,
)


def main():
    data = json.loads(GUIDE.read_text())
    for code, extra in EXTRA.items():
        bucket = data.setdefault(code, {})
        for key, value in extra.items():
            bucket.setdefault(key, value)
    required = set(data["en"])
    missing = []
    for code, pack in PACKS.items():
        absent = required - set(pack)
        if absent:
            missing.append(f"{code}: {sorted(absent)}")
        data[code] = {key: pack[key] for key in data["en"]}
    if missing:
        raise SystemExit("missing keys\n" + "\n".join(missing))
    codes = (
        "en", "es", "pt", "fil", "ceb", "vi", "id",
        "fr", "sw", "am", "ht", "hi", "bn", "ne", "ur", "my", "km", "lo", "th",
        "zh-Hans", "zh-Hant", "ja", "ko", "ms", "dz", "ar", "ru", "ro", "hu", "mk", "de", "sv",
        "nv", "cro", "lkt",
    )
    for code in codes:
        if code not in data:
            raise SystemExit(f"no pack for {code}")
        if set(data[code]) != required:
            raise SystemExit(f"{code} key set drifted")
        for key, value in data[code].items():
            if BANNED.search(value):
                raise SystemExit(f"banned wording in {code}.{key}: {value}")
            if "{" in data["en"][key] and data["en"][key].count("{") != value.count("{"):
                raise SystemExit(f"placeholder mismatch {code}.{key}")
    ordered = {code: data[code] for code in codes}
    GUIDE.write_text(json.dumps(ordered, ensure_ascii=False, indent=2) + "\n")
    print(f"wrote {GUIDE} ({len(codes)} languages, {len(required)} keys)")


if __name__ == "__main__":
    main()
