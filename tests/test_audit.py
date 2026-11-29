import io
import unittest
from audit import audit, reference_key


def run(rows):
    return audit(io.StringIO("record_id,vendor_id,invoice_reference\n" + rows))


class AuditTests(unittest.TestCase):
    def test_vendor_scope(self):
        groups = run("1,V,A-01\n2,W,A01\n3,V,a 01\n4,V,A1\n")
        self.assertEqual(len(groups), 1)
        self.assertEqual([r["record_id"] for r in groups[0]["records"]], ["1", "3"])

    def test_unicode(self):
        self.assertEqual(reference_key("ＡＢ－００１"), "ab001")

    def test_invalid_records(self):
        for rows in ("1,V,---", "1,V,X\n1,V,X", "1,,A", "1,V"):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                run(rows)

    def test_clean_export(self):
        self.assertEqual(run("1,V,001\n2,V,01"), [])
        self.assertEqual(run(""), [])
