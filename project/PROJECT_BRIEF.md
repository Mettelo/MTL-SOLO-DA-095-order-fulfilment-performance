# Order Fulfilment and Late Delivery Performance — Project brief

**Project:** MTL-SOLO-DA-095 · **Stakeholder:** Fulfilment Operations Manager · **Role:** Supply-chain analyst / logistics analyst

## Business context
A retailer is reviewing delivery reliability. Management can investigate only a small number of shipping-mode and regional combinations this month. The source dataset records order lines, so counting each line as a shipment could exaggerate the number of delayed orders. The manager needs a defensible order-level view of where missed delivery promises are concentrated.

## Assignment
Identify up to two shipping-mode/region combinations for operational review, comparing the number and rate of delayed orders with the overall delivery performance. Explain what information the logistics team needs to establish the underlying cause.

## Scope
Approved deterministic sample of up to 5,000 distinct DataCo orders, retaining the lines needed to assess order-level consistency. Analyse actual versus scheduled shipping days. Exclude cancelled orders, inconsistent orders and invalid day values from eligible performance; show exclusion counts. No customer details, carrier causality or guaranteed savings.

## Analytical requirements
1. Establish one eligible record per order and account for excluded orders. Define late as actual shipping days greater than scheduled days.
2. Calculate order volume, late order count, late-order rate and the positive delay in days. Compare shipping-mode and region combinations with the overall late rate; restrict prioritisation to segments with at least 30 eligible orders.
3. Identify where late-order volume is concentrated and distinguish a high-volume segment from a particularly high-rate segment. Summarise delay severity among late orders.
4. Select up to two operational priorities, showing the specific evidence and questions about routing, fulfilment capacity or carrier performance that require investigation.

See [data access](../data/DOWNLOAD_GUIDE.md), [deliverables](DELIVERABLES.md), [acceptance criteria](ACCEPTANCE_CRITERIA.md) and [submission guide](../submission/SUBMISSION_GUIDE.md).
