"""Shared app configuration for the EV charging stations dashboard skeleton."""

APP_TITLE = "EV Charging Stations"
APP_SUBTITLE = "EV Charging Stations"
APP_ICON = "⚡"
PAGE_LAYOUT = "wide"

PAGE_REGISTRY = [
    {
        "title": "Home",
        "path": "app.py",
        "description": "Main landing page for the dashboard workspace.",
    },
    {
        "title": "EV Adoption Analysis",
        "path": "pages/1_EV_Adoption_Analysis.py",
        "description": "Framework for EV uptake, market readiness, and adoption patterns.",
    },
    {
        "title": "EV Infrastructure Analysis",
        "path": "pages/2_EV_Infrastructure_Analysis.py",
        "description": "Framework for charger network, station readiness, and infrastructure capacity.",
    },
    {
        "title": "Traffic Analysis",
        "path": "pages/3_Traffic_Analysis.py",
        "description": "Framework for roadway intensity, mobility context, and traffic-driven demand.",
    },
]
