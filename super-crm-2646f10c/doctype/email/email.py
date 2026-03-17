Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Email" in the "Email Integration" module.

### 1. Python Controller (`email.py`)

```python
# email.py
from frappe.model.document import Document
import frappe
from frappe.utils import nowdate

class Email(Document):
    def before_insert(self):
        # Automatically set the sent_date to the current date if not provided
        if not self.sent_date:
            self.sent_date = nowdate()

    def validate(self):
        # Ensure that recipient email is valid
        if self.recipient and not frappe.utils.validate_email_address(self.recipient):
            frappe.throw(frappe._("Please enter a valid email address for the recipient."))

    def on_submit(self):
        # Logic to send email when the document is submitted
        self.send_email()

    def send_email(self):
        # Placeholder for sending email logic
        if self.recipient and self.email_subject and self.email_body:
            # Use Frappe's email API to send the email
            frappe.sendmail(
                recipients=self.recipient,
                subject=self.email_subject,
                message=self.email_body
            )
            frappe.msgprint(frappe._("Email sent to {0}").format(self.recipient))
        else:
            frappe.throw(frappe._("Email Subject, Body, and Recipient are required to send an email."))
```

### 2. Client Script (`email.js`)

```javascript
// email.js
frappe.ui.form.on('Email', {
    refresh: function(frm) {
        // Add a custom button to send email manually
        frm.add_custom_button(__('Send Email'), function() {
            frm.call('send_email').then(response => {
                if (response.message) {
                    frappe.msgprint(__('Email sent successfully.'));
                }
            });
        });
    },
    validate: function(frm) {
        // Client-side validation for email format
        if (frm.doc.recipient && !frappe.utils.validate_email(frm.doc.recipient)) {
            frappe.msgprint(__('Please enter a valid email address for the recipient.'));
            frappe.validated = false;
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, you can create one. However, the above Python controller already handles most server-side logic. If you have specific requirements for a server script, please let me know!

### Notes:
- The `before_insert` method ensures that the `sent_date` is set to the current date if not provided.
- The `validate` method checks for a valid email address format.
- The `on_submit` method is used to send the email when the document is submitted.
- The client script adds a button to manually send the email and performs client-side validation for the recipient's email address.

Make sure to adjust the permissions and roles as needed in your Frappe application to ensure that users have the appropriate access to this DocType.