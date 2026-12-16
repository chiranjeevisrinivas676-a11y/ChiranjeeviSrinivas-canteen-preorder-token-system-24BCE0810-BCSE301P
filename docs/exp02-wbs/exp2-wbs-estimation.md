# Experiment 2: Work Breakdown Structure and Estimation

## 1. Experiment Number, Title and Date

| Field | Details |
| --- | --- |
| Experiment No. | 2 of 10 |
| Title | Work Breakdown Structure and Estimation |
| Date | 16 December 2026 (Lab sessions 2 and 3) |
| Student | Chiranjeevi Srinivas R (`24BCE0810`) – individual project |
| Course | BCSE301P Software Engineering Lab |
| Faculty | Prof. Anil Kumar K, SCOPE, VIT Vellore |
| Project | Canteen Pre-order and Token System |

## 2. Aim

To break the Canteen Pre-order and Token System into a work breakdown structure (WBS) in four ways (product, process, geographic and role based), to estimate the effort, time, staff and cost using Basic COCOMO and PERT, and to make a schedule in ProjectLibre with dependencies, milestones and the critical path.

## 3. Tools Used (with Versions)

| Category | Tool & Version | Use |
| --- | --- | --- |
| WBS diagrams | draw.io desktop 32.8.0 [11] | `wbs/*.drawio` – four WBS views |
| Scheduling | ProjectLibre 1.9.8 [10] | `projectlibre/exp2-schedule.pod`, Gantt PDF, baseline |
| Estimation | Microsoft Excel | `exp2-estimation.xlsx` – COCOMO, PERT, CPM, cost |
| Documentation | Microsoft Word, VS Code 1.96 | `exp2-lab-record.docx`, this report |
| Version control | Git 2.56.0, GitHub Projects | branch `feature/exp2-wbs`, tag `exp2-final` |

## 4. Brief Theory

A **work breakdown structure** [3], [4] breaks the full project into smaller parts until each part is a **work package**: small enough to estimate, given to one person, and about 8 to 80 hours of work. The **100% rule** [3] says the child items of any box must cover all of its work, nothing less and nothing more. The same work packages can be grouped by **product** (parts of the system), **process** (phases), **geography** (place of work) or **role** (who is responsible). The total work stays the same in every view.

**Basic COCOMO** [2] (organic): E = 2.4 × KLOC^1.05 person-months, D = 2.5 × E^0.38 months, Staff = E ÷ D. **PERT** [7]: Te = (O + 4M + P) ÷ 6, σ = (P − O) ÷ 6. The longest chain of linked tasks is the **critical path** [8]; if a task on it gets late, the project gets late. **Effort** is the total work in person-hours and **duration** is the calendar time.

## 5. Procedure Followed, Including Any Deviations

1. Listed the main deliverables from my Experiment 1 backlog (US-01 to US-12) and the plan for Experiments 3 to 10, as given in the lab procedure [1].
2. Made the product-based WBS in draw.io (system, 7 deliverables, 21 work packages) and checked the 100% rule.
3. Moved the same 21 packages into process (6 phases), geographic (Vellore campus, Chennai, Cloud) and role (5 roles) views.
4. Wrote the WBS dictionary for all 21 work packages (below and in `exp2-wbs-dictionary.md`).
5. Estimated the size as 3.1 KLOC and applied Basic COCOMO (organic).
6. Gave O, M and P values for each work package and calculated Te, σ and effort in Excel.
7. Opened the plan in ProjectLibre (start Mon 14 Dec 2026), indented the tasks as per the WBS, used Te as the duration and linked the tasks finish-to-start.
8. Added 12 weekly review milestones (every Friday) and a final release milestone with the Iteration 13 review (12 Mar 2027) as its deadline, and assigned myself at 50% to each package.
9. The resource histogram showed 150% load on working days 15 to 18, so I added the link 4.3 → 5.1 to fix it.
10. Noted the critical path, saved the baseline, exported the Gantt chart as PDF and committed everything to `docs/exp02-wbs/`.

