# ProjectLibre plan

`exp2-schedule-projectlibre.xml` is the plan in MS Project XML format, which ProjectLibre opens directly.

## Steps used to produce the `.pod` and Gantt PDF

1. ProjectLibre → **File → Open** → `exp2-schedule-projectlibre.xml`.
2. Check the project start date is **Mon 14 Dec 2026** (Project → Project Information).
3. Check the 21 work packages are indented under the 7 deliverables, with Te as duration and finish-to-start links.
4. Check the resource **Chiranjeevi Srinivas R** is assigned at 50% to every work package.
5. Levelling demo: delete the predecessor 4.3 on task 5.1 → View → **Histogram** shows 150% in early January → add the link back → overload gone.
6. View → **Network** and Gantt: the critical path (red) runs 7.1 → 7.2 → 7.3 → 2.1 … 6.3 → 7.5, finishing 9 Mar 2027.
7. **Project → Save Baseline**.
8. **File → Save As** → `exp2-schedule.pod`.
9. Gantt view → **File → Print / Save as PDF** → `exp2-gantt.pdf`.
