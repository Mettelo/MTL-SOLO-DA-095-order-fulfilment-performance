# Local build guide

## Choose your workflow

- Excel: Data > Get Data > From Text/CSV, JSON or Workbook. For semicolon CSV set delimiter; for JSON expand list/record in Power Query. Save original data separately and add calculated columns/pivots on new sheets. LibreOffice works for CSV; use Python to flatten JSON if needed.
- Python: install Python 3, then optionally `python -m pip install pandas openpyxl matplotlib`. Place your notebook/script in analysis/ and use relative paths. Export CSV with headers and without row index. No cloud credential needed.
- SQL: import a clean CSV into a local engine (DuckDB/SQLite); retain import steps, SQL file and exported results.

## Exact project workflow
1. Owner first downloads original Mendeley CSV locally outside any repository; from project root run python scripts/prepare_supply_chain.py "C:/Downloads/DataCoSupplyChainDataset.csv". Participants use orders_scoped.csv only when provided; see official fallback if not yet supplied.
2. Power Query: group by Order Id, check unique mode/region/status/day values; deduplicate exact repeated item rows, quarantine conflicts; collapse to one order. Assign exclusions in required order; keep counts.
3. For valid orders create late_flag=IF(actual>scheduled,1,0) and delay=max(actual−scheduled,0); pivot group by mode and region; mean_delay_days uses only late orders. Rank count among eligible.

**Scope**: DataCo historical supply-chain order data; deterministic 5,000 distinct-order sample, all their lines, order grain; no customer personal data, payment details or named people.

**Illustrative calculation:** Actual 5 days, scheduled 3 days, delay 2 days and late_flag=1; a 3-day actual against 3 scheduled is on time.

**Output contract:** [analysis specification](ANALYSIS_SPECIFICATION.md) and [deliverables](DELIVERABLES.md). Export exact required CSVs, not just screenshots. Record excluded rows, preserve source and rerun workflow.