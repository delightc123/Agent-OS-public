#!/usr/bin/env python3
"""
Search skills_and_plugins_index.json and agents_index.json by keyword.
Returns matching skills, plugins, and agents, sorted by relevance.

Usage:
    python search_index.py "pdf"
    python search_index.py "frontend"
    python search_index.py --type plugin "scraper"
    python search_index.py --type agent "payment"
"""

import argparse
import json
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path


def get_workspace_root() -> Path:
    p = Path(__file__).resolve()
    for parent in p.parents:
        if (parent / ".agents").exists() and (parent / ".skills").exists():
            return parent
    return Path(".").resolve()


def get_skills_root(ws: Path) -> Path:
    return ws / ".skills"


STOPWORDS = {
    "the", "and", "for", "from", "with", "that", "this", "when", "what",
    "have", "has", "will", "would", "could", "should", "into", "with",
    "not", "are", "but", "can", "use", "using", "used", "does", "doesnt",
    "your", "you", "all", "any", "each", "every", "about", "also", "skill",
    "plugin", "agent"
}


def load_data(ws: Path, skills_root: Path) -> tuple[list[dict], list[dict], list[dict]]:
    skills = []
    plugins = []
    agents = []

    skills_index_path = skills_root / "skills_and_plugins_index.json"
    if skills_index_path.exists():
        try:
            sdata = json.loads(skills_index_path.read_text(encoding="utf-8", errors="ignore"))
            skills = sdata.get("skills", [])
            plugins = sdata.get("plugins", [])
        except Exception:
            pass

    agents_index_path = ws / ".agents" / "agents_index.json"
    if agents_index_path.exists():
        try:
            adata = json.loads(agents_index_path.read_text(encoding="utf-8", errors="ignore"))
            agents = adata.get("agents", [])
        except Exception:
            pass

    return skills, plugins, agents


def score_entry(entry: dict, query_words: set[str]) -> float:
    name_words = set(entry.get("name", "").lower().replace("-", " ").replace("_", " ").split())
    desc_words = set(entry.get("description", "").lower().split())
    role_words = set(entry.get("role", "").lower().split())
    title_words = set(entry.get("title", "").lower().split())
    use_cases = entry.get("use_cases", [])
    use_case_words = set(" ".join(use_cases).split()) if isinstance(use_cases, list) else set()

    score = 0.0
    if name_words & query_words:
        score += 10.0
    if title_words & query_words:
        score += 8.0
    if role_words & query_words:
        score += 6.0
    if use_case_words & query_words:
        score += 4.0
    if desc_words & query_words:
        score += 3.0

    return score


def search_index(query: str, filter_type: str = "all") -> list[tuple[str, float, dict]]:
    ws = get_workspace_root()
    skills_root = get_skills_root(ws)
    skills, plugins, agents = load_data(ws, skills_root)

    query_words = set(
        w.strip("-") for w in query.lower().split() if len(w.strip("-")) >= 2
    ) - STOPWORDS

    items_to_search = []
    if filter_type in ("all", "skill"):
        items_to_search.extend([("skill", item) for item in skills])
    if filter_type in ("all", "plugin"):
        items_to_search.extend([("plugin", item) for item in plugins])
    if filter_type in ("all", "agent"):
        items_to_search.extend([("agent", item) for item in agents])

    if not query_words:
        return [(kind, 1.0, item) for kind, item in items_to_search]

    results = []
    for kind, item in items_to_search:
        score = score_entry(item, query_words)
        if score > 0:
            results.append((kind, score, item))

    results.sort(key=lambda x: x[1], reverse=True)
    return results


def main():
    parser = argparse.ArgumentParser(description="Search skills, plugins, and agents by keyword.")
    parser.add_argument("query", nargs="*", help="Search terms")
    parser.add_argument("--type", choices=["all", "skill", "plugin", "agent"], default="all", help="Filter by type")
    args = parser.parse_args()

    query = " ".join(args.query).strip()
    if not query:
        print("Usage: search_index.py <query> [--type all|skill|plugin|agent]")
        sys.exit(1)

    results = search_index(query, filter_type=args.type)
    if not results:
        print(f"No results found for: '{query}' (type={args.type})")
        return

    print(f"\nFound {len(results)} matches for '{query}':\n")
    for kind, score, item in results[:15]:
        name = item.get("display_name") or item.get("title") or item.get("name", "")
        desc = item.get("short_description") or item.get("description", "")
        path = item.get("path", "")
        category = item.get("category") or item.get("bundle", "")

        cat_str = f" [{category}]" if category else ""
        print(f"  [{kind.upper()}]{cat_str} {name}")
        if desc:
            print(f"    {desc[:120]}...")
        print(f"    Path: {path}")
        print()


if __name__ == "__main__":
    main()