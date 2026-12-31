# Order Fulfilment and Late Delivery Performance

**Project:** MTL-SOLO-DA-095 · **Solo** · Supply chain · logistics analyst · **Level:** beginner–intermediate · **Estimated effort:** 8–12 hours

## 1. The problem you will solve
You are a solo analyst reporting to the **Fulfilment Operations Manager** in a simulated commission using real published data.

A fulfilment operations manager can investigate two shipping-mode/region segments this month to improve promise reliability. Line-item datasets can double count an order and customer data must not be distributed. Build a privacy-safe, order-level view of actual versus scheduled shipping days, identify where late orders concentrate, and recommend the operational evidence to collect.

**Decision and success outcome:** Use deterministic 5,000-order cohort; eligible segments have ≥30 valid orders. Sort positive late order counts descending (tie higher late rate). Choose up to two, show rate vs overall rate and mean late-day delay; if segment is not above overall rate, note volume rather than high rate. Do not infer cause without carrier/route data.

**Scope:** DataCo historical supply-chain order data; deterministic 5,000 distinct-order sample, all their lines, order grain; no customer personal data, payment details or named people.

## 2. Get your data before analysis


## Exact input files

| Local filename | Official source |
|---|---|
| `DataCoSupplyChainDataset.csv` | [Open/download](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |

**Publisher page:** [Source and documentation](https://data.mendeley.com/datasets/8gx2fvg2k6/1)

**Fallback:** [Publisher or documented alternative](https://doi.org/10.17632/8gx2fvg2k6.1)

**Expected size/scope:** Original CSV about 91.5 MB; reduced 5,000-order scoped CSV is much smaller.

Open Mendeley V1; select DataCoSupplyChainDataset.csv and Download (or download the archive and extract that file only). Keep it locally outside Git. Run supplied scripts/prepare_supply_chain.py from repo root with source file path; it creates data/raw/orders_scoped.csv containing only allowlisted fields. Download the accompanying DescriptionDataCoSupplyChain.csv (3.36 KB) for field meanings. Only the owner should handle the original 91.5 MB file outside GitHub and participant portal; distribute orders_scoped.csv after the privacy-safe script and check. If download is unavailable, request the exact scoped CSV from Mettelo; do not use unrelated Kaggle mirrors.

**Required data fields:** Order Id, Order Item Id, Days for shipping (real), Days for shipment (scheduled), Shipping Mode, Order Region, Delivery Status, Order Status. No customer fields.

**Licence and attribution:** CC BY 4.0; Fabian Constante, Fernando Silva and António Pereira, DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Mendeley Data V1; cite DOI. Licence does not waive privacy: do not redistribute original customer fields.

**Data readiness (31 December 2026):** SOURCE ROUTE IDENTIFIED — original payload has not been downloaded or opened in this workspace. Before participant release, Mettelo should validate the download/import and optionally upload a fixed source pack.




Follow [exact download and access guide](data/DOWNLOAD_GUIDE.md) and [data access verification](data/ACCESS_VERIFICATION.md). Open approved files, inspect five source rows/cells, record provenance and source fields, then start analysis. Do not use an unapproved substitute. If Mettelo has supplied the reduced orders_scoped.csv, use it; do not download the original 91.5 MB as a participant unless approved and necessary.

## 3. Business questions
Q1. What proportion of eligible orders is late?

Q2. Which shipping-mode/region combinations contribute the most distinct late orders?

Q3. Which combinations have ≥30 eligible orders and how do late rates compare to overall?

Q4. How large is delay among late orders?

Q5. Which two specific segments should operations investigate first?

## 4. How to complete it
1. Owner first downloads original Mendeley CSV locally outside any repository; from project root run python scripts/prepare_supply_chain.py "C:/Downloads/DataCoSupplyChainDataset.csv". Participants use orders_scoped.csv only when provided; see official fallback if not yet supplied.
2. Power Query: group by Order Id, check unique mode/region/status/day values; deduplicate exact repeated item rows, quarantine conflicts; collapse to one order. Assign exclusions in required order; keep counts.
3. For valid orders create late_flag=IF(actual>scheduled,1,0) and delay=max(actual−scheduled,0); pivot group by mode and region; mean_delay_days uses only late orders. Rank count among eligible.

Illustrative example (fictional numbers): Actual 5 days, scheduled 3 days, delay 2 days and late_flag=1; a 3-day actual against 3 scheduled is on time.

Tools: Excel/Power Query, Python or SQL; one reproducible approach is sufficient. Power BI optional. [Detailed analysis/output specification](project/ANALYSIS_SPECIFICATION.md) and [local build guide](project/LOCAL_BUILD_GUIDE.md).

## 5. Deliverables
| ID | Required files | Specific acceptance evidence |
|---|---|---|
| D1 | `docs/01-discovery/requirements.md`, `data/metadata/SOURCE_MANIFEST.md`, `data/source_manifest.csv` | Stakeholder, decision, Q1–Q5, scope/field mapping; filenames, source/version, retrieval date, size/hash, row counts, five source checks and licence/portal access. |
| D2 | Editable `analysis/analysis.xlsx`, `analysis/analysis.ipynb` or `analysis/analysis.sql`; `data/processed/clean_data.csv`; `docs/02-implementation/method_log.md` | Reproducible from approved source, grain one order (collapse line rows after checking consistency); all filters/formulas/exclusion logic documented. |
| D3 | `outputs/summary.csv`, `outputs/overall_fulfilment.csv`, `outputs/review_segments.csv`, `outputs/data_quality.csv`, `outputs/quality_log.csv`, `outputs/report.pdf` or `outputs/report.md` | Exactly specified headers/rows and all five questions answered quantitatively. Three required visuals (below) and source/period/units/denominators labelled. |
| D4 | `docs/03-validation/test_results.csv`, `docs/03-validation/source_spot_checks.csv` | T1–T5 expected, actual, evidence, pass/fail/blocked and disposition; ≥5 independent checks, no unresolved material issue. |
| D5 | `docs/04-handover/recommendation.md` | Apply stated prioritisation rule; actual value, comparator, linked evidence, owner, next step, due date or timeframe, follow-up metric and limitation for each proposed review. |
| D6 | `submission/FINAL_SUBMISSION.md`, `CONTRIBUTIONS.md` | Assigned delivery repository under Mettelo, exact final commit SHA/tag, artifact links, source/AI disclosure and repeatability instructions. |

### Exact CSV outputs

| Path | Columns in order | Grain/required coverage |
|---|---|---|
| `data/processed/clean_data.csv` | `order_id,shipping_mode,order_region,actual_days,scheduled_days,order_status,late_flag` | one order (collapse line rows after checking consistency) |
| `outputs/summary.csv` | `shipping_mode,order_region,eligible_orders,late_orders,late_rate,mean_delay_days,late_order_share,eligible_segment` | all shipping-mode × region combinations, Unknown if applicable |
| `outputs/overall_fulfilment.csv` | `sample_orders,excluded_cancelled,excluded_invalid,excluded_inconsistent,eligible_orders,late_orders,late_rate,mean_late_delay_days` | One row; exclusions mutually exclusive (inconsistent first, cancelled second, invalid third). |
| `outputs/review_segments.csv` | `shipping_mode,order_region,eligible_orders,late_orders,late_rate,overall_late_rate,mean_delay_days,review_rank,investigation_question` | Up to two eligible priority segments, no individual details. |
| `outputs/data_quality.csv` | `check_id,input_count,retained_count,excluded_count,missing_count,reason,unit` | One row per meaningful filter or quality check; don't add overlapping counts. |
| `outputs/quality_log.csv` | `check_id,issue,affected_rows,action,evidence` | One row per material issue or empty header if none. |
| `docs/03-validation/source_spot_checks.csv` | `check_id,source_file,source_locator,metric,expected,actual,status,evidence` | At least five independent checks. |

Use blank CSV cells for not available, not zero. Record units: percentages as proportions unless header says pct/pp; `*_pp` is percentage-point number, `*_pct` is percentage number. Do not round before calculation; display in suitable units, with rounding noted.

### Decision pack
- One-page decision summary, followed by methods, data quality and limitations (2–4 pages total or equivalent Markdown).
- Chart 1: Late-order rate by shipping mode/region (n≥30 highlighted).
- Chart 2: Pareto of late-order count by mode/region.
- Chart 3: Distribution of positive delay days, or mean late-delay by segment.
- Each conclusion links to a relevant table/chart and numerical result, with scope/denominator.
- Provide editable source, not screenshot-only. Supporting tables must be exports of the analysis or traceable calculations.

## 6. Acceptance criteria
- T1: 5,000 distinct selected Order IDs if source has ≥5,000; all source lines for selected IDs retained; only eight allowlisted fields in scoped extract.
- T2: Exactly one row per eligible order; inconsistent, cancelled and invalid mutually exclusive; raw sample distinct orders = excluded + eligible; duplicate item IDs documented.
- T3: Late iff actual days > scheduled, delay=max(actual−scheduled,0); 0≤late rate≤1; segment mean delay computed among late orders only, blank if none.
- T4: All segment counts sum to overall eligible and late count; late_order_share = late_orders / total late orders (null if zero); ≥30 eligibility; priority ranking correct.
- T5: Five order-level checks including multi-line and non-late where available; no identifiers beyond order keys and no customer fields.

Use [full acceptance criteria](project/ACCEPTANCE_CRITERIA.md), [assessment rubric](project/ASSESSMENT_RUBRIC.md) and validation log. Data ready, all D1–D6, correct checks, traceability and own Mettelo delivery repository are mandatory. Material errors block sign-off.

## 7. Submit your work
Create/use your assigned **private repository under the Mettelo GitHub organisation** (recommended naming pattern `MTL-SOLO-DA-095-<github-username>`, unless assigned another name). Never commit your solution to this master challenge. Accept invitation, select owner Mettelo, upload authored files, commit and tag `v1.0-mettelo-submission`. If organisation permission is missing, request provisioning. Submit exact URL, tag and final SHA using the designated Mettelo submission channel. Full [submission guide](submission/SUBMISSION_GUIDE.md) and [final submission template](submission/FINAL_SUBMISSION.md).

## 8. Project navigation
[Getting started](project/GETTING_STARTED.md) · [Project brief](project/PROJECT_BRIEF.md) · [Data download](data/DOWNLOAD_GUIDE.md) · [Analysis specification](project/ANALYSIS_SPECIFICATION.md) · [Deliverables](project/DELIVERABLES.md) · [Acceptance](project/ACCEPTANCE_CRITERIA.md) · [Submission](submission/SUBMISSION_GUIDE.md)
