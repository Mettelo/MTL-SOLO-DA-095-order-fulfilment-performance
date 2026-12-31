# Download and prepare the data

## Exact input files

| Local filename | Official source |
|---|---|
| `DataCoSupplyChainDataset.csv` | [Save file / open](https://data.mendeley.com/datasets/8gx2fvg2k6/1) |

**Publisher page:** [Source and documentation](https://data.mendeley.com/datasets/8gx2fvg2k6/1)

**Fallback:** [Publisher or documented alternative](https://doi.org/10.17632/8gx2fvg2k6.1)

**Expected size/scope:** Original CSV about 91.5 MB; reduced 5,000-order scoped CSV is much smaller.

Open Mendeley V1; select DataCoSupplyChainDataset.csv and Download (or download the archive and extract that file only). Keep it locally outside Git. Run supplied scripts/prepare_supply_chain.py from repo root with source file path; it creates data/raw/orders_scoped.csv containing only allowlisted fields. Download the accompanying DescriptionDataCoSupplyChain.csv (3.36 KB) for field meanings. Only the owner should handle the original 91.5 MB file outside GitHub and participant portal; distribute orders_scoped.csv after the privacy-safe script and check. If download is unavailable, request the exact scoped CSV from Mettelo; do not use unrelated Kaggle mirrors.

**Required data fields:** Order Id, Order Item Id, Days for shipping (real), Days for shipment (scheduled), Shipping Mode, Order Region, Delivery Status, Order Status. No customer fields.

**Licence and attribution:** CC BY 4.0; Fabian Constante, Fernando Silva and António Pereira, DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Mendeley Data V1; cite DOI. Licence does not waive privacy: do not redistribute original customer fields.

**Data availability (31 December 2026):** SOURCE ROUTE IDENTIFIED — original payload has not been downloaded or opened in this workspace. Mettelo's actual-file validation remains pending; request the approved pack if access fails.

## Access and use

Participants should obtain `orders_scoped.csv` from the approved Mettelo data pack when available. The original `DataCoSupplyChainDataset.csv` (91.5 MB) is not a participant deliverable; it contains customer fields. Mettelo administrators should prepare the scoped file locally using [the privacy-safe preparation script](../scripts/prepare_supply_chain.py) and verify it before release. Use `DescriptionDataCoSupplyChain.csv` for field definitions. Required fields: Order Id, Order Item Id, actual and scheduled shipping days, Shipping Mode, Order Region, Delivery Status and Order Status.

If Mettelo publishes an approved pack, use that fixed version. If the official route fails and no pack is available, report the project ID, filename and error before beginning. Do not use an unrelated dataset.

Open the file to confirm it contains the expected fields and scope rather than an error page. Record source/version, retrieval date, relevant field mapping and limitations in the analysis or accompanying documentation. Preserve original inputs; do not commit sensitive or restricted files. Use any suitable tool.

## Download from the original publisher

Open [Mendeley V1 — DataCo](https://data.mendeley.com/datasets/8gx2fvg2k6/1). Select **Download All** above Files, or use the download control for each file rather than clicking the preview. Extract the two named CSVs from the archive. Do not substitute a different dataset version. The 91.5 MB original includes unnecessary customer data: keep it private and create the approved `orders_scoped.csv` using the supplied preparation script. Do not upload the original to the public repository or participant portal. The V1 individual file endpoints were not verified; the publisher's Download All route is the recommended fallback.