**Deviations:** This is an individual project, so I hold all five roles. The geographic view assumes I work from Vellore campus and Chennai, plus cloud services. ProjectLibre does not level resources automatically, so I did it by hand with one extra link. I work on each package at 50%, so one coding task and one design or documentation task can run together.

## 6. Outputs: Diagrams, Tables, Code and Screenshots

### 6.1 WBS views

| File | View | Level 1 |
| --- | --- | --- |
| `wbs/exp2-wbs-product.drawio` | Product based | 1 User access · 2 Menu and cart · 3 Ordering, slots and payment · 4 Tokens and kitchen queue · 5 Administration and reports · 6 Integration, quality and release · 7 Project management and documentation |
| `wbs/exp2-wbs-process.drawio` | Process based | 1 Project management (7.2, 7.5) · 2 Requirements (7.1) · 3 Design (7.3, 7.4) · 4 Implementation (1.1–5.2, 6.1) · 5 Testing (6.2, 6.3) · 6 Deployment (6.4) |
| `wbs/exp2-wbs-geographic.drawio` | Geographic based | 1 Vellore – VIT campus (2.1, 3.1, 4.2, 4.3, 5.1, 6.1, 7.5) · 2 Chennai – remote (1.1, 1.2, 2.2, 3.2, 3.3, 4.1, 5.2, 6.2, 7.1–7.4) · 3 Cloud (6.3, 6.4) |
| `wbs/exp2-wbs-role.drawio` | Role based | 1 Product owner (7.1, 7.5) · 2 Architect (6.1, 7.3, 7.4) · 3 Developer (1.1–5.2) · 4 Quality lead (6.2, 6.3) · 5 Scrum master & repository owner (6.4, 7.2) |

![Product-based WBS](wbs/exp2-wbs-product.png)

**100% rule check:** every view has all 21 work packages exactly once (none missing, none repeated). All 12 user stories are covered by work packages 1.1 to 5.2, and every package is between 8.7 and 25.3 hours.

### 6.2 WBS dictionary

