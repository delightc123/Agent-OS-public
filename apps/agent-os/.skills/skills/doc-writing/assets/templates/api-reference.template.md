---
title: "API Reference: [Service / Domain Name]"
description: "REST and WebSocket API specification for [Service Name], including schemas, parameters, auth requirements, and error responses."
date: "YYYY-MM-DD"
last_updated: "YYYY-MM-DD"
author: "[Author / Agent Name]"
category: "spec"
status: "approved"
tags:
  - "api"
  - "spec"
  - "[domain]"
target_audience: "api-consumers, frontend-engineers"
---

# 🔌 API Reference: [Service Name]

`Engineering` / `API Reference` / **`[v1 / Service Name]`**

---

## ⚡ Global API Conventions

- **Base URL**: `https://api.example.com/v1`
- **Authentication**: Bearer JWT passed via `Authorization: Bearer <token>`
- **Content-Type**: `application/json` (All timestamps are ISO 8601 UTC)
- **Rate Limits**: 100 requests per minute per authenticated user (returns `429 Too Many Requests`)

---

## 🔄 Interaction Flow

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant Gateway as API Gateway
    participant Auth as Auth Validator
    participant Service as Domain Service
    participant DB as Postgres

    Client->>Gateway: POST /v1/transactions
    Gateway->>Auth: Verify JWT & Permissions
    Auth-->>Gateway: Claims OK { userId, role }
    Gateway->>Service: Dispatch Request
    Service->>DB: Atomic Write
    DB-->>Service: Commit OK
    Service-->>Client: 201 Created { transactionId, balance }
```

---

## 📡 Endpoints

### 1. `POST /v1/transactions`
Initiates an atomic ledger transaction for the authenticated account.

#### Request Headers
| Header | Type | Required | Description |
| :--- | :---: | :---: | :--- |
| `Authorization` | `string` | **Yes** | `Bearer <jwt_token>` |
| `Idempotency-Key`| `string` | **Yes** | Unique UUID v4 to guarantee deduplication |

#### Request Body Parameters
| Parameter | Type | Required | Description | Constraints |
| :--- | :---: | :---: | :--- | :--- |
| `account_id` | `uuid` | **Yes** | Target wallet identifier | Must belong to auth user |
| `amount_cents` | `bigint`| **Yes** | Transfer amount in integer cents | Must be > 0 |
| `currency` | `string` | **Yes** | 3-letter currency code | `USD`, `EUR`, `GBP` |
| `metadata` | `object` | *No* | Arbitrary key-value metadata | Max 5 KB |

<details>
<summary><b>📄 View Example Request Payload (JSON)</b></summary>

```json
{
  "account_id": "a98b2c41-89d2-4e92-bbf7-1049c32f8120",
  "amount_cents": 500000,
  "currency": "USD",
  "metadata": {
    "source": "investor_dashboard",
    "deposit_method": "ach"
  }
}
```

</details>

#### Response Codes & Schemas
| Status Code | Description | Schema / Example |
| :---: | :--- | :--- |
| `201 Created` | Transaction committed successfully | See JSON response below |
| `400 Bad Request`| Validation failed (Zod schema rejection) | `{ "error": "Invalid amount" }` |
| `401 Unauthorized` | Invalid or expired token | `{ "error": "Unauthorized" }` |
| `409 Conflict` | Duplicate idempotency key | `{ "error": "Idempotent replay" }` |

<details>
<summary><b>🟢 View Example Success Response (201 Created)</b></summary>

```json
{
  "transaction_id": "tx_99812401",
  "account_id": "a98b2c41-89d2-4e92-bbf7-1049c32f8120",
  "amount_cents": 500000,
  "balance_cents": 12500000,
  "status": "settled",
  "created_at": "2026-09-23T18:00:00Z"
}
```

</details>
