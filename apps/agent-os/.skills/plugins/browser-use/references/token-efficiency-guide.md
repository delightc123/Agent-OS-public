# Token-Efficiency & Lightweight Browsing Guide

> **Core Metric**: Standard raw HTML dumps from modern Single-Page Applications (Next.js, React, Angular) easily exceed **50,000–120,000 tokens** per page turn. The `browser-use` skill implements an accessibility pruning pipeline that condenses this into **<800 tokens** of structured interactive intent.

---

## 1. The Token Exhaustion Problem

When an agent browses the web naively, it wastes context tokens on:
1. Massive inline CSS styles, tailwind class lists, and stylesheet links.
2. Huge SVG icons and vector geometry paths.
3. Base64-encoded inline images and tracking scripts.
4. Hidden DOM subtrees (`display: none`, `visibility: hidden`, `opacity: 0`).
5. Redundant layout container wrappers (`<div><div><div>...</div></div></div>`).

---

## 2. Four-Pillar Optimization Architecture

```mermaid
flowchart LR
    Page[Raw Web Page] --> Filter[1. Visibility & Semantic Filtering]
    Filter --> CleanTree[2. Pruned Accessibility Tree]
    CleanTree --> RefIndex[3. Ref Number Indexing e1, e2...]
    RefIndex --> BatchExec[4. Compound Action Batching]
```

### Pillar 1: Accessibility Tree Pruning (95% Token Slashed)
The JavaScript extraction snippet selectively captures **only** elements that accept user interaction:
- `a[href]`
- `button`
- `input:not([type="hidden"])`
- `select`
- `textarea`
- Elements with ARIA roles: `button`, `link`, `tab`, `checkbox`, `menuitem`

Everything else (decorations, layout wrappers, inline SVGs, script tags) is completely discarded before the model ever sees it.

### Pillar 2: Stable Element Indexing (`[e1]`, `[e2]`, `[e3]`)
Instead of making the model construct fragile, multi-line CSS or XPath selectors like:
```css
/* Fragile Selector - Burns tokens & breaks easily */
div.checkout-container > form > div:nth-child(3) > div.relative > input[name="billing_email"]
```

The engine injects stable, 1-based data attributes into the live DOM:
```text
/* Token-Frugal Reference - 5 tokens */
[e2] INPUT: "Email" [type='email']
```

The agent clicks or fills directly by ID:
```bash
browser-use --url <url> --action "fill e2 user@example.com" --action "click e4"
```

### Pillar 3: On-Demand Visual Budgeting
Vision models charge per image tile. Multimodal screenshots are **never** transmitted on every functional turn.
- Form fills, table extraction, and sequential button clicks run purely on the compact semantic tree.
- Screenshots are captured **only** when visual verification is explicitly requested (`--screenshot` or UI/UX audit).

### Pillar 4: Compound Action Chaining
Rather than executing one action per LLM round-trip (which wastes hundreds of input tokens re-reading the prompt), the agent batches sequential actions in a single command:
```bash
browser-use --url "http://localhost:3000/login" \
  --action "fill e1 test@example.com" \
  --action "fill e2 password123" \
  --action "click e3"
```
