#!/usr/bin/env python3
"""
Install Agent - Imports an agent definition file into .agents/agents/<domain>/.

Usage:
    install_agent.py --source <path-or-url> --domain "<Domain>" [--name <Agent_Name>]
"""

import argparse
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import urllib.request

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


def get_workspace_root() -> Path:
    p = Path(__file__).resolve()
    for parent in p.parents:
        if (parent / ".agents").exists() and (parent / ".skills").exists():
            return parent
    return Path(".").resolve()


def main():
    parser = argparse.ArgumentParser(description="Install an external agent into Agent OS.")
    parser.add_argument("--source", required=True, help="Local file path or URL to markdown agent definition")
    parser.add_argument("--domain", required=True, help=f"Domain folder: {', '.join(VALID_DOMAINS)}")
    parser.add_argument("--name", default="", help="Override target filename (e.g. Docker_Specialist)")
    args = parser.parse_args()

    workspace_root = get_workspace_root()
    agents_dir = workspace_root / ".agents" / "agents"

    matched_domain = None
    for d in VALID_DOMAINS:
        if d.lower() == args.domain.lower() or args.domain.lower() in d.lower():
            matched_domain = d
            break

    if not matched_domain:
        print(f"[ERROR] Invalid domain '{args.domain}'")
        sys.exit(1)

    target_dir = agents_dir / matched_domain
    target_dir.mkdir(parents=True, exist_ok=True)

    # Fetch content
    if args.source.startswith("http://") or args.source.startswith("https://"):
        try:
            req = urllib.request.Request(args.source, headers={"User-Agent": "AgentOS-Installer"})
            with urllib.request.urlopen(req) as resp:
                content = resp.read().decode("utf-8")
            base_name = args.source.rstrip("/").split("/")[-1]
        except Exception as e:
            print(f"[ERROR] Failed to fetch agent from URL: {e}")
            sys.exit(1)
    else:
        src_path = Path(args.source)
        if not src_path.exists():
            print(f"[ERROR] Source file does not exist: {src_path}")
            sys.exit(1)
        content = src_path.read_text(encoding="utf-8", errors="ignore")
        base_name = src_path.name

    filename = args.name or base_name
    if not filename.endswith(".md"):
        filename += ".md"
    filename = filename.replace(" ", "_")

    dest_file = target_dir / filename
    dest_file.write_text(content, encoding="utf-8")
    print(f"[OK] Installed agent to {dest_file}")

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
