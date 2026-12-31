#!/usr/bin/env python3
"""Keep the PCG Global Missions Mailchimp newsletter signup in place on PTC.

Fails when:
  - assets/js/lang-suggest.js (loaded on every page) no longer builds the
    footer signup with the Mailchimp form action, the EMAIL field, or the honeypot
  - a published page no longer loads assets/js/lang-suggest.js
  - scripts/build.py no longer adds assets/js/lang-suggest.js to generated pages
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ACTION = "https://pcg.us3.list-manage.com/subscribe/post?u=88c9b92be739a7dcb99fb48b7&id=5449fea6cb"
HONEYPOT = "b_88c9b92be739a7dcb99fb48b7_5449fea6cb"
SKIP_DIRS = {".git", "node_modules", ".github", ".vercel", "design"}

problems = []

path = os.path.join(ROOT, "assets", "js", "lang-suggest.js")
script = open(path, encoding="utf-8", errors="replace").read() if os.path.isfile(path) else ""
for needle, what in (
    (ACTION, "the Mailchimp form action"),
    (HONEYPOT, "the Mailchimp honeypot field"),
    ('name="EMAIL"', "the EMAIL field"),
    ("pcg-newsletter", "the footer signup block"),
    ("Stay connected with PCG Global Missions", "the signup heading"),
):
    if needle not in script:
        problems.append(f"assets/js/lang-suggest.js: missing {what}")

build = os.path.join(ROOT, "scripts", "build.py")
if os.path.isfile(build):
    if 'src="/assets/js/lang-suggest.js"' not in open(build, encoding="utf-8", errors="replace").read():
        problems.append("scripts/build.py: no longer adds assets/js/lang-suggest.js to generated pages")

count = 0
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for name in filenames:
        if not name.endswith(".html"):
            continue
        page = os.path.join(dirpath, name)
        rel = os.path.relpath(page, ROOT).replace(os.sep, "/")
        count += 1
        with open(page, encoding="utf-8", errors="replace") as fh:
            html = fh.read()
        if 'src="/assets/js/lang-suggest.js"' not in html:
            problems.append(f"{rel}: does not load assets/js/lang-suggest.js, so the footer signup is missing")

if problems:
    print("\n".join("error: " + p for p in problems))
    print(f"newsletter signup check: {len(problems)} error(s)")
    sys.exit(1)
print(f"newsletter signup check: ok ({count} pages)")
