# Security & Threat Mitigation Engineering Rules

> **Scope**: Governs zero-trust backend enforcement, API key safety, Row Level Security policies, OWASP LLM vulnerabilities, authentication security, and automated security verification.

---

## 1. Domain Invariants (Hard Constraints)

1. **Zero-Trust Architecture**:
   - Never trust frontend limits: UI restrictions (disabled buttons, max inputs) are UX conveniences, not security barriers. All constraints must be strictly enforced on the server.
   - Never trust client data: All incoming payloads must be parsed, validated, and sanitized using schema validators (e.g. Zod) before touching business logic or the database.
   - Never route sensitive operations through the client: All third-party operations (Stripe payments, Resend email sends, LLM API keys) must execute in backend Route Handlers or Edge Functions.
2. **Strict API Key Management**:
   - Hardcoded Secrets Ban: API keys, secrets, and private credentials must NEVER be committed as raw strings in any file.
   - Frontend Exposure Ban: Never expose service-role or secret keys in client-accessible environment variables (`NEXT_PUBLIC_*`). Only public/anon keys are permitted on the frontend.
3. **Row-Level Security (RLS) Rigor**:
   - The "True" Trap Ban: Never use `true` as a blanket policy for `INSERT`, `UPDATE`, or `DELETE` operations.
   - Enforce exact identity matching (`auth.uid() = profile_id` or `get_user_role() = 'admin'`).
   - Isolate sensitive administrative data (roles, quotas, subscription levels) in distinct tables with zero public write access.
4. **Rate Limiting & Defensive APIs**:
   - Endpoints executing expensive operations (LLM generation, payments, email sends) must implement backend rate limiting (e.g. IP-based and user-based token bucket algorithms).
5. **Web Fundamentals & Authentication**:
   - All session cookies must declare `HttpOnly`, `Secure`, and `SameSite` attributes.
   - State-changing forms must be protected with anti-CSRF measures.
   - Plaintext passwords are strictly forbidden.
6. **PII Log Scrubbing**:
   - Never deploy `console.log()` statements that output personal identifiable information (PII), full token payloads, or server stack traces to browser consoles.
7. **Secure File Uploads**:
   - File upload endpoints must validate file magic bytes / MIME types and enforce strict file size limits on the backend.
8. **Supply Chain Dependency Paranoia**:
   - Do not install third-party NPM packages for simple utility functions that can be implemented in a few lines of native code.
   - Always verify and consult before adding an external dependency to `package.json`.
9. **OWASP LLM Vulnerability Defenses**:
   - Treat all LLM outputs as untrusted user input. Never pipe unparsed LLM outputs directly into raw database queries or eval-like environments.
   - Implement prompt injection defenses and boundary delimiters when passing user prompts to AI models.
10. **Automated Security Testing Mandate**:
    - Never rely solely on manual UI testing for security policies. Write automated tests (e.g. Vitest + Supabase test client) that explicitly attempt unauthorized actions (e.g., User A attempting to modify User B's record) to verify that the database rejects the action.

---

## 2. Approved Implementation Patterns

### Backend Zod Validation Guard
```typescript
import { z } from 'zod';
import { NextResponse } from 'next/server';

const updateProfileSchema = z.object({
  fullName: z.string().min(2).max(100).trim(),
  notificationEmail: z.string().email(),
});

export async function POST(req: Request) {
  const json = await req.json();
  const parsed = updateProfileSchema.safeParse(json);

  if (!parsed.success) {
    return NextResponse.json({ error: 'Invalid input', details: parsed.error.flatten() }, { status: 400 });
  }

  // Safe to process parsed.data
}
```

---

## 3. Prohibited Anti-Patterns

| Anti-Pattern | Why Prohibited | Approved Alternative |
| :--- | :--- | :--- |
| `NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY` | Exposes master database bypass key to all users | Backend environment variable `SUPABASE_SERVICE_ROLE_KEY` |
| `USING (true)` on UPDATE RLS policy | Allows any authenticated user to update any row | `USING (auth.uid() = user_id)` |
| Client-side Stripe payment execution | Users can manipulate price or quantity client-side | Create checkout session on backend |
| Leaving `console.log(userToken)` in production | Exposes tokens in public browser developer tools | Scrub all debug logs before deployment |

---

## 4. Verification Checklist

- [ ] Are all server endpoints protected with Zod validation schemas?
- [ ] Are all service role keys strictly confined to backend execution?
- [ ] Is RLS enabled with explicit identity verification on all tables?
- [ ] Have automated security test cases been written to assert unauthorized rejection?
