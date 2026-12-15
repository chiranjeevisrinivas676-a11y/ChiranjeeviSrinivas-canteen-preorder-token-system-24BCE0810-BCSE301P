# Initial Product Backlog & Kanban Board Plan

**Project:** Canteen Pre-order and Token System  
**Student:** Chiranjeevi Srinivas R (`24BCE0810`)  
**Methodology:** Extreme Programming (XP) with Kanban Flow Board  

## Board Columns Overview

| Column | Work-In-Progress (WIP) Limit | Stories Assigned |
| --- | :---: | --- |
| **Backlog** | Unlimited | `US-04`, `US-05`, `US-06`, `US-07`, `US-08`, `US-09`, `US-10`, `US-11`, `US-12` |
| **Sprint** | 3 | `US-02`, `US-03` |
| **In progress** | 2 | *(Ready for Iteration 2 kickoff)* |
| **Review** | 2 | *(Awaiting pre-merge test & diagram check)* |
| **Done** | Unlimited | `US-01` (Baseline auth specification & dataset ready) |

## User Stories (12 Stories)

| ID | User Story Title | Actor | Priority | Points | Status | Acceptance Criteria |
| --- | --- | --- | :---: | :---: | :---: | --- |
| `US-01` | Student login with VIT registration number | Student | High | 3 | Done | Valid registration number and password authenticates session and rejects invalid credentials |
| `US-02` | Browse live canteen menu by category | Student | High | 3 | Sprint | Menu lists price, prep time, and stock availability; sold-out items are disabled |
| `US-03` | Add items to cart with stock check | Student | High | 5 | Sprint | Cart prevents ordering quantities above `daily_stock` and updates subtotal dynamically |
| `US-04` | Select pickup time slot before checkout | Student | High | 3 | Backlog | Only slots with remaining kitchen capacity are selectable for pre-order |
| `US-05` | Simulated payment checkout and callback handling | Student / Payment Gateway | High | 5 | Backlog | `PAID`, `PENDING`, and `FAILED` states are handled cleanly without issuing tokens on failure |
| `US-06` | Duplicate order guard via idempotency key | Student / System | High | 5 | Backlog | Repeated checkout click with the same `idempotency_key` returns existing order instead of double-charging |
| `US-07` | Generate sequential pickup token after payment | System | High | 3 | Backlog | Confirmed paid order receives a unique non-repeating token number linked to its pickup slot |
| `US-08` | Canteen staff live order queue view | Canteen Staff | High | 5 | Backlog | Staff dashboard orders active tokens chronologically by pickup slot and `placed_at` time |
| `US-09` | Update order status from Preparing to Ready | Canteen Staff | Medium | 3 | Backlog | Status transition validates state order and notifies student screen immediately |
| `US-10` | Verify token and mark order Collected | Canteen Staff | Medium | 2 | Backlog | Token can only be marked `COLLECTED` once and moves off active counter display |
| `US-11` | Admin menu item and daily stock management | Administrator | Medium | 3 | Backlog | Admin can add items, edit prices, toggle availability, and reset daily stock counts |
| `US-12` | Peak-hour demand summary and cancellation refund log | Administrator | Low | 3 | Backlog | Admin views hourly order counts, wait times, and cancelled/refunded order totals |
