# Example: Visual UI/UX Audit & Goal Navigation

## Scenario
An agent is instructed to perform an exploratory UI/UX assessment of an application, verifying visual appeal, contrast, and navigation usability.

---

## 1. Execution Command

```bash
.skills/plugins/browser-use/bin/browser-use \
  --url "http://localhost:3000" \
  --intent "explore the checkout flow like a first-time user and evaluate visual polish" \
  --mode agentic \
  --screenshot "/tmp/ux_audit.png"
```

---

## 2. Interactive Vision Loop
1. The engine draws interactive red coordinate bounding boxes around all clickable elements:
   - `[1] Button: 'Get Started'`
   - `[2] Nav: 'Pricing'`
   - `[3] Card: 'Pro Plan'`
2. Emits both the tagged screenshot (`/tmp/ux_audit.png`) and the element coordinate matrix back to the agent.
3. The parent agent evaluates the visual layout, catches visual clipping or overflow issues, and decides the next step.
