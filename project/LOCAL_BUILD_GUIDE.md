# Local build guide

## Choose your workflow

- Excel: Data > Get Data > From Text/CSV, JSON or Workbook. For semicolon CSV set delimiter; for JSON expand list/record in Power Query. Save original data separately and add calculated columns/pivots on new sheets. LibreOffice works for CSV; use Python to flatten JSON if needed.
- Python: install Python 3, then optionally `python -m pip install pandas openpyxl matplotlib`. Place your notebook/script in analysis/ and use relative paths. Export CSV with headers and without row index. No cloud credential needed.
- SQL: import a clean CSV into a local engine (DuckDB/SQLite); retain import steps, SQL file and exported results.

## Exact project workflow
1. Use the supplied privacy-safe sample script or Mettelo scoped CSV; verify order and order item IDs; never upload original source.
2. Collapse item rows per order; quarantine inconsistent mode, region, status or day values rather than selecting arbitrarily.
3. Exclude cancelled and missing/negative-day orders; report exclusions; late = actual days > scheduled days, delay = max(actual−scheduled,0).
4. Compute late volume/rate by shipping mode and region; rank only groups with ≥30 eligible orders, show counts and contribution to total late orders.
5. Recommend two high-volume/high-rate segments with concrete next operational checks; no conversion of delivery status into the target without validation.



**Expected cleaned grain:** one order (collapse line rows after checking consistency). **Columns:** `order_id,shipping_mode,order_region,actual_days,scheduled_days,order_status,late_flag`. Save to `data/processed/clean_data.csv`.

**Output columns:** `shipping_mode,order_region,eligible_orders,late_orders,late_rate,mean_delay_days,late_order_share,eligible_segment`. Save to `outputs/summary.csv`.

**Worked example — not source data:** Actual 5 days, scheduled 3 days, delay 2 days and late_flag=1; a 3-day actual against 3 scheduled is on time.

Use source documentation for definitions. Do not quietly drop rows: record exclusions and reasons. Avoid putting raw external data into your public repository unless redistribution is permitted.
