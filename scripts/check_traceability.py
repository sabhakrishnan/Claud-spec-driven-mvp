#!/usr/bin/env python3
"""Check that every requirement is covered by the design and the tasks.

Usage: python scripts/check_traceability.py <feature> [--specs-dir specs]
Exit code 0 when no errors are found, 1 otherwise.
"""

import argparse
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"\b[A-Z][A-Z0-9]*-(?:REQ|NFR)-\d+\b")
DEFINED_RE = re.compile(r"^\*\*([A-Z][A-Z0-9]*-(?:REQ|NFR)-\d+)\*\*", re.MULTILINE)
STATUS_RE = re.compile(r"^\s*\|?\s*\*\*Status\*\*\s*[:|]\s*\*\*([A-Za-z]+)\", re.MULTILINE)
TASK_ROW_RE = re.compile(r"^\|\s*\[([ xX])\]\s*\|\s*(\d+)\s*\|(.*)\|\s*$", re.MULTILINE)


def read(path: Path):
    return path.read_text(encoding="utf-8") if path.exists() else None


def status_of(text: str) -> str:
    match = STATUS_RE.search(text)
    return match.group(1) if match else "unknown"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("feature")
    parser.add_argument("--specs-dir", default="specs")
    args = parser.parse_args()

    base = Path(args.specs_dir) / args.feature
    docs = {name: read(base / f"{name}.md") for name in ("intake", "requirements", "design", "tasks")}
    errors, warnings = [], []

    if docs["intake"] is not None:
        rows = re.findall(r"^\|[^|\n]*\|\s*unanswered\s*\|\s*$", docs["intake"], re.MULTILINE)
        if rows:
            errors.append(f"intake.md has {len(rows)} unanswered checklist row(s)")
    else:
        warnings.append("intake.md not found")

    if docs["requirements"] is None:
        print(f"ERROR: {base / 'requirements.md'} not found")
        return 1

    defined = set(DEFINED_RE.findall(docs["requirements"]))
    if not defined:
        errors.append("requirements.md defines no requirement IDs (expected lines like **AUTH-REQ-1**)")

    for name in ("design", "tasks"):
        text = docs[name]
        if text is None:
            if name == "design" or docs["design"] is not None:
                warnings.append(f"{name}.md not written yet")
            continue
        used = set(ID_RE.findall(text))
        for missing in sorted(defined - used):
            errors.append(f"{missing} is not covered in {name}.md")
        for unknown in sorted(used - defined):
            errors.append(f"{unknown} appears in {name}.md but is not defined in requirements.md")

    if docs["tasks"] is not None:
        rows = TASK_ROW_RE.findall(docs["tasks"])
        open_tasks = [num for mark, num, _ in rows if mark == " "]
        for mark, num, rest in rows:
            cells = [c.strip() for c in rest.split("|")]
            if not cells or not cells[-1] or cells[-1].startswith("<"):
                errors.append(f"task {num} has no done-check")
        if open_tasks:
            warnings.append(f"{len(open_tasks)} task(s) not ticked: {', '.join(open_tasks)}")

    for name, text in docs.items():
        if text is None:
            continue
        assumed = len(re.findall(r"\[Assumed\]", text))
        todo = len(re.findall(r"\[to be provided\]", text))
        if assumed:
            warnings.append(f"{name}.md has {assumed} [Assumed] mark(s)")
        if todo:
            warnings.append(f"{name}.md has {todo} [to be provided] placeholder(s)")
        if "<FEATURE>" in text:
            errors.append(f"{name}.md still has template placeholders such as <FEATURE>")
        status = status_of(text)
        if status.lower() != "approved":
            warnings.append(f"{name}.md Status is {status}, not Approved")

    print(f"Feature: {args.feature}")
    print(f"Requirements defined: {len(defined)}")
    for line in errors:
        print(f"ERROR: {line}")
    for line in warnings:
        print(f"WARN: {line}")
    if not errors:
        print("OK: no traceability errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