| ID | Work package and description | Deliverable | Owner (role) | Acceptance criterion |
| --- | --- | --- | --- | --- |
| 1.1 | **Registration-number login and sessions** – Sign-in with VIT registration number and password, session handling and logout. | Login page, auth service, session middleware with unit tests | Developer | Valid credentials start a session; invalid ones are rejected with a message (US-01). |
| 1.2 | **Role-based access control** – Separate Student, Canteen staff and Administrator permissions on every route. | Role guard middleware and role seed data | Developer | Each role reaches only its own screens; forbidden routes return 403. |
| 2.1 | **Live menu catalogue by category** – Menu listing by category with price, prep time and live stock; sold-out items disabled. | Menu API and menu page reading canteen_menu data | Developer | Menu shows all 15 baseline items; sold-out items cannot be added (US-02). |
| 2.2 | **Cart with daily-stock check** – Cart that blocks quantities above daily_stock and recomputes the subtotal. | Cart component and stock-check service with tests | Developer | Quantity above daily_stock is refused; subtotal is always correct (US-03). |
| 3.1 | **Pickup slot selection and capacity** – Pickup-slot picker that offers only slots with remaining kitchen capacity. | Slot model, capacity rules and slot picker UI | Developer | Full slots are not selectable; capacity never goes below zero (US-04). |
| 3.2 | **Simulated payment gateway and callbacks** – Checkout against a simulated gateway handling PAID, PENDING, FAILED and REFUNDED callbacks. | Payment adapter interface, simulator and callback handler with state tests | Developer | No token is issued unless status is PAID; all four states are tested (US-05). |
| 3.3 | **Idempotent checkout guard** – Idempotency key per checkout so repeated clicks return the existing order. | Idempotency-key store and checkout guard with duplicate-click tests | Developer | A repeated request with the same key never creates a second order or charge (US-06). |
| 4.1 | **Sequential token generation** – Unique, non-repeating token numbers per pickup slot, issued only after payment. | Token service and token_queue_log records | Developer | Tokens are unique and sequential within a slot; failed orders get none (US-07). |
| 4.2 | **Staff live order queue** – Kitchen dashboard ordering active tokens by pickup slot and placed_at time. | Staff queue screen with auto-refresh | Developer | Queue order matches slot then placed_at for the sample data (US-08). |
| 4.3 | **Order status updates and token collection** – Status transitions CONFIRMED > PREPARING > READY > COLLECTED and one-time token verification. | State-transition service, staff actions and student status view | Developer | Invalid transitions are rejected; a token is collected only once (US-09, US-10). |
| 5.1 | **Admin menu, stock and slot management** – Admin screens to add items, edit prices, toggle availability, reset stock and set slot capacity. | Admin CRUD pages and audit of changes | Developer | Admin changes appear on the student menu immediately (US-11). |
| 5.2 | **Peak-hour summary and refund log** – Hourly order counts, average counter wait and cancelled or refunded totals. | Reports page and summary queries | Developer | Figures match a hand calculation on the baseline datasets (US-12). |
| 6.1 | **UI shell and end-to-end integration** – Common layout, navigation and wiring of all modules into one working flow. | Integrated web application in src/ | Architect | A student can go from login to token collection in one uninterrupted flow. |
| 6.2 | **Integration and regression test suite** – Automated integration tests and Selenium UI tests over the full ordering flow. | tests/ suite running in GitHub Actions | Quality lead | All tests pass in CI; every user story has at least one acceptance test. |
| 6.3 | **Peak-hour load testing** – JMeter load test simulating lunch-hour checkout bursts against the deployed build. | JMeter .jmx plan and load-test report | Quality lead | No duplicate orders or tokens at 100 concurrent checkouts; results recorded. |
| 6.4 | **Cloud deployment and release build** – Deploy the integrated build to a free cloud host with environment configuration. | Public demo URL and deployment notes in README | Repository owner | The deployed build passes a smoke test of the ordering flow. |
| 7.1 | **Requirements and backlog refinement** – User stories US-01 to US-12 with acceptance criteria, priorities and story points. | Product backlog on GitHub Projects and user_stories_backlog.csv | Product owner | Every story has an actor, priority, points and a testable acceptance criterion. |
| 7.2 | **WBS, estimation and schedule** – Four WBS views, WBS dictionary, COCOMO and PERT estimates and the ProjectLibre plan. | docs/exp02-wbs/ (draw.io views, workbook, .pod, Gantt PDF) | Repository owner | WBS passes the 100% rule; plan has dependencies, milestones and a baseline. |
| 7.3 | **Data and behaviour models** – ER diagram and schema, context and level-1/2 DFDs, order and payment state and activity diagrams. | docs/exp03-erd/, docs/exp04-dfd/, docs/exp05-behaviour/ | Architect | Models are consistent with the backlog and with each other (quality-lead review). |
| 7.4 | **UML and architecture models** – Use-case, class, sequence and collaboration diagrams plus component and deployment views. | docs/exp06-usecase-class/, docs/exp07-interaction/, docs/exp08-architecture/ | Architect | Every use case traces to a story; classes match the Exp 3 schema. |
| 7.5 | **Lab records, reviews and final release** – Weekly lab records, viva preparation, final demo and tagged release. | Lab records in docs/, tags exp*-final | Product owner | Every experiment has a record, a tag and a passing CI run. |

### 6.3 Basic COCOMO (organic)

Size 3,100 delivered lines = **3.1 KLOC** (user access 350, menu and cart 500, ordering/slots/payment 750, tokens and queue 550, admin and reports 500, integration 450; test code excluded).

