Certainly! Below is the code for the "Sales Pipeline" DocType in a Frappe application.

### 1. Python Controller (`sales_pipeline.py`)

```python
from frappe.model.document import Document

class SalesPipeline(Document):
    def validate(self):
        self.validate_pipeline_name()
        self.validate_stage()

    def validate_pipeline_name(self):
        if not self.pipeline_name:
            frappe.throw(_("Pipeline Name is required"))

    def validate_stage(self):
        valid_stages = ["Lead", "Opportunity", "Negotiation", "Closed Won", "Closed Lost"]
        if self.stage not in valid_stages:
            frappe.throw(_("Invalid Stage. Must be one of {0}").format(", ".join(valid_stages)))
```

### 2. Client Script (`sales_pipeline.js`)

```javascript
frappe.ui.form.on('Sales Pipeline', {
    refresh: function(frm) {
        frm.add_custom_button(__('View Leads'), function() {
            frappe.set_route('List', 'Lead', {'pipeline': frm.doc.name});
        }, __('View'));
    },
    stage: function(frm) {
        if (frm.doc.stage === 'Closed Won') {
            frappe.msgprint(__('Congratulations on closing the deal!'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, you can create one. Here's an example of a server script that updates the expected revenue based on certain conditions:

```python
# Server Script: sales_pipeline_server_script.py

@frappe.whitelist()
def update_expected_revenue(pipeline_name, new_revenue):
    pipeline = frappe.get_doc('Sales Pipeline', pipeline_name)
    if pipeline:
        pipeline.expected_revenue = new_revenue
        pipeline.save()
        frappe.msgprint(_("Expected Revenue updated successfully"))
    else:
        frappe.throw(_("Sales Pipeline not found"))
```

### Explanation

- **Python Controller**: This handles server-side logic, such as validation of fields. The `validate` method ensures that the `pipeline_name` is provided and that the `stage` is valid.
  
- **Client Script**: This handles client-side interactions. It adds a custom button to view related leads and displays a message when the stage is set to "Closed Won".

- **Server Script**: This is an optional script that can be used to perform server-side operations, such as updating the expected revenue.

Make sure to place these scripts in the appropriate directories within your Frappe app, and update any necessary configurations to ensure they are executed correctly.