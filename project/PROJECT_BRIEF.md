# Project brief — Order Fulfilment and Late Delivery Performance

Commissioner: Fulfilment Operations Manager. A retailer needs to reduce missed promised delivery times and identify whether particular shipping modes or regions contribute disproportionate late-order volume.

## Decision
Prioritise two mode-region combinations for service-level investigation.

## Scope and boundaries
DataCo historical supply-chain order data; deterministic 5,000 distinct-order sample, all their lines, order grain; no customer personal data, payment details or named people.

## Requirements
Q1 — What share of eligible orders is late?

Q2 — Which modes and regions account for most late orders?

Q3 — Which segments have high rate and sufficient volume?

Q4 — How large is late delay?

Q5 — Where should logistics investigate routing or capacity?

## Required method
1. Use the supplied privacy-safe sample script or Mettelo scoped CSV; verify order and order item IDs; never upload original source.
2. Collapse item rows per order; quarantine inconsistent mode, region, status or day values rather than selecting arbitrarily.
3. Exclude cancelled and missing/negative-day orders; report exclusions; late = actual days > scheduled days, delay = max(actual−scheduled,0).
4. Compute late volume/rate by shipping mode and region; rank only groups with ≥30 eligible orders, show counts and contribution to total late orders.
5. Recommend two high-volume/high-rate segments with concrete next operational checks; no conversion of delivery status into the target without validation.

## Acceptance
See [criteria](ACCEPTANCE_CRITERIA.md) and [deliverables](DELIVERABLES.md).
