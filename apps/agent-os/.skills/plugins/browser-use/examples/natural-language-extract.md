# Example: Natural Language Data Extraction (Stagehand Hybrid)

## Scenario
An agent needs to extract structured pricing tiers and features into a JSON format without writing custom CSS selectors.

---

## 1. Execution Command

```bash
.skills/plugins/browser-use/bin/browser-use \
  --url "https://example.com/pricing" \
  --intent "extract all plan names, prices, and features into structured schema" \
  --mode hybrid \
  --json
```

---

## 2. Structured JSON Output
```json
{
  "status": "success",
  "url": "https://example.com/pricing",
  "engine": "stagehand-hybrid",
  "extracted_data": [
    {
      "plan": "Starter",
      "price": "$0/mo",
      "features": ["1 User", "5 Projects", "Community Support"]
    },
    {
      "plan": "Pro",
      "price": "$29/mo",
      "features": ["Unlimited Users", "Unlimited Projects", "Priority Support"]
    }
  ]
}
```
