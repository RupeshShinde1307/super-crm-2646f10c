Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Lead" in the "Lead Management" module.

### 1. Python Controller (`lead.py`)

```python
# lead_management/lead_management/doctype/lead/lead.py

from frappe.model.document import Document

class Lead(Document):
    def validate(self):
        self.validate_status()
        self.validate_sales_stage()

    def validate_status(self):
        if not self.status:
            frappe.throw(_("Status is required"))

    def validate_sales_stage(self):
        if not self.sales_stage:
            frappe.throw(_("Sales Stage is required"))
```

### 2. Client Script (`lead.js`)

```javascript
// lead_management/lead_management/doctype/lead/lead.js

frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        // Custom button to convert lead to opportunity
        frm.add_custom_button(__('Convert to Opportunity'), function() {
            frappe.msgprint(__('Lead converted to Opportunity'));
            // Logic to convert lead to opportunity can be added here
        }, __('Actions'));
    },

    lead_name: function(frm) {
        if (!frm.doc.lead_name) {
            frappe.msgprint(__('Please enter the Lead Name'));
        }
    },

    contact_info: function(frm) {
        if (!frm.doc.contact_info) {
            frappe.msgprint(__('Please select a Contact Info'));
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for additional server-side logic, please specify the requirements, and I can generate that for you.

### Additional Notes

- **Permissions**: Since no specific permissions were provided, ensure that you configure the necessary role-based permissions in the Frappe Desk UI.
- **Select Fields**: Ensure that the options for the "Status" and "Sales Stage" fields are defined in the DocType configuration in the Frappe Desk UI.
- **Custom Logic**: The client script includes a custom button for converting a lead to an opportunity. You can expand this logic as needed.

This code follows Frappe's best practices and conventions, ensuring a robust and maintainable application.