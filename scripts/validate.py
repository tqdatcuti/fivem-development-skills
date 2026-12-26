#!/usr/bin/env python3
"""Validate the FiveM skills bundle. Pure stdlib.

Checks for every Markdown file under the root:
- SKILL.md files carry YAML frontmatter with non-empty name + description.
- Relative internal Markdown links resolve to existing files (dangling links reported),
  including #fragment anchors checked against the target's headings.
- Required standard sections per file type (SKILL.md / tests / references / README).
Prints a PASS/FAIL report per file. Exit code 0 = all pass, 1 = any failure.
Never crashes on missing files/dirs mid-build: it reports what is actually there.
Generated output (dist/) and dependency folders (node_modules/) are skipped.
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
REF_DEF_RE = re.compile(r"^[ \t]{0,3}\[([^\]]+)\]:[ \t]*(\S+)", re.M)
FENCE_RE = re.compile(r"^\s*(```+|~~~+)")
SKIP_TOP_DIRS = {"dist", "node_modules", ".git", "__pycache__"}

# Regular skills: these headings (case-insensitive substring) are required,
# plus at least one from the middle group.
SKILL_REQUIRED = ["mục đích", "kích hoạt", "ví dụ", "lỗi thường gặp", "checklist", "tham chiếu"]
SKILL_MIDDLE_GROUP = ["kiến thức & quy tắc", "quy trình", "api"]
ROUTER_REQUIRED = ["mục đích", "kích hoạt", "tham chiếu"]
TEST_REQUIRED = ["## tình huống", "## yêu cầu với agent", "## tiêu chí đạt", "## lỗi điển hình bị trừ điểm"]


def strip_code_fences(text: str) -> str:
    """Blank fenced code block contents so headings/links inside examples do not count."""
    out = []
    fence = None
    for line in text.splitlines():
        m = FENCE_RE.match(line)
        if fence is None:
            if m:
                fence = m.group(1)[0]
                out.append("")
            else:
                out.append(line)
        else:
            out.append("")
            if m and m.group(1)[0] == fence:
                fence = None
    return "\n".join(out)


def headings(text: str):
    return [m.group(0).strip().lower() for m in re.finditer(r"^#{1,6}\s+.*$", text, re.M)]


def github_slug(heading: str) -> str:
    """Approximate GitHub's heading anchor slugger (Unicode-aware)."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)          # links -> label
    text = re.sub(r"[`*_~]", "", text)                                # inline code / emphasis markers
    text = text.strip().lower()
    text = "".join(c for c in text if c.isalnum() or c in " -_")
    return text.replace(" ", "-")


def anchors_for(text: str):
    """All fragment anchors a file exposes: heading slugs (with -1/-2 dup suffixes) + explicit ids."""
    anchors = set()
    seen = {}
    for m in re.finditer(r"^#{1,6}\s+(.*)$", text, re.M):
        slug = github_slug(m.group(1).strip())
        if not slug:
            continue
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    anchors.update(re.findall(r'<a\s+[^>]*id="([^"]+)"', text))
    anchors.update(re.findall(r'id="([^"]+)"', text))
    return anchors


def check_sections(text, rel_path: Path):
    failures = []
    clean = strip_code_fences(text)
    heads = headings(clean)
    joined = "\n".join(heads)
    name = rel_path.name.lower()
    parts = [p.lower() for p in rel_path.parts]
    if name == "skill.md":
        is_router = len(parts) == 1  # only the bundle-root SKILL.md
        required = ROUTER_REQUIRED if is_router else SKILL_REQUIRED
        for req in required:
            if req not in joined:
                failures.append(f"missing required section: {req}")
        if not is_router and not any(g in joined for g in SKILL_MIDDLE_GROUP):
            failures.append("missing middle section (one of: kiến thức & quy tắc / quy trình / api)")
    elif "tests" in parts:
        low = clean.lower()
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
            if kw not in clean.lower():
                failures.append(f"README missing topic: {kw}")
    else:
        if not heads:
            failures.append("missing any heading")
    return failures


