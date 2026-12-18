#!/usr/bin/env python3
"""Load Ordination Series courses O301, O302, O304, O305, O306, and O307."""

from load_exhorter_courses import dump
from ordination_o301_o302 import o301, o302
from ordination_o304_o305 import o304, o305
from ordination_o306_o307 import o306, o307


def kinds(course):
    found = set()
    for unit in course["units"]:
        for chap in unit["chapters"]:
            for act in chap["activities"]:
                found.add((act.get("body") or {}).get("kind"))
    return found


if __name__ == "__main__":
    built = [o301(), o302(), o304(), o305(), o306(), o307()]
    for course in built:
        dump(course)
        print(" ", sorted(kinds(course)))
