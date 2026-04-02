frappe.ui.form.on('Fatwa', {
    refresh: function(frm) {
        if (frm.doc.status === "Draft") {
            frm.add_custom_button(__('Submit for Approval'), function() {
                frm.set_value("status", "Submitted");
                frm.save();
            });
        }
    }
});
