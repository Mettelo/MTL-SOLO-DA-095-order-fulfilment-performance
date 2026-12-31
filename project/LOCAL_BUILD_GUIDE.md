# Working approach

You may use any suitable analytical or reporting tools, including Excel, Power BI, Tableau, SQL, Python, R, Google Sheets, or a combination. A dashboard is not mandatory if an analytical report communicates the required evidence clearly. No specific language, software licence, dashboard layout or file format is prescribed. The submitted analytical work must be editable or reproducible with the chosen tools; a screenshot alone is not sufficient.

The [project brief](PROJECT_BRIEF.md) specifies the problem; the [data guide](../data/DOWNLOAD_GUIDE.md) identifies source files and access routes. Prepare the data at the scope and grain in the brief, document decisions and validate the critical measures against the source. Choose how to implement the analysis and communicate the results.

## Project-specific requirements
1. Establish one eligible record per order and account for excluded orders. Define late as actual shipping days greater than scheduled days.
2. Calculate order volume, late order count, late-order rate and the positive delay in days. Compare shipping-mode and region combinations with the overall late rate; restrict prioritisation to segments with at least 30 eligible orders.
3. Identify where late-order volume is concentrated and distinguish a high-volume segment from a particularly high-rate segment. Summarise delay severity among late orders.
4. Select up to two operational priorities, showing the specific evidence and questions about routing, fulfilment capacity or carrier performance that require investigation.

Use the [deliverable requirements](DELIVERABLES.md) and [acceptance criteria](ACCEPTANCE_CRITERIA.md) to verify your work before submission. The repository folders and templates are optional organisational aids.