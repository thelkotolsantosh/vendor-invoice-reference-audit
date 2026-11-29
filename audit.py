"""Group potentially duplicated AP records by vendor and invoice reference."""
import argparse
import csv
import json
import unicodedata
from collections import defaultdict


def reference_key(value):
    folded = unicodedata.normalize("NFKC", value).casefold()
    return "".join(char for char in folded if char.isalnum())


def audit(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["record_id", "vendor_id", "invoice_reference"]:
        raise ValueError("expected record_id,vendor_id,invoice_reference header")
    groups = defaultdict(list)
    seen = set()
    for row in reader:
        if len(row) != 3:
            raise ValueError(f"line {reader.line_num}: expected three fields")
        record, vendor, reference = (field.strip() for field in row)
        key = reference_key(reference)
        if not record or not vendor or not key:
            raise ValueError(f"line {reader.line_num}: missing identifier or unusable reference")
        if record in seen:
            raise ValueError(f"line {reader.line_num}: repeated record_id")
        seen.add(record)
        groups[vendor, key].append({"record_id": record, "invoice_reference": reference})
    return [{"vendor_id": vendor, "reference_key": key, "records": records}
            for (vendor, key), records in sorted(groups.items()) if len(records) > 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export")
    args = parser.parse_args()
    try:
        with open(args.export, encoding="utf-8-sig", newline="") as stream:
            findings = audit(stream)
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, f"audit: {exc}\n")
    print(json.dumps(findings, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
