# -*- coding: utf-8 -*-
import frappe

# Keep this in sync with the dashboard tiles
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
    # 5 dummy tiles
    "reports": ["All"],
    "crm": ["Sales User", "System Manager"],
    "assets": ["Accounts User", "System Manager"],
    "training": ["All"],
    "settings": ["System Manager"],
}


def _allowed(slug, roles):
    allowed = _FEATURES.get(slug)
    if not allowed:  # unknown slug
        return None, "unknown"
    if "All" in allowed:  # open to all logged-in/guest
        return True, None
    if set(roles) & set(allowed):
        return True, None
    return False, "denied"


@frappe.whitelist(allow_guest=True)
def check_feature_access(slug: str):
    """AJAX guard used by the dashboard. Returns {ok, reason, url}"""
    slug = (slug or "").strip()
    user = frappe.session.user or "Guest"
    roles = frappe.get_roles(user) if user != "Guest" else ["Guest"]
    url = f"/dashboard/feature?f={slug}"

    ok, why = _allowed(slug, roles)
    if ok is None:
        frappe.throw("Unknown feature", frappe.DoesNotExistError)

    if user == "Guest" and not ok:
        return {"ok": False, "reason": "login", "url": url}
    if ok:
        return {"ok": True, "reason": None, "url": url}
    return {"ok": False, "reason": "denied", "url": url}
