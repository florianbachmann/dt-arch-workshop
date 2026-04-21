#!/usr/bin/env python3
"""Mechanical rubric check for a SKILL.md. Scores the 7 deterministic rows.
Judgement rows (description quality, concreteness, testing coverage) stay for Claude.

Usage: python3 check.py .claude/skills/<name>/SKILL.md
Exits 0 if all mechanical checks pass, 1 otherwise.
"""
import re
import sys
from pathlib import Path

RESERVED_WORDS = {"claude", "anthropic"}
NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
XML_TAG_RE = re.compile(r"<[a-zA-Z][^>]*>")
REQUIRED_SECTIONS = [
    "Rule",
    "What to check",
    "How to check",
    "What a fix looks like",
    "Reference",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Extract the --- block at the top. Returns (fields, body)."""
    if text.startswith("﻿"):
        text = text[1:]
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    block = text[4:end]
    body = text[end + 5 :]
    fields: dict[str, str] = {}
    for line in block.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            fields[k.strip()] = v.strip()
    return fields, body


def first_person(text: str) -> bool:
    """Heuristic: obvious first/second person giveaways in description."""
    markers = [r"\bI ", r"\bI'", r"\bYou can ", r"\bYou should ", r"\bWe "]
    return any(re.search(p, text) for p in markers)


def check(path: Path) -> list[tuple[str, bool, str]]:
    text = path.read_text()
    fm, body = parse_frontmatter(text)
    name = fm.get("name", "")
    desc = fm.get("description", "").strip("\"'")

    results: list[tuple[str, bool, str]] = []

    results.append((
        "name is lowercase-hyphens, ≤64 chars",
        bool(NAME_RE.match(name)),
        f"got {name!r}" if not NAME_RE.match(name) else "ok",
    ))
    results.append((
        "name has no reserved words",
        not any(w in name.lower() for w in RESERVED_WORDS),
        "ok" if not any(w in name.lower() for w in RESERVED_WORDS) else "contains reserved word",
    ))
    results.append((
        "description present, ≤1024 chars, no XML tags",
        bool(desc) and len(desc) <= 1024 and not XML_TAG_RE.search(desc),
        f"len={len(desc)}" + (" (XML tag found)" if XML_TAG_RE.search(desc) else ""),
    ))
    results.append((
        "description looks third-person (no obvious I/You/We)",
        not first_person(desc),
        "ok" if not first_person(desc) else "first/second-person language detected",
    ))

    for section in REQUIRED_SECTIONS:
        present = bool(re.search(rf"^##\s+{re.escape(section)}\b", body, re.MULTILINE))
        results.append((f"has ## {section} section", present, "ok" if present else "missing"))

    line_count = body.count("\n")
    results.append((
        "body under 500 lines",
        line_count < 500,
        f"{line_count} lines",
    ))

    ref_ok = "guidelines/" in body
    results.append((
        "references a file under guidelines/",
        ref_ok,
        "ok" if ref_ok else "no guidelines/ path found",
    ))

    return results


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check.py <SKILL.md>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"not a file: {path}", file=sys.stderr)
        return 2

    rows = check(path)
    passed = sum(1 for _, ok, _ in rows if ok)
    total = len(rows)

    for label, ok, note in rows:
        mark = "✓" if ok else "✗"
        print(f"  {mark} {label} — {note}")
    print(f"\n{passed}/{total} mechanical checks passed")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
