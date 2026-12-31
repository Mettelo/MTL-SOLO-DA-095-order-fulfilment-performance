# Order Fulfilment and Late Delivery Performance

**Project:** MTL-SOLO-DA-095 · **Solo** · Supply chain · logistics analyst · **Level:** beginner–intermediate · **Estimated effort:** 8–12 hours

## 1. The case study

You are the analyst commissioned by the **Fulfilment Operations Manager**. A retailer needs to reduce missed promised delivery times and identify whether particular shipping modes or regions contribute disproportionate late-order volume.

**Business decision:** Prioritise two mode-region combinations for service-level investigation.

This is a simulated business commission using real public data, not a claim of work commissioned by the data publisher. One participant owns all stages; no team, paid cloud service or advanced machine learning is required.

**Scope:** DataCo historical supply-chain order data; deterministic 5,000 distinct-order sample, all their lines, order grain; no customer personal data, payment details or named people.

## 2. Get the data first

## Exact input files

| Local filename | Official source |
|---|---|
| `DataCoSupplyChainDataset.csv` | [Open/download](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |

**Publisher page:** [Source and documentation](https://data.mendeley.com/datasets/8gx2fvg2k6/1)

**Fallback:** [Publisher or documented alternative](https://doi.org/10.17632/8gx2fvg2k6.1)

**Expected size/scope:** Original CSV about 91.5 MB; reduced 5,000-order scoped CSV is much smaller.

Open Mendeley V1; select DataCoSupplyChainDataset.csv and Download (or download the archive and extract that file only). Keep it locally outside Git. Run supplied scripts/prepare_supply_chain.py from repo root with source file path; it creates data/raw/orders_scoped.csv containing only allowlisted fields. If download is unavailable, request the exact scoped CSV from Mettelo; do not use unrelated Kaggle mirrors.

**Required data fields:** Order Id, Order Item Id, Days for shipping (real), Days for shipment (scheduled), Shipping Mode, Order Region, Delivery Status, Order Status. No customer fields.

**Licence and attribution:** CC BY 4.0; Fabian Constante, Fernando Silva and António Pereira, DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Mendeley Data V1; cite DOI. Licence does not waive privacy: do not redistribute original customer fields.

**Data readiness (31 December 2026):** SOURCE ROUTE IDENTIFIED — original payload has not been downloaded or opened in this workspace. Before participant release, Mettelo should validate the download/import and optionally upload a fixed source pack.


Read [download guide](data/DOWNLOAD_GUIDE.md) and [data access verification](data/ACCESS_VERIFICATION.md) before importing. If the file is unavailable, follow the fallback above and contact Mettelo only if both routes fail; do not invent the dataset. Raw data goes in `data/raw/`. 

## 3. Questions to answer

Q1 — What share of eligible orders is late?

Q2 — Which modes and regions account for most late orders?

Q3 — Which segments have high rate and sufficient volume?

Q4 — How large is late delay?

Q5 — Where should logistics investigate routing or capacity?

## 4. How to complete the project

1. Use the supplied privacy-safe sample script or Mettelo scoped CSV; verify order and order item IDs; never upload original source.
2. Collapse item rows per order; quarantine inconsistent mode, region, status or day values rather than selecting arbitrarily.
3. Exclude cancelled and missing/negative-day orders; report exclusions; late = actual days > scheduled days, delay = max(actual−scheduled,0).
4. Compute late volume/rate by shipping mode and region; rank only groups with ≥30 eligible orders, show counts and contribution to total late orders.
5. Recommend two high-volume/high-rate segments with concrete next operational checks; no conversion of delivery status into the target without validation.

**Illustrative calculation (fictional numbers):** Actual 5 days, scheduled 3 days, delay 2 days and late_flag=1; a 3-day actual against 3 scheduled is on time.

Recommended tools: Excel/LibreOffice for small CSVs, Power Query for JSON and workbooks, or Python/pandas or SQL. Choose one reproducible workflow; Power BI is optional for visuals, not a requirement.

## 5. Deliverables

| ID | Deliverable and exact submission location | Minimum acceptance |
|---|---|---|
| D1 | `docs/01-discovery/analysis_plan.md` + completed `data/source_manifest.csv` | Decision, Q1–Q5, scope, source URLs, actual download date and version, row counts, exclusions and data limitations. |
| D2 | `analysis/analysis.xlsx`, `analysis/analysis.ipynb` or `analysis/analysis.sql` plus import/run instructions; `data/processed/clean_data.csv` | Repeatable source-to-clean-to-output workflow; cleaned grain: one order (collapse line rows after checking consistency); fields as specified below. |
| D3 | `outputs/summary.csv` + `outputs/report.pdf` (or `report.md`) + editable analysis file | All Q1–Q5 answered with correct values, counts, denominators; three relevant visuals: Late rate by mode and region, late volume Pareto, delay distribution. |
| D4 | `docs/03-validation/test_results.csv` + `outputs/quality_log.csv` | T1–T5 passed or exception justified; at least five traced source checks; corrections/exclusions logged. |
| D5 | `outputs/recommendations.md` | 2–3 decision-ready actions, each with evidence, owner, timeframe, follow-up KPI and limitation. |
| D6 | `submission/FINAL_SUBMISSION.md` | Link to own repo/workspace; run instructions, file links, source credit and self-assessment; no raw restricted files. |

Clean CSV columns: `order_id,shipping_mode,order_region,actual_days,scheduled_days,order_status,late_flag`.

Summary CSV columns: `shipping_mode,order_region,eligible_orders,late_orders,late_rate,mean_delay_days,late_order_share,eligible_segment`.

Quality log columns: `check_id,issue,affected_rows,action,evidence`.


## 6. Acceptance and success

T1 — Sample contains 5,000 distinct order IDs if source has at least 5,000; includes their lines; no PII columns.

T2 — Unique order IDs after roll-up; log inconsistent and cancelled orders.

T3 — Late flag = actual > scheduled, rates 0–1; negative days excluded.

T4 — Segment totals reconcile to eligible order count; small segments flagged.

T5 — Five manually verified orders and no causal claim.

Success means evidence is complete, traceable, repeatable and actionable. No target business improvement is assumed from historical data. Read [acceptance criteria](project/ACCEPTANCE_CRITERIA.md) and [assessment rubric](project/ASSESSMENT_RUBRIC.md).

## 7. Where to work

- [Getting started](project/GETTING_STARTED.md) and [local build](project/LOCAL_BUILD_GUIDE.md)
- [Business context](project/BUSINESS_CONTEXT.md) and [project brief](project/PROJECT_BRIEF.md)
- [Data sources](data/DATA_SOURCES.md), [download guide](data/DOWNLOAD_GUIDE.md), [source register](data/SOURCE_REGISTER.md)
- [Deliverables](project/DELIVERABLES.md), [traceability](project/REQUIREMENTS_TRACEABILITY.md), [success metrics](project/SUCCESS_METRICS.md)
- [Analysis](analysis/README.md), [outputs](outputs/README.md), [tests](tests/README.md)

## 8. Submission

Use your own authorised workspace/repository; preserve the original Mettelo brief. Complete [submission guide](submission/SUBMISSION_GUIDE.md) and [final submission](submission/FINAL_SUBMISSION.md). Do not share private data, raw restricted files or credentials. Credit Mettelo as the project brief and the original publisher as data source.