| Quantity | Calculation | Result |
| --- | --- | --- |
| Effort E | 2.4 × 3.1^1.05 | **7.87 person-months** |
| Duration D | 2.5 × 7.87^0.38 | **5.48 months** |
| Staff | 7.87 ÷ 5.48 | **1.44 people** |
| Cost | 7.87 × INR 50,000 | **INR 393,651** |

### 6.4 PERT estimates (days at 50% allocation; effort = Te × 8 h × 0.5)

| ID | Work package | O | M | P | Te | σ | Effort (h) | Critical |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| 1.1 | Registration-number login and sessions | 1 | 2 | 4 | 2.17 | 0.50 | 8.7 | No |
| 1.2 | Role-based access control | 1 | 2 | 5 | 2.33 | 0.67 | 9.3 | No |
| 2.1 | Live menu catalogue by category | 1 | 2 | 4 | 2.17 | 0.50 | 8.7 | **Yes** |
| 2.2 | Cart with daily-stock check | 2 | 3 | 6 | 3.33 | 0.67 | 13.3 | **Yes** |
| 3.1 | Pickup slot selection and capacity | 2 | 3 | 5 | 3.17 | 0.50 | 12.7 | **Yes** |
| 3.2 | Simulated payment gateway and callbacks | 3 | 5 | 10 | 5.50 | 1.17 | 22.0 | **Yes** |
| 3.3 | Idempotent checkout guard | 1 | 2 | 5 | 2.33 | 0.67 | 9.3 | **Yes** |
| 4.1 | Sequential token generation | 1 | 2 | 4 | 2.17 | 0.50 | 8.7 | **Yes** |
| 4.2 | Staff live order queue | 2 | 4 | 7 | 4.17 | 0.83 | 16.7 | **Yes** |
| 4.3 | Order status updates and token collection | 2 | 3 | 5 | 3.17 | 0.50 | 12.7 | **Yes** |
| 5.1 | Admin menu, stock and slot management | 2 | 3 | 5 | 3.17 | 0.50 | 12.7 | **Yes** |
| 5.2 | Peak-hour summary and refund log | 1 | 2 | 4 | 2.17 | 0.50 | 8.7 | **Yes** |
| 6.1 | UI shell and end-to-end integration | 3 | 5 | 9 | 5.33 | 1.00 | 21.3 | **Yes** |
| 6.2 | Integration and regression test suite | 2 | 4 | 7 | 4.17 | 0.83 | 16.7 | **Yes** |
| 6.3 | Peak-hour load testing | 2 | 3 | 6 | 3.33 | 0.67 | 13.3 | **Yes** |
| 6.4 | Cloud deployment and release build | 1 | 2 | 4 | 2.17 | 0.50 | 8.7 | No |
| 7.1 | Requirements and backlog refinement | 2 | 3 | 5 | 3.17 | 0.50 | 12.7 | **Yes** |
| 7.2 | WBS, estimation and schedule | 2 | 3 | 6 | 3.33 | 0.67 | 13.3 | **Yes** |
| 7.3 | Data and behaviour models | 4 | 6 | 9 | 6.17 | 0.83 | 24.7 | **Yes** |
| 7.4 | UML and architecture models | 4 | 6 | 10 | 6.33 | 1.00 | 25.3 | No |
| 7.5 | Lab records, reviews and final release | 3 | 4 | 7 | 4.33 | 0.67 | 17.3 | **Yes** |
| | **Total** | | | | **74.17** | | **296.7** | |

### 6.5 Cost and comparison (rate assumption: INR 50,000 per person-month, 152 h)

| Measure | COCOMO | PERT + schedule |
| --- | --- | --- |
| Effort | 7.87 PM | 1.95 PM (297 h) |
| Duration | 5.48 months | 2.82 months (61.2 working days) |
| Staff | 1.44 | 1 student, two 50% streams |
| Cost | INR 393,651 | INR 97,588 |

COCOMO gives about four times more effort than PERT, because its numbers come from big company projects of the 1970s with no modern frameworks and a lot of documentation. I used PERT for the schedule and kept COCOMO as an upper limit.

### 6.6 Schedule (after levelling)

Start Mon 14 Dec 2026; Mon–Fri calendar, 08:00–12:00 and 13:00–17:00, no holidays. Milestones M1–M12 every Friday (18 Dec 2026 – 5 Mar 2027) plus a final-release milestone whose deadline is the Iteration 13 review (12 Mar 2027). 1.1 and 1.2 run at the start alongside 7.1 (ProjectLibre did not accept a 7.1 → 1.1 link).

| ID | Predecessors | ES | EF | Float | Start | Finish |
| --- | --- | ---: | ---: | ---: | --- | --- |
| 1.1 | - | 0.00 | 2.17 | 8.17 | 14 Dec | 16 Dec |
| 1.2 | 1.1 | 2.17 | 4.50 | 8.17 | 16 Dec | 18 Dec |
| 2.1 | 1.2, 7.3 | 12.67 | 14.83 | 0.00 | 30 Dec | 01 Jan |
| 2.2 | 2.1 | 14.83 | 18.17 | 0.00 | 01 Jan | 07 Jan |
| 3.1 | 2.2 | 18.17 | 21.33 | 0.00 | 07 Jan | 12 Jan |
| 3.2 | 3.1 | 21.33 | 26.83 | 0.00 | 12 Jan | 19 Jan |
| 3.3 | 3.2 | 26.83 | 29.17 | 0.00 | 19 Jan | 22 Jan |
| 4.1 | 3.3 | 29.17 | 31.33 | 0.00 | 22 Jan | 26 Jan |
| 4.2 | 4.1 | 31.33 | 35.50 | 0.00 | 26 Jan | 01 Feb |
| 4.3 | 4.2 | 35.50 | 38.67 | 0.00 | 01 Feb | 04 Feb |
| 5.1 | 2.1, 4.3 | 38.67 | 41.83 | 0.00 | 04 Feb | 09 Feb |
| 5.2 | 5.1, 4.3 | 41.83 | 44.00 | 0.00 | 09 Feb | 11 Feb |
| 6.1 | 5.2, 7.4 | 44.00 | 49.33 | 0.00 | 12 Feb | 19 Feb |
| 6.2 | 6.1 | 49.33 | 53.50 | 0.00 | 19 Feb | 25 Feb |
| 6.3 | 6.2, 6.4 | 53.50 | 56.83 | 0.00 | 25 Feb | 02 Mar |
| 6.4 | 6.1 | 49.33 | 51.50 | 2.00 | 19 Feb | 23 Feb |
| 7.1 | - | 0.00 | 3.17 | 0.00 | 14 Dec | 17 Dec |
| 7.2 | 7.1 | 3.17 | 6.50 | 0.00 | 17 Dec | 22 Dec |
| 7.3 | 7.2 | 6.50 | 12.67 | 0.00 | 22 Dec | 30 Dec |
| 7.4 | 7.3 | 12.67 | 19.00 | 25.00 | 30 Dec | 07 Jan |
| 7.5 | 6.3 | 56.83 | 61.17 | 0.00 | 02 Mar | 09 Mar |

**Levelling:** In my first plan, 5.1 ran at the same time as the 2.2 to 4.3 coding tasks and 7.4, so my load was 150% on working days 15 to 18 (1 to 6 Jan). After adding the link 4.3 → 5.1, the load is at most 100% and the finish moves from 3 Mar to **09 March 2027**.

**Critical path:** 7.1 → 7.2 → 7.3 → 2.1 → 2.2 → 3.1 → 3.2 → 3.3 → 4.1 → 4.2 → 4.3 → 5.1 → 5.2 → 6.1 → 6.2 → 6.3 → 7.5 = **61.17 working days**. σ(path) = 2.90 days; P(finish by Iteration 13 review, 65 working days) = Φ(1.32) ≈ **91%**.

