# [Project / Platform Name]

> [High-signal, one-line summary of what the system does, its architecture, and its primary purpose for LLM agents.]

## System Invariants & Rules
- Language & Runtime: TypeScript 5.x / Next.js 15 App Router / Node.js 20+
- Database: Supabase PostgreSQL with strict Row Level Security (RLS)
- Architecture: Monorepo managed via `pnpm` and Turborepo
- UI Framework: React 19, Tailwind CSS, Lucide React

## Core Documentation Files
- [AGENTS.md](./AGENTS.md): Master agent orchestration index and universal invariants
- [.rules/database.rules.md](./.rules/database.rules.md): PostgreSQL schemas, RLS policies, migrations
- [.rules/frontend.rules.md](./.rules/frontend.rules.md): Atomic design component rules and client islands
- [.rules/financial.rules.md](./.rules/financial.rules.md): Ledger immutability and precision arithmetic

## Domain Architecture Map
- `apps/admin/`: Admin Control Tower for risk monitoring and capital allocations
- `apps/user/`: Investor Dashboard for portfolio management and live feeds
- `packages/ui/`: Shared atomic design primitives and design tokens
- `packages/database/`: Typed Supabase client and migration scripts

## Key API Endpoints
- `POST /api/v1/ledger/deposit`: Creates immutable journal entry for capital inflow
- `POST /api/v1/trader/allocate`: Reallocates margin to certified trader accounts
