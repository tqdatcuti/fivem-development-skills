#!/usr/bin/env python3
"""Gộp toàn bộ bộ skill thành 1 file SKILL.md duy nhất (cho agent chỉ nạp được 1 file).

Cách dùng:
    python scripts/build_single_skill.py [--root .] [--out dist/single-skill.md]

Thứ tự gộp: router SKILL.md ở ROOT trước, rồi theo thư mục
core/, frameworks/, integrations/, development/, reverse-engineering/,
migration/, workflows/, references/. Frontmatter riêng của từng file con
được lược bỏ; link markdown tương đối được đổi thành anchor trong file.
"""
import argparse
import re
import sys
from pathlib import Path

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

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def anchor_for(rel_path: Path) -> str:
    s = str(rel_path.with_suffix("")).replace("\\", "/").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def collect(root: Path):
    files = []
    parts = []
    # 1) router ở ROOT
    router = root / "SKILL.md"
    if router.is_file():
        parts.append(strip_frontmatter(router.read_text(encoding="utf-8")))
    # 2) các thư mục theo ORDER
    for dirname in ORDER:
        base = root / dirname
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.md")):
            if p.name in BASE_FILES and len(p.parts) == len(root.parts) + 1:
                continue
            files.append(p)
            rel = p.relative_to(root)
            body = strip_frontmatter(p.read_text(encoding="utf-8"))
            parts.append(f'<a id="{anchor_for(rel)}"></a>\n\n<!-- src: {rel.as_posix()} -->\n\n{body}')
    return files, parts


def rewrite_links(text: str, current: Path, root: Path) -> str:
    def repl(m: re.Match) -> str:
        label, target = m.group(1), m.group(2).strip()
        if target.startswith(("http://", "https://", "#", "mailto:")):
            return m.group(0)
        path_part = target.split("#")[0]
        if not path_part.endswith(".md"):
            return m.group(0)
        resolved = (current.parent / path_part).resolve()
        try:
            rel = resolved.relative_to(root.resolve())
        except ValueError:
            return label
        return f"[{label}](#{anchor_for(rel)})"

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

    files, parts = collect(root)
    if not files:
        print("Không tìm thấy file skill con nào.", file=sys.stderr)
        return 2

    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = root / out_path
    out_path.parent.mkdir(parents=True, exist_ok=True)

    header = (
        "---\nname: fivem-development-skills\ndescription: "
        "Phiên bản gộp 1 file của bộ FiveM Development Skills (QBX, ESX Legacy, QBCore). "
        "Được sinh bởi scripts/build_single_skill.py từ cấu trúc thư mục đầy đủ.\n---\n"
    )
    toc = "\n".join(
        f"- [{p.relative_to(root).as_posix()}](#{anchor_for(p.relative_to(root))})" for p in files
    )
    body = "\n\n---\n\n".join(parts)
    # rewrite link tương đối trong toàn văn: tính theo thư mục ROOT là đủ gần đúng
    # (link chuẩn trong bộ skill đều hướng về file đích có anchor tương ứng).
    body = rewrite_links(body, root / "SKILL.md", root)
    out_path.write_text(header + f"# FiveM Development Skills (single file)\n\n## Mục lục\n\n{toc}\n\n---\n\n{body}", encoding="utf-8")
    print(f"Đã gộp {len(files)} file -> {out_path} ({out_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
