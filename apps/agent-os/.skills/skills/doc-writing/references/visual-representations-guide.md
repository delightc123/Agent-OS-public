# Visual Representations Guide

Comprehensive reference for embedding high-signal, 100% native renderable visual representations in Markdown documents.

---

## 1. Golden Rules of Document Visuals

1. **100% Native Renderability**: Never use proprietary plugins, server-dependent renderers (PlantUML), or non-text JSON formats (raw Excalidraw). Every visual must render natively in standard GitHub, VS Code, Notion, and Obsidian.
2. **Text-First Portability**: Diagrams must be defined in pure, human-readable text blocks (````mermaid ... ````, ASCII, or Markdown tables) so they can be diffed, version-controlled, and edited directly.
3. **Mandatory Visual Requirement**: Any technical document exceeding 50 lines MUST include at least one visual representation (diagram, data flow, ERD, or comparison table).

---

## 2. Mermaid Diagram Catalog

### A. Entity Relationship Diagrams (`erDiagram`)
Use for database schemas, entity relationships, foreign keys, and domain modeling.

```mermaid
erDiagram
    TENANT ||--o{ USER : contains
    USER ||--o{ WALLET : owns
    USER {
        uuid id PK
        string email UK
        string status
        timestamptz created_at
    }
    WALLET ||--o{ TRANSACTION : executes
    WALLET {
        uuid id PK
        uuid user_id FK
        bigint balance_cents
        string currency
    }
    TRANSACTION {
        uuid id PK
        uuid wallet_id FK
        bigint amount_cents
        string type
        timestamptz timestamp
    }
```

*Cardinality cheatsheet*:
- `||--||` : Exactly one to exactly one
- `||--o{` : One to zero or many
- `||--|{` : One to one or many
- `}|--o{` : Many to zero or many

---

### B. Architecture & Logic Flowcharts (`flowchart TD` / `flowchart LR`)
Use for system topologies, data ingestion pipelines, and decision trees.

```mermaid
flowchart TD
    Client["Client (Next.js / Mobile)"]
    Gateway["API Gateway / Edge Proxy"]
    Auth{"Valid JWT?"}
    ServiceA["Trader Allocation Service"]
    ServiceB["Financial Ledger Service"]
    DB[(PostgreSQL / Supabase)]
    Queue[("Redis Event Stream")]

    Client -->|HTTPS Request| Gateway
    Gateway --> Auth
    Auth -->|Yes| ServiceA
    Auth -->|No - 401| Client
    ServiceA --> Queue
    Queue --> ServiceB
    ServiceB --> DB
```

*Styling tips*:
- Use `[(Database)]` for databases, `{"Decision"}` for branching logic, `["Box"]` for services.
- Keep direction top-to-bottom (`TD`) for pipelines, or left-to-right (`LR`) for sequence flows.

---

### C. Sequence Diagrams (`sequenceDiagram`)
Use for API interactions, authentication handshakes, WebSockets, and asynchronous event loops.

```mermaid
sequenceDiagram
    autonumber
    actor Investor
    participant App as Investor Dashboard
    participant API as Edge API Handler
    participant Ledger as Ledger Engine
    participant DB as Postgres (RLS)

    Investor->>App: Clicks "Deposit Funds" ($5,000)
    App->>API: POST /api/v1/ledger/deposit
    API->>API: Validate Payload (Zod)
    API->>Ledger: Submit Immutable Journal Entry
    Ledger->>DB: Begin Atomic Transaction
    DB-->>Ledger: Transaction Committed
    Ledger-->>API: Deposit Event Emitted (tx_8812)
    API-->>App: 201 Created { txId, balance }
    App-->>Investor: Show Success & Updated Balance
```

*Features to utilize*:
- `autonumber`: Always add for easy referencing in discussion.
- `alt / else / end`: For conditional outcomes.
- `critical / end`: For atomic rollback boundaries.

---

### D. State Machine Diagrams (`stateDiagram-v2`)
Use for modeling order lifecycles, connection managers, subscription states, and investment horizons.

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> InReview: Submit for Review
    InReview --> ChangesRequested: Admin Rejects
    ChangesRequested --> InReview: Author Re-submits
    InReview --> Approved: Risk Checks Pass
    Approved --> Active: Capital Allocated
    Active --> Matured: Term Completed
    Active --> Defaulted: Margin Call Failed
    Matured --> [*]
    Defaulted --> Liquidation
    Liquidation --> [*]
