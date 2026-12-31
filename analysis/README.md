# Analysis workspace

Create analysis.xlsx, analysis.ipynb or analysis.sql here; include instructions to reproduce all outputs. Follow [local build guide](../project/LOCAL_BUILD_GUIDE.md).

1. Use the supplied privacy-safe sample script or Mettelo scoped CSV; verify order and order item IDs; never upload original source.
2. Collapse item rows per order; quarantine inconsistent mode, region, status or day values rather than selecting arbitrarily.
3. Exclude cancelled and missing/negative-day orders; report exclusions; late = actual days > scheduled days, delay = max(actual−scheduled,0).
4. Compute late volume/rate by shipping mode and region; rank only groups with ≥30 eligible orders, show counts and contribution to total late orders.
5. Recommend two high-volume/high-rate segments with concrete next operational checks; no conversion of delivery status into the target without validation.
