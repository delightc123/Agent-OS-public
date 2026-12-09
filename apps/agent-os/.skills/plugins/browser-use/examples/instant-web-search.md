# Example: Instant Web Search (<300ms)

## Scenario
An agent needs to quickly research documentation or libraries across the web without booting a heavy browser.

---

## 1. Execution Command

```bash
.skills/plugins/browser-use/bin/browser-use \
  search "Next.js 15 Server Actions patterns" --limit 3
```

### Output Received by Agent (<300ms):
```text
### Web Search Results for: "Next.js 15 Server Actions patterns"

1. **[Data Fetching: Server Actions and Mutations | Next.js](https://nextjs.org/docs/app/building-your-application/data-fetching/server-actions-and-mutations)**
   Server Actions are asynchronous functions that are executed on the server. They can be used in Server and Client Components to handle form submissions and data mutations...

2. **[How to use Server Actions in Next.js 15](https://example.com/blog/nextjs15-actions)**
   Step-by-step guide on creating type-safe server actions with optimistic updates...

3. **[Next.js Server Actions: Best Practices and Security](https://example.com/security/actions)**
   Security review and threat modeling for public server action endpoints...
```

---

## 2. Follow-Up Workflow
Once the agent sees the top ranked URLs, it can immediately use `browser-use scrape <url>` to pull the complete clean Markdown from the best result!
