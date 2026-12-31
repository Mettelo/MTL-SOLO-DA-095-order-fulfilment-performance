# Acceptance criteria — Order Fulfilment and Late Delivery Performance

## Data readiness (mandatory)
Open every approved input and inspect ≥5 rows/cells; confirm exact schema, period and grain, correct source and reuse terms, source size/hash, download date, row counts and scope. Save evidence in D1. If download fails, use documented equivalent route or obtain Mettelo approval; no made-up rows or alternate dataset. Pending source packs must not be marked ready.

## Scenario-specific validation

| Test | Pass condition | Evidence |
|---|---|---|
| T1 | 5,000 distinct selected Order IDs if source has ≥5,000; all source lines for selected IDs retained; only eight allowlisted fields in scoped extract. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T2 | Exactly one row per eligible order; inconsistent, cancelled and invalid mutually exclusive; raw sample distinct orders = excluded + eligible; duplicate item IDs documented. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T3 | Late iff actual days > scheduled, delay=max(actual−scheduled,0); 0≤late rate≤1; segment mean delay computed among late orders only, blank if none. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T4 | All segment counts sum to overall eligible and late count; late_order_share = late_orders / total late orders (null if zero); ≥30 eligibility; priority ranking correct. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |
| T5 | Five order-level checks including multi-line and non-late where available; no identifiers beyond order keys and no customer fields. | Record actual count/value and source or output row/formula; status PASS/FAIL/BLOCKED. |

## Sign-off gates
| Gate | Pass condition |
|---|---|
| A1 | D1 actual approved data opened and provenance complete; Q1–Q5 and scope recorded. |
| A2 | D2 same results when rerun from approved inputs; correct grain, filters, missing values and exclusions; no hidden manual steps. |
| A3 | D3 CSV header/order, row coverage and calculations meet [deliverables](DELIVERABLES.md), including `outputs/overall_fulfilment.csv`, `outputs/review_segments.csv`; report quantitatively answers all Q1–Q5. |
| A4 | All three charts labelled with units, dates, cohort and source; figures trace to summary; T1–T5 executed, five source checks recorded; no unresolved material discrepancy. |
| A5 | D5 follows the decision rule below with evidence, comparator, practical owner/timeframe/KPI and limitations. |
| A6 | D6 repository is the participant's assigned delivery repository under Mettelo, reviewer has access; tag and SHA match, contributions/attribution complete; no prohibited data committed. |

## Decision rule
Use deterministic 5,000-order cohort; eligible segments have ≥30 valid orders. Sort positive late order counts descending (tie higher late rate). Choose up to two, show rate vs overall rate and mean late-day delay; if segment is not above overall rate, note volume rather than high rate. Do not infer cause without carrier/route data.

Material gate or test failure blocks sign-off. Unknown, unavailable, suppressed or excluded values must be stated; a BLOCKED test is not a pass. No marks for fictional findings.