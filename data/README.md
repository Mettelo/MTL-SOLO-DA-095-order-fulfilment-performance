# Data

## Exact input files

| Local filename | Official source |
|---|---|
| `DataCoSupplyChainDataset.csv` | [Open/download](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |

**Publisher page:** [Source and documentation](https://data.mendeley.com/datasets/8gx2fvg2k6/1)

**Fallback:** [Publisher or documented alternative](https://doi.org/10.17632/8gx2fvg2k6.1)

**Expected size/scope:** Original CSV about 91.5 MB; reduced 5,000-order scoped CSV is much smaller.

Open Mendeley V1; select DataCoSupplyChainDataset.csv and Download (or download the archive and extract that file only). Keep it locally outside Git. Run supplied scripts/prepare_supply_chain.py from repo root with source file path; it creates data/raw/orders_scoped.csv containing only allowlisted fields. If download is unavailable, request the exact scoped CSV from Mettelo; do not use unrelated Kaggle mirrors.

**Required data fields:** Order Id, Order Item Id, Days for shipping (real), Days for shipment (scheduled), Shipping Mode, Order Region, Delivery Status, Order Status. No customer fields.

**Licence and attribution:** CC BY 4.0; Fabian Constante, Fernando Silva and António Pereira, DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Mendeley Data V1; cite DOI. Licence does not waive privacy: do not redistribute original customer fields.

**Data readiness (31 December 2026):** SOURCE ROUTE IDENTIFIED — original payload has not been downloaded or opened in this workspace. Before participant release, Mettelo should validate the download/import and optionally upload a fixed source pack.


Never edit the original files. Process a separate copy in data/processed. Record actual download date, source revision, row counts, SHA-256 where possible and any transformations in [source manifest](source_manifest.csv).