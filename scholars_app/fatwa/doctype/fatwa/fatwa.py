import frappe
from frappe.model.document import Document

class Fatwa(Document):
    def on_submit(self):
        frappe.msgprint("Fatwa published successfully")
        frappe.sendmail(
            recipients=["admin@example.com"],
            subject="New Fatwa Published",
            message=f"Fatwa {self.name} has been published"
        )
