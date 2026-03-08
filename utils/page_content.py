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
        "title": "EV Data Analysis",
        "subtitle": "Prepared structure for EV-related CSV analysis using Plotly visualizations and descriptive interpretation blocks.",
        "eyebrow": "EV Analysis",
        "meta": [
            ("Library", "Plotly"),
            ("Input", "CSV files"),
            ("Status", "Ready for data wiring"),
        ],
        "sections": [
            {
                "title": "Adoption Trends",
                "eyebrow": "Section 01",
                "description": "Use this section for time-based EV adoption trends, growth trajectories, and yearly registration patterns.",
                "visualizations": [
                    {
                        "chart_title": "EV Growth Over Time",
                        "chart_subtitle": "Replace this placeholder with a yearly EV registration trend from your CSV file.",
                        "mode": "line",
                        "description_title": "Trend overview",
                        "description_body": "This chart area is intended for the primary EV growth story. Once your CSV is added, it can show how electric vehicle registrations evolve over time and where growth accelerates.",
                        "bullets": [
                            "Ideal for yearly or monthly adoption series",
                            "Good place to compare EVs against total vehicle counts",
                            "Supports quick trend interpretation on the right",
                        ],
                        "data_hint": "Suggested CSV content: year, electric_vehicle_count, total_vehicle_count",
                    },
                    {
                        "chart_title": "Fuel Type Composition",
                        "chart_subtitle": "Placeholder for comparing electric vehicles with other fuel categories.",
                        "mode": "bar",
                        "description_title": "Vehicle mix context",
                        "description_body": "Use this space to contextualize EV growth within the broader vehicle fleet. This helps explain whether EV adoption is still marginal or becoming structurally important.",
                        "bullets": [
                            "Suitable for stacked or grouped bar charts",
                            "Useful for fuel-type comparisons across years",
                            "Can support national or regional fleet mix narratives",
                        ],
                        "data_hint": "Suggested CSV content: year, fuel_type, vehicle_count",
                    },
                ],
            },
            {
                "title": "Spatial and Comparative EV Views",
                "eyebrow": "Section 02",
                "description": "Reserve this section for comparing EV indicators across categories, districts, or scenario groupings once data is connected.",
                "visualizations": [
                    {
                        "chart_title": "EV Distribution Comparison",
                        "chart_subtitle": "Placeholder for cross-category or geographic EV comparisons.",
                        "mode": "scatter",
                        "description_title": "Comparative view",
                        "description_body": "This slot is suited for comparing multiple EV indicators at once. It can later become a district comparison, adoption hotspot view, or a relationship chart between two EV metrics.",
                        "bullets": [
                            "Works well for district-level comparison",
                            "Can become a bubble chart with a third variable",
                            "Useful for identifying outliers and leaders",
                        ],
                        "data_hint": "Suggested CSV content: category_or_district, metric_x, metric_y, optional_size",
                    }
                ],
            },
        ],
        "note": {
            "title": "Integration Note",
            "copy": "This page is now structured for Plotly-based EV analytics. Once your EV-related CSV files are added, the placeholder charts can be replaced with real figures without changing the layout.",
        },
    },
    "traffic": {
        "title": "Traffic Data Analysis",
        "subtitle": "Prepared structure for traffic-related CSV analysis using Plotly visualizations and descriptive interpretation blocks.",
        "eyebrow": "Traffic Analysis",
        "meta": [
            ("Library", "Plotly"),
            ("Input", "CSV files"),
            ("Status", "Ready for data wiring"),
        ],
        "sections": [
            {
                "title": "Traffic Intensity",
                "eyebrow": "Section 01",
                "description": "Use this section for high-level traffic activity, volume variation, and sensor-based movement trends.",
                "visualizations": [
                    {
                        "chart_title": "Traffic Volume Trend",
                        "chart_subtitle": "Replace this placeholder with a time-based traffic volume chart from your CSV data.",
                        "mode": "line",
                        "description_title": "Volume overview",
                        "description_body": "This chart space is intended for showing how traffic intensity changes across time. It can become the primary chart for daily, monthly, or sensor-aggregated vehicle counts.",
                        "bullets": [
                            "Suitable for daily, hourly, or monthly trends",
                            "Helps reveal seasonal and temporal traffic shifts",
                            "A good anchor chart for traffic demand narratives",
                        ],
                        "data_hint": "Suggested CSV content: timestamp_or_period, vehicle_count",
                    },
                    {
                        "chart_title": "Traffic Speed or Sensor Comparison",
                        "chart_subtitle": "Placeholder for comparing sensors, corridors, or speed-based metrics.",
                        "mode": "bar",
                        "description_title": "Sensor comparison",
                        "description_body": "Use this slot for side-by-side comparison between traffic sensors, road segments, or aggregated speed and flow indicators. It will help highlight where movement conditions differ the most.",
                        "bullets": [
                            "Works for grouped bar comparison by sensor or corridor",
                            "Can compare volume, speed, or congestion metrics",
                            "Supports identifying priority locations for deeper analysis",
                        ],
                        "data_hint": "Suggested CSV content: sensor_or_corridor, metric_value, optional_group",
                    },
                ],
            },
            {
                "title": "Spatial and Pattern Exploration",
                "eyebrow": "Section 02",
                "description": "Reserve this section for pattern exploration, hotspot detection, and multi-variable traffic relationships.",
                "visualizations": [
                    {
                        "chart_title": "Traffic Pattern Relationship",
                        "chart_subtitle": "Placeholder for multi-variable traffic exploration.",
                        "mode": "scatter",
                        "description_title": "Pattern exploration",
                        "description_body": "This plot area is well suited for exploring the relationship between volume, speed, congestion, or sensor activity across different locations. It can evolve into a richer exploratory view once your CSV data is available.",
                        "bullets": [
                            "Good for correlation-style analysis",
                            "Can be adapted to show hotspots or anomaly clusters",
                            "Supports location-based traffic interpretation",
                        ],
                        "data_hint": "Suggested CSV content: metric_x, metric_y, optional_location_or_size",
                    }
                ],
            },
        ],
        "note": {
            "title": "Integration Note",
            "copy": "This page is now structured for Plotly-based traffic analytics. Once your traffic CSV files are added, the placeholder charts can be replaced with real figures without changing the layout.",
        },
    },
}
