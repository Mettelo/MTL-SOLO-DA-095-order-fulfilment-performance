# Analytical validation

- Input is the approved scoped order sample, with no customer personal data. Order-line records are not counted as distinct orders.
- Each eligible order appears once; inconsistent, cancelled and invalid orders are accounted for without double counting; eligible plus excluded distinct orders reconcile to the sample.
- Late flag, delay and rate follow the specified denominator; segment counts reconcile to overall eligible and late totals; small segments are not ranked as reliable priorities.
- Recommendations use measured late-order performance and do not infer a root cause from shipping-day data alone.

Use checks appropriate to your tool; the optional input-check script confirms structural access only, not analytical correctness. Record sufficient representative checks, reconcile critical metrics and disclose unresolved issues.