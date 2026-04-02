import frappe
from frappe.model.document import Document
from frappe.utils import today

class Scholar(Document):
    def validate(self):
        if self.date_of_birth and self.date_of_birth > today():
            frappe.throw("Date of birth cannot be in the future")
        if frappe.db.exists("Scholar", {"full_name": self.full_name, "name": ["!=", self.name]}):
            frappe.throw("A scholar with the same full name already exists")

    def before_save(self):
        self.full_name = self.full_name.title()
