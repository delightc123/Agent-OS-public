---
name: code-mode
description: "Programmatic tool composition, scratch scripting, local goal assertion, and token-efficient batch execution. Use when an agent needs to execute multi-step inspections, batch refactors, noisy test/lint loops, or complex data filtering without burning context tokens on conversational tool ping-pong. Triggers include 'code mode', 'programmatic execution', 'batch commands', 'script orchestration', 'reduce context bloat', 'token-efficient execution', 'self-heal loop'."
---

# Code Mode & Programmatic Tool Execution

> **Focus**: Orchestrate complex, multi-step operations using local programmatic scripts (Python, Bash, or Node) that enforce goal assertions and self-healing locally, returning only a compact, high-signal summary to the agent context.

---

## 1. Overview & Mechanical Reality

Standard LLM tool calling operates in a conversational ping-pong loop: each tool invocation emits raw, noisy payloads directly into the prompt history. Across 5–10 steps, this burns tens of thousands of tokens and causes severe context degradation.

**Code Mode** shifts the agent from a chatty tool caller to a **programmatic orchestrator**:
- The agent drafts a self-contained scratch script or chained pipeline.
- The script executes multi-step logic, file traversals, and test assertions locally.
- Intermediate logs, stack traces, and noise are suppressed within the script runtime.
- Only the synthesized delta (e.g. clean JSON or 3–5 line diagnostic) is returned to the model.

```mermaid
flowchart TD
    subgraph Traditional["Conversational Ping-Pong (Context Exhaustion)"]
        T1["LLM Context"] -->|"Call 1"| O1["Tool Output (Raw 4KB)"]
        O1 -->|"Feed into Context"| T2["LLM Context (Larger)"]
        T2 -->|"Call 2"| O2["Tool Output (Raw 15KB)"]
        O2 -->|"Feed into Context"| T3["LLM Context (Saturated)"]
    end

    subgraph CodeMode["Code Mode (Programmatic Orchestration)"]
        C1["LLM Context"] -->|"1 Prompt: Draft Script"| S1["Local Scratch Script"]
        S1 -->|"Loop 1..N"| E1["Local Environment"]
        E1 -->|"Assert & Self-Heal"| S1
        S1 -->|"Synthesized Result (< 20 lines)"| C2["LLM Context (Clean & Sharp)"]
    end
```

---

## 2. When to Activate Code Mode

Activate this skill when any of the following apply:

| Scenario | Indicator / Trigger | Why Use Code Mode |
| :--- | :--- | :--- |
| **Multi-File Search & Filtering** | Searching across > 5 files where full content is not needed | Filter with regex in a Python one-liner; return only matches and line numbers. |
| **Noisy Test or Lint Runs** | Running compiler or test suites that output 200+ lines | Pipe through error filters (`head`, `grep`, or `scripts/runner.py`) to capture only failures. |
| **Batch Code Modifications** | Renaming imports or modifying patterns across multiple components | Perform batch AST or regex replace via script; assert syntax before committing. |
| **Iterative Test-and-Fix Loops** | "Run test, if failed apply fix, re-test" | Wrap in a shell loop (`test || fix && retest`) so recovery happens within 1 turn. |
| **Data Parsing & Aggregation** | Reading large JSON, lockfiles, or API payloads | Extract specific keys in Python/Node instead of reading 5,000-line JSON files into context. |

> [!TIP]
> **Single-file surgical edits do NOT need Code Mode.** If you know the exact file path and lines to change, use direct file read and edit tools. Use Code Mode when operations require loops, filtering, or batching.

---

## 3. Core Execution Workflow

```mermaid
sequenceDiagram
    participant Agent as AI Agent (Orchestrator)
    participant Scratch as Scratch Script / Pipeline
    participant OS as Workspace Runtime

    Agent->>Scratch: Write script (Python/Bash) with Assertions & Max-Output Cap
    Agent->>OS: Execute script via single run_command
    OS->>Scratch: Run steps locally, filter logs, test condition
    alt Goal Passed
        Scratch-->>Agent: {"status": "SUCCESS", "delta": "All 12 imports updated."}
    else Goal Failed & Self-Heal Triggered
        Scratch->>OS: Run internal fallback remedy
        Scratch-->>Agent: {"status": "RECOVERED", "action": "Applied fallback patch."}
    end
```

### Step 1 — Formulate the Goal & Invariants
Define the exact success criteria before generating code:
- What is the expected final state? (e.g. exit code 0, 0 TypeScript errors, specific string present).
- What is the maximum acceptable output length? (Default: ≤ 25 lines).

### Step 2 — Draft the Programmatic Wrapper
Choose the runtime that best suits the operation:
- **Bash**: Best for command chaining, build runners, and Unix pipe filtering.
- **Python**: Best for AST parsing, regex searches across directory trees, and structured JSON output.
- **Node**: Best for workspace-specific TypeScript imports and AST tools.

### Step 3 — Enforce Local Goal Assertion & Noise Capping
Ensure the script:
1. Catches non-zero exit codes.
2. Formats output as structured, concise JSON or bullet points.
3. Suppresses verbose stdout when passing (e.g. `2>&1 | grep -i error || true`).

### Step 4 — Run via the Standard Command Runner
Execute the script in a single shot. Use the bundled runner utility when helpful:
```bash
python ".skills/skills/code-mode/scripts/runner.py" "pnpm run build" --max-lines 20
```

---

## 4. Anti-Patterns & Failure Handling

> [!WARNING]
> **Do not write infinite loops in self-heal scripts.** Always cap retries to a maximum of 2 iterations inside the script. If the assertion fails after 2 attempts, terminate and return the diagnostic payload to the agent.

| Prohibited Anti-Pattern | Reason | Approved Standard |
| :--- | :--- | :--- |
| Sequential `run_command` spam (5+ calls) | Saturates LLM context with intermediate logs | Batch into a single scratch script or pipeline |
| Uncapped raw dumps (`cat`, `find .`) | Burns thousands of tokens on unparsed text | Cap with `head -n 25`, `jq`, or Python slices |
| Over-scripting 1-line file edits | Adds unnecessary script creation latency | Use native file edit tools for single known edits |
| Swallowing errors silently | Leaves the agent blind to failure | Output explicit JSON error status with line numbers |

---

## 5. Reference Documentation

For concrete code templates and architectural justifications:
- [Patterns & Recipes](references/patterns-and-recipes.md): Ready-to-use Python, Bash, and Node batching templates.
- [Token Economy & Context Protection](references/token-economy.md): Mathematical breakdown and decision matrices.
