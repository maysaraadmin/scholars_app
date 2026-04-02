frappe.ui.form.on('Scholar', {
    refresh: function(frm) {
        frm.add_custom_button(__('View Lectures'), function() {
            frappe.set_route('List', 'Lecture', { scholar: frm.doc.name });
        });
    }
});