```

---

### E. Class & Interface Diagrams (`classDiagram`)
Use for domain-driven design, TypeScript type relationships, and interface contracts.

```mermaid
classDiagram
    class BaseEntity {
        +UUID id
        +Date createdAt
        +Date updatedAt
    }
    class Account {
        +String accountNumber
        +BigInt balanceCents
        +deposit(amount: BigInt)
        +withdraw(amount: BigInt)
    }
    class Investor {
        +String taxId
        +KYCStatus kycStatus
        +verifyIdentity()
    }
    BaseEntity <|-- Account
    BaseEntity <|-- Investor
    Investor "1" *-- "many" Account : owns
```

---

### F. Git Graphs (`gitGraph`)
Use for documenting branch strategies, release flows, and hotfix policies.

```mermaid
gitGraph
    commit id: "Initial Commit"
    branch develop
    checkout develop
    commit id: "feat: auth module"
    commit id: "feat: database rls"
    checkout main
    merge develop id: "release: v1.0.0" tag: "v1.0.0"
    checkout develop
    commit id: "feat: realtime feed"
    branch hotfix
    checkout hotfix
    commit id: "fix: token expiry"
    checkout main
    merge hotfix id: "hotfix: v1.0.1" tag: "v1.0.1"
    checkout develop
    merge hotfix
```

---

### G. User Journey Maps (`journey`)
Use for UX workflows, customer onboarding friction, and conversion funnel analysis.

```mermaid
journey
    title Investor Portfolio Allocation Experience
    section Onboarding
      Sign up with Email: 5: Investor
      Verify KYC ID: 3: Investor, Compliance
      Link Bank Account: 4: Investor
    section Investment
      Browse Active Funds: 5: Investor
      Review Risk Disclosure: 3: Investor
      Confirm Allocation: 5: Investor
    section Monitoring
      View Realtime Dashboard: 5: Investor
      Receive Weekly Statement: 4: Investor
```

---

### H. Mindmaps (`mindmap`)
Use for concept clustering, feature breakdowns, and architecture taxonomies.

```mermaid
mindmap
  root((Example Platform))
    Apps
      Admin Control Tower
      Investor Dashboard
      Public Marketing Site
    Packages
      UI Primitives
      Financial Ledger
      Supabase Client
      TypeScript Configs
    Infrastructure
      Supabase Postgres
      Redis PubSub
      Vercel Edge
```

---

### I. Quadrant Decision Charts (`quadrantChart`)
Use for prioritization matrices, risk assessment, and technical debt evaluation.

```mermaid
quadrantChart
    title Technical Initiative Prioritization
    x-axis Low Effort --> High Effort
    y-axis Low Value --> High Value
    quadrant-1 Strategic Bets
    quadrant-2 Quick Wins
    quadrant-3 Deprioritize
    quadrant-4 Resource Drains
    "Supabase RLS Hardening": [0.3, 0.9]
    "Realtime WebSocket Refactor": [0.8, 0.85]
    "Button Styling Tweaks": [0.15, 0.2]
    "Custom Internal Analytics Engine": [0.9, 0.25]
```

---

### J. Timelines & Gantt Schedules (`timeline`, `gantt`)
Use for project phases, migration milestones, and quarterly roadmaps.

```mermaid
timeline
    title Monorepo Modularization Roadmap
    Phase 1 (Week 1-2) : Audit monolithic files : Establish .rules & .memory structure
    Phase 2 (Week 3-4) : Extract shared UI package : Refactor Admin Control Tower
    Phase 3 (Week 5-6) : Migrate Investor App : Deploy Turbo Remote Caching
    Phase 4 (Week 7)   : Complete E2E Tests : Final Production Cutover
```

---

### K. Quantitative Trend Charts (`xychart-beta`, `pie`)
Use for latency benchmarks, memory consumption, or distribution breakdowns.

```mermaid
xychart-beta
    title "API Response Latency (p99) Across Versions (ms)"
    x-axis ["v1.0", "v1.1", "v1.2", "v2.0 (Edge)", "v2.1 (Cached)"]
    y-axis "Latency in ms" 0 --> 350
    bar [320, 280, 240, 85, 25]
    line [310, 275, 230, 80, 22]
