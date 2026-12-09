---
title: "ADR: [Decision Title]"
description: "Architecture Decision Record capturing context, options evaluated, rationale, and consequences for [Architecture Choice]."
date: "YYYY-MM-DD"
last_updated: "YYYY-MM-DD"
author: "[Author / Agent Name]"
category: "adr"
status: "approved" # draft | in-review | approved | deprecated | superseded
tags:
  - "adr"
  - "architecture"
  - "[domain]"
target_audience: "all-engineers"
---

# 🏛️ ADR: [Decision Title]

`Architecture` / `ADR` / **`[Decision ID or Name]`**

---

## ⚡ Context & Problem Statement

[Describe the context, technical constraints, business drivers, or limitations that made this decision necessary].

---

## ⚖️ Options Evaluated

| Option | Pros | Cons | Verdict |
| :--- | :--- | :--- | :---: |
| **Option 1: [Name]** | [Advantage 1]<br>[Advantage 2] | [Disadvantage 1]<br>[Disadvantage 2] | ❌ Rejected |
| **Option 2: [Selected]** | [Advantage 1]<br>[Advantage 2] | [Acceptable Tradeoff] | 🟢 **Selected** |
| **Option 3: [Name]** | [Advantage 1] | [Fatal Flaw] | ❌ Rejected |

---

## 🎯 Decision & Rationale

> [!IMPORTANT]
> **We decided to adopt [Option 2] because [Core 1-2 sentence rationale].**

### Detailed Justification:
1. **Factor 1**: [Explanation]
2. **Factor 2**: [Explanation]
3. **Factor 3**: [Explanation]

---

## 🔄 System Impact & State Changes

```mermaid
stateDiagram-v2
    [*] --> LegacyPattern
    LegacyPattern --> CutoverScheduled: ADR Approved
    CutoverScheduled --> DualWrite: Staging Rollout
    DualWrite --> ModernPattern: Migration Complete
    ModernPattern --> [*]
```

---

## ⚠️ Consequences & Tradeoffs

### Positive Consequences
- [Positive consequence 1]
- [Positive consequence 2]

### Negative / Accepted Tradeoffs
> [!WARNING]
> [Detail any overhead, migration effort, or constraints accepted as a result of this decision].
