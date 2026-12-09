# Example: End-to-End Form Fill & Submission

## Scenario
An agent needs to test a newly created registration form on a local application (`http://localhost:3000/register`).

---

## 1. Step 1: Inspect Page & Extract Interactive Map

```bash
.skills/plugins/browser-use/bin/browser-use \
  --url "http://localhost:3000/register" \
  --intent "inspect registration form"
```

### Output Received by Agent (<500 tokens):
```text
=== Page Title: Create Account ===
=== Current URL: http://localhost:3000/register ===

--- Pruned Accessibility Map ---
PAGE: Create Account (http://localhost:3000/register)
INTERACTIVE ELEMENTS:
  [e1] INPUT: "Full Name" [type='text']
  [e2] INPUT: "Email" [type='email']
  [e3] INPUT: "Password" [type='password']
  [e4] BUTTON: "Create Account"
--------------------------------
```

---

## 2. Step 2: Batch Form Submission in One Shot

```bash
.skills/plugins/browser-use/bin/browser-use \
  --url "http://localhost:3000/register" \
  --action "fill e1 John Doe" \
  --action "fill e2 john@example.com" \
  --action "fill e3 SuperSecret123" \
  --action "click e4" \
  --screenshot "/tmp/registration_success.png"
```

### Verification
The agent receives the post-submission accessibility map (e.g. `[e1] A: "Go to Dashboard"`) and confirms the full user journey succeeded.
