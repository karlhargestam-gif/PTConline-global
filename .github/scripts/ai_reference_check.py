#!/usr/bin/env python3
"""Fail when published site text mentions AI.

Scans pages, content files, captions, metadata, and downloadable text.
Skips code identifiers. False positives go in .github/ai-term-allowlist.txt.

Usage: python3 .github/scripts/ai_reference_check.py [--root .]
"""

import os
import re
import shutil
import subprocess
import sys

SKIP_DIRS = {".git", "node_modules", ".vercel", "design"}
SKIP_FILES = {
    ".github/ai-term-allowlist.txt",
    ".github/scripts/ai_reference_check.py",
}

TEXT_EXTS = {
    ".html", ".json", ".md", ".mdx", ".yml", ".yaml",
    ".xml", ".txt", ".tpl", ".vtt", ".js",
}

# Phrases, any case. Bare "ia" is the Portuguese imperfect and is not listed.
# Bare "artificial" is not listed: captions use it for a staged religious atmosphere.
PHRASES = re.compile(
    "|".join(
        (
            r"artificial intelligence",
            r"inteligencia artificial",
            r"inteligência artificial",
            r"machine learning",
            r"aprendizaje autom[aá]tico",
            r"aprendizado de m[aá]quina",
            r"ai[-\s]?(?:first|powered|driven|enabled|generated|based|assisted)",
            r"powered by ai",
            r"(?:primero|primeiro)\s+en\s+ia",
            r"(?:en|em)\s+ia\b",
            r"chatgpt",
            r"chatbots?",
            r"generative ai",
            r"\bgenerative\b",
            r"\bllms?\b",
            r"\bgpt(?:-\d+)?\b",
            r"\bgrok\b",
            r"\bclaude\b",
            r"a\.i\.",
            r"intelligence platform",
            r"plataforma de inteligencia",
            r"plataforma de inteligência",
            r"inteligencia completa",
            r"inteligência completa",
        )
    ),
    re.IGNORECASE,
)
# Uppercase acronyms in any scanned file.
UPPER_ACRONYM = re.compile(r"\b(?:AI|IA)\b")
# Lowercase "ai" on pages and content. Captions keep the Portuguese interjection "ai".
LOWER_AI = re.compile(r"\bai\b")
LOWER_AI_EXTS = {".html", ".json", ".md", ".mdx", ".yml", ".yaml", ".xml", ".txt", ".tpl", ".js"}


def repo_rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, "/")


def load_allowlist(root):
    path = os.path.join(root, ".github", "ai-term-allowlist.txt")
    rules = []
    if not os.path.isfile(path):
        return rules
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            raw = line.rstrip("\n")
            if not raw.strip() or raw.lstrip().startswith("#"):
                continue
            if "\t" not in raw:
                raise SystemExit(f"{repo_rel(root, path)}:{lineno}: expected path, tab, substring")
            rel, sub = raw.split("\t", 1)
            rel = rel.strip()
            if not rel or not sub:
                raise SystemExit(f"{repo_rel(root, path)}:{lineno}: empty path or substring")
            rules.append((rel, sub))
    return rules


def mask(text, rel, rules):
    for rule_path, sub in rules:
        if rule_path == "*" or rule_path == rel:
            text = text.replace(sub, " ")
    return text


def hits_in(text, rel):
    found = []
    for match in PHRASES.finditer(text):
        found.append(match.group(0))
    for match in UPPER_ACRONYM.finditer(text):
        found.append(match.group(0))
    ext = os.path.splitext(rel)[1].lower()
    if ext in LOWER_AI_EXTS and ext != ".vtt":
        for match in LOWER_AI.finditer(text):
            found.append(match.group(0))
    return found


def snippet(text, needle):
    idx = text.lower().find(needle.lower())
    if idx < 0:
        return needle
    start = max(0, idx - 48)
    end = min(len(text), idx + len(needle) + 48)
    return " ".join(text[start:end].split())


def iter_text_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            ext = os.path.splitext(name)[1].lower()
            if ext not in TEXT_EXTS:
                continue
            path = os.path.join(dirpath, name)
            rel = repo_rel(root, path)
            if rel in SKIP_FILES:
                continue
            yield rel, path


def pdf_text(path):
    proc = subprocess.run(
        ["pdftotext", "-q", "-enc", "UTF-8", path, "-"],
        check=False,
        capture_output=True,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        raise RuntimeError(err or f"pdftotext exited {proc.returncode}")
    return proc.stdout.decode("utf-8", "replace")


def iter_pdfs(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.lower().endswith(".pdf"):
                path = os.path.join(dirpath, name)
                yield repo_rel(root, path), path


def check(root):
    rules = load_allowlist(root)
    problems = []
    scanned = 0
    for rel, path in iter_text_files(root):
        scanned += 1
        with open(path, encoding="utf-8", errors="replace") as fh:
            raw = fh.read()
        text = mask(raw, rel, rules)
        found = hits_in(text, rel)
        for needle in found:
            problems.append(f"{rel}: {snippet(raw, needle)}")
    pdfs = list(iter_pdfs(root))
    if pdfs and not shutil.which("pdftotext"):
        problems.append("pdftotext is required to check downloadable PDF text (poppler-utils)")
    else:
        for rel, path in pdfs:
            scanned += 1
            try:
                raw = pdf_text(path)
            except RuntimeError as exc:
                problems.append(f"{rel}: could not read PDF text ({exc})")
                continue
            text = mask(raw, rel, rules)
            # PDF pages are not captions. Still skip bare lowercase "ai"/"ia":
            # textbook prose uses "human intelligence" and names like La'ia.
            for match in PHRASES.finditer(text):
                problems.append(f"{rel}: {snippet(raw, match.group(0))}")
            for match in UPPER_ACRONYM.finditer(text):
                problems.append(f"{rel}: {snippet(raw, match.group(0))}")
    return scanned, problems


def self_test():
    cases = (
        ("index.html", "It is AI-first and built on PCG's full intelligence platform.", True),
        ("es/index.html", "Es primero en IA y está construido sobre la plataforma de inteligencia completa de PCG.", True),
        ("pt/index.html", "É primeiro em IA.", True),
        ("about/index.html", "artificial intelligence", True),
        ("x.html", "powered by AI", True),
        ("x.md", "a chatbot and ChatGPT", True),
        ("x.html", "Cultural intelligence, on that path, is embodied practice.", False),
        ("x.html", "ele ia perguntar", False),
        ("x.vtt", 'tipo "ai meu Deus, estamos na prisão"', False),
        ("x.vtt", "atmosfera religiosa artificial", False),
        ("x.vtt", "pela inteligência humana", False),
        ("book.pdf", "La'ia and human intelligence", False),
    )
    failed = []
    for rel, text, expect in cases:
        found = hits_in(text, rel)
        if rel.endswith(".pdf"):
            found = [m.group(0) for m in PHRASES.finditer(text)]
            found += [m.group(0) for m in UPPER_ACRONYM.finditer(text)]
        got = bool(found)
        if got != expect:
            failed.append(f"{rel!r} expected {expect} got {found!r} for {text!r}")
    return failed


def main():
    root = "."
    args = sys.argv[1:]
    if "--root" in args:
        root = args[args.index("--root") + 1]
    root = os.path.abspath(root)
    failed = self_test()
    if failed:
        for item in failed:
            print(f"error: self-test {item}")
        sys.exit(1)
    scanned, problems = check(root)
    for item in problems:
        print(f"error: {item}")
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::error::{item}")
    print(f"\nChecked {scanned} file(s): {len(problems)} AI reference(s).")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
