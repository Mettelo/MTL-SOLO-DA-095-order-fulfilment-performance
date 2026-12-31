"""Extract a deterministic sample of orders, preserving all selected order lines; no PII."""
import argparse, csv, hashlib
from pathlib import Path
FIELDS = ["Order Id","Order Item Id","Days for shipping (real)","Days for shipment (scheduled)","Shipping Mode","Order Region","Delivery Status","Order Status"]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="Path to original CSV outside repository")
args = parser.parse_args()
output = Path(__file__).resolve().parents[1] / "data/raw/orders_scoped.csv"
if args.source.resolve() == output.resolve(): raise SystemExit("Source and output must differ")
def reader(fh):
    r = csv.DictReader(fh)
    missing = set(FIELDS) - set(r.fieldnames or [])
    if missing: raise SystemExit(f"Missing source columns: {sorted(missing)}")
    return r
ids = set()
with args.source.open(encoding="latin-1", newline="") as fh:
    for row in reader(fh):
        if row["Order Id"].strip(): ids.add(row["Order Id"].strip())
chosen = set(sorted(ids, key=lambda i: (hashlib.sha256(i.encode()).hexdigest(), i))[:5000])
if not chosen: raise SystemExit("No order IDs")
output.parent.mkdir(parents=True, exist_ok=True)
lines = 0
with args.source.open(encoding="latin-1", newline="") as fh, output.open("w", encoding="utf-8", newline="") as dst:
    writer = csv.DictWriter(dst, fieldnames=FIELDS); writer.writeheader()
    for row in reader(fh):
        if row["Order Id"].strip() in chosen:
            writer.writerow({k:row[k] for k in FIELDS}); lines += 1
print(f"Saved {lines} lines from {len(chosen)} distinct orders to {output}. No customer columns retained.")
