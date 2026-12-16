# Canteen Pre-order and Token System

**Course:** BCSE301P Software Engineering Lab  
**Faculty:** Prof. Anil Kumar K, SCOPE, VIT Vellore  
**Student:** Chiranjeevi Srinivas R (`24BCE0810`)  
**Repository:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P  
**Project Board:** https://github.com/users/chiranjeevisrinivas676-a11y/projects/2/views/1  
**Issues Backlog:** https://github.com/chiranjeevisrinivas676-a11y/ChiranjeeviSrinivas-canteen-preorder-token-system-24BCE0810-BCSE301P/issues  

## Project Overview

The Canteen Pre-order and Token System is a web-based ordering and counter queue management application built for college campus dining. Students browse real-time menu availability, reserve a pickup time slot, pay through a simulated payment gateway, and receive a sequential collection token. Canteen staff track incoming paid orders on a live kitchen queue, update preparation states, and close tokens at pickup, while administrators manage menu stock and daily slot capacities.

## Aim and Expected Outcomes (Experiment 1)

- **Aim:** Analyse the project's technical risks, requirement volatility, and feedback needs, evaluate candidate software process models using a weighted decision matrix, and tailor the highest-scoring model for an individual semester build.
- **Selected Process Model:** **Extreme Programming (XP)** (score `4.55 / 5.00`), tailored with a GitHub Projects Kanban board for backlog flow and explicit documentation checkpoints for Experiments 2–10.
- **Expected Outcomes:**
  1. Clear comparison of classical, evolutionary, and agile process models from the lab specification.
  2. Justified selection of Extreme Programming (XP) backed by a weighted scoring matrix in Excel (`docs/exp01-process-model/exp1-decision-matrix.xlsx`).
  3. Baseline datasets (`datasets/`) and an initial 12-story product backlog ready for iterative implementation.

## Experiment 2: WBS and Estimation

- **WBS:** 7 deliverables and 21 work packages in four views (product, process, geographic, role) – `docs/exp02-wbs/wbs/*.drawio`, all passing the 100% rule.
- **Estimates:** Basic COCOMO for 3.1 KLOC = 7.87 person-months, 5.48 months, 1.44 people, INR 3.94 lakh; bottom-up PERT = 297 hours (INR 0.98 lakh) – `docs/exp02-wbs/exp2-estimation.xlsx`.
- **Schedule:** 14 Dec 2026 – 9 Mar 2027 (61.2 working days) after levelling, 12 weekly iteration-review milestones plus the Iteration 13 review as the deadline, 17-package critical path; ProjectLibre `.pod`, Gantt PDF and screenshots included; tag `exp2-final` – `docs/exp02-wbs/projectlibre/`.
- **Report:** `docs/exp02-wbs/exp2-wbs-estimation.md` and `docs/exp02-wbs/exp2-lab-record.docx`.

## Repository Structure

```text
canteen-preorder-token-system/
├── README.md
├── datasets/
│   ├── README.md
│   ├── canteen_menu.csv
│   ├── sample_orders.csv
│   ├── token_queue_log.csv
│   └── user_stories_backlog.csv
├── docs/
│   ├── exp01-process-model/
│   │   ├── exp1-process-model.md
│   │   ├── exp1-decision-matrix.xlsx
│   │   ├── exp1-backlog-user-stories.md
│   │   ├── exp1-lab-record.docx
│   │   ├── exp1-lab-record.pdf
│   │   └── screenshots/
│   ├── exp02-wbs/
│   │   ├── exp2-wbs-estimation.md
│   │   ├── exp2-wbs-dictionary.md
│   │   ├── exp2-estimation.xlsx
│   │   ├── exp2-lab-record.docx
│   │   ├── wbs/            (4 .drawio views + PNG)
│   │   ├── projectlibre/   (.xml import, .pod, Gantt PDF)
│   │   ├── figures/
│   │   └── screenshots/
│   ├── exp03-erd/
│   ├── exp04-dfd/
│   ├── exp05-behaviour/
│   ├── exp06-usecase-class/
│   ├── exp07-interaction/
│   ├── exp08-architecture/
│   ├── exp09-testing/
│   └── exp10-ui/
├── src/
├── tests/
│   └── validate_datasets.py
└── .github/
    └── workflows/
        └── ci.yml
```

## Datasets Included

| File | Description | Records |
| --- | --- | --- |
| `datasets/canteen_menu.csv` | Menu catalog with pricing, prep time, and daily stock counts | 15 items |
| `datasets/sample_orders.csv` | Pre-order transactions covering paid, pending, failed, and refunded states | 15 orders |
| `datasets/token_queue_log.csv` | Token issuance and counter collection timing records | 12 tokens |
| `datasets/user_stories_backlog.csv` | Initial product backlog with actors, priorities, and acceptance criteria | 12 stories |

## Verification

Run the dataset integrity checks locally with Python 3.12+:

```bash
python tests/validate_datasets.py
```
