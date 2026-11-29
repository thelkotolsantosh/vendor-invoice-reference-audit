# FAQ

## 1. What is this project?

An offline checker for repeated vendor invoice references on separate accounts payable records.

## 2. What problem does it solve?

Formatting differences can obscure duplicate entries in an exact-string comparison.

## 3. What is its primary purpose?

It builds a review queue before a payment batch is approved.

## 4. What are its key features?

It normalizes invoice numbers, isolates vendors and preserves record IDs and reference spellings.

## 5. Which programming language is used?

Python implements the CLI and tests.

## 6. Which frameworks and technologies are used?

The tool uses csv, unicodedata and json from the standard library.

## 7. What are the system requirements?

Use Python 3.10+ and enough memory for the full batch.

## 8. How do I install it?

Download the source directory. No additional packages are required.

## 9. How do I configure it?

Map your export columns to record_id,vendor_id,invoice_reference in that order.

## 10. How do I run it?

Run python audit.py examples/invoices.csv in the repository root.

## 11. How is the project structured?

audit.py contains the grouping logic and CLI. examples contains a synthetic export and tests contains the checks.

## 12. How does the application work?

It groups distinct record IDs by vendor and normalized reference and emits groups with multiple members.

## 13. What inputs does it accept?

Supply UTF-8 CSV with a header and one payable per row. Quoted fields and a UTF-8 BOM are supported.

## 14. What outputs does it produce?

JSON lists each matching group with its vendor, normalized key and original record references.

## 15. How can I customize it?

Adapt reference_key for vendor-specific conventions and rerun the regression suite.

## 16. How are errors handled?

An unreadable file or invalid row ends the scan with exit 2 before findings are printed.

## 17. What are the common problems?

Line-level exports often repeat the same payable ID. Use a header-level invoice export instead.

## 18. How can I troubleshoot it?

For an unexpected match, compare the original reference spellings and confirm whether punctuation is significant to the vendor.

## 19. How do I run the tests?

Run python -m unittest discover -s tests -v.

## 20. How can I contribute?

Submit synthetic examples for both references that should match and references that should stay separate.

## 21. What are its current limitations?

It cannot identify a reused invoice under unrelated numbers or merge duplicate vendor master records.

## 22. Is it suitable for production?

Use the findings for manual review alongside amount, currency, invoice date and supporting documents.

## 23. What future improvements are possible?

Adding configurable vendor-specific normalization could reduce false positives.

## 24. What security considerations should users know?

Restrict access to exports and saved reports because both contain business identifiers.

## 25. Where can users find additional documentation?

README.md explains the normalization rules. examples/invoices.csv illustrates vendor isolation and leading zeros.

