#!/usr/bin/env python3
"""Validate Agent Skills manifests in this repository."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
MAX_SKILL_BYTES = 46_080


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter opening delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing YAML frontmatter closing delimiter")
    fields = {}
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if match:
            value = match.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
                value = value[1:-1]
            fields[match.group(1)] = value
    return fields


def main():
    failures = []
    manifests = sorted(SKILLS_DIR.glob("*/SKILL.md")) if SKILLS_DIR.exists() else []
    if not manifests:
        failures.append("No .agents/skills/*/SKILL.md files found.")

    seen = set()
    for path in manifests:
        relative = path.relative_to(ROOT)
        try:
            content = path.read_text(encoding="utf-8")
            metadata = parse_frontmatter(content)
        except (OSError, UnicodeError, ValueError) as exc:
            failures.append(f"{relative}: {exc}")
            continue

        name = metadata.get("name", "")
        description = metadata.get("description", "")
        expected = path.parent.name
        if not name:
            failures.append(f"{relative}: missing name")
        elif name != expected:
            failures.append(f"{relative}: name '{name}' does not match folder '{expected}'")
        if name in seen:
            failures.append(f"{relative}: duplicate skill name '{name}'")
        seen.add(name)
        if not description:
            failures.append(f"{relative}: missing description")
        elif len(description) > 1024:
            failures.append(f"{relative}: description exceeds 1024 characters")
        if path.stat().st_size > MAX_SKILL_BYTES:
            failures.append(f"{relative}: SKILL.md exceeds {MAX_SKILL_BYTES} bytes")

    if failures:
        print("Skill validation failed:")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print(f"Validated {len(manifests)} skill manifest(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
