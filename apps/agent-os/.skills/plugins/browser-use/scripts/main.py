#!/usr/bin/env python3
"""
main.py - Primary CLI & execution entrypoint referenced by plugin.json.
Delegates to cli.py with pre-flight doctor check.
"""

import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_ROOT))

from cli import main

if __name__ == "__main__":
    main()
