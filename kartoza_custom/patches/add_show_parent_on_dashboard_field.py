import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_field


def execute():
    """Add a checkbox to Cost Center for flagging group cost centers that
    should be rolled up and shown on the Kartoza dashboard.

    Only group cost centers with this checked are rolled up from their leaf
    descendants and shown on the Cost/Profit Center chart. Other group cost
    centers are excluded so their leaf descendants are not double counted.
    """
    create_custom_field(
        "Cost Center",
        {
            "fieldname": "custom_show_parent_on_dashboard",
            "label": "Show Parent on Kartoza Dashboard",
            "fieldtype": "Check",
            "insert_after": "custom_cost_center_type",
            "depends_on": "eval:doc.is_group",
            "default": "0",
            "description": (
                "When checked, this group cost center is rolled up from its "
                "leaf descendants and shown on the Kartoza Cost/Profit "
                "Center dashboard chart."
            ),
        },
    )

    if frappe.db.exists("Cost Center", "Sales - K - K"):
        frappe.db.set_value(
            "Cost Center", "Sales - K - K", "custom_show_parent_on_dashboard", 1)
