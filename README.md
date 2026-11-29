# Vendor invoice reference audit
Review an accounts payable export for distinct records that reuse a vendor's invoice reference. This offline checker catches differences in case, spacing, punctuation and full-width characters. It keeps leading zeros and groups only within the same vendor ID.

## Run
Download the repository and open its root with Python 3.10 or later. Dependencies are included in Python.

```sh
python audit.py examples/invoices.csv
python -m unittest discover -s tests -v
```

The example returns one group for vendor V01 with records AP101 and AP103. Both references normalize to inv0042. AP102 belongs to another vendor and AP104 has different digits.

## Input and output
Export one UTF-8 CSV row per payable, with the exact header in examples/invoices.csv. Record IDs must be unique throughout the file. Vendor IDs are case-sensitive. The checker trims outer whitespace, applies Unicode NFKC and case folding to invoice references, then keeps alphanumeric characters. JSON output preserves the trimmed reference for review. Exit 0 indicates a completed scan, including scans with findings. Exit 2 indicates invalid input.

Check the source invoices before acting on a match. Vendors can intentionally reuse a reference and punctuation can carry meaning. The tool reads an export and has no connection to your ERP.
