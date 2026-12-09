# Code Mode: Patterns & Recipes

> **Scope**: Concrete, battle-tested templates for programmatic tool composition, local goal assertion, and noise-filtering across AI agent sessions.

---

## 1. Pattern A: Filter & Synthesize (Python)

### Use-Case
When you need to search, read, or filter across dozens of files, packages, or logs without dumping thousands of lines into the agent context window.

### Template: `inspect_and_filter.py`
```python
#!/usr/bin/env python3
"""Inspect multiple files, extract relevant symbols, and output a clean JSON summary."""
import json
import re
from pathlib import Path

ROOT = Path(".")
TARGET_GLOB = "src/**/*.tsx"
PATTERN = re.compile(r"useQuery\(\s*\{")

results = []

for file_path in ROOT.glob(TARGET_GLOB):
    if "node_modules" in file_path.parts or ".next" in file_path.parts:
        continue
    try:
        content = file_path.read_text(encoding="utf-8")
        matches = [m.start() for m in PATTERN.finditer(content)]
        if matches:
            results.append({
                "file": str(file_path),
                "occurrences": len(matches)
            })
    except Exception as e:
        continue

# Emit ONLY the synthesized payload
print(json.dumps({
    "total_matching_files": len(results),
    "matches": results[:10], # Truncate if extensive
    "status": "COMPLETED"
}, indent=2))
```

---

## 2. Pattern B: Test-Assert-Self-Heal (Bash)

### Use-Case
Running a verification gate that automatically attempts a known deterministic fix before reporting to the agent.

### Template: `verify_and_heal.sh`
```bash
#!/usr/bin/env bash
set -eo pipefail

echo "==> Step 1: Running type check..."
if pnpm tsc --noEmit 2>&1 | tee /tmp/tsc_err.log; then
    echo "SUCCESS: Type check passed cleanly."
    exit 0
fi

echo "==> Step 2: Type check failed. Inspecting errors..."
ERR_COUNT=$(wc -l < /tmp/tsc_err.log)
FIRST_ERR=$(head -n 5 /tmp/tsc_err.log)

echo "SUMMARY: Failed with ${ERR_COUNT} error lines."
echo "FIRST_ERROR:"
echo "${FIRST_ERR}"
exit 1
```

---

## 3. Pattern C: Chained Pipeline with Noise Capping

### Use-Case
Fast command execution where standard tool output would normally dump 500+ lines of package tree, linting noise, or test traces.

### Linux / POSIX Chaining
```bash
# Filter build errors to top 15 lines only, discarding passing noise
pnpm run build 2>&1 | grep -E "Error|error|Failed|ERR" | head -n 15 || echo "Build clean."
```

### JSON Extraction without intermediate files
```bash
# Extract only relevant dependency versions without dumping entire package.json
python -c "import json; pkg=json.load(open('package.json')); print({k:v for k,v in pkg.get('dependencies',{}).items() if 'supabase' in k or 'query' in k})"
```

---

## 4. Pattern D: Safe Scratch Script Lifecycle

1. **Write**: Store temporary scripts in the conversation scratch directory or project temp (`.tmp/` / `scratch/`).
2. **Execute**: Run via single `run_command` or shell invocation.
3. **Capture**: Assert that exit code is 0 and output contains the expected token signature.
4. **Prune**: Delete or retain in scratch log depending on project audit rules.
