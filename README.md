# Order Fulfilment and Late Delivery Performance

**Project:** MTL-SOLO-DA-095 · **Solo project**  
**Career focus:** Supply-chain analyst / logistics analyst · **Stakeholder:** Fulfilment Operations Manager

## Business context and problem statement

A retailer is reviewing delivery reliability. Management can investigate only a small number of shipping-mode and regional combinations this month. The source dataset records order lines, so counting each line as a shipment could exaggerate the number of delayed orders. The manager needs a defensible order-level view of where missed delivery promises are concentrated.

## Your assignment

Identify up to two shipping-mode/region combinations for operational review, comparing the number and rate of delayed orders with the overall delivery performance. Explain what information the logistics team needs to establish the underlying cause.

**Scope:** Approved deterministic sample of up to 5,000 distinct DataCo orders, retaining the lines needed to assess order-level consistency. Analyse actual versus scheduled shipping days. Exclude cancelled orders, inconsistent orders and invalid day values from eligible performance; show exclusion counts. No customer details, carrier causality or guaranteed savings.

## Data and resources

**Data availability:** The participant-ready extract has not yet been received and validated. Do not redistribute or analyse the unapproved source file containing customer fields.

**How to download:** Open the original Mendeley V1 page and select **Download All** above the Files section (not the file preview). This is an administrator-only source; participants use `orders_scoped.csv` after preparation and approval.

| File | Access |
|---|---|
| `orders_scoped.csv` | Mettelo approved data pack (pending validation; request from Mettelo if unavailable) |
| `DataCoSupplyChainDataset.csv` | [Original source — administrator only](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |
| `DescriptionDataCoSupplyChain.csv` | [Field descriptions — same publisher page](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |

Participants should obtain `orders_scoped.csv` from the approved Mettelo data pack when available. The original `DataCoSupplyChainDataset.csv` (91.5 MB) is not a participant deliverable; it contains customer fields. Mettelo administrators should prepare the scoped file locally using [the privacy-safe preparation script](scripts/prepare_supply_chain.py) and verify it before release. Use `DescriptionDataCoSupplyChain.csv` for field definitions. Required fields: Order Id, Order Item Id, actual and scheduled shipping days, Shipping Mode, Order Region, Delivery Status and Order Status.

**Publisher:** [Source and documentation](https://data.mendeley.com/datasets/8gx2fvg2k6/1) · **Alternative access:** [Publisher or documented alternative](https://doi.org/10.17632/8gx2fvg2k6.1). [Detailed download guide](data/DOWNLOAD_GUIDE.md) · [Source/access status](data/ACCESS_VERIFICATION.md).

**Attribution and handling:** CC BY 4.0; Fabian Constante, Fernando Silva and António Pereira, DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Mendeley Data V1; cite DOI. Licence does not waive privacy: do not redistribute original customer fields. Keep restricted or large original inputs outside the delivery repository; provide source links or an approved accessible data path instead.

## Analytical requirements

Your approach is your decision. Your work must address the following questions and evidence requirements:

1. Establish one eligible record per order and account for excluded orders. Define late as actual shipping days greater than scheduled days.
2. Calculate order volume, late order count, late-order rate and the positive delay in days. Compare shipping-mode and region combinations with the overall late rate; restrict prioritisation to segments with at least 30 eligible orders.
3. Identify where late-order volume is concentrated and distinguish a high-volume segment from a particularly high-rate segment. Summarise delay severity among late orders.
4. Select up to two operational priorities, showing the specific evidence and questions about routing, fulfilment capacity or carrier performance that require investigation.

## Tools and approach

You may use any suitable analytical or reporting tools, including Excel, Power BI, Tableau, SQL, Python, R, Google Sheets, or a combination. A dashboard is not mandatory if an analytical report communicates the required evidence clearly. No specific language, software licence, dashboard layout or file format is prescribed. The submitted analytical work must be editable or reproducible with the chosen tools; a screenshot alone is not sufficient.

## Expected deliverables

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

## Acceptance criteria

The project is complete when all three outcomes are present and the following evidence can be reviewed:

- Input is the approved scoped order sample, with no customer personal data. Order-line records are not counted as distinct orders.
- Each eligible order appears once; inconsistent, cancelled and invalid orders are accounted for without double counting; eligible plus excluded distinct orders reconcile to the sample.
- Late flag, delay and rate follow the specified denominator; segment counts reconcile to overall eligible and late totals; small segments are not ranked as reliable priorities.
- Recommendations use measured late-order performance and do not infer a root cause from shipping-day data alone.
- The chosen approach is reproducible or auditable from accessible working files and sources; key figures in the decision product match the analysis. Record representative independent source checks and material limitations in a location the reviewer can identify.
- The submission is accessible to authorised Mettelo reviewers, and no unauthorised personal/restricted material or fabricated result is included.

## How to submit

1. Accept the Mettelo GitHub organisation invitation. Open your assigned delivery repository under [Mettelo](https://github.com/orgs/Mettelo/repositories), or create a **private repository owned by Mettelo** if you have permission. Recommended name: `MTL-SOLO-DA-095-<github-username>`. Use the assigned name if provided. If you cannot select Mettelo as owner, request provisioning rather than using a personal namespace.
2. Complete the analysis in your delivery repository, not in this master challenge. Organise your work so a reviewer can locate the three deliverables, source references, calculations and evidence. The provided folders and CSV headers are optional starting points, not a requirement to create separate files for every check.
3. Include a clear README in your delivery repository with the problem, tools used, source and version/access details, how to reproduce or inspect the analysis, links to the three deliverables, and any limitations or external/AI assistance. Commit your authored work; do not commit restricted or personal source data. Tag the final commit `v1.0-mettelo-submission`.
4. Submit the repository URL, tag and final commit SHA through the designated Mettelo submission channel; ensure Mettelo reviewers can access all necessary materials. See [submission guide](submission/SUBMISSION_GUIDE.md).

---

[Project brief](project/PROJECT_BRIEF.md) · [Deliverables](project/DELIVERABLES.md) · [Assessment rubric](project/ASSESSMENT_RUBRIC.md) · [Data access](data/DOWNLOAD_GUIDE.md) · [Submission guide](submission/SUBMISSION_GUIDE.md)
