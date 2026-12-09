#!/usr/bin/env python3
"""
Shared CHANGELOG utilities for skill-management scripts.
All skill create/update/install operations should call these to keep CHANGELOG.md in sync.
"""

from datetime import date
from pathlib import Path

def _resolve_changelog_path() -> Path:
    target = Path(".readme/changelog.readme.md")
    if target.exists():
        return target
    fallback = Path("CHANGELOG.md")
    if fallback.exists():
        return fallback
    if Path(".readme").is_dir():
        return target
    return fallback

CHANGELOG_PATH = _resolve_changelog_path()
_UNRELEASED_MARKER = "## [Unreleased]"


def append_changelog_entry(skill_name: str, change_type: str, description: str, source: str = "") -> None:
    """
    Append an entry to the [Unreleased] section of CHANGELOG.md.

    Args:
        skill_name: Name of the skill affected
        change_type: One of "Added", "Updated", "Removed"
        description: Brief description of the change
        source: Optional source (e.g., "installed from GitHub: owner/repo")
    """
    today = date.today().isoformat()

    entry_lines = []
    if change_type == "Added":
        entry_lines.append(f"- **{skill_name}** — {description}")
    elif change_type == "Updated":
        entry_lines.append(f"- **{skill_name}** — {description}")
    elif change_type == "Removed":
        entry_lines.append(f"- **{skill_name}** — {description}")
    else:
        entry_lines.append(f"- **{skill_name}** — {description}")

    if source:
        entry_lines[-1] += f" Source: {source}."

    entry_text = "\n".join(entry_lines) + "\n"

    if not CHANGELOG_PATH.exists():
        content = (
            "# Changelog\n\n"
            f"{_UNRELEASED_MARKER} - {today}\n\n"
            f"### {change_type}\n{entry_text}\n"
        )
        CHANGELOG_PATH.write_text(content, encoding="utf-8")
        print(f"[CHANGELOG] Created CHANGELOG.md with entry for '{skill_name}'")
        return

    content = CHANGELOG_PATH.read_text(encoding="utf-8")

    # If there's no [Unreleased] section, add one at the top after the header
    if _UNRELEASED_MARKER not in content:
        # Find first H2 (##) and insert before it
        lines = content.split("\n")
        insert_idx = 0
        for i, line in enumerate(lines):
            if line.startswith("## "):
                insert_idx = i
                break
        header = (
            f"{_UNRELEASED_MARKER} - {today}\n\n"
            f"### {change_type}\n{entry_text}\n\n"
        )
        lines.insert(insert_idx, header)
        content = "\n".join(lines)
    else:
        # Find the [Unreleased] section and inject after the header line
        lines = content.split("\n")
        unreleased_idx = None
        added_idx = None
        for i, line in enumerate(lines):
            if _UNRELEASED_MARKER in line and unreleased_idx is None:
                unreleased_idx = i
            elif unreleased_idx is not None and line.startswith("### ") and added_idx is None:
                # Check if it's the right subsection
                if "Added" in line or "Updated" in line or "Removed" in line:
                    added_idx = i
                    break

        if added_idx is not None:
            lines.insert(added_idx + 1, entry_text)
        elif unreleased_idx is not None:
            # No subsections yet — add "### Added" after unreleased header
            lines.insert(unreleased_idx + 1, f"### {change_type}\n{entry_text}")
        else:
            # Fallback: append at end
            content += f"\n{entry_text}"

        content = "\n".join(lines)

    CHANGELOG_PATH.write_text(content, encoding="utf-8")
    print(f"[CHANGELOG] Updated with entry for '{skill_name}'")
