#!/usr/bin/env python3
"""Load License Series courses L201-L207 into the step player."""

from load_exhorter_courses import dump
from license_l201 import l201
from license_l202_l203 import l202, l203
from license_l204 import l204
from license_l205 import l205
from license_l206_l207 import l206, l207


def kinds(course):
    found = set()
    for unit in course["units"]:
        for chap in unit["chapters"]:
            for act in chap["activities"]:
                found.add((act.get("body") or {}).get("kind"))
    return found


if __name__ == "__main__":
    built = [l201(), l202(), l203(), l204(), l205(), l206(), l207()]
    for course in built:
        dump(course)
    native = {}
    for course in built:
        native[course["id"]] = kinds(course)
    if "true_false" not in native["the-gospels"]:
        raise SystemExit("L203 missing true/false steps")
    for cid in ("spiritual-leadership", "celebration-of-discipline", "our-story"):
        body = native[cid]
        if "true_false" not in body or "matching" not in body or "ordering" not in body:
            raise SystemExit(f"{cid} missing a native step: {body}")
    if "audio" not in native["celebration-of-discipline"]:
        raise SystemExit("L206 has no audio step")
    if "ordering" not in native["truth-about-the-family"] or "matching" not in native["truth-about-the-family"]:
        raise SystemExit("L201 missing matching or ordering")
