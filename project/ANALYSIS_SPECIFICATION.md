# Analytical requirements — Order Fulfilment and Late Delivery Performance

## Assignment
Identify up to two shipping-mode/region combinations for operational review, comparing the number and rate of delayed orders with the overall delivery performance. Explain what information the logistics team needs to establish the underlying cause.

## Scope
Approved deterministic sample of up to 5,000 distinct DataCo orders, retaining the lines needed to assess order-level consistency. Analyse actual versus scheduled shipping days. Exclude cancelled orders, inconsistent orders and invalid day values from eligible performance; show exclusion counts. No customer details, carrier causality or guaranteed savings.

## Requirements
1. Establish one eligible record per order and account for excluded orders. Define late as actual shipping days greater than scheduled days.
2. Calculate order volume, late order count, late-order rate and the positive delay in days. Compare shipping-mode and region combinations with the overall late rate; restrict prioritisation to segments with at least 30 eligible orders.
3. Identify where late-order volume is concentrated and distinguish a high-volume segment from a particularly high-rate segment. Summarise delay severity among late orders.
4. Select up to two operational priorities, showing the specific evidence and questions about routing, fulfilment capacity or carrier performance that require investigation.

## Expected evidence
### Deliverable 1 — Order-level delivery analysis
- An editable order-level analytical dataset and segment comparison including eligible orders, late orders, rate, average delay among late orders and share of late-order volume. Show shipping-mode/region combinations and explicit overall totals.
- Include the selected-order cohort and exclusion reconciliation and document how multi-line, inconsistent and cancelled orders were treated. Do not include any personal customer fields.

Acceptable format: an editable workbook, SQL project, notebook/script, BI model, or equivalent working analysis with accessible supporting data or source references.

### Deliverable 2 — Fulfilment performance review
- An operational delivery performance dashboard or report showing overall order eligibility and delivery reliability, segmented late order volume and rate, and delay severity. Present sample sizes and mark segments below the 30-order review threshold.
- Provide an evidence-led comparison for the two highest-priority segments; indicate whether each priority is driven by count, rate or both.

Acceptable format: dashboard, analytical report or presentation, with supporting figures/tables and an accessible export or preview if the authoring platform requires a licence or login.

### Deliverable 3 — Shipping-segment investigation plan
- A targeted fulfilment improvement review plan for up to two combinations. For each include its actual late rate and count, overall comparator, likely investigation areas (not unsupported causal claims), responsible operational role and a practical monitoring KPI.

Acceptable format: concise action brief, written recommendations or a clearly labelled recommendation section within Deliverable 2. The three outcomes must be identifiable; they need not be three separate files.

You may use any suitable analytical or reporting tools, including Excel, Power BI, Tableau, SQL, Python, R, Google Sheets, or a combination. A dashboard is not mandatory if an analytical report communicates the required evidence clearly. No specific language, software licence, dashboard layout or file format is prescribed. The submitted analytical work must be editable or reproducible with the chosen tools; a screenshot alone is not sufficient.

The example headers in templates/ are optional structures. Preserve the analytical meaning and coverage of the deliverables, not a particular CSV header order.