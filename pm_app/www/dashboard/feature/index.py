# -*- coding: utf-8 -*-
import frappe

_FEATURES = {
    "discuss": ["All"],
    "license": ["System Manager"],
    "calendar": ["All"],
    "notes": ["All"],
    "contacts": ["All"],
    "git": ["System Manager", "Developer"],
    "website": ["Website Manager", "System Manager", "All"],
    "inventory": ["Stock User", "System Manager"],
    "project": ["Projects User", "System Manager"],
    "faqs": ["All"],
    "timesheets": ["HR User", "System Manager"],
    "employees": ["HR User", "System Manager"],
    "time-off": ["HR User", "Employee", "System Manager"],
    "expenses": ["Accounts User", "System Manager"],
    "subscriptions": ["Accounts User", "System Manager"],
    "maintenance": ["Maintenance User", "System Manager"],
    "equipments": ["Maintenance User", "System Manager"],
    "dashboards": ["All"],
    "reports": ["All"],
    "crm": ["Sales User", "System Manager"],
    "assets": ["Accounts User", "System Manager"],
    "training": ["All"],
    "settings": ["System Manager"],
}


def get_context(context):
    args = frappe.form_dict or {}
    slug = (args.get("f") or "").strip()
    user = frappe.session.user or "Guest"
    roles = frappe.get_roles(user) if user != "Guest" else ["Guest"]

    allowed = _FEATURES.get(slug)
    context.slug = slug
    context.feature_name = (slug or "").replace("-", " ").title()
    context.user_roles = roles
    context.allowed = False
    context.required_roles = ", ".join(allowed or [])

    if not allowed:
        context.not_found = True
        context.http_status_code = 404
        return context

    if "All" in allowed or (set(roles) & set(allowed)):
        context.allowed = True
        return context

    context.http_status_code = 403
    return context
