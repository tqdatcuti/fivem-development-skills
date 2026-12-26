#!/usr/bin/env python3
"""Detect FiveM framework (QBX / ESX / QBCore) for a resource or a directory of resources.

Pure stdlib. Reads fxmanifest.lua (dependencies, shared/server/client scripts) and
scans *.lua for framework markers, scoring each framework with file:line evidence.
Prints JSON + human-readable text. Exit code: 0 = clear winner for every resource,
1 = strong conflict / tie / partially unknown, 2 = unknown / unreadable input.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

# (regex, weight, label) evaluated per framework per line; only the max weight per
# framework per line counts, so one line cannot double-score the same framework.
PATTERNS = {
    "qbx": [
        (re.compile(r"exports(?:\.qbx_core|\[['\"]qbx_core['\"]\])"), 4, "exports.qbx_core"),
        (re.compile(r"@qbx_core/"), 4, "@qbx_core/..."),
        (re.compile(r"qbx_core:server:|qbx_core:client:"), 4, "qbx_core:... event"),
        (re.compile(r"\bqbx_core\b"), 2, "qbx_core mention"),
    ],
    "esx": [
        (re.compile(r"exports(?:\.es_extended|\[['\"]es_extended['\"]\])\s*:\s*getSharedObject"), 5, "es_extended:getSharedObject"),
        (re.compile(r"@es_extended/"), 4, "@es_extended/..."),
        (re.compile(r"ESX\.(GetPlayerFromId|RegisterServerCallback|TriggerServerCallback|AwaitServerCallback|RegisterUsableItem)"), 4, "ESX.* API"),
        (re.compile(r"\besx:(playerLoaded|setJob|showNotification|addAccountMoney|removeAccountMoney)"), 3, "esx:... event"),
        (re.compile(r"getSharedObject"), 2, "getSharedObject (weak)"),
        (re.compile(r"\bes_extended\b"), 3, "es_extended mention"),
        (re.compile(r"\bESX\."), 2, "ESX. mention"),
    ],
    "qbcore": [
        (re.compile(r"exports\[['\"]qb-core['\"]\]\s*:\s*GetCoreObject"), 5, "qb-core:GetCoreObject"),
        (re.compile(r"QBCore\.Functions\."), 4, "QBCore.Functions.*"),
        (re.compile(r"@qb-core/"), 4, "@qb-core/..."),
        # QBCore:Client:/QBCore:Server:OnPlayerLoaded events also fire on QBX via its
        # compat layer, so they are only a weak hint, never enough alone to flip a verdict.
        (re.compile(r"QBCore:Server:OnPlayerLoaded|QBCore:Client:"), 1, "QBCore:... event (weak, may be QBX compat)"),
        (re.compile(r"\bqb-core\b"), 3, "qb-core mention"),
        (re.compile(r"\bQBCore\b"), 1, "QBCore mention (weak)"),
    ],
}
FRAMEWORK_NAMES = {"qbx": "QBX (qbx_core)", "esx": "ESX (es_extended)", "qbcore": "QBCore (qb-core)"}
MANIFEST_DEP = {
    "qbx": re.compile(r"['\"]qbx_core['\"]"),
    "esx": re.compile(r"['\"]es_extended['\"]"),
    "qbcore": re.compile(r"['\"]qb-core['\"]"),
}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def _long_bracket_level(source: str, i: int):
    """If source[i:] starts a Lua long bracket, return its level ('=' count), else None."""
    if i >= len(source) or source[i] != "[":
        return None
    j = i + 1
    while j < len(source) and source[j] == "=":
        j += 1
    if j < len(source) and source[j] == "[":
        return j - i - 1
    return None


def strip_comments(source: str, keep_strings: bool = False) -> str:
    """Remove Lua comments (and optionally string contents) in one linear pass.

    Newlines are preserved so line numbers stay correct. Unterminated comments or
    strings simply run to EOF -- unlike a regex over the whole file this never
    backtracks catastrophically, and a `--` inside a string is not a comment
    (strings are tokenized before comments, left to right).
    """
    out = []
    i, n = 0, len(source)
    while i < n:
        ch = source[i]
        # Comment ?
        if ch == "-" and source.startswith("--", i):
            level = _long_bracket_level(source, i + 2)
            if level is not None:
                close = "]" + "=" * level + "]"
                end = source.find(close, i + 2 + level + 2)
                segment = source[i:] if end == -1 else source[i:end + len(close)]
                out.append("".join("\n" if c == "\n" else " " for c in segment))
                i = n if end == -1 else end + len(close)
                continue
            end = source.find("\n", i)
            if end == -1:
                out.append(" " * (n - i))
                i = n
            else:
                out.append(" " * (end - i))
                i = end
            continue
        # Long string ?
        level = _long_bracket_level(source, i)
        if level is not None:
            close = "]" + "=" * level + "]"
            end = source.find(close, i + level + 2)
            segment = source[i:] if end == -1 else source[i:end + len(close)]
            if keep_strings:
                out.append(segment)
            else:
                out.append("".join("\n" if c == "\n" else " " for c in segment))
            i = n if end == -1 else end + len(close)
            continue
        # Short string ?
        if ch in ("\"", "'"):
            j = i + 1
            while j < n:
                c = source[j]
                if c == "\\":
                    j += 2
                    continue
                if c == ch or c == "\n":
                    break
                j += 1
            if j < n and source[j] == ch:
                j += 1
            segment = source[i:j]
            if keep_strings:
                out.append(segment)
            else:
                out.append("".join("\n" if c == "\n" else " " for c in segment))
            i = j
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def walk_files(root: Path, suffix: str):
    """Yield files under root with the given suffix, deterministic order.

    Symlinked/junction directories are followed at most once (visited by resolved
    path), so a self-referencing junction cannot loop or multiply results.
    """
    visited_dirs = set()
    results = []

    def recurse(directory: Path):
        try:
            key = str(directory.resolve())
        except OSError:
            return
        if key in visited_dirs:
            return
        visited_dirs.add(key)
        try:
            entries = sorted(os.scandir(directory), key=lambda e: e.name)
        except OSError:
            return
        for entry in entries:
            if entry.is_dir(follow_symlinks=True):
                if entry.name not in SKIP_DIRS:
                    recurse(Path(entry.path))
            elif entry.name.lower().endswith(suffix):
                results.append(Path(entry.path))

    if root.is_dir():
        recurse(root)
    return sorted(results, key=lambda p: p.as_posix())


def find_resources(root: Path):
    """Return (resource_dirs, single_file). A resource dir contains fxmanifest.lua."""
    if root.is_file():
        return [root.parent], root
    manifests = [p for p in walk_files(root, ".lua") if p.name == "fxmanifest.lua"]
    dirs = sorted({p.parent for p in manifests}, key=lambda p: p.as_posix())
    if dirs:
        return dirs, None
    return [root], None  # no manifest anywhere: scan the whole tree as one resource


def scan_resource(resource_dir: Path, scan_root: Path, all_dirs, single_file=None):
    scores = {"qbx": 0, "esx": 0, "qbcore": 0}
    evidence = []
    warnings = []
    nested = [d for d in all_dirs if d != resource_dir and _is_relative_to(d, resource_dir)]
    if single_file is not None:
        lua_files = [single_file]
    else:
        lua_files = [p for p in walk_files(resource_dir, ".lua")
                     if not any(_is_relative_to(p, d) for d in nested)]
    scanned = 0
    for lua_path in lua_files:
        try:
            text = lua_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            warnings.append(f"{lua_path}: unreadable ({exc.__class__.__name__})")
            continue
        scanned += 1
        is_manifest = lua_path.name == "fxmanifest.lua"
        original_lines = text.splitlines()
        # Manifest dependency names live inside strings, so keep strings there;
        # in code files, blank string contents so a UI/help string merely naming
        # a framework cannot flip the verdict.
        lines = strip_comments(text, keep_strings=is_manifest).splitlines()
        try:
            rel = lua_path.relative_to(scan_root).as_posix()
        except ValueError:
            rel = lua_path.as_posix()
        for lineno, line in enumerate(lines, 1):
            snippet = original_lines[lineno - 1].strip()[:200] if lineno <= len(original_lines) else ""
            for fw, pats in PATTERNS.items():
                best = None
                for rx, weight, label in pats:
                    if rx.search(line) and (best is None or weight > best[0]):
                        best = (weight, label)
                if is_manifest and MANIFEST_DEP[fw].search(line):
                    if best is None or 5 > best[0]:
                        best = (5, "fxmanifest dependency/script mention")
                if best:
                    weight, label = best
                    scores[fw] += weight
                    evidence.append({
                        "framework": fw, "file": rel, "line": lineno,
                        "weight": weight, "pattern": label,
                        "snippet": snippet,
                    })
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    top_fw, top_score = ranked[0]
    second_fw, second_score = ranked[1]
    tie = top_score > 0 and top_score == second_score
    strong_conflict = bool(tie or (top_score > 0 and second_score >= 8 and second_score >= 0.4 * top_score))
    unknown = top_score == 0
    verdict = "unknown" if unknown else ("conflict" if strong_conflict else top_fw)
    return {
        "resource": str(resource_dir),
        "framework": verdict,
        "winner": None if unknown else top_fw,
        "scores": scores,
        "runner_up": second_fw,
        "strong_conflict": strong_conflict,
        "lua_files_scanned": scanned,
        "warnings": warnings,
        "evidence": evidence,
    }


def _is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except (ValueError, OSError):
        return False


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    parser = argparse.ArgumentParser(
        description="Detect FiveM framework (QBX/ESX/QBCore) from fxmanifest.lua and *.lua markers. "
                    "Accepts one .lua file, one resource directory, or a directory containing many resources.")
    parser.add_argument("path", help="Lua file, resource directory, or directory containing multiple resources")
    parser.add_argument("--json-only", action="store_true", help="Print only JSON (no human-readable text)")
    args = parser.parse_args(argv)

    root = Path(args.path)
    if not root.exists():
        print(json.dumps({"error": f"path not found: {root}"}, ensure_ascii=False, indent=2))
        return 2

    resources, single_file = find_resources(root)
    scan_root = single_file.parent if single_file is not None else root
    results = [scan_resource(r, scan_root, resources, single_file) for r in resources]
    overall_conflict = any(r["strong_conflict"] for r in results)
    overall_unknown = all(r["framework"] == "unknown" for r in results)
    any_unknown = any(r["framework"] == "unknown" for r in results)
    payload = {
        "input": str(root),
        "resources": results,
        "strong_conflict": overall_conflict,
        "unknown": overall_unknown,
        "partial_unknown": any_unknown and not overall_unknown,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))

    if not args.json_only:
        print("\n--- human-readable summary ---")
        for r in results:
            scores = r["scores"]
            label = FRAMEWORK_NAMES.get(r["winner"], "UNKNOWN") if r["winner"] else "UNKNOWN"
            print(f"Resource: {r['resource']}  ({r['lua_files_scanned']} lua files)")
            print(f"  Scores: QBX={scores['qbx']}  ESX={scores['esx']}  QBCore={scores['qbcore']}")
            if r["warnings"]:
                print(f"  Warnings: {len(r['warnings'])} file(s) unreadable (see JSON)")
            if r["framework"] == "unknown":
                print("  Verdict: UNKNOWN - no framework markers found")
            elif r["strong_conflict"]:
                print(f"  Verdict: CONFLICT - {label} leads but {FRAMEWORK_NAMES[r['runner_up']]} "
                      f"also has strong evidence ({scores[r['runner_up']]}). Ask the user; may be a bridge/compat layer.")
            else:
                print(f"  Verdict: {label}")
            for ev in r["evidence"][:15]:
                print(f"    [{ev['framework']}] {ev['file']}:{ev['line']} (+{ev['weight']}, {ev['pattern']}) {ev['snippet']}")
            if len(r["evidence"]) > 15:
                print(f"    ... and {len(r['evidence']) - 15} more evidence entries in JSON")
    if overall_unknown:
        return 2
    return 1 if (overall_conflict or any_unknown) else 0


if __name__ == "__main__":
    sys.exit(main())
