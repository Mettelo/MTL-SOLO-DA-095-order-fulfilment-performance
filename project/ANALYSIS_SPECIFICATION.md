# Analysis specification — Order Fulfilment and Late Delivery Performance

## Decision
Use deterministic 5,000-order cohort; eligible segments have ≥30 valid orders. Sort positive late order counts descending (tie higher late rate). Choose up to two, show rate vs overall rate and mean late-day delay; if segment is not above overall rate, note volume rather than high rate. Do not infer cause without carrier/route data.

## Walkthrough
1. Owner first downloads original Mendeley CSV locally outside any repository; from project root run python scripts/prepare_supply_chain.py "C:/Downloads/DataCoSupplyChainDataset.csv". Participants use orders_scoped.csv only when provided; see official fallback if not yet supplied.
2. Power Query: group by Order Id, check unique mode/region/status/day values; deduplicate exact repeated item rows, quarantine conflicts; collapse to one order. Assign exclusions in required order; keep counts.
3. For valid orders create late_flag=IF(actual>scheduled,1,0) and delay=max(actual−scheduled,0); pivot group by mode and region; mean_delay_days uses only late orders. Rank count among eligible.

**Illustrative calculation (fictional):** Actual 5 days, scheduled 3 days, delay 2 days and late_flag=1; a 3-day actual against 3 scheduled is on time.

## Output contract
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

## Questions
Q1. What proportion of eligible orders is late?

Q2. Which shipping-mode/region combinations contribute the most distinct late orders?

Q3. Which combinations have ≥30 eligible orders and how do late rates compare to overall?

Q4. How large is delay among late orders?

Q5. Which two specific segments should operations investigate first?

## Validation
See [acceptance criteria](ACCEPTANCE_CRITERIA.md).