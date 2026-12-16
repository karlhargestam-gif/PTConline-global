"""Write Navajo, Crow, and Lakota i18n files, player packs, and guide lines."""

import json
from pathlib import Path

from tribal import CODES, translate, walk

ROOT = Path(__file__).resolve().parents[1]


def _write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    english_keys = json.loads((ROOT / "content/i18n/sv.json").read_text(encoding="utf-8"))
    player = json.loads((ROOT / "content/player/en.json").read_text(encoding="utf-8"))
    guide_path = ROOT / "scripts/data/step-guide.json"
    guide = json.loads(guide_path.read_text(encoding="utf-8"))
    course_path = ROOT / "scripts/data/step-courses/missiology.json"
    course = json.loads(course_path.read_text(encoding="utf-8"))
    for code in CODES:
        _write(ROOT / "content/i18n" / f"{code}.json", {key: translate(code, key) for key in english_keys})
        _write(ROOT / "content/player" / f"{code}.json", walk(code, player))
        guide[code] = {key: translate(code, value) if isinstance(value, str) else value for key, value in guide["en"].items()}
    for unit in course.get("units") or []:
        for chapter in unit.get("chapters") or []:
            titles = chapter.get("titles")
            if not isinstance(titles, dict) or "en" not in titles:
                continue
            for code in CODES:
                titles[code] = translate(code, titles["en"])
    _write(guide_path, guide)
    _write(course_path, course)
    print("wrote", ", ".join(CODES))


if __name__ == "__main__":
    main()
