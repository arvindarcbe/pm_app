# -*- coding: utf-8 -*-
import frappe


def get_context(context):
    user = frappe.session.user or "Guest"
    roles = frappe.get_roles(user) if user != "Guest" else ["Guest"]

    def href(slug):
        return f"/dashboard/feature?f={slug}"

    FEATURES = [
        dict(name="Discuss", slug="discuss", color="#c65a86", icon="💬", roles=["All"]),
        dict(
            name="License Management",
            slug="license",
            color="#5aa157",
            icon="📜",
            roles=["System Manager"],
        ),
        dict(
            name="Calendar", slug="calendar", color="#c9b35c", icon="📅", roles=["All"]
        ),
        dict(name="Notes", slug="notes", color="#6b6b6b", icon="📝", roles=["All"]),
        dict(
            name="Contacts", slug="contacts", color="#168f84", icon="👤", roles=["All"]
        ),
        dict(
            name="Git",
            slug="git",
            color="#d65a42",
            icon="🛠️",
            roles=["System Manager", "Developer"],
        ),
        dict(
            name="Website",
            slug="website",
            color="#e07b4e",
            icon="🌐",
            roles=["Website Manager", "System Manager", "All"],
        ),
        dict(
            name="Inventory",
            slug="inventory",
            color="#b6514c",
            icon="📦",
            roles=["Stock User", "System Manager"],
        ),
        dict(
            name="Project",
            slug="project",
            color="#c2a75a",
            icon="🧩",
            roles=["Projects User", "System Manager"],
        ),
        dict(name="FAQs", slug="faqs", color="#2a5fd0", icon="📑", roles=["All"]),
        dict(
            name="Timesheets",
            slug="timesheets",
            color="#b84747",
            icon="⏱️",
            roles=["HR User", "System Manager"],
        ),
        dict(
            name="Employees",
            slug="employees",
            color="#179b87",
            icon="👥",
            roles=["HR User", "System Manager"],
        ),
        dict(
            name="Time Off",
            slug="time-off",
            color="#b2b55a",
            icon="🌴",
            roles=["HR User", "Employee", "System Manager"],
        ),
        dict(
            name="Expenses",
            slug="expenses",
            color="#526884",
            icon="💳",
            roles=["Accounts User", "System Manager"],
        ),
        dict(
            name="Subscriptions",
            slug="subscriptions",
            color="#c6a95a",
            icon="🔁",
            roles=["Accounts User", "System Manager"],
        ),
        dict(
            name="Maintenance",
            slug="maintenance",
            color="#7c7c7c",
            icon="🔧",
            roles=["Maintenance User", "System Manager"],
        ),
        dict(
            name="Equipments",
            slug="equipments",
            color="#7b3f84",
            icon="⚙️",
            roles=["Maintenance User", "System Manager"],
        ),
        dict(
            name="Dashboards",
            slug="dashboards",
            color="#c65aa3",
            icon="📊",
            roles=["All"],
        ),
        # 5 dummy
        dict(name="Reports", slug="reports", color="#4a90e2", icon="📈", roles=["All"]),
        dict(
            name="CRM",
            slug="crm",
            color="#50e3c2",
            icon="🤝",
            roles=["Sales User", "System Manager"],
        ),
        dict(
            name="Assets",
            slug="assets",
            color="#7ed321",
            icon="🏷️",
            roles=["Accounts User", "System Manager"],
        ),
        dict(
            name="Training", slug="training", color="#bd10e0", icon="🎓", roles=["All"]
        ),
        dict(
            name="Settings",
            slug="settings",
            color="#9b9b9b",
            icon="⚙️",
            roles=["System Manager"],
        ),
    ]
    for f in FEATURES:
        f["href"] = href(f["slug"])
        f["roles_text"] = ", ".join(f.get("roles") or [])

    return {"features": FEATURES, "user_roles": roles, "page_title": "Apps Dashboard"}
