# Experiment 1: Analysis and Identification of Suitable Process Models

**Course:** BCSE301P Software Engineering Lab  
**Faculty:** Prof. Anil Kumar K, SCOPE, VIT Vellore  
**Experiment:** 1 of 10  
**Date:** 15 December 2026  
**Repository:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P  
**GitHub Project Board:** https://github.com/users/chiranjeevisrinivas676-a11y/projects/2/views/1  
**GitHub Issues:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/issues  
**Git Tag:** `exp1-final`  

---

## 1. Project Title, Student Details and Roles

- **Project Title:** Canteen Pre-order and Token System (Project #3)
- **Student Name:** Chiranjeevi Srinivas R
- **Registration Number:** 24BCE0810
- **Project Mode:** Individual Project

Because this project is executed individually rather than in a four-person team, all four course roles are mapped to dedicated responsibilities within each weekly release cycle:

| Role | Responsibility Mapping (Individual Execution) |
| --- | --- |
| Product Owner | Maintains the product backlog, validates acceptance criteria, and keeps scope consistent across Experiments 1–10 |
| Architect | Designs the WBS, ERD, DFD, UML diagrams, and module structure using draw.io and standard modelling tools |
| Quality Lead | Writes test-first unit and integration checks, audits diagram consistency before merges, and tracks defect fixes |
| Repository & Release Owner | Manages feature branches, pull-request self-reviews, GitHub Projects board states, CI checks, and `exp*-final` tags |

### Aim, Tools and Expected Outcomes

- **Aim:** To analyse the characteristics of the Canteen Pre-order and Token System and justify the most suitable software process model using a weighted decision matrix.
- **Tools Used:** Visual Studio Code (1.96), Git (2.56.0), GitHub & GitHub Actions, Microsoft Excel / OOXML (`exp1-decision-matrix.xlsx`), Python (3.12.5) for dataset validation, draw.io (planned for Experiments 2–8).
- **Expected Outcomes:**
  1. Compare classical, evolutionary, and agile process models against project constraints.
  2. Identify project factors (volatility, risk, early release need, user availability, documentation need) that govern model fit.
  3. Select and tailor the highest-scoring model with a working backlog, datasets, and decision matrix spreadsheet.

---

## 2. Project Description

The Canteen Pre-order and Token System is a web application built to cut down counter congestion and waiting queues in a college canteen during peak break hours. Students sign in using their registration number, browse live menu availability, select a pickup time slot, place advance orders, and pay through a simulated payment gateway to receive a unique sequential collection token. Canteen staff view an ordered kitchen queue grouped by pickup slot, transition orders from `CONFIRMED` to `PREPARING`, `READY`, and `COLLECTED`, and verify tokens at handoff, while administrators adjust menu stock, pricing, and slot capacities. The primary design challenges are preventing duplicate orders from repeated clicks using idempotency keys, handling pending or failed payment callbacks without issuing invalid tokens, and keeping queue wait times predictable under lunch-hour load.

---

## 3. Project Characteristics

Each factor is rated on a scale from `1` (low) to `5` (high):

| Factor | Rating | One-line Reason |
| --- | :---: | --- |
| Requirement clarity | 3 | Core ordering and token workflow are known, while cancellation cutoffs and peak-slot caps need refinement. |
| Expected requirement change | 4 | Menu filtering, slot capacities, and staff queue screens are likely to change after early student and staff feedback. |
| Technical risk | 4 | Peak-hour concurrency, duplicate checkout clicks, and payment-state consistency require strict automated testing. |
| Need for early delivery | 5 | A working early release for menu browsing and order placement is needed quickly to validate usability. |
| Availability of users for feedback | 4 | Campus students and canteen staff are readily available to test short releases and suggest workflow adjustments. |
| Need for formal documentation or compliance | 3 | Course deliverables require structured design artefacts (ERD, DFD, UML) and payment audit logs, without heavy regulatory overhead. |

---

## 4. Models Considered

Six process models were shortlisted from the course specification to compare classical sequential, risk-driven, iterative-documented, flow-based, and engineering-centric agile approaches:

1. **Waterfall Model:** Executes requirements, design, implementation, testing, and deployment once in strict sequence. Works when requirements are locked upfront, but handles late changes poorly and delays user feedback until the end.
2. **V-Model:** Extends Waterfall by pairing every development phase with a corresponding test verification level. Strong for regulated systems needing rigid traceability, though expensive when UI or slot rules change.
3. **Spiral Model:** Combines iterative releases with explicit risk analysis in every cycle. Effective for large, high-risk systems, but its formal risk-assessment cycles add unnecessary overhead for a single-student web application.
4. **Unified Process (RUP):** A use-case-driven, architecture-centric iterative framework split into inception, elaboration, construction, and transition phases. Balances iteration and documentation, yet remains heavyweight for one developer.
5. **Kanban:** Manages continuous delivery through a visual board with explicit work-in-progress (WIP) limits. Fits steady flow and solo work well, though pure Kanban lacks fixed timeboxed release checkpoints unless paired with milestone dates.
6. **Extreme Programming (XP):** An agile model centered on short releases, test-first development (TDD), continuous integration, simple design, refactoring, and rapid user feedback. Fits small, fast-changing web builds where correctness under edge cases (payments and queues) matters.

---

## 5. Weighted Decision Matrix and Calculation

Criteria weights sum to `100`. Scoring scale: `1` = very poor fit, `2` = poor fit, `3` = moderate fit, `4` = good fit, `5` = excellent fit.

| Selection Criterion | Weight | Waterfall | V-Model | Spiral | Unified Process (RUP) | Kanban | Extreme Programming (XP) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Handles changing requirements | 25 | 1 | 1 | 3 | 3 | 4 | **5** |
| Early working release | 20 | 1 | 1 | 2 | 3 | 4 | **5** |
| Frequent user feedback | 20 | 1 | 1 | 3 | 3 | 4 | **5** |
| Risk control | 15 | 2 | 3 | 5 | 4 | 3 | **4** |
| Fits individual student project | 10 | 4 | 3 | 2 | 2 | 5 | **4** |
| Documentation and traceability | 10 | 5 | 5 | 4 | 5 | 3 | **3** |
| **Weighted Score (out of 5)** | **100** | **1.85** | **1.90** | **3.10** | **3.25** | **3.85** | **4.55** |
| **Rank** | — | **6** | **5** | **4** | **3** | **2** | **1** |

### Calculation

$$\text{Weighted Score} = \frac{\sum (\text{Weight} \times \text{Score})}{100}$$

- **Waterfall:** $(25\times1 + 20\times1 + 20\times1 + 15\times2 + 10\times4 + 10\times5) / 100 = 185 / 100 = \mathbf{1.85}$
- **V-Model:** $(25\times1 + 20\times1 + 20\times1 + 15\times3 + 10\times3 + 10\times5) / 100 = 190 / 100 = \mathbf{1.90}$
- **Spiral:** $(25\times3 + 20\times2 + 20\times3 + 15\times5 + 10\times2 + 10\times4) / 100 = 310 / 100 = \mathbf{3.10}$
- **Unified Process (RUP):** $(25\times3 + 20\times3 + 20\times3 + 15\times4 + 10\times2 + 10\times5) / 100 = 325 / 100 = \mathbf{3.25}$
- **Kanban:** $(25\times4 + 20\times4 + 20\times4 + 15\times3 + 10\times5 + 10\times3) / 100 = 385 / 100 = \mathbf{3.85}$
- **Extreme Programming (XP):** $(25\times5 + 20\times5 + 20\times5 + 15\times4 + 10\times4 + 10\times3) / 100 = 455 / 100 = \mathbf{4.55}$

All spreadsheet formulas (`SUM`, `SUMPRODUCT`, `RANK`) are stored in [exp1-decision-matrix.xlsx](exp1-decision-matrix.xlsx).

---

## 6. Selected Model and Justification

**Selected Process Model:** **Extreme Programming (XP)** (highest score: **4.55 / 5.00**).

Reasons tied directly to the Canteen Pre-order and Token System:

1. **Test-First Reliability for Payment & Token Logic:** XP enforces writing automated unit tests before feature code. In this project, idempotency keys (preventing duplicate charges), stock depletion checks, and preventing token issuance on `FAILED` or `PENDING` payments are non-negotiable invariants best protected by test-first checks.
2. **Short Releases for Peak-Hour Workflow Validation:** Weekly small releases allow students and canteen staff to inspect the menu screen, slot selector, and counter queue display early, surfacing practical UX gaps (such as sold-out indicators or queue sorting) before late-stage integration.
3. **Continuous Integration & Safe Refactoring:** Automated GitHub Actions checks run on every branch merge, letting the codebase evolve cleanly as new features (slot caps, refund logs, counter displays) are added across Experiments 2–10 without breaking earlier modules.
4. **Low Ceremony for a Solo Developer:** Unlike RUP or full Scrum ceremonies designed for multi-person teams, XP keeps planning lightweight through user stories and acceptance criteria while maintaining strict engineering discipline.

---

## 7. Tailoring: Iteration Length, Ceremonies, Artefacts, Tools & Datasets

### Iteration Cadence and Solo Adaptations

- **Iteration Length:** **1-week iterations** aligned with the lab schedule across Experiments 1–10.
- **Ceremonies (Tailored for Individual Work):**
  - *Weekly Planning (Monday, 20 mins):* Pull 1–2 user stories from the Kanban backlog (`docs/exp01-process-model/exp1-backlog-user-stories.md`) and define clear acceptance test cases before coding.
  - *Self-Review & Refactoring Gate (replacing live Pair Programming):* Every task is built on a dedicated branch (`feature/exp*-*`) and passes a structured self-review checklist plus automated tests before merging to `main`.
  - *Weekly Demo & Retrospective Note (Lab Session):* Present working outputs/diagrams to faculty or peers and adjust backlog priorities for the next iteration.
- **Combining XP with Kanban & Documentation Definition of Done:** To address XP's lower raw score (`3/5`) on formal documentation, the project uses a **GitHub Projects Kanban board** (`Backlog`, `Sprint`, `In progress`, `Review`, `Done`) and requires every experiment's Definition of Done to commit the corresponding architectural/design artefact before tagging `exp*-final`.

### Planned Artefacts Across Experiments 2–10

| Experiment | Focus | Target Repository Artefacts |
| --- | --- | --- |
| Exp 2 | Work Breakdown & Scheduling | `docs/exp02-wbs/` (WBS chart, ProjectLibre `.pod`, Gantt PDF) |
| Exp 3 | Data Modelling | `docs/exp03-erd/` (ERD `.mwb`, normalized `schema.sql`) |
| Exp 4 | Process Modelling | `docs/exp04-dfd/` (Context & Level-1/2 DFDs `.drawio`, data dictionary) |
| Exp 5 | Behavioural Modelling | `docs/exp05-behaviour/` (Order/Payment State & Activity diagrams) |
| Exp 6 | Object & Use-Case Modelling | `docs/exp06-usecase-class/` (Use Case & Class diagrams) |
| Exp 7 | Interaction Modelling | `docs/exp07-interaction/` (Sequence & Collaboration diagrams for checkout/token flow) |
| Exp 8 | Architecture Design | `docs/exp08-architecture/` (Layered component & deployment views) |
| Exp 9 | Automated & Load Testing | `docs/exp09-testing/` & `tests/` (Unit, Selenium UI, JMeter peak-hour scripts) |
| Exp 10 | UI Prototype & Final Build | `docs/exp10-ui/` & `src/` (Working web UI, end-to-end demo) |

### Datasets Identified and Included (`datasets/`)

| Dataset File | Records | Purpose in System & Later Experiments |
| --- | :---: | --- |
| `datasets/canteen_menu.csv` | 15 | Menu catalog with category, price (INR), prep duration, and daily stock limits |
| `datasets/sample_orders.csv` | 15 | Order records across `PAID`, `PENDING`, `FAILED`, `REFUNDED` states and `idempotency_key` values |
| `datasets/token_queue_log.csv` | 12 | Sequential token assignment, ready/collection timestamps, and counter wait times |
| `datasets/user_stories_backlog.csv` | 12 | Initial product backlog stories (`US-01` to `US-12`) with story points and acceptance criteria |

All datasets are validated automatically via `tests/validate_datasets.py` in GitHub Actions (`.github/workflows/ci.yml`).

### Tools Used

- **Version Control & Board:** Git `2.56.0`, GitHub Repository & GitHub Projects Kanban board
- **Spreadsheet & Calculation:** Microsoft Excel / OOXML (`docs/exp01-process-model/exp1-decision-matrix.xlsx`)
- **Documentation & Diagrams:** Visual Studio Code `1.96`, Markdown, draw.io (upcoming experiments)
- **Verification:** Python `3.12.5` (`tests/validate_datasets.py`), GitHub Actions CI

---

## 8. Risks of the Chosen Model and Mitigation

| Risk in XP / Project | Impact | Mitigation Strategy |
| --- | --- | --- |
| Absence of a live pair programmer in a solo project | Subtle logic or security bugs in payment/token code might go unnoticed | Enforce feature branches, a written pre-merge review checklist, and mandatory unit tests (`tests/`) before merging |
| Lightweight XP documentation drifting from design models | Diagrams (ERD, DFD, UML) can become outdated after code refactors | Add "Update corresponding `docs/exp*-*/` diagrams" to every iteration's Definition of Done |
| Scope creep from frequent feedback loops | Extra features (e.g., loyalty points or external wallet APIs) could delay core delivery | Freeze out-of-scope features in `Backlog` and enforce a Work-In-Progress limit of 2 active stories |
| Test-first setup overhead slowing early UI spikes | Delayed visual prototype for user feedback | Use short UI prototyping spikes before writing full UI tests, while keeping strict TDD on backend order/token logic |
| Duplicate checkout submissions during peak lunch load | Double orders or conflicting token numbers | Validate `idempotency_key` uniqueness and transactional token sequencing in automated tests (`validate_datasets.py` and Exp 9 JMeter load tests) |

---

## 9. Viva Questions and Answers

**Q1. Why is the waterfall model a poor fit for most web applications today?**

**Answer:** In waterfall, all requirements are fixed at the start and users see the product only at the end. Web applications change a lot after real users try them, so late changes in waterfall are slow and costly, and problems are found very late. For example, in my canteen system the staff may ask to change the order queue screen after the first trial, which waterfall cannot handle easily.

**Q2. How does the V-Model link each development phase to a test level?**

**Answer:** Each phase on the left side of the V has a matching test level on the right side. Requirements are checked by acceptance testing, system design by system testing, architecture (high-level) design by integration testing, and module (detailed) design by unit testing, with coding at the bottom of the V. The test plan for each level is written during its matching phase, so every requirement can be traced to a test.

**Q3. What is the difference between incremental and iterative development?**

**Answer:** Incremental development delivers the system in pieces, and each piece adds new finished features (for example, menu first, then payment, then tokens). Iterative development builds a rough version first and then improves the same features again and again in repeated cycles based on feedback. Agile methods like XP and Scrum use both: each iteration adds an increment and also improves earlier work.

**Q4. Why is risk analysis central to the spiral model?**

**Answer:** Every loop of the spiral starts by finding the biggest risks and reducing them (for example with a prototype or a quick test) before any engineering is done. The plan for the next loop depends on what risks are left, and the project can even be stopped if a risk is too high. So effort goes first to the parts most likely to fail. In my project, the main risks are payment failures and duplicate orders.

**Q5. When should a prototype be thrown away rather than evolved?**

**Answer:** A prototype should be thrown away when it was made quickly only to understand the requirements, for example a rough UI mock-up, with shortcuts, no tests, poor structure or the wrong technology. Building the real product on it would carry these weaknesses forward. It can be evolved only when it was built with proper design and quality and the requirements are mostly clear.

**Q6. Name the three Scrum roles, the five events and the three artefacts.**

**Answer:** Roles: Product Owner, Scrum Master and Developers. Events: the Sprint, Sprint Planning, Daily Scrum, Sprint Review and Sprint Retrospective. Artefacts: Product Backlog, Sprint Backlog and Increment.

**Q7. Which XP practices support quality, and how?**

**Answer:** Test-first development (TDD) means tests are written before code, so bugs are caught early and the tests protect against future breaks. Pair programming gives a constant code review. Continuous integration builds and tests every change, so errors are found the same day. Refactoring keeps the code clean, simple design avoids extra complexity, and small releases give fast user feedback. In my project I use TDD, CI with GitHub Actions and a self-review checklist in place of pair programming.

**Q8. Can a team combine two process models? Give an example.**

**Answer:** Yes. Real teams often mix models to cover each other's weak points. For example, CampusConnect uses Scrum with a one-week prototyping sprint (Sprint 0) to agree the UI first. My project uses XP engineering practices together with a Kanban board on GitHub Projects for visual flow and WIP limits. Banks often combine agile development with V-Model style traceability for regulators.

## 10. AI-Use Declaration

I used Claude, an AI assistant made by Anthropic, as a support tool during this experiment. It was used in the following ways:

- Understanding the topic: explaining the process models (Waterfall, V-Model, Incremental, Spiral, RUP, Scrum, Kanban and XP) and how they compare.
- Preparing draft material: the project characteristics, the weighted decision matrix, the justification for the selected model, the tailoring of XP (iteration length, ceremonies, artefacts and tools) and the risks with their mitigations.
- Viva preparation: drafting answers to the viva questions given in the lab sheet.
- Formatting: arranging this lab record and the Markdown report in the required format.

I did not use the AI output without checking it. I reviewed all of the draft material, checked the weights, scores and weighted totals in the decision matrix, made sure the selected model fits my own project (an individual project with peak-hour load, simulated payments and token generation), and corrected the content where it did not match my understanding.

I take full responsibility for the content of this record, and I can explain every model, score and decision in it.