```

---

### L. C4 Architecture Diagrams (`C4Context`)
Use for enterprise software boundary modeling and external integrations.

```mermaid
C4Context
    title System Context Diagram for Example Financial Core

    Person(investor, "Investor", "Retail and institutional capital allocators.")
    Person(admin, "Risk Officer", "Manages platform capital and monitors trader risk.")

    System(example, "Example Platform", "Monorepo handling trader allocation and investor accounting.")

    System_Ext(bank, "Banking Rail / Plaid", "Handles ACH transfers and KYC verification.")
    System_Ext(telegram, "Telegram Alert Bot", "Dispatches high-priority trade and margin notifications.")

    Rel(investor, example, "Views portfolio & deposits capital", "HTTPS")
    Rel(admin, example, "Enforces trade limits & allocations", "HTTPS")
    Rel(example, bank, "Initiates settlements", "REST / Webhooks")
    Rel(example, telegram, "Broadcasts alerts", "Bot API")
```

---

## 3. Unicode & ASCII Box-Drawing Diagrams

When diagrams must render in raw text files, CLI environments, git commit messages, or terminal outputs, use Unicode Box-Drawing characters (`┌`, `─`, `┐`, `│`, `└`, `┘`, `►`).

### System Component Architecture (ASCII)
```text
┌─────────────────────────────────────────────────────────────┐
│                    Next.js Edge Proxy                       │
└──────────────────────────────┬──────────────────────────────┘
                               │
               ┌───────────────┴───────────────┐
               ▼                               ▼
┌─────────────────────────────┐ ┌─────────────────────────────┐
│    Admin App (Port 3000)    │ │    User App (Port 3001)     │
│   - Trader Risk Monitor     │ │   - Portfolio Analytics     │
│   - Capital Allocations     │ │   - Transaction History     │
└──────────────┬──────────────┘ └──────────────┬──────────────┘
               │                               │
               └───────────────┬───────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────┐
│              PostgreSQL (Supabase Engine)                   │
│   - Row Level Security (RLS) Enforced                       │
│   - Immutable Financial Ledger                              │
└─────────────────────────────────────────────────────────────┘
```

### Directory Trees (Unicode)
```text
project/
├── .rules/                     # Domain rule clusters
│   ├── database.rules.md
│   └── frontend.rules.md
├── .memory/                    # Domain decision records
│   ├── database.memory.md
│   └── frontend.memory.md
├── AGENTS.md                   # Root router & invariants
└── memory.md                   # Master index & active state
```

---

## 4. High-Density Markdown Tables

Markdown tables should never be sparse or unaligned. Use column alignment indicators (`:---` left, `:---:` center, `---:` right) and semantic emoji chips.

| Service / Feature | Target SLA | Latency (p99) | Status | Risk Level |
| :--- | :---: | ---: | :---: | :--- |
| **Auth PKCE Flow** | 99.99% | 45 ms | `🟢 Operational` | Low |
| **Ledger Journal Writes** | 99.999% | 18 ms | `🟢 Operational` | Critical |
| **Telegram Alert Stream**| 99.9% | 120 ms | `🟡 Degraded` | Medium |
| **Old Deprecated Feed** | 95.0% | 680 ms | `🔴 Deprecated` | High |

---

## 5. LaTeX / KaTeX Mathematical Formulas

Use LaTeX math syntax for formal logic, financial formulas, and algorithm complexities.

### Inline Formula
The compound annual growth rate is calculated as `$CAGR = \left(\frac{V_{final}}{V_{initial}}\right)^{\frac{1}{t}} - 1$`.

### Block Equation
$$
\text{Sharpe Ratio} = \frac{R_p - R_f}{\sigma_p}
$$

Where:
- $R_p$ = Expected portfolio return
- $R_f$ = Risk-free rate of return
- $\sigma_p$ = Standard deviation of portfolio excess return

---

## 6. Strict Exclusion Guide (What NOT to Use)

| Format | Why It Is Strictly Banned | Approved Replacement |
| :--- | :--- | :--- |
| ❌ **Raw Excalidraw JSON** | Multi-thousand-line JSON blobs pollute markdown and explode LLM context windows. Never renders as text. | **Mermaid.js** or **ASCII Box Art** |
| ❌ **PlantUML (`@startuml`)** | Requires external Java runtime or private PlantUML server; renders as broken text on standard GitHub/Notion. | **Mermaid.js** |
| ❌ **Graphviz DOT syntax** | Requires native `graphviz` system binaries (`dot.exe`); fails to render in web markdown previews. | **Mermaid `flowchart`** |
| ❌ **HTML Canvas / iFrames** | Blocked by all markdown sanitizers and IDE security parsers. | **Static Mermaid diagrams** |
