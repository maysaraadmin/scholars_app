import frappe
import unittest

class TestScholar(unittest.TestCase):
    def test_full_name_required(self):
        doc = frappe.get_doc({"doctype": "Scholar"})
        with self.assertRaises(frappe.ValidationError):
            doc.insert()

    def test_unique_full_name(self):
        scholar1 = frappe.get_doc({"doctype": "Scholar", "full_name": "John Doe"}).insert()
        scholar2 = frappe.get_doc({"doctype": "Scholar", "full_name": "John Doe"})
        with self.assertRaises(frappe.ValidationError):
            scholar2.insert()
        scholar1.delete()
