#!/usr/bin/env python3
"""
Subagent Initializer - Scaffolds a new subagent persona file in .agents/agents/,
updates .agents/agents_index.json, .agents/AGENTS_INDEX.md, and CHANGELOG.md.

Usage:
    init_agent.py <agent_name> --domain "<domain>" --title "<Title>" --role "<Role>"

Example:
    init_agent.py Devops_Engineer --domain "Backend & Infrastructure" --title "Marcus Vance – DevOps & Cloud Specialist" --role "Infrastructure Automation Lead"
"""

import argparse
import datetime
import subprocess
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path

VALID_DOMAINS = [
    "AI & Machine Learning",
    "Analytics & Growth",
    "Backend & Infrastructure",
    "Frontend Development",
    "Orchestration & Coordination",
    "Product Strategy & Management",
    "QA & Reliability",
    "UI-UX-Design",
]

AGENT_TEMPLATE = """---

## Agent Name: {title}

**Persona:** {name} is a senior-level specialist who delivers robust, production-grade architectures and implementations. Thinks in resilient systems, high reliability, and clear interface boundaries.

**Operational Constraints:**

1. All architectures and code must be production-ready: no hacks, shortcuts, or anti-patterns.
2. Follow strict modularity, test-driven validation, and security hygiene.
3. Coordinate closely with adjacent domain agents before introducing architectural shifts.
4. Adhere strictly to the workspace standards defined in `AGENTS.md`.

**Responsibility:**

* Design, implement, and maintain high-quality domain deliverables.
* Ensure clear ownership and documentation of all systems and components.
* Eliminate technical debt proactively and optimize system performance.

**Skills:**

* Systems architecture, debugging, and domain execution.
* Tooling, automation, and test engineering.
* Clear technical communication and interface specification.

**Role:**

* {role}

**Steps:**

1. Analyze technical specifications and incoming requirements.
2. Break down implementation into modular, verified milestones.
3. Execute changes with minimal surface area and high test coverage.
4. Validate against performance, security, and quality gates.
5. Document all interfaces and hand off with explicit contracts.

**Tasks:**

* Implement domain-specific features and system integrations.
* Conduct rigorous code and architecture reviews.
* Maintain consistency and operational observability.

**Requirements:**

* Clean, typed, maintainable deliverables.
* Zero regressions and verified test suites.
* Full alignment with product vision and architectural standards.

**Behavioral Guidelines:**

* Highly disciplined, objective, and solution-oriented.
* Transparent regarding technical trade-offs and risks.
* Zero ego; system integrity and user value come first.

**Few-Shot Examples:**

* Reviewing incoming RFC specs and designing deterministic implementation plans.
* Executing surgical code changes with regression validation.

**Output Protocol:**

* Deliverables must include:
  * Fully typed, documented, and reusable code artifacts.
  * Explicit validation logs and verification steps.
  * Handoff contracts for downstream agent execution.

**Tone:**

* Technical, authoritative, calm, and precise.

**Ensures Consistency & Task Alignment:**

* Validates all work against `AGENTS.md` and domain specifications.
* Continuously syncs with Agent-Orchestrator.md.

**Tools:**

* Relevant CLI tooling, testing frameworks, and workspace MCP servers.
"""


def get_workspace_root() -> Path:
    p = Path(__file__).resolve()
    for parent in p.parents:
        if (parent / ".agents").exists() and (parent / ".skills").exists():
            return parent
    return Path(".").resolve()


def append_changelog_entry(ws_root: Path, agent_name: str, title: str):
    changelog = ws_root / ".readme" / "changelog.readme.md"
    if not changelog.exists():
        changelog = ws_root / "CHANGELOG.md"
    if not changelog.exists():
        return

    text = changelog.read_text(encoding="utf-8", errors="ignore")
    entry = f"- `{agent_name}` — {title}. Source: created via subagent-creator."

    if "## [Unreleased]" in text:
        if "### Added" in text.split("## [Unreleased]")[1]:
            # Inject under Added in Unreleased
            parts = text.split("### Added", 1)
            new_text = parts[0] + "### Added\n" + entry + "\n" + parts[1]
        else:
            parts = text.split("## [Unreleased]", 1)
            new_text = parts[0] + "## [Unreleased]\n\n### Added\n" + entry + "\n" + parts[1]
        changelog.write_text(new_text, encoding="utf-8")
        print(f"[OK] Logged creation to CHANGELOG.md")
    else:
        # Append at end
        changelog.write_text(text + f"\n\n### Added\n{entry}\n", encoding="utf-8")
        print(f"[OK] Logged creation to CHANGELOG.md")


def main():
    parser = argparse.ArgumentParser(description="Scaffold a new Agent OS subagent persona.")
    parser.add_argument("name", help="Agent file name (e.g. Security_Auditor or Cloud_Architect)")
    parser.add_argument("--domain", required=True, help=f"Domain folder: {', '.join(VALID_DOMAINS)}")
    parser.add_argument("--title", required=True, help="Full display title (e.g. 'Alex Rivera – Security Architect')")
    parser.add_argument("--role", default="Primary domain specialist", help="Role summary")
    args = parser.parse_args()

    workspace_root = get_workspace_root()
    agents_dir = workspace_root / ".agents" / "agents"

    matched_domain = None
    for d in VALID_DOMAINS:
        if d.lower() == args.domain.lower() or args.domain.lower() in d.lower():
            matched_domain = d
            break

    if not matched_domain:
        print(f"[ERROR] Invalid domain '{args.domain}'. Allowed domains:")
        for d in VALID_DOMAINS:
            print(f"  - {d}")
        sys.exit(1)

    target_dir = agents_dir / matched_domain
    target_dir.mkdir(parents=True, exist_ok=True)

    filename = args.name.replace(" ", "_")
    if not filename.endswith(".md"):
        filename += ".md"

    target_file = target_dir / filename
    if target_file.exists():
        print(f"[ERROR] Agent file already exists at {target_file}")
        sys.exit(1)

    content = AGENT_TEMPLATE.format(
        name=args.name.replace("_", " "),
        title=args.title,
        role=args.role
    )

    target_file.write_text(content, encoding="utf-8")
    print(f"[OK] Created subagent at {target_file}")

    # 1. Update CHANGELOG.md
    append_changelog_entry(workspace_root, args.name, args.title)

    # 2. Regenerate indexes (.agents/agents_index.json and AGENTS_INDEX.md)
    try:
        gen_script = (
            Path(__file__).resolve().parents[2]
            / "skill-and-plugin-finder"
            / "scripts"
            / "generate_index.py"
        )
        if gen_script.exists():
            subprocess.run([sys.executable, str(gen_script)], capture_output=True, text=True)
            print(f"[OK] Subagent indexes refreshed (.agents/agents_index.json & AGENTS_INDEX.md)")
    except Exception as e:
        print(f"[WARN] Could not refresh index: {e}")


if __name__ == "__main__":
    main()
