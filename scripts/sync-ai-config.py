#!/usr/bin/env python3
"""Generate thin AI-tool adapters from the canonical .ai/ policy files."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AI = ROOT / ".ai"
RULES = AI / "rules"
WORKFLOW = AI / "workflows" / "clean-root.md"
START = "<!-- BEGIN AUTO-GENERATED FROM .ai/ — DO NOT EDIT -->"
END = "<!-- END AUTO-GENERATED FROM .ai/ -->"
HEADER = "<!-- AUTO-GENERATED FROM .ai/; DO NOT EDIT BY HAND. Edit .ai/ and rerun scripts/sync-ai-config.py. -->\n"


def read_source(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Required canonical source is missing: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8").rstrip() + "\n"


def upsert_section(path: Path, title: str, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    current = path.read_text(encoding="utf-8") if path.exists() else ""
    block = f"{START}\n# {title}\n\n{HEADER}{body.rstrip()}\n{END}"
    if START in current and END in current:
        before = current.split(START, 1)[0].rstrip()
        after = current.split(END, 1)[1].lstrip("\n")
        updated = (before + "\n\n" if before else "") + block
        if after:
            updated += "\n\n" + after
    else:
        updated = current.rstrip()
        updated = (updated + "\n\n" if updated else "") + block + "\n"
    path.write_text(updated, encoding="utf-8")


def write_generated(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEADER + content.rstrip() + "\n", encoding="utf-8")


def copy_rules(destination: Path, flat: bool = False) -> list[Path]:
    written = []
    for source in sorted(RULES.glob("*.md")):
        target = destination / source.name
        write_generated(target, source.read_text(encoding="utf-8"))
        written.append(target)
    return written


def detect_tools() -> list[str]:
    detected = []
    if (ROOT / ".claude").exists() or (ROOT / "CLAUDE.md").exists():
        detected.append("claude")
    if (ROOT / ".agents").exists() or (ROOT / "GEMINI.md").exists():
        detected.append("gemini")
    if (ROOT / ".cursor").exists():
        detected.append("cursor")
    if (ROOT / ".github").is_dir() or (ROOT / ".github" / "copilot-instructions.md").exists():
        detected.append("copilot")
    if (ROOT / "AGENTS.md").exists():
        detected.append("codex")
    return detected


def sync_claude() -> list[Path]:
    rules = read_source(RULES / "docs-placement.md") + "\n" + read_source(RULES / "asset-placement.md")
    workflow = read_source(WORKFLOW)
    upsert_section(ROOT / "CLAUDE.md", "Shared project rules", "Read and follow the canonical rules in `.ai/rules/`.\n\n" + rules)
    written = copy_rules(ROOT / ".claude" / "rules" / "docs")
    command = ROOT / ".claude" / "commands" / "clean-root.md"
    write_generated(command, workflow)
    return [ROOT / "CLAUDE.md", *written, command]


def sync_gemini_antigravity() -> list[Path]:
    rules = read_source(RULES / "docs-placement.md") + "\n" + read_source(RULES / "asset-placement.md")
    workflow = read_source(WORKFLOW)
    upsert_section(ROOT / "GEMINI.md", "Shared project rules", "Read and follow the canonical rules in `.ai/rules/`.\n\n" + rules)
    written = copy_rules(ROOT / ".agents" / "rules")
    skill = ROOT / ".agents" / "skills" / "clean-root" / "SKILL.md"
    write_generated(skill, "# Clean root workflow\n\n" + workflow)
    return [ROOT / "GEMINI.md", *written, skill]


def sync_cursor() -> list[Path]:
    content = """---
description: Shared file placement policy. Follow canonical rules in .ai/rules/.
globs: ["**/*"]
alwaysApply: true
---

# Shared AI file governance

<!-- AUTO-GENERATED FROM .ai/; DO NOT EDIT BY HAND. -->
The canonical policy lives in `.ai/rules/docs-placement.md` and `.ai/rules/asset-placement.md`.
Before creating or moving files, read both files. For root cleanup, follow `.ai/workflows/clean-root.md`.
Do not duplicate policy text here; update `.ai/` and run `python3 -I scripts/sync-ai-config.py --tool cursor`.
"""
    target = ROOT / ".cursor" / "rules" / "ai-file-governance.mdc"
    write_generated(target, content)
    return [target]


def sync_copilot() -> list[Path]:
    target = ROOT / ".github" / "copilot-instructions.md"
    body = """Read and follow the canonical file-placement policies in `.ai/rules/docs-placement.md` and `.ai/rules/asset-placement.md` before creating or moving files. Keep the repository root clean and update `docs/README.md` whenever a document is added. For cleanup, follow `.ai/workflows/clean-root.md`. The `.ai/` directory is the single source of truth; do not maintain separate policy copies."""
    upsert_section(target, "Shared AI file governance", body)
    return [target]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--tool",
        default="auto",
        help="Comma-separated: auto, claude, gemini, antigravity, cursor, copilot, codex, all",
    )
    args = parser.parse_args()

    if not (RULES / "docs-placement.md").is_file() or not (RULES / "asset-placement.md").is_file() or not WORKFLOW.is_file():
        print("ERROR: canonical .ai/ rules/workflow are incomplete.", file=sys.stderr)
        return 2

    requested = [item.strip().lower() for item in args.tool.split(",") if item.strip()]
    if requested == ["auto"]:
        selected = detect_tools()
    elif "all" in requested:
        selected = ["claude", "gemini", "cursor", "copilot", "codex"]
    else:
        aliases = {"antigravity": "gemini"}
        selected = list(dict.fromkeys(aliases.get(item, item) for item in requested))

    valid = {"claude", "gemini", "cursor", "copilot", "codex"}
    unknown = sorted(set(selected) - valid)
    if unknown:
        print("ERROR: unsupported tool(s): " + ", ".join(unknown), file=sys.stderr)
        return 2

    written: list[Path] = []
    for tool in selected:
        if tool == "claude":
            written.extend(sync_claude())
        elif tool == "gemini":
            written.extend(sync_gemini_antigravity())
        elif tool == "cursor":
            written.extend(sync_cursor())
        elif tool == "copilot":
            written.extend(sync_copilot())
        elif tool == "codex":
            agents = ROOT / "AGENTS.md"
            if not agents.is_file():
                print("WARNING: AGENTS.md is missing; create the root map before using Codex.", file=sys.stderr)

    if written:
        print("Generated/updated files:")
        for path in written:
            print(f"- {path.relative_to(ROOT).as_posix()}")
    else:
        print("No AI-tool adapters selected or detected; no files changed.")
    print("Canonical source: .ai/ — edit canonical files, never generated adapters.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
