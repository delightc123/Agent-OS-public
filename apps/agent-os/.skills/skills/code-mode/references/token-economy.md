# Token Economy & Context Protection in Code Mode

> **Scope**: Mathematical justification, context degradation analysis, and heuristics for choosing when to use Code Mode vs. individual tools.

---

## 1. The Context Window Mathematics

### Conversational Tool Ping-Pong (Traditional)
For an operation requiring 5 sequential inspections or validations:
- Turn 1: 500 input + 100 output + 2,000 tool response = **2,600 tokens**
- Turn 2: 2,600 input + 100 output + 4,000 tool response = **6,700 tokens**
- Turn 3: 6,700 input + 100 output + 3,000 tool response = **9,800 tokens**
- Turn 4: 9,800 input + 100 output + 5,000 tool response = **14,900 tokens**
- Turn 5: 14,900 input + 100 output + 1,000 tool response = **16,000 tokens**
- **Cumulative Tokens Billed Across Turns**: **50,000+ tokens**
- **Effective Attention Loss**: High. The original user prompt is now buried beneath 15KB of intermediate logs.

### Programmatic Execution (Code Mode)
- Turn 1: 500 input + 200 output (Script creation)
- Tool Execution: Executes script locally, filters 15KB of logs down to a 10-line JSON summary.
- Turn 2: 700 input + 150 output (Synthesized diagnosis & fix)
- **Cumulative Tokens Billed**: **~1,550 tokens**
- **Token Reduction**: **> 95%**
- **Effective Attention Loss**: Zero. The model's reasoning window remains razor-sharp.

---

## 2. Decision Matrix: When to Use Code Mode

| Scenario | Conventional Tool Call | Code Mode (Scripted) | Why |
| :--- | :---: | :---: | :--- |
| Reading a single known file (< 100 lines) | ✅ | ❌ | Overhead of writing a script exceeds direct tool read. |
| Making a surgical 1-line edit | ✅ | ❌ | Single direct edit tool is faster and cleaner. |
| Searching for a string across unknown files | ⚠️ | ✅ | Script can grep, aggregate, and return only file paths + line numbers. |
| Running tests with noisy passing logs | ❌ | ✅ | Script can filter for failure stacks only and suppress 500 lines of OKs. |
| Multi-file refactor or renaming imports | ❌ | ✅ | Script can perform batch replacement and assert syntax cleanly. |
| Verifying compile -> fix -> recompile loop | ❌ | ✅ | Loop runs locally without wasting LLM conversational turns. |

---

## 3. Anti-Patterns to Avoid

| Anti-Pattern | Why Bad | Approved Alternative |
| :--- | :--- | :--- |
| **Over-Scripting Trivial Reads** | Creating a python script just to read `package.json` adds latency. | Use direct `read_file` for single known targets. |
| **Unbounded Output in Script** | Writing a script that still prints thousands of unformatted lines defeats the purpose. | Always pipe through `head`, `jq`, or parse into structured JSON slices. |
| **Silent Failures** | Script catches exceptions and exits 0 with empty stdout, blinding the agent. | Print explicit JSON status: `{"status": "ERROR", "message": "..."}`. |
