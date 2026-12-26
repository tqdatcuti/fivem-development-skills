#!/usr/bin/env python3
"""Gộp toàn bộ bộ skill thành 1 file SKILL.md duy nhất (cho agent chỉ nạp được 1 file).

Cách dùng:
    python scripts/build_single_skill.py [--root .] [--out dist/single-skill.md]

Thứ tự gộp: router SKILL.md ở ROOT trước, rồi theo thư mục
core/, frameworks/, integrations/, development/, reverse-engineering/,
migration/, workflows/, references/. Frontmatter riêng của từng file con
được lược bỏ; link markdown tương đối được đổi thành anchor trong file,
tính theo đúng thư mục của từng file nguồn.
"""
import argparse
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ORDER = [
    "core",
    "frameworks",
    "integrations",
    "development",
    "reverse-engineering",
    "migration",
    "workflows",
    "references",
]
BASE_FILES = ["README.md"]  # không gộp README vào single skill
# Thư mục ngoài ORDER bị bỏ qua có chủ đích (không cảnh báo):
SILENT_SKIP_DIRS = {"dist", "tests", ".git", "node_modules", "__pycache__"}

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n") or text.startswith("---\r\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def anchor_for(rel_path: Path) -> str:
    s = str(rel_path.with_suffix("")).replace("\\", "/").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def iter_md_files(base: Path):
    """Walk *.md under base in deterministic (POSIX-path) order.

    Symlinked/junction directories are visited once per resolved path, so a
    self-referencing junction cannot multiply files in the output.
    """
    visited = set()
    results = []

    def recurse(directory: Path):
        try:
            key = str(directory.resolve())
        except OSError:
            return
        if key in visited:
            return
        visited.add(key)
        try:
            entries = sorted(os.scandir(directory), key=lambda e: e.name)
        except OSError:
            return
        for entry in entries:
            if entry.is_dir(follow_symlinks=True):
                recurse(Path(entry.path))
            elif entry.name.lower().endswith(".md"):
                results.append(Path(entry.path))

    recurse(base)
    return results


def read_skill(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"LỖI: không đọc được {path}: {exc}", file=sys.stderr)
        raise SystemExit(2)


def collect(root: Path, exclude_path=None):
    files = []
    for dirname in ORDER:
        base = root / dirname
        if not base.is_dir():
            continue
        for p in iter_md_files(base):
            if p.name in BASE_FILES:
                continue
            if exclude_path is not None and p.resolve() == exclude_path:
                continue
            files.append(p)
    files.sort(key=lambda p: (ORDER.index(p.relative_to(root).parts[0]),
                              p.relative_to(root).as_posix()))

    # Assign collision-free anchors deterministically (router first).
    anchor_map = {}
    used = set()

    def assign(rel: Path) -> str:
        base = anchor_for(rel)
        candidate, n = base, 2
        while candidate in used:
            candidate = f"{base}-{n}"
            n += 1
        used.add(candidate)
        anchor_map[rel.as_posix()] = candidate
        return candidate

    router = root / "SKILL.md"
    has_router = router.is_file()
    if has_router:
        assign(Path("SKILL.md"))
    for p in files:
        assign(p.relative_to(root))

    parts = []
    if has_router:
        body = rewrite_links(strip_frontmatter(read_skill(router)), router, root, anchor_map)
        parts.append(f'<a id="{anchor_map["SKILL.md"]}"></a>\n\n{body}')
    for p in files:
        rel = p.relative_to(root)
        body = rewrite_links(strip_frontmatter(read_skill(p)), p, root, anchor_map)
        parts.append(f'<a id="{anchor_map[rel.as_posix()]}"></a>\n\n<!-- src: {rel.as_posix()} -->\n\n{body}')
    return files, parts, anchor_map, has_router


def rewrite_links(text: str, current: Path, root: Path, anchor_map: dict) -> str:
    """Rewrite relative .md links of one source file to in-file anchors.

    `current` is the file the text came from, so `../sibling.md` resolves
    against that file's directory -- not against the bundle root.
    """
    def repl(m: re.Match) -> str:
        label, raw = m.group(1), m.group(2).strip()
        if raw.startswith(("http://", "https://", "#", "mailto:", "ftp://", "//")):
            return m.group(0)
        if raw.startswith("<"):
            target = raw[1:raw.find(">")] if ">" in raw else raw.strip("<>")
        else:
            target = raw.split()[0] if raw.split() else ""
        path_part = unquote(target.split("#")[0])
        if not path_part.endswith(".md"):
            return m.group(0)
        resolved = (current.parent / path_part).resolve()
        try:
            rel = resolved.relative_to(root.resolve())
        except ValueError:
            return label
        anchor = anchor_map.get(rel.as_posix())
        if anchor is None:
            return label
        return f"[{label}](#{anchor})"

    return LINK_RE.sub(repl, text)


def main(argv=None) -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".", help="Thư mục gốc bộ skill (mặc định: .)")
    ap.add_argument("--out", default="dist/single-skill.md", help="File đầu ra (mặc định: dist/single-skill.md)")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"LỎI: thư mục gốc không tồn tại: {root}", file=sys.stderr)
        return 2

    for child in sorted(root.iterdir(), key=lambda p: p.name):
        if child.is_dir() and child.name not in ORDER and child.name not in SILENT_SKIP_DIRS:
            if iter_md_files(child):
                print(f"Cảnh báo: thư mục '{child.name}' không thuộc thứ tự gộp "
                      f"({', '.join(ORDER)}), sẽ bị bỏ qua trong single-skill.", file=sys.stderr)

    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = root / out_path
    out_resolved = out_path.resolve()

    files, parts, anchor_map, has_router = collect(root, exclude_path=out_resolved)
    if not files and not has_router:
        print("Không tìm thấy file skill con nào.", file=sys.stderr)
        return 2

    out_path.parent.mkdir(parents=True, exist_ok=True)

    header = (
        "---\nname: fivem-development-skills\ndescription: "
        "Phiên bản gộp 1 file của bộ FiveM Development Skills (QBX, ESX Legacy, QBCore). "
        "Được sinh bởi scripts/build_single_skill.py từ cấu trúc thư mục đầy đủ.\n---\n"
    )
    toc = "\n".join(
        f"- [{p.relative_to(root).as_posix()}](#{anchor_map[p.relative_to(root).as_posix()]})" for p in files
    )
    body = "\n\n---\n\n".join(parts)
    out_path.write_text(
        header + f"# FiveM Development Skills (single file)\n\n## Mục lục\n\n{toc}\n\n---\n\n{body}",
        encoding="utf-8", newline="\n")
    print(f"Đã gộp {len(files)} file -> {out_path} ({out_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
