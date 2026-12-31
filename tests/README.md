# Tests

Run structural check with `python scripts/check_inputs.py` from repo root. It is not a substitute for analytical validation. Perform and record:

T1 — Sample contains 5,000 distinct order IDs if source has at least 5,000; includes their lines; no PII columns.

T2 — Unique order IDs after roll-up; log inconsistent and cancelled orders.

T3 — Late flag = actual > scheduled, rates 0–1; negative days excluded.

T4 — Segment totals reconcile to eligible order count; small segments flagged.

T5 — Five manually verified orders and no causal claim.

Record five independent source spot checks and document any discrepancy before submission.