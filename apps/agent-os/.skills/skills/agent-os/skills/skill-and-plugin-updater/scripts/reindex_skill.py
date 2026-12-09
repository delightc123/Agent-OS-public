#!/usr/bin/env python3
"""
Reindex a single skill or plugin in skills_and_plugins_index.json.
Delegates to generate_index.py to ensure both JSON and Markdown indexes stay synchronized.

Usage:
    python reindex_skill.py [path]
"""

import sys
from pathlib import Path

_SCRIPT_DIR = Path(__file__).resolve().parent
_FINDER_SCRIPT = _SCRIPT_DIR.parents[1] / "skill-and-plugin-finder" / "scripts" / "generate_index.py"

if _FINDER_SCRIPT.exists():
    import importlib.util
    spec = importlib.util.spec_from_file_location("generate_index", str(_FINDER_SCRIPT))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    gen.main()
else:
    print(f"[ERROR] Could not find generate_index.py at {_FINDER_SCRIPT}")
    sys.exit(1)