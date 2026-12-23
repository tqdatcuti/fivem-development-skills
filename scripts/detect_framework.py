#!/usr/bin/env python3
"""Detect FiveM framework (QBX / ESX / QBCore) for a resource or a directory of resources.

Pure stdlib. Reads fxmanifest.lua (dependencies, shared/server/client scripts) and
scans *.lua for framework markers, scoring each framework with file:line evidence.
Prints JSON + human-readable text. Exit code: 0 = clear winner, 1 = strong conflict,
2 = unknown / unreadable input.
"""
import argparse
import json
import re
import sys
from pathlib import Path

# (regex, weight, label) evaluated per framework per line; only the max weight per
# framework per line counts, so one line cannot double-score the same framework.
PATTERNS = {
    "qbx": [
        (re.compile(r"exports\.qbx_core"), 4, "exports.qbx_core"),
        (re.compile(r"@qbx_core/"), 4, "@qbx_core/..."),
        (re.compile(r"qbx_core:server:|qbx_core:client:"), 4, "qbx_core:... event"),
        (re.compile(r"\bqbx_core\b"), 2, "qbx_core mention"),
        (re.compile(r"\box_lib\b|lib\.callback|lib\.notify"), 1, "ox_lib hint (weak)"),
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
        (re.compile(r"QBCore:Server:OnPlayerLoaded|QBCore:Client:"), 3, "QBCore:... event (may be QBX compat)"),
        (re.compile(r"GetCoreObject"), 3, "GetCoreObject"),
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


# Chuỗi được khớp trước để "--" nằm trong chuỗi không bị coi là comment.
LUA_TOKEN = re.compile(
    r"""(--\[(=*)\[.*?\]\2\]|--[^\n]*)|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\[(=*)\[.*?\]\3\]""",
    re.S)


def strip_comments(source: str) -> str:
    """Bỏ comment Lua nhưng giữ nguyên số dòng."""
    return LUA_TOKEN.sub(
        lambda m: "\n" * m.group(0).count("\n") if m.group(1) else m.group(0), source)


def find_resources(root: Path):
    """Return list of resource directories. A resource dir contains fxmanifest.lua."""
    if root.is_file():
        return [root.parent]
    if (root / "fxmanifest.lua").exists():
        return [root]
    found = []
    for path in root.rglob("fxmanifest.lua"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        found.append(path.parent)
    if found:
        return sorted(found)
    return [root]  # no manifest anywhere: scan the whole tree as one resource


def scan_resource(resource_dir: Path, scan_root: Path):
    scores = {"qbx": 0, "esx": 0, "qbcore": 0}
    evidence = []
    lua_files = sorted(resource_dir.rglob("*.lua")) if resource_dir.is_dir() else []
    lua_files = [p for p in lua_files if not any(part in SKIP_DIRS for part in p.parts)]
    for lua_path in lua_files:
        try:
            lines = strip_comments(lua_path.read_text(encoding="utf-8", errors="ignore")).splitlines()
        except OSError:
            continue
        is_manifest = lua_path.name == "fxmanifest.lua"
        try:
            rel = str(lua_path.relative_to(scan_root))
        except ValueError:
            rel = str(lua_path)
        for lineno, line in enumerate(lines, 1):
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
                        "snippet": line.strip()[:200],
                    })
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    top_fw, top_score = ranked[0]
    second_fw, second_score = ranked[1]
    strong_conflict = bool(
        top_score > 0 and second_score >= 8 and second_score >= 0.4 * top_score
    )
    unknown = top_score == 0
    verdict = "unknown" if unknown else ("conflict" if strong_conflict else top_fw)
    return {
        "resource": str(resource_dir),
        "framework": verdict,
        "winner": None if unknown else top_fw,
        "scores": scores,
        "runner_up": second_fw,
        "strong_conflict": strong_conflict,
        "lua_files_scanned": len(lua_files),
        "evidence": evidence,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Detect FiveM framework (QBX/ESX/QBCore) from fxmanifest.lua and *.lua markers. "
                    "Accepts one resource directory or a directory containing many resources.")
    parser.add_argument("path", help="Resource directory, or directory containing multiple resources")
    parser.add_argument("--json-only", action="store_true", help="Print only JSON (no human-readable text)")
    args = parser.parse_args(argv)

    root = Path(args.path)
    if not root.exists():
        print(json.dumps({"error": f"path not found: {root}"}, ensure_ascii=False, indent=2))
        return 2

    resources = find_resources(root)
    results = [scan_resource(r, root) for r in resources]
    overall_conflict = any(r["strong_conflict"] for r in results)
    overall_unknown = all(r["framework"] == "unknown" for r in results)
    payload = {
        "input": str(root),
        "resources": [{k: v for k, v in r.items()} for r in results],
        "strong_conflict": overall_conflict,
        "unknown": overall_unknown,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))

    if not args.json_only:
        print("\n--- human-readable summary ---")
        for r in results:
            scores = r["scores"]
            label = FRAMEWORK_NAMES.get(r["winner"], "UNKNOWN") if r["winner"] else "UNKNOWN"
            print(f"Resource: {r['resource']}  ({r['lua_files_scanned']} lua files)")
            print(f"  Scores: QBX={scores['qbx']}  ESX={scores['esx']}  QBCore={scores['qbcore']}")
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
    return 1 if overall_conflict else 0


if __name__ == "__main__":
    sys.exit(main())