![Gantt chart](figures/exp2-gantt-preview.png)
![Network diagram](figures/exp2-network-preview.png)
![Resource histogram](figures/exp2-resource-histogram-preview.png)

**ProjectLibre check:** same dates and finish (9 Mar 2027, 61.17 days) as the Excel CPM; ProjectLibre shows 2.1 and 7.1–7.3 with 3.83 days of slack because of how it treats links between tasks under different summary tasks, but 2.1 ends exactly when critical task 2.2 starts, so the Excel CPM critical path is used.

ProjectLibre outputs: `projectlibre/exp2-schedule.pod` (baseline saved) and `projectlibre/exp2-gantt.pdf`.

## 7. Consistency Check Against Earlier Experiments

| Experiment 1 item | Experiment 2 | Status |
| --- | --- | --- |
| 4 actors incl. payment gateway | All have work packages; gateway = 3.2 | Consistent |
| US-01 to US-12 | All mapped to 1.1–5.2 | Consistent |
| XP, 1-week iterations [9] | Weekly review milestones M1–M12 plus the Iteration 13 deadline | Consistent |
| Four roles, one student | Same roles in role-based WBS (+ Developer) | Consistent |
| WIP limit 2 stories | Max two 50% packages at once | Consistent |
| Iterations "aligned with Exp 1–10" | The estimates need 13 iterations; lab work stays in iterations 1 to 10 and 11 to 13 finish the coding | Updated |

## 8. Result

I broke the system into 7 deliverables and 21 work packages and showed them in four views, all passing the 100% rule. COCOMO (3.1 KLOC) gives 7.87 PM, 5.48 months, 1.44 people and INR 393,651. PERT gives 297 hours (INR 97,588). After fixing the overload, the schedule runs from 14 Dec 2026 to 09 March 2027 (61.2 working days), with 17 work packages on the critical path and about a 91% chance of finishing before the Iteration 13 review.

## 9. Viva Questions and Answers

**Q1. State the 100% rule. Why does it matter?**

**Answer:** The 100% rule says a WBS must include all of the work in the project scope, and the child items of every box must add up to exactly the work of that box, nothing less and nothing more. It matters because if some work is missing, the estimate and schedule become too low, and if work is counted twice or extra work is added, the cost becomes too high. In my WBS, all four views contain the same 21 work packages exactly once.

**Q2. What makes a good work package?**

**Answer:** A good work package has one clear deliverable, one owner and a clear acceptance criterion. It is small enough to estimate well, usually 8 to 80 hours of work, and it can be scheduled and tracked on its own. For example, 3.3 Idempotent checkout guard has one owner, one deliverable (the checkout guard with tests), about 9.3 hours of effort and a testable check: a repeated click never creates a second order.

**Q3. When would a geographic WBS be more useful than a product WBS?**

**Answer:** A geographic WBS is more useful when the team works from different places, such as different cities, countries or time zones, or with an offshore team. It shows what each location is responsible for, which helps with handovers, communication and local costs. When the whole team sits in one place, a product WBS is usually better because it follows the system's parts.

**Q4. What are the three modes of COCOMO and how do they differ?**

**Answer:** Organic mode is for small teams working on familiar problems with flexible requirements (a = 2.4, b = 1.05, c = 2.5, d = 0.38). Semi-detached mode is for medium-sized projects with a mix of experienced and new people (a = 3.0, b = 1.12, c = 2.5, d = 0.35). Embedded mode is for projects with tight hardware, software or real-time limits (a = 3.6, b = 1.20, c = 2.5, d = 0.32). A higher exponent b means effort grows faster as the size grows. I used organic mode because my project is small and familiar.

**Q5. Why does PERT weight the most likely value by 4?**

**Answer:** PERT assumes task times follow a beta distribution, where the most likely value happens much more often than the best or worst case. Giving M a weight of 4 (out of a total of 6) keeps the expected time close to the most likely value, while still pulling it a little towards the optimistic or pessimistic side. For example, for 3.2 Payment, M is 5 days but Te is 5.5 days because the pessimistic value (10 days) is far away.

