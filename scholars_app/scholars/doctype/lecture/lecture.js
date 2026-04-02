frappe.ui.form.on('Lecture', {
    refresh: function(frm) {
        if (frm.doc.scholar) {
            frm.add_custom_button(__('View Scholar'), function() {
                frappe.set_route('Form', 'Scholar', frm.doc.scholar);
            });
        }
    }
});
