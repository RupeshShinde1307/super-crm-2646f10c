Certainly! Below is the code for the `Contact` DocType in the "Contact Management" module of the Frappe application `super-crm-2646f10c`.

### 1. Python Controller (`contact.py`)

```python
# contact.py

from frappe.model.document import Document
import frappe
from frappe import _

class Contact(Document):
    def validate(self):
        self.validate_email()
        self.validate_phone()

    def validate_email(self):
        if self.email and not frappe.utils.validate_email_address(self.email):
            frappe.throw(_("Please enter a valid email address."))

    def validate_phone(self):
        if self.phone and not self.phone.isdigit():
            frappe.throw(_("Phone number should only contain digits."))

    def before_save(self):
        self.full_name = f"{self.first_name} {self.last_name}".strip()

    def on_update(self):
        frappe.msgprint(_("Contact {0} has been updated.").format(self.full_name))
```

### 2. Client Script (`contact.js`)

```javascript
// contact.js

frappe.ui.form.on('Contact', {
    refresh: function(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__('Send Email'), function() {
                frappe.msgprint(__('Email functionality is not yet implemented.'));
            });
        }
    },
    first_name: function(frm) {
        frm.trigger('set_full_name');
    },
    last_name: function(frm) {
        frm.trigger('set_full_name');
    },
    set_full_name: function(frm) {
        if (frm.doc.first_name || frm.doc.last_name) {
            frm.set_value('full_name', `${frm.doc.first_name || ''} ${frm.doc.last_name || ''}`.trim());
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, please specify the requirements, and I can generate that for you.

### Explanation

- **Python Controller**: This handles server-side logic. It includes validation for email and phone fields and sets a `full_name` field before saving. It also provides feedback when a contact is updated.
  
- **Client Script**: This handles client-side logic. It adds a custom button to send an email (functionality not implemented) and updates the `full_name` field dynamically when `first_name` or `last_name` changes.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application. If you need further customization or additional features, feel free to ask!