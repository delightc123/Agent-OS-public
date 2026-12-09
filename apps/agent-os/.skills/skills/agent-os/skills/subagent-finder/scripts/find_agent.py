#!/usr/bin/env python3
"""
Find Agent - Searches for subagents in Agent OS by role, skills, domain, or persona.

Usage:
    find_agent.py <query> [--domain "<Domain>"]
"""

import argparse
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path

# Resolve search_index.py relative to agent-os/skills/
_SCRIPT_DIR = Path(__file__).resolve().parent
_FINDER_SCRIPT = _SCRIPT_DIR.parents[1] / "skill-and-plugin-finder" / "scripts" / "search_index.py"

if _FINDER_SCRIPT.exists():
    import importlib.util
    spec = importlib.util.spec_from_file_location("search_index", str(_FINDER_SCRIPT))
    si = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(si)

    def main():
        parser = argparse.ArgumentParser(description="Find an agent in Agent OS.")
        parser.add_argument("query", nargs="*", help="Agent keywords, role, or skill")
        parser.add_argument("--domain", default="", help="Filter by domain folder")
        args = parser.parse_args()

        query_str = " ".join(args.query).strip()
        results = si.search_index(query_str, filter_type="agent")

        if args.domain:
            results = [r for r in results if args.domain.lower() in r[2].get("category", "").lower()]

        if not results:
            print(f"No agents found matching '{query_str}'" + (f" in domain '{args.domain}'" if args.domain else ""))
            return

        print(f"\nFound {len(results)} matching agent(s):\n")
        for _, _, agent in results[:10]:
            name = agent.get("title") or agent.get("name")
            cat = agent.get("category", "General")
            role = agent.get("role", "")
            path = agent.get("path", "")
            persona = agent.get("persona", "")

            print(f"  ● {name} [{cat}]")
            if role:
                print(f"    Role: {role}")
            if persona:
                print(f"    Persona: {persona[:130]}...")
            print(f"    File: {path}\n")

    if __name__ == "__main__":
        main()
else:
    print(f"[ERROR] search_index.py not found at {_FINDER_SCRIPT}")
