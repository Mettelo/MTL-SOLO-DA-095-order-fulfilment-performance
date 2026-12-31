# Validation

Complete test_results.csv and add five manual source spot checks with source row, calculation, expected and actual. Record all issues in outputs/quality_log.csv.

T1 — Sample contains 5,000 distinct order IDs if source has at least 5,000; includes their lines; no PII columns.

T2 — Unique order IDs after roll-up; log inconsistent and cancelled orders.

T3 — Late flag = actual > scheduled, rates 0–1; negative days excluded.

T4 — Segment totals reconcile to eligible order count; small segments flagged.

T5 — Five manually verified orders and no causal claim.
