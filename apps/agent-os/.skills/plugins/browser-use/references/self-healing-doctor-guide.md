# Self-Healing Doctor Guide

> **Core Philosophy**: Autonomous agent workflows must never crash or freeze due to missing dependencies, unseeded browser binaries, or environment drift. The `doctor.py` bootstrap engine provides a 100% self-healing runtime check that runs in **<15ms** when cached.

---

## 1. How Doctor Works

```mermaid
sequenceDiagram
    autonumber
    actor CLI as bin/browser-use
    participant Doc as doctor.py
    participant Cache as .cache/doctor.ready
    participant Env as Host / Venv Environment

    CLI->>Doc: run with --quiet
    Doc->>Cache: Read mtime & validity (<24 hours)
    alt Cache Valid
        Cache-->>Doc: Valid
        Doc-->>CLI: Exit 0 (<15ms)
    else Cache Invalid or Missing
        Doc->>Env: Check Python 3.12 & uv package manager
        Doc->>Env: Verify isolated venv at ~/.cache/agents-os/browser-use-venv
        Doc->>Env: Launch test Playwright Chromium instance
        alt Missing Chromium Binary
            Doc->>Env: Execute playwright install chromium
        end
        Doc->>Cache: Write updated ready timestamp
        Doc-->>CLI: Exit 0 (Setup verified & healed)
    end
```

---

## 2. Invariants & Guardrails

1. **Zero System Python Pollution**:
   - Never installs into `/usr/bin/python3.14` or system directories.
   - Leverages `uv` to maintain an isolated virtual environment at `~/.cache/agents-os/browser-use-venv/`.
2. **Sub-15ms Cached Invocations**:
   - Fast filesystem `stat` check ensures agents don't suffer a multi-second startup delay on repeated invocations.
3. **Automatic Binary Drift Healing**:
   - Tests `playwright.chromium.launch()` directly in Python. If a mismatch exists between Python package versions and installed browser revisions, the doctor auto-downloads the exact matching build.

---

## 3. Manual Health Check & Repair Commands

To manually force a full repair and health audit:

```bash
# Force full re-verification of all engines and browsers
python3 doctor.py --force

# Run quiet check (used by CLI wrappers)
python3 doctor.py --quiet

# Return JSON report for programmatic consumption
python3 doctor.py --json
```
