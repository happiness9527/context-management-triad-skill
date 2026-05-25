#!/usr/bin/env python3
"""Basic repository checks for Context Management Triad."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = ROOT / "context-management-triad"

REQUIRED_FILES = [
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    ".gitignore",
    "docs/github-publish-guide.md",
    "context-management-triad/SKILL.md",
    "context-management-triad/agents/openai.yaml",
]

TEXT_SUFFIXES = {
    ".md",
    ".py",
    ".yaml",
    ".yml",
    ".txt",
    ".gitignore",
    ".svg",
}

RISK_PATTERNS = [
    re.compile(r"/Users/[A-Za-z0-9_.-]+/"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(api[_-]?key|access[_-]?token|secret)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
]


def fail(message: str) -> None:
    print(f"[FAIL] {message}")
    sys.exit(1)


def iter_text_files() -> list[Path]:
    paths: list[Path] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.is_file() and (path.suffix in TEXT_SUFFIXES or path.name == ".gitignore"):
            paths.append(path)
    return paths


def check_required_files() -> None:
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).is_file()]
    if missing:
        fail("Missing required files: " + ", ".join(missing))


def check_skill_frontmatter() -> None:
    skill_file = SKILL_DIR / "SKILL.md"
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    if "name: context-management-triad" not in text:
        fail("SKILL.md frontmatter must name the skill context-management-triad")
    if "description:" not in text:
        fail("SKILL.md frontmatter must include description")


def check_no_unfinished_markers() -> None:
    forbidden = ["[" + "TODO", "TODO" + ":", "place" + "holder"]
    for path in iter_text_files():
        text = path.read_text(encoding="utf-8")
        for token in forbidden:
            if token in text:
                fail(f"Found unfinished marker {token!r} in {path.relative_to(ROOT)}")


def check_privacy_patterns() -> None:
    for path in iter_text_files():
        text = path.read_text(encoding="utf-8")
        for pattern in RISK_PATTERNS:
            if pattern.search(text):
                fail(f"Potential private or secret value in {path.relative_to(ROOT)}")


def main() -> int:
    check_required_files()
    check_skill_frontmatter()
    check_no_unfinished_markers()
    check_privacy_patterns()
    print("[OK] Context Management Triad repository checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
