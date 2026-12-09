#!/usr/bin/env python3
"""
Update Agent - Audits and updates subagent definitions in .agents/agents/.

Usage:
    update_agent.py <Agent_Name> [--add-tool "<tool>"] [--validate]
"""

import argparse
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Agent Name:",
    "**Persona:**",
    "**Operational Constraints:**",
    "**Responsibility:**",
    "**Skills:**",
    "**Role:**",
    "**Steps:**",
    "**Tasks:**",
    "**Requirements:**",
    "**Behavioral Guidelines:**",
    "**Few-Shot Examples:**",
    "**Output Protocol:**",
    "**Tone:**",
    "**Ensures Consistency & Task Alignment:**",
    "**Tools:**",
]


def get_workspace_root() -> Path:
    p = Path(__file__).resolve()
    for parent in p.parents:
        if (parent / ".agents").exists() and (parent / ".skills").exists():
            return parent
    return Path(".").resolve()


def find_agent_file(agents_dir: Path, name: str) -> Path | None:
    clean_name = name.replace(".md", "").lower()
    for f in agents_dir.rglob("*.md"):
        if f.stem.lower() == clean_name or f.stem.lower() == clean_name.replace(" ", "_"):
            return f
    return None


def main():
    parser = argparse.ArgumentParser(description="Audit or update an Agent OS subagent persona.")
    parser.add_argument("name", help="Agent name or filename (e.g. Frontend or Backend)")
    parser.add_argument("--add-tool", action="append", default=[], help="Tool to append to the agent's **Tools:** section")
    parser.add_argument("--validate", action="store_true", help="Audit the agent against the 15-section standard")
    args = parser.parse_args()

    workspace_root = get_workspace_root()
    agents_dir = workspace_root / ".agents" / "agents"

    agent_path = find_agent_file(agents_dir, args.name)
    if not agent_path:
        agent_path = find_agent_file(workspace_root / ".agents", args.name)

    if not agent_path:
        print(f"[ERROR] Could not find agent matching '{args.name}' in {agents_dir}")
        sys.exit(1)

    print(f"[OK] Found agent: {agent_path}")
    content = agent_path.read_text(encoding="utf-8")

    # Validate sections
    missing = [sec for sec in REQUIRED_SECTIONS if sec not in content]
    if missing:
        print(f"[WARN] Agent is missing {len(missing)} standard section(s):")
        for m in missing:
            print(f"  - {m}")
    else:
        print("[OK] Agent adheres to all 15 standard schema sections.")

    # Add tools if specified
    if args.add_tool:
        if "**Tools:**" in content:
            tools_block = "\n".join(f"* {t}" for t in args.add_tool)
            content = content.replace("**Tools:**", f"**Tools:**\n{tools_block}")
            agent_path.write_text(content, encoding="utf-8")
            print(f"[OK] Appended {len(args.add_tool)} tool(s) to {agent_path.name}")
        else:
            print("[WARN] Could not find **Tools:** header in file to append tools.")

    # Reindex
    try:
        gen_script = (
            Path(__file__).resolve().parents[2]
            / "skill-and-plugin-finder"
            / "scripts"
            / "generate_index.py"
        )
        if gen_script.exists():
            import subprocess
            subprocess.run([sys.executable, str(gen_script)], capture_output=True, text=True)
            print("[OK] Registry index updated")
    except Exception as e:
        print(f"[WARN] Could not update index: {e}")


if __name__ == "__main__":
    main()
