#!/usr/bin/env python3
"""Load the eight extracted Exhorter courses into the step player.

Source: the Dec 17, 2026 read-only TalentLMS extract for E101–E108.
Questions use only keys, pairings, and orders from that extract.
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts", "data", "step-courses")

BANNED = re.compile(
    r"\bfree\b|\$\s*\d|\bfee\b|Pslam|\[REDACTED\]|\bcoach(?:ing)?\b|boot camp|G12|Castellanos",
    re.I,
)


def video(title, youtube):
    return {
        "type": "Video",
        "title": title,
        "body": {"kind": "video", "youtube": youtube, "videoTitle": title},
    }


def article(title, line):
    return {
        "type": "Article",
        "title": title,
        "body": {"kind": "article", "title": title, "paragraphs": [line]},
    }


def reading(title, line):
    return {
        "type": "Reading",
        "title": title,
        "body": {"kind": "article", "title": title, "paragraphs": [line]},
    }


def reflect(course_id, key, title, prompt, min_chars=40):
    return {
        "type": "Reflection Assignment",
        "title": title,
        "body": {"kind": "coming"},
        "assessment": {
            "id": f"{course_id}-{key}-reflect",
            "status": "live",
            "kind": "assignment",
            "prompt": prompt,
            "minChars": min_chars,
        },
    }


def quiz(course_id, key, title, questions):
    return {
        "type": "Quiz",
        "title": title,
        "body": {"kind": "coming"},
        "assessment": {
            "id": f"{course_id}-{key}",
            "status": "live",
            "kind": "quiz",
            "passMark": 80,
            "questions": questions,
        },
    }


def q(text, choices, answer, explain=""):
    if isinstance(choices, str):
        choices = [choices]
    return {
        "text": text,
        "choices": list(choices),
        "answer": answer,
        "explain": explain or choices[answer],
    }


def tf(text, yes):
    return q(text, ["True", "False"], 0 if yes else 1, "True." if yes else "False.")


def key(text, answer):
    return q(text, [answer], 0, answer)


def mc(text, options, correct):
    if correct not in options:
        raise SystemExit(f"missing correct choice: {correct!r} in {text}")
    return q(text, options, options.index(correct), correct)


def both(text, a, b):
    return mc(text, [a, b, f"{a} and {b}"], f"{a} and {b}")


def match_set(pairs):
    rights = []
    for _left, right in pairs:
        if right not in rights:
            rights.append(right)
    out = []
    for left, right in pairs:
        out.append(mc(left, rights, right))
    return out


def order_q(text, items):
    correct = " → ".join(items)
    wrongs = []
    if len(items) > 1:
        wrongs.append(" → ".join(list(reversed(items))))
        wrongs.append(" → ".join(items[1:] + items[:1]))
    choices = [correct]
    for item in wrongs:
        if item not in choices:
            choices.append(item)
    return q(text, choices, 0, correct)


def words_q(text, groups):
    """groups is a list of word lists. The first group is the keyed line."""
    choices = [" / ".join(group) for group in groups]
    return q(text, choices, 0, choices[0])


def chapter(title, activities):
    return {"title": title, "activities": activities}


def shell(course_id, code, title, book, chapters, description, level="Exhorter"):
    welcome = chapter(
        "Welcome",
        [
            article(
                title,
                description,
            )
        ],
    )
    return {
        "id": course_id,
        "code": code,
        "title": title,
        "level": level,
        "series": "PCG Minister's Study Series on PTC",
        "passMark": 80,
        "rule": "Complete all units.",
        "completionLine": "Course completed - PCG Minister's Study Series on PTC",
        "credentialLine": "To receive credentials, apply through your national Pentecostal Church of God leadership.",
        "partners": [],
        "book": book,
        "units": [{"title": title, "chapters": [welcome] + chapters}],
    }


def dump(course):
    raw = json.dumps(course, ensure_ascii=False, indent=2)
    hit = BANNED.search(raw)
    if hit:
        raise SystemExit(f"{course['id']} blocked term: {hit.group(0)}")
    if '"kind": "coming"' in raw and '"kind": "assignment"' not in raw:
        pass
    # Placeholder bodies are allowed only on live assessments.
    data = json.loads(raw)
    for unit in data["units"]:
        for chap in unit["chapters"]:
            for act in chap["activities"]:
                body = act.get("body") or {}
                assessment = act.get("assessment") or {}
                live = assessment.get("status") == "live" and assessment.get("kind") in ("quiz", "assignment")
                if body.get("kind") == "coming" and not live:
                    raise SystemExit(f"placeholder left in {course['id']}: {act.get('title')}")
                if assessment.get("kind") == "quiz":
                    for question in assessment.get("questions") or []:
                        if not question.get("choices"):
                            raise SystemExit(f"empty choices in {course['id']}")
                        if question["answer"] >= len(question["choices"]):
                            raise SystemExit(f"bad answer index in {course['id']}")
    path = os.path.join(OUT, course["id"] + ".json")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(raw + "\n")
    print(course["id"], "chapters", sum(len(u["chapters"]) for u in course["units"]))


if __name__ == "__main__":
    from exhorter_e101_e104 import e101, e102, e103, e104
    from exhorter_e105_e108 import e105, e106, e107, e108
    for builder in (e101, e102, e103, e104, e105, e106, e107, e108):
        dump(builder())
