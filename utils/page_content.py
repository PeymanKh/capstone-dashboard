"""Content definitions for the EV charging stations dashboard skeleton pages."""

PAGE_CONTENT = {
    "home": {
        "title": "Home",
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
                    "description": "This dataset provides yearly statistics about registered vehicles by fuel type in Turkey, including gasoline, diesel, LPG, hybrid, and electric vehicles. The data helps illustrate the growth of EVs over time and provides context for the increasing importance of charging infrastructure.",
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
        "subtitle": "A dedicated workspace for analyzing EV uptake, market readiness, ownership patterns, and adoption momentum.",
        "eyebrow": "Adoption Layer",
        "meta": [
            ("Project", "EV Charging Stations"),
            ("Focus", "Adoption patterns"),
            ("Stage", "Structure only"),
        ],
        "sections": [
            {
                "title": "Adoption KPI Shelf",
                "eyebrow": "Signals",
                "description": "Reserve this row for adoption-focused KPIs that summarize market growth, geographic variation, and demand readiness.",
                "layout": "kpis",
                "items": [
                    {"title": "EV Growth Rate", "value": "Pending", "caption": "Future slot for year-over-year EV adoption growth or trend change."},
                    {"title": "Market Penetration", "value": "Pending", "caption": "Placeholder for EV share across the target geography or segment."},
                    {"title": "Adoption Hotspots", "value": "Pending", "caption": "Reserved for identifying high-momentum areas for EV uptake."},
                    {"title": "Demand Readiness", "value": "Pending", "caption": "Future signal for where charger demand is likely to emerge first."},
                ],
            },
            {
                "title": "Adoption Storyline",
                "eyebrow": "Main Content",
                "description": "This layout is ready for future charts and narrative modules explaining adoption behavior and its planning implications.",
                "layout": "two_up",
                "items": [
                    {
                        "title": "Adoption trend canvas",
                        "copy": "A large placeholder for trend charts, segment comparisons, and adoption trajectories.",
                        "bullets": [
                            "Growth over time",
                            "Regional variation",
                            "Market segmentation",
                        ],
                        "height": "22rem",
                    },
                    {
                        "title": "Adoption insights rail",
                        "copy": "Use this panel for concise interpretation of adoption shifts, leading indicators, and emerging areas of demand.",
                        "bullets": [
                            "Key observations",
                            "Behavioral signals",
                            "Planning implications",
                        ],
                        "height": "22rem",
                    },
                ],
            },
            {
                "title": "Support Modules",
                "eyebrow": "Supporting Views",
                "description": "Keep room for demographic overlays, scenario analysis, and contextual notes as the page evolves.",
                "layout": "three_up",
                "items": [
                    {"title": "Demographics block", "copy": "Reserved for population, income, or household characteristics linked to EV uptake."},
                    {"title": "Scenario block", "copy": "Reserved for future adoption scenarios and projection assumptions."},
                    {"title": "Context block", "copy": "Reserved for market context, policy notes, and adoption caveats."},
                ],
            },
        ],
        "note": {
            "title": "Adoption Interpretation",
            "copy": "Use this bottom panel for a concise reading of what adoption patterns imply for EV Charging Stations planning and prioritization.",
        },
    },
    "ev_infrastructure": {
        "title": "EV Infrastructure Analysis",
        "subtitle": "A dedicated workspace for charger network coverage, station capacity, deployment readiness, and physical infrastructure constraints.",
        "eyebrow": "Infrastructure Layer",
        "meta": [
            ("Project", "EV Charging Stations"),
            ("Focus", "Network readiness"),
            ("Stage", "Structure only"),
        ],
        "sections": [
            {
                "title": "Infrastructure KPI Shelf",
                "eyebrow": "Signals",
                "description": "Reserve this row for charger availability, station coverage, reliability, and deployment-readiness metrics.",
                "layout": "kpis",
                "items": [
                    {"title": "Installed Stations", "value": "Pending", "caption": "Future slot for total stations, ports, or active charger counts."},
                    {"title": "Coverage Quality", "value": "Pending", "caption": "Placeholder for service reach and spatial coverage quality."},
                    {"title": "Site Readiness", "value": "Pending", "caption": "Reserved for utility, permitting, and site-preparation status."},
                    {"title": "Reliability Outlook", "value": "Pending", "caption": "Future summary for uptime, maintenance exposure, or operational risk."},
                ],
            },
            {
                "title": "Infrastructure Layout",
                "eyebrow": "Main Content",
                "description": "This page is structured for a large infrastructure analysis module with supporting notes and interpretation panels.",
                "layout": "stacked_split",
                "items": [
                    {
                        "title": "Infrastructure canvas",
                        "copy": "A primary placeholder for network maps, charger mix summaries, capacity views, or station inventories.",
                        "bullets": ["Station inventory", "Coverage view", "Capacity breakdown"],
                        "height": "23rem",
                    },
                    {
                        "title": "Readiness brief",
                        "copy": "Use this card for utility conditions, site constraints, and rollout dependencies.",
                        "bullets": ["Utility context", "Build constraints", "Permitting notes"],
                        "height": "11rem",
                    },
                    {
                        "title": "Infrastructure narrative",
                        "copy": "Use this card for concise interpretation of infrastructure strengths, gaps, and rollout implications.",
                        "bullets": ["Key findings", "Gap summary", "Planning impact"],
                        "height": "11rem",
                    },
                ],
            },
            {
                "title": "Support Modules",
                "eyebrow": "Supporting Views",
                "description": "Keep these cards available for charger-type segmentation, maintenance context, and supporting operational detail.",
                "layout": "three_up",
                "items": [
                    {"title": "Charger mix block", "copy": "Reserved for charger types, power levels, and connector breakdowns."},
                    {"title": "Operations block", "copy": "Reserved for maintenance context, uptime, and service observations."},
                    {"title": "Dependency block", "copy": "Reserved for grid, permitting, or partner dependencies."},
                ],
            },
        ],
        "note": {
            "title": "Infrastructure Interpretation",
            "copy": "Use this bottom panel for a concise summary of how the infrastructure picture affects EV Charging Stations expansion decisions.",
        },
    },
    "traffic": {
        "title": "Traffic Analysis",
        "subtitle": "A dedicated workspace for traffic patterns, roadway intensity, travel behavior, and mobility context that can inform charging demand.",
        "eyebrow": "Traffic Layer",
        "meta": [
            ("Project", "EV Charging Stations"),
            ("Focus", "Mobility context"),
            ("Stage", "Structure only"),
        ],
        "sections": [
            {
                "title": "Traffic KPI Shelf",
                "eyebrow": "Signals",
                "description": "Reserve this row for traffic volume, movement intensity, corridor pressure, and mobility-driven demand indicators.",
                "layout": "kpis",
                "items": [
                    {"title": "Roadway Volume", "value": "Pending", "caption": "Future slot for corridor traffic volume or mobility intensity."},
                    {"title": "Peak Pressure", "value": "Pending", "caption": "Placeholder for time-based congestion or load concentration patterns."},
                    {"title": "Travel Corridors", "value": "Pending", "caption": "Reserved for high-importance corridors relevant to station planning."},
                    {"title": "Demand Potential", "value": "Pending", "caption": "Future summary signal connecting traffic patterns to likely charging demand."},
                ],
            },
            {
                "title": "Traffic Storyline",
                "eyebrow": "Main Content",
                "description": "This layout is prepared for large traffic visuals paired with supporting context on roadway behavior and mobility patterns.",
                "layout": "two_up",
                "items": [
                    {
                        "title": "Traffic analysis canvas",
                        "copy": "A large placeholder for traffic maps, corridor charts, temporal flow visuals, or movement summaries.",
                        "bullets": [
                            "Corridor intensity",
                            "Time-of-day patterns",
                            "Mobility hotspots",
                        ],
                        "height": "22rem",
                    },
                    {
                        "title": "Traffic insights rail",
                        "copy": "Use this panel for concise interpretation of how traffic dynamics may influence charger placement and capacity needs.",
                        "bullets": [
                            "Flow interpretation",
                            "Priority corridors",
                            "Planning implications",
                        ],
                        "height": "22rem",
                    },
                ],
            },
            {
                "title": "Support Modules",
                "eyebrow": "Supporting Views",
                "description": "Reserve these cards for trip-purpose context, temporal segmentation, and supplementary roadway notes.",
                "layout": "three_up",
                "items": [
                    {"title": "Trip pattern block", "copy": "Reserved for commute, destination, or behavioral trip segmentation."},
                    {"title": "Temporal block", "copy": "Reserved for peak/off-peak and weekday/weekend comparisons."},
                    {"title": "Corridor notes block", "copy": "Reserved for roadway context, access considerations, and caveats."},
                ],
            },
        ],
        "note": {
            "title": "Traffic Interpretation",
            "copy": "Use this bottom panel for a concise summary of how traffic patterns should inform EV Charging Stations siting and capacity strategy.",
        },
    },
}