**Q6. What is the critical path, and what happens if a task on it slips?**

**Answer:** The critical path is the longest chain of dependent tasks from start to finish. Its tasks have zero float, and it decides the shortest possible project duration. If a task on it slips by some days, the whole project finish slips by the same number of days, unless the time is recovered by adding people or overlapping tasks. In my plan the critical path has 17 work packages and takes 61.17 working days, so if 3.2 Payment slips by one day, the finish moves from 9 March to 10 March.

**Q7. What is the difference between effort and duration?**

**Answer:** Effort is the amount of work needed, measured in person-hours or person-months. Duration is the calendar time from start to finish. Duration depends on how many people work and for how many hours a day. For example, 3.2 Payment has a duration of 5.5 working days, but since I work on it at 50% (4 hours a day), its effort is about 22 hours.

## 10. Repository Link and Tag for This Experiment

- **Repository:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P
- **Report file:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/blob/exp2-final/docs/exp02-wbs/exp2-wbs-estimation.md
- **Lab record:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/blob/exp2-final/docs/exp02-wbs/exp2-lab-record.docx
- **Tag:** exp2-final (https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/tree/exp2-final)
- **Experiment folder:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/tree/exp2-final/docs/exp02-wbs
- **WBS views (draw.io):** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/tree/exp2-final/docs/exp02-wbs/wbs
- **WBS dictionary:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/blob/exp2-final/docs/exp02-wbs/exp2-wbs-dictionary.md
- **Estimation workbook:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/blob/exp2-final/docs/exp02-wbs/exp2-estimation.xlsx
- **ProjectLibre plan:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/tree/exp2-final/docs/exp02-wbs/projectlibre
- **Project board:** https://github.com/users/chiranjeevisrinivas676-a11y/projects/2/views/1
- **Issues backlog:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/issues?q=is%3Aissue
- **Experiment 2 deliverables:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/issues/16, https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/issues/17, https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/issues/18

## 11. AI-Use Declaration

I used an AI assistant (Claude, Anthropic) to help with this experiment, including help in preparing draft material for the WBS, estimates and this record. I checked all the content, the calculations and the schedule in ProjectLibre, and I can explain every diagram and number in this record.

## References

1. Anil Kumar K, "BCSE301P Software Engineering Lab – Experiment 2: Work breakdown structure and estimation," lab manual, SCOPE, VIT Vellore, Dec. 2026.
2. B. W. Boehm, Software Engineering Economics. Englewood Cliffs, NJ: Prentice Hall, 1981.
3. Project Management Institute, Practice Standard for Work Breakdown Structures, 3rd ed. Newtown Square, PA: PMI, 2019.
4. Project Management Institute, A Guide to the Project Management Body of Knowledge (PMBOK Guide), 7th ed. Newtown Square, PA: PMI, 2021.
5. R. S. Pressman and B. R. Maxim, Software Engineering: A Practitioner's Approach, 9th ed. New York: McGraw-Hill, 2020.
6. I. Sommerville, Software Engineering, 10th ed. Boston: Pearson, 2016.
7. D. G. Malcolm, J. H. Roseboom, C. E. Clark and W. Fazar, "Application of a technique for research and development program evaluation," Operations Research, vol. 7, no. 5, pp. 646–669, 1959.
8. J. E. Kelley and M. R. Walker, "Critical-path planning and scheduling," in Proc. Eastern Joint IRE-AIEE-ACM Computer Conf., 1959, pp. 160–173.
9. K. Beck and C. Andres, Extreme Programming Explained: Embrace Change, 2nd ed. Boston: Addison-Wesley, 2004.
10. ProjectLibre, "ProjectLibre – open source project management," https://www.projectlibre.com
11. JGraph Ltd, "draw.io desktop," https://www.drawio.com
