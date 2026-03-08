"""Content definitions for the EV charging stations dashboard."""

PAGE_CONTENT = {
    "about": {
        "title": "About",
        "eyebrow": "Project Overview",
        "overview": {
            "title": "Decision Support Model for Electric Vehicle Charging Station Location Selection",
            "body": "This dashboard analyzes data related to EV charging stations and traffic in Istanbul. The goal is to evaluate how well existing EV charging infrastructure aligns with areas of high vehicle activity. By combining traffic sensor data with information about charging stations and vehicle trends, the dashboard helps identify patterns and insights that can support more informed decisions about where future charging infrastructure may be needed.",
        },
        "data_description": {
            "title": "Data Description",
            "description": "This dashboard integrates multiple publicly available datasets to analyze EV infrastructure and traffic patterns.",
            "sources": [
                {
                    "title": "EV Infrastructure Data",
                    "source": "Istanbul Metropolitan Municipality",
                    "url": "https://data.ibb.gov.tr/",
                    "description": "This dataset contains detailed information about EV charging infrastructure, including charging station locations, operators, brands, charging socket types, and power levels. Geographic coordinates are used to visualize the spatial distribution of charging stations.",
                },
                {
                    "title": "Traffic Sensor Data",
                    "source": "TÜİK",
                    "url": "https://veriportali.tuik.gov.tr/en",
                    "description": "This dataset includes 36M traffic records collected from traffic sensors. Each observation records the number of vehicles detected, speed, and the location and time. These measurements provide insights into traffic intensity across different areas and time periods.",
                },
                {
                    "title": "Registered Vehicle Statistics",
                    "source": "Istanbul Metropolitan Municipality",
                    "url": "https://data.ibb.gov.tr/",
                    "description": "This dataset provides yearly statistics about registered vehicles by fuel type in Turkey, including electric vehicles. The data helps illustrate the growth of EVs over time and provides context for the increasing importance of charging infrastructure.",
                },
            ],
        },
        "team": {
            "title": "Team Members",
            "description": "",
            "members": [
                {"name": "Itır Berber", "role": "Student"},
                {"name": "Eslem Türkoğlu", "role": "Student"},
                {"name": "Mustafa Talha Kaynar", "role": "Student"},
                {"name": "Peyman Khodabandehlouei", "role": "Student"},
            ],
            "professors": [
                {"name": "Assoc. Prof. Adnan Çorum", "role": "Advisor"},
                {"name": "Assist. Prof. Betül Erdoğdu", "role": "Advisor"},
            ],
        },
    },
    "ev_adoption": {
        "title": "EV Adoption Analysis",
        "subtitle": "This page is reserved for the EV adoption analysis content.",
        "eyebrow": "Coming Soon",
        "empty_state": {
            "title": "Page Under Construction",
            "copy": "The EV Adoption Analysis page has been intentionally cleared so the full content can be designed from scratch in the next step.",
        },
    },
    "ev_infrastructure": {
        "title": "EV Infrastructure Analysis",
        "subtitle": "This page is reserved for the EV infrastructure analysis content.",
        "eyebrow": "Coming Soon",
        "empty_state": {
            "title": "Page Under Construction",
            "copy": "The EV Infrastructure Analysis page has been intentionally cleared so the full content can be designed from scratch in the next step.",
        },
    },
    "traffic": {
        "title": "Traffic Analysis",
        "subtitle": "This page is reserved for the traffic analysis content.",
        "eyebrow": "Coming Soon",
        "empty_state": {
            "title": "Page Under Construction",
            "copy": "The Traffic Analysis page has been intentionally cleared so the full content can be designed from scratch in the next step.",
        },
    },
}
