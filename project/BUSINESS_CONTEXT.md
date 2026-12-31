# Project brief — Order Fulfilment and Late Delivery Performance

## Commission and problem
**Your role:** Supply chain · logistics analyst. You are the solo analyst reporting to the **Fulfilment Operations Manager** in a simulated commission using authentic published data.

A fulfilment operations manager can investigate two shipping-mode/region segments this month to improve promise reliability. Line-item datasets can double count an order and customer data must not be distributed. Build a privacy-safe, order-level view of actual versus scheduled shipping days, identify where late orders concentrate, and recommend the operational evidence to collect.

## Decision and outcome
Use deterministic 5,000-order cohort; eligible segments have ≥30 valid orders. Sort positive late order counts descending (tie higher late rate). Choose up to two, show rate vs overall rate and mean late-day delay; if segment is not above overall rate, note volume rather than high rate. Do not infer cause without carrier/route data.

## In scope
DataCo historical supply-chain order data; deterministic 5,000 distinct-order sample, all their lines, order grain; no customer personal data, payment details or named people.

Out of scope: work requiring team members, paid services or production infrastructure, unapproved data substitution, fabricated outcomes, and unsupported causal or individual-level conclusions. The dataset represents the specified published source, not a real engagement with its publisher.

## Required business questions
Q1. What proportion of eligible orders is late?

Q2. Which shipping-mode/region combinations contribute the most distinct late orders?

Q3. Which combinations have ≥30 eligible orders and how do late rates compare to overall?

Q4. How large is delay among late orders?

Q5. Which two specific segments should operations investigate first?

## How to work
1. Owner first downloads original Mendeley CSV locally outside any repository; from project root run python scripts/prepare_supply_chain.py "C:/Downloads/DataCoSupplyChainDataset.csv". Participants use orders_scoped.csv only when provided; see official fallback if not yet supplied.
2. Power Query: group by Order Id, check unique mode/region/status/day values; deduplicate exact repeated item rows, quarantine conflicts; collapse to one order. Assign exclusions in required order; keep counts.
3. For valid orders create late_flag=IF(actual>scheduled,1,0) and delay=max(actual−scheduled,0); pivot group by mode and region; mean_delay_days uses only late orders. Rank count among eligible.

See [calculation and output specification](ANALYSIS_SPECIFICATION.md), [deliverables](DELIVERABLES.md), [acceptance criteria](ACCEPTANCE_CRITERIA.md) and [data download guide](../data/DOWNLOAD_GUIDE.md).
