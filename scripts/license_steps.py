"""Shared step builders for the License Series courses."""

from load_exhorter_courses import article, chapter, mc, quiz, reading, reflect, shell, video


def true_false(title, prompt, yes, explain=""):
    return {
        "type": "True or false",
        "title": title,
        "body": {
            "kind": "true_false",
            "prompt": prompt,
            "answer": bool(yes),
            "explain": explain or ("True." if yes else "False."),
        },
    }


def matching(title, pairs):
    return {
        "type": "Matching",
        "title": title,
        "body": {
            "kind": "matching",
            "pairs": [{"left": left, "right": right} for left, right in pairs],
        },
    }


def ordering(title, items):
    return {
        "type": "Ordering",
        "title": title,
        "body": {"kind": "ordering", "items": list(items)},
    }


def audio(title, note, href=None, link_title=None):
    body = {"kind": "audio", "title": title, "note": note}
    if href:
        body["href"] = href
        if link_title:
            body["linkTitle"] = link_title
    return {"type": "Audio", "title": title, "body": body}


def web(title, url, line):
    body = {"kind": "article", "title": title, "paragraphs": [line]}
    if url:
        body["source"] = url
    return {"type": "Article", "title": title, "body": body}


def multi(text, pairs):
    goods = [label for label, ok in pairs if ok]
    bads = [label for label, ok in pairs if not ok]
    if not goods:
        raise SystemExit("multi has no correct answer: " + text)
    joined = "; ".join(goods)
    if joined in bads or joined in goods and len(goods) == 1:
        return mc(text, [label for label, _ok in pairs], goods[0])
    return mc(text, bads + [joined], joined)


def licensed(course_id, code, title, book, chapters, description):
    return shell(course_id, code, title, book, chapters, description, level="Licensed")


def ordained(course_id, code, title, book, chapters, description):
    return shell(course_id, code, title, book, chapters, description, level="Ordained")


def missions(course_id, code, title, book, chapters, description):
    return shell(course_id, code, title, book, chapters, description, level="World Missions")


def forerunner(course_id, code, title, book, chapters, description):
    return shell(course_id, code, title, book, chapters, description, level="Forerunner")


def lay(acts, course_id, key, title, items):
    """Keep multiple-choice questions in a quiz. Use native steps for the other kinds."""
    buf = []
    part = 0

    def flush():
        nonlocal part
        if not buf:
            return
        part += 1
        name = title if part == 1 else f"{title} ({part})"
        acts.append(quiz(course_id, f"{key}-q{part}", name, list(buf)))
        buf.clear()

    for item in items:
        kind = item[0]
        if kind == "mc":
            buf.append(mc(item[1], item[2], item[3]))
        elif kind == "multi":
            buf.append(multi(item[1], item[2]))
        elif kind == "tf":
            flush()
            acts.append(true_false(item[1], item[2], item[3], item[4] if len(item) > 4 else ""))
        elif kind == "match":
            flush()
            acts.append(matching(item[1], item[2]))
        elif kind == "order":
            flush()
            acts.append(ordering(item[1], item[2]))
        else:
            raise SystemExit("unknown check kind " + kind)
    flush()