def _frontmatter_value(lines, key):
    """Return the effective scalar value of a frontmatter key, or None if absent/empty.

    Handles empty block scalars (`description: >` with no indented body) and
    comment-only values, which a naive `key: (.+)` regex would wrongly accept.
    """
    for idx, line in enumerate(lines):
        m = re.match(rf"^{re.escape(key)}\s*:\s*(.*)$", line)
        if not m:
            continue
        value = m.group(1).strip()
        if value in (">", ">-", ">+", "|", "|-", "|+"):
            for following in lines[idx + 1:]:
                if following.strip():
                    return following.strip()
                if not following.startswith((" ", "\t")):
                    break
            return None
        if not value or value.startswith("#"):
            return None
        return value.strip("'\"")
    return None


def check_frontmatter(text):
    failures = []
    if not text.startswith("---"):
        return ["missing YAML frontmatter (file must start with ---)"]
    end = text.find("\n---", 3)
    if end == -1:
        return ["unterminated YAML frontmatter"]
    lines = text[3:end].splitlines()
    for key in ("name", "description"):
        if not _frontmatter_value(lines, key):
            failures.append(f"frontmatter missing/empty: {key}")
    return failures


def exists_exact(path: Path) -> bool:
    """Existence check that stays case-sensitive even on case-insensitive filesystems."""
    if not path.exists():
        return False
    parts = path.resolve().parts
    current = Path(parts[0]) if parts else path
    for part in parts[1:]:
        try:
            entries = {e.name for e in current.iterdir()}
        except OSError:
            return False
        if part not in entries:
            return False
        current = current / part
    return True


def _parse_link_target(raw: str):
    """Extract (path, fragment) from the inside of a Markdown inline link."""
    raw = raw.strip()
    if raw.startswith("<"):
        close = raw.find(">")
        target = raw[1:close] if close != -1 else raw.strip("<>")
    else:
        target = raw.split()[0] if raw.split() else ""
    if "#" in target:
        path_part, fragment = target.split("#", 1)
    else:
        path_part, fragment = target, ""
    return unquote(path_part), unquote(fragment)


def check_links(md_path: Path, text, anchor_cache: dict):
    failures = []
    clean = strip_code_fences(text)
    targets = [m.group(2) for m in LINK_RE.finditer(clean)]
    targets += [m.group(2) for m in REF_DEF_RE.finditer(clean)]
    for raw in targets:
        target, fragment = _parse_link_target(raw)
        if not target and not fragment:
            continue
        if target.startswith(("http://", "https://", "ftp://", "//", "mailto:", "tel:")):
            continue
        if not target:
            resolved = md_path.resolve()
            path_part = ""
        else:
            resolved = (md_path.parent / target).resolve()
            path_part = target
        if path_part and not exists_exact(resolved):
            failures.append(f"dangling link: {target}")
            continue
        if fragment:
            anchors = anchor_cache.get(str(resolved))
            if anchors is not None and fragment.lower() not in anchors:
                failures.append(f"dangling anchor: #{fragment} in {path_part or md_path.name}")
    return failures


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    parser = argparse.ArgumentParser(
        description="Validate the FiveM skills bundle: frontmatter, internal links (incl. anchors), required sections.")
    parser.add_argument("root", nargs="?", default=".", help="Skills root directory (default: current directory)")
    args = parser.parse_args(argv)

    root = Path(args.root)
    if not root.exists():
        print(f"FAIL root not found: {root}")
        return 1
    md_files = sorted(
        p for p in root.rglob("*.md")
        if not (p.relative_to(root).parts and p.relative_to(root).parts[0].lower() in SKIP_TOP_DIRS)
    )
    if not md_files:
        print(f"FAIL no markdown files under {root}")
        return 1

    texts = {}
    for md in md_files:
        try:
            texts[md] = md.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            texts[md] = None
    anchor_cache = {
        str(md.resolve()): anchors_for(strip_code_fences(text))
        for md, text in texts.items() if text is not None
    }

    results = []
    for md in md_files:
        text = texts[md]
        if text is None:
            results.append((md.relative_to(root), ["unreadable file"]))
            continue
        rel = md.relative_to(root)
        failures = []
        if md.name.lower() == "skill.md":
            failures += check_frontmatter(text)
        failures += check_links(md, text, anchor_cache)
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
