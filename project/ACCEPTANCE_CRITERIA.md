# Acceptance criteria

## Functional tests
T1 — Sample contains 5,000 distinct order IDs if source has at least 5,000; includes their lines; no PII columns.

T2 — Unique order IDs after roll-up; log inconsistent and cancelled orders.

T3 — Late flag = actual > scheduled, rates 0–1; negative days excluded.

T4 — Segment totals reconcile to eligible order count; small segments flagged.

T5 — Five manually verified orders and no causal claim.

## Definition of done
- AC1: D1 includes exact original source/versions and input fields; all scope decisions documented.
- AC2: D2 workflow can be rerun from the documented inputs; no manual hidden calculations.
- AC3: D3 answers Q1–Q5 numerically, includes intended three visuals and clean/summary schemas; no invented results.
- AC4: D4 records T1–T5 with expected/actual/status and five independently traced values; unresolved material defects block submission.
- AC5: D5 supports the commissioned decision: Prioritise two mode-region combinations for service-level investigation. Actions include role, timeframe, KPI, evidence and caveat.
- AC6: D6 gives a working project link, attribution, rerun steps and actual limitation disclosure.

A failed check must be corrected or clearly justified; unavailable data is never marked as passed.
