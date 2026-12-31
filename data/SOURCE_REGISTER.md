# Source register

## Exact input files

| Local filename | Official source |
|---|---|
| `DataCoSupplyChainDataset.csv` | [Save file / open](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |

**Publisher page:** [Source and documentation](https://data.mendeley.com/datasets/8gx2fvg2k6/1)

**Fallback:** [Publisher or documented alternative](https://doi.org/10.17632/8gx2fvg2k6.1)

**Expected size/scope:** Original CSV about 91.5 MB; reduced 5,000-order scoped CSV is much smaller.

Open Mendeley V1; select DataCoSupplyChainDataset.csv and Download (or download the archive and extract that file only). Keep it locally outside Git. Run supplied scripts/prepare_supply_chain.py from repo root with source file path; it creates data/raw/orders_scoped.csv containing only allowlisted fields. If download is unavailable, request the exact scoped CSV from Mettelo; do not use unrelated Kaggle mirrors.

**Required data fields:** Order Id, Order Item Id, Days for shipping (real), Days for shipment (scheduled), Shipping Mode, Order Region, Delivery Status, Order Status. No customer fields.

**Licence and attribution:** CC BY 4.0; Fabian Constante, Fernando Silva and António Pereira, DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Mendeley Data V1; cite DOI. Licence does not waive privacy: do not redistribute original customer fields.

**Data readiness (31 December 2026):** SOURCE ROUTE IDENTIFIED — original payload has not been downloaded or opened in this workspace. Before participant release, Mettelo should validate the download/import and optionally upload a fixed source pack.


Publisher source page checked 31 December 2026. Direct URLs are published links or documented API queries; file payload/availability must still be smoke-tested by owner. No representation of full binary verification is made. Fallback is for the same source/cohort, not interchangeable data.


For browser previews or API responses, follow the [download and save-to-file instructions](DOWNLOAD_GUIDE.md).