Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Task".

### 1. Python Controller (`task.py`)

```python
from frappe.model.document import Document
import frappe
from frappe.utils import today

class Task(Document):
    def validate(self):
        self.validate_due_date()

    def validate_due_date(self):
        if self.due_date and self.due_date < today():
            frappe.throw("Due Date cannot be in the past.")

    def before_save(self):
        self.set_status()

    def set_status(self):
        if not self.status:
            self.status = "Open"
```

### 2. Client Script (`task.js`)

```javascript
frappe.ui.form.on('Task', {
    refresh: function(frm) {
        frm.add_custom_button(__('Mark as Completed'), function() {
            frm.set_value('status', 'Completed');
            frm.save();
        }).addClass('btn-primary');
    },
    due_date: function(frm) {
        if (frm.doc.due_date && frm.doc.due_date < frappe.datetime.get_today()) {
            frappe.msgprint(__('Due Date cannot be in the past.'));
            frm.set_value('due_date', '');
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional logic, such as scheduled tasks or automated notifications, please specify the requirements, and I can generate that for you.

### Explanation

- **Python Controller (`task.py`)**: This file contains the server-side logic for the Task DocType. It includes validation to ensure the due date is not set in the past and sets a default status if none is provided.

- **Client Script (`task.js`)**: This script adds a custom button to the form to mark a task as completed and includes client-side validation for the due date.

These scripts follow Frappe's best practices and conventions, ensuring a robust and maintainable application. If you have any additional requirements or need further customization, feel free to ask!