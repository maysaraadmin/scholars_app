app_name = "scholars_app"
app_title = "Scholars Management System"
app_publisher = "Your Name"
app_description = "Manage scholars, fatwas, lectures, and publications"
app_email = "you@example.com"
app_license = "MIT"

# Roles to install
install_roles = [
    {"role_name": "Scholar Manager", "desk_access": 1},
    {"role_name": "Fatwa Approver", "desk_access": 1},
    {"role_name": "Content Editor", "desk_access": 1}
]

# DocType Events
doc_events = {
    "Scholar": {
        "validate": "scholars_app.api.validate_scholar"
    },
    "Fatwa": {
        "on_submit": "scholars_app.api.publish_fatwa"
    }
}

# Scheduled Jobs
scheduler_events = {
    "daily": ["scholars_app.api.daily_reminder"],
    "hourly": ["scholars_app.api.update_metrics"]
}

# After install hook to create roles (optional, already handled by install_roles)
def after_install():
    from frappe.permissions import add_permission
    print("Scholars App installed")
