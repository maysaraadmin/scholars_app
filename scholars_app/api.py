import frappe
from frappe.utils import nowdate

@frappe.whitelist()
def validate_scholar(doc, method):
    if doc.date_of_birth and doc.date_of_birth > nowdate():
        frappe.throw("Date of birth cannot be in the future")

@frappe.whitelist()
def publish_fatwa(doc, method):
    frappe.sendmail(
        recipients=["admin@example.com"],
        subject="New Fatwa Published",
        message=f"Fatwa {doc.name} has been published"
    )

@frappe.whitelist()
def get_scholar_public_profile(scholar_name):
    doc = frappe.get_doc("Scholar", scholar_name)
    return {
        "full_name": doc.full_name,
        "biography": doc.biography,
        "photo": doc.photo
    }

def daily_reminder():
    """Send email reminders for events happening today."""
    today = frappe.utils.today()
    events = frappe.get_all("Event", filters={"start_date": ["between", [today, today]]})
    for ev in events:
        frappe.sendmail(
            recipients=["admin@example.com"],
            subject=f"Event Today: {ev.title}",
            message="Reminder of today's event"
        )
    frappe.logger().info("Daily reminder task executed")

def update_metrics():
    """Hourly task to update any metrics (example)."""
    frappe.logger().info("Hourly metrics updated")
