#!/usr/bin/env python3
"""Check root-level files against the shared AI file-placement policy."""

from __future__ import annotations

import fnmatch
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXACT_FILES = {
    "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".mcp.json",
    "package.json", "package-lock.json", "npm-shrinkwrap.json",
    "pnpm-lock.yaml", "yarn.lock", "bun.lock", "bun.lockb",
    "go.mod", "pyproject.toml", "tsconfig.json", "index.html",
    "Dockerfile", "docker-compose.yml", "docker-compose.yaml",
    "compose.yml", "compose.yaml", "Makefile", ".gitignore",
    "README.md", "LICENSE", "LICENSE.md", "LICENSE.txt",
}
EXACT_DIRS = {
    ".ai", ".claude", ".agents", ".agent", ".codex", ".cursor", ".github",
}
ROOT_CONFIG_PATTERNS = (
    "vite.config.*", "next.config.*", "eslint.config.*", ".eslintrc*",
    "docker-compose.*", "docker-compose-*", "LICENSE.*", ".env*",
)
BUILD_DIRS = {"dist", "coverage"}


def is_allowed(path: Path) -> bool:
    name = path.name
    if name in EXACT_FILES or name in EXACT_DIRS:
        return True
    if name in BUILD_DIRS:
        return False
    return any(fnmatch.fnmatchcase(name, pattern) for pattern in ROOT_CONFIG_PATTERNS)


def suggest(path: Path) -> str:
    name = path.name
    suffix = path.suffix.lower()
    lower = name.lower()

    if lower in {"dist", "coverage"}:
        return f"build/{lower}/"
    if suffix == ".md":
        if any(word in lower for word in ("readme", "overview", "intro", "scope", "goal")):
            return "docs/01-tong-quan/"
        if any(word in lower for word in ("api", "database", "db", "architecture", "security")):
            return "docs/02-ky-thuat/"
        if any(word in lower for word in ("prd", "spec", "story", "product")):
            return "docs/03-san-pham/"
        if any(word in lower for word in ("deploy", "runbook", "backup", "release", "incident")):
            return "docs/04-van-hanh/"
        if any(word in lower for word in ("template", "checklist", "sample")):
            return "docs/05-mau/"
        if any(word in lower for word in ("ui", "ux", "design", "diagram", "flow")):
            return "docs/06-design/"
        return "docs/99-ghi-chu/"
    if suffix in {".html", ".htm"}:
        return "docs/06-design/ (hoac nhom docs phu hop)"
    if suffix in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".mp4", ".webm", ".mov"}:
        return "assets/"
    if suffix in {".json", ".csv", ".xml"}:
        return "data/<nguon>/"
    if suffix in {".py", ".js", ".ts", ".ps1", ".sh", ".bat", ".cmd"}:
        return "scripts/ (neu la script tien ich chay mot lan)"
    if suffix in {".log"} or "log" in lower:
        return "build/logs/"
    if any(word in lower for word in ("download", "export", "archive", "backup")):
        return "downloads/ hoac tmp/ (xac dinh theo muc dich)"
    return "tmp/ (tam thoi; can xem lai noi dung truoc khi di chuyen)"


def main() -> int:
    if not ROOT.is_dir():
        print(f"ERROR: project root not found: {ROOT}", file=sys.stderr)
        return 2

    misplaced = []
    for entry in sorted(ROOT.iterdir(), key=lambda item: item.name.casefold()):
        if entry.is_file() and not is_allowed(entry):
            misplaced.append(entry)
        elif entry.is_dir() and entry.name in BUILD_DIRS:
            misplaced.append(entry)

    if not misplaced:
        print("PASS: no misplaced root-level files or build directories found.")
        return 0

    print("FAIL: found root-level items outside the approved exceptions:")
    print("Review .ai/rules/docs-placement.md and .ai/rules/asset-placement.md.")
    for path in misplaced:
        kind = "directory" if path.is_dir() else "file"
        print(f"- {kind}: {path.name} -> suggested destination: {suggest(path)}")
    print("No files were moved, renamed, or deleted.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
