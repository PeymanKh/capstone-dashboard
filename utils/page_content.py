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
        "title": "EV Data Analysis",
        "subtitle": "Prepared structure for EV-related CSV analysis using Plotly visualizations and descriptive interpretation blocks.",
        "eyebrow": "EV Analysis",
        "hide_header": True,
        "stats": [
            {"title": "EV stations in Istanbul", "value": "2,933", "accent": "teal"},
            {"title": "Total Charging sockets", "value": "8,877", "accent": "blue"},
            {"title": "Average socket per station", "value": "3", "accent": "emerald"},
            {"title": "Active public stations", "value": "2,029", "accent": "teal"},
            {"title": "Active private stations", "value": "904", "accent": "blue"},
            {"title": "Active operators", "value": "133", "accent": "emerald"},
        ],
        "sections": [
            {
                "title": "EV Adoption in Turkey",
                "eyebrow": "Section 01",
                "description": "In this section we examine how electric vehicles have grown over time.",
                "visualizations": [
                    {
                        "chart_title": "Electric Vehicles in Turkey Over Time",
                        "chart_subtitle": "Yearly growth of registered electric vehicles in Turkey.",
                        "mode": "line",
                        "kind": "ev_growth_turkey",
                        "data_file": "data/turkey_vehicles_fuel_type.csv",
                        "description_title": "Electric Vehicles in Turkey Over Time",
                        "description_body": "The chart shows that the number of electric vehicles in Turkey started to increase noticeably after around 2021. Since then, the growth has been very sharp, especially in the last few years. This sharp increase suggests that electric vehicles are becoming much more common, which also means the need for charging infrastructure will continue to grow.",
                        "data_hint": "Source: https://data.ibb.gov.tr",
                    },
                    {
                        "chart_title": "Electric Vehicle Share of Total Vehicles (%)",
                        "chart_subtitle": "Yearly share of electric vehicles within the total registered vehicle fleet.",
                        "mode": "line",
                        "kind": "ev_share_turkey",
                        "data_file": "data/turkey_vehicles_fuel_type.csv",
                        "description_title": "Electric Vehicle Share of Total Vehicles (%)",
                        "description_body": "The chart shows that electric vehicles still make up a very small share of the total vehicle fleet in Turkey, but their share has started to increase rapidly in recent years. Until around 2020, the percentage of EVs was almost negligible, but after that point the growth becomes much steeper. Although EVs currently represent only a small portion of all vehicles, the sharp upward trend suggests that their share is expected to continue rising in the coming years.",
                        "data_hint": "Source: https://data.ibb.gov.tr",
                    },
                ],
            },
            {
                "title": "Istanbul EV Infrastructure",
                "eyebrow": "Section 02",
                "description": "In this section we examine the structure of EV charging infrastructure in Istanbul.",
                "visualizations": [
                    {
                        "chart_title": "Locations of EV Charging Stations by Charging Type (AC vs DC)",
                        "chart_subtitle": "Map view of station locations classified by available charging type.",
                        "mode": "map",
                        "kind": "station_type_map",
                        "stations_file": "data/ev_stations.csv",
                        "merged_file": "data/ev_stations_sockets_merged.csv",
                        "full_width": True,
                    },
                    {
                        "chart_title": "Top 10 Brands by Number of Stations in Istanbul",
                        "chart_subtitle": "Brand-level distribution of charging stations across Istanbul.",
                        "mode": "bar",
                        "kind": "top_brands_istanbul",
                        "data_file": "data/ev_stations.csv",
                        "description_title": "Top 10 Companies by Number of Stations in Istanbul",
                        "description_body": "The chart shows that the EV charging station market in Istanbul is led by a few major brands. ZES and VOLTRUN have the largest networks, each operating more than 270 stations, which places them clearly ahead of other providers. Overall, the distribution suggests that the charging infrastructure is dominated by a small number of leading providers, with several additional companies contributing to the broader network.",
                        "data_hint": "Source: https://data.ibb.gov.tr",
                    },
                    {
                        "chart_title": "EV Charging Sockets by Current Type",
                        "chart_subtitle": "Share of sockets by AC and DC current type.",
                        "mode": "pie",
                        "kind": "socket_current_type_pie",
                        "data_file": "data/ev_sockets.csv",
                        "description_title": "EV Charging Sockets by Current Type",
                        "description_body": "The chart shows that most charging sockets are AC type, accounting for about 70% of the total infrastructure, while DC fast chargers make up roughly 30%. This indicates that the current charging network is still largely based on standard AC charging, with a smaller but significant portion of faster DC charging options.",
                        "data_hint": "Source: https://data.ibb.gov.tr",
                    },
                    {
                        "chart_title": "Charging Power (Kw) Distribution by Current Type",
                        "chart_subtitle": "Distribution of charging power levels across AC and DC sockets.",
                        "mode": "box",
                        "kind": "power_by_current_box",
                        "data_file": "data/ev_sockets.csv",
                        "description_title": "Power distribution by socket current",
                        "description_body": "The chart compares the charging power levels of AC and DC charging sockets. DC chargers generally operate at much higher power levels, with most values concentrated between roughly 50 kW and 180 kW and some fast chargers reaching even higher levels. In contrast, AC chargers typically operate at lower power levels, mostly below 25 kW.",
                        "data_hint": "Source: https://data.ibb.gov.tr",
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
                        "data_hint": "Suggested CSV content: timestamp_or_period, vehicle_count",
                    },
                    {
                        "chart_title": "Traffic Speed or Sensor Comparison",
                        "chart_subtitle": "Placeholder for comparing sensors, corridors, or speed-based metrics.",
                        "mode": "bar",
                        "description_title": "Sensor comparison",
                        "description_body": "Use this slot for side-by-side comparison between traffic sensors, road segments, or aggregated speed and flow indicators. It will help highlight where movement conditions differ the most.",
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
