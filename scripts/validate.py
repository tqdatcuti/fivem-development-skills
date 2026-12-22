#!/usr/bin/env python3
"""Validate the FiveM skills bundle. Pure stdlib.

Checks for every Markdown file under the root:
- SKILL.md files carry YAML frontmatter with non-empty name + description.
- Relative internal Markdown links resolve to existing files (dangling links reported).
- Required standard sections per file type (SKILL.md / tests / references / README).
Prints a PASS/FAIL report per file. Exit code 0 = all pass, 1 = any failure.
Never crashes on missing files/dirs mid-build: it reports what is actually there.
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

# Regular skills: these headings (case-insensitive substring) are required,
# plus at least one from the middle group.
SKILL_REQUIRED = ["mục đích", "kích hoạt", "ví dụ", "lỗi thường gặp", "checklist", "tham chiếu"]
SKILL_MIDDLE_GROUP = ["kiến thức & quy tắc", "quy trình", "api"]
ROUTER_REQUIRED = ["mục đích", "kích hoạt", "tham chiếu"]
TEST_REQUIRED = ["## tình huống", "## yêu cầu với agent", "## tiêu chí đạt", "## lỗi điển hình bị trừ điểm"]


def headings(text):
    return [m.group(0).strip().lower() for m in re.finditer(r"^#{1,6}\s+.*$", text, re.M)]


def check_sections(text, rel_path: Path):
    failures = []
    heads = headings(text)
    joined = "\n".join(heads)
    name = rel_path.name.lower()
    parts = [p.lower() for p in rel_path.parts]
    if name == "skill.md":
        is_router = len(parts) <= 2  # ROOT/SKILL.md
        required = ROUTER_REQUIRED if is_router else SKILL_REQUIRED
        for req in required:
            if req not in joined:
                failures.append(f"missing required section: {req}")
        if not is_router and not any(g in joined for g in SKILL_MIDDLE_GROUP):
            failures.append("missing middle section (one of: kiến thức & quy tắc / quy trình / api)")
    elif "tests" in parts:
        low = text.lower()
        for req in TEST_REQUIRED:
            if req not in low:
                failures.append(f"missing required section: {req.strip('# ')}")
    elif "references" in parts:
        if not heads:
            failures.append("missing any heading")
        if "tham chiếu" not in joined:
            failures.append("missing section: tham chiếu (expected for reference docs)")
    elif name == "readme.md":
        for kw in ["cấu trúc", "cách dùng", "mở rộng", "scripts"]:
            if kw not in text.lower():
                failures.append(f"README missing topic: {kw}")
    else:
        if not heads:
            failures.append("missing any heading")
    return failures


def check_frontmatter(text):
    failures = []
    if not text.startswith("---"):
        return ["missing YAML frontmatter (file must start with ---)"]
    end = text.find("\n---", 3)
    if end == -1:
        return ["unterminated YAML frontmatter"]
    block = text[3:end]
    for key in ("name", "description"):
        m = re.search(rf"^{key}:\s*(.+)$", block, re.M)
        if not m or not m.group(1).strip().strip("'\""):
            failures.append(f"frontmatter missing/empty: {key}")
    return failures


def check_links(md_path: Path, text):
    failures = []
    for target in LINK_RE.findall(text):
        target = target.strip().strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "tel:")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        target = unquote(target)
        resolved = (md_path.parent / target).resolve()
        if not resolved.exists():
            failures.append(f"dangling link: {target}")
    return failures


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate the FiveM skills bundle: frontmatter, internal links, required sections.")
    parser.add_argument("root", nargs="?", default=".", help="Skills root directory (default: current directory)")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.exists():
        print(f"FAIL root not found: {root}")
        return 1
    md_files = sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)
    if not md_files:
        print(f"FAIL no markdown files under {root}")
        return 1

    results = []
    for md in md_files:
        try:
            text = md.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            results.append((md, [f"unreadable: {exc}"]))
            continue
        rel = md.relative_to(root)
        failures = []
        if md.name.lower() == "skill.md":
            failures += check_frontmatter(text)
        failures += check_links(md, text)
        failures += check_sections(text, rel)
        results.append((rel, failures))

    passed = sum(1 for _, f in results if not f)
    for rel, failures in results:
        if failures:
            print(f"FAIL {rel}")
            for f in failures:
                print(f"  - {f}")
        else:
            print(f"PASS {rel}")
    print(f"\n{passed}/{len(results)} files PASS, {len(results) - passed} FAIL")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
