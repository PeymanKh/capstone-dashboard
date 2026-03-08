"""Plotly figure helpers for the dashboard."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

PLOT_BG = "rgba(255,255,255,0)"
PAPER_BG = "rgba(255,255,255,0)"
GRID = "rgba(255,255,255,0.08)"
TEXT = "#f4f7fb"
TEXT_MUTED = "rgba(232, 239, 247, 0.68)"
ACCENT = "#5eead4"
ACCENT_ALT = "#7dd3fc"
PIE_COLORS = ["#5eead4", "#7dd3fc", "#34d399", "#38bdf8", "#94a3b8"]
BOX_COLORS = ["#7dd3fc", "#5eead4", "#34d399", "#38bdf8"]


def apply_base_layout(fig: go.Figure, title: str | None = None) -> go.Figure:
    """Apply a shared dark Plotly layout consistent with the dashboard theme."""
    fig.update_layout(
        title=title,
        template="plotly_dark",
        paper_bgcolor=PAPER_BG,
        plot_bgcolor=PLOT_BG,
        font={"color": TEXT, "family": '"Avenir Next", "Segoe UI", sans-serif'},
        margin={"l": 28, "r": 18, "t": 56, "b": 32},
        xaxis={"gridcolor": GRID, "zerolinecolor": GRID},
        yaxis={"gridcolor": GRID, "zerolinecolor": GRID},
        legend={"bgcolor": "rgba(0,0,0,0)", "font": {"color": TEXT_MUTED}},
        hoverlabel={"bgcolor": "#10233d", "font": {"color": TEXT}},
        title_font={"size": 18},
    )
    return fig


def create_placeholder_figure(title: str, subtitle: str, mode: str = "bar") -> go.Figure:
    """Create a styled placeholder Plotly figure until real CSV data is wired in."""
    if mode == "line":
        fig = go.Figure(
            data=[
                go.Scatter(
                    x=["Q1", "Q2", "Q3", "Q4"],
                    y=[18, 34, 29, 47],
                    mode="lines+markers",
                    line={"color": ACCENT, "width": 3},
                    marker={"size": 8, "color": ACCENT_ALT},
                    name="Placeholder",
                )
            ]
        )
    elif mode == "scatter":
        fig = go.Figure(
            data=[
                go.Scatter(
                    x=[1, 2, 3, 4, 5, 6],
                    y=[12, 22, 19, 36, 31, 44],
                    mode="markers",
                    marker={"size": [14, 18, 16, 22, 20, 24], "color": [1, 2, 3, 4, 5, 6], "colorscale": [[0, ACCENT], [1, ACCENT_ALT]], "opacity": 0.85},
                    name="Placeholder",
                )
            ]
        )
    else:
        fig = go.Figure(
            data=[
                go.Bar(
                    x=["A", "B", "C", "D"],
                    y=[22, 31, 27, 38],
                    marker={"color": [ACCENT, ACCENT_ALT, "#38bdf8", "#34d399"]},
                    name="Placeholder",
                )
            ]
        )

    fig.add_annotation(
        text=subtitle,
        xref="paper",
        yref="paper",
        x=0,
        y=1.14,
        xanchor="left",
        showarrow=False,
        font={"size": 12, "color": TEXT_MUTED},
    )

    fig.update_xaxes(title=None)
    fig.update_yaxes(title=None)
    return apply_base_layout(fig, title=title)


def _load_vehicle_fuel_df(csv_path: str | Path) -> pd.DataFrame:
    return pd.read_csv(csv_path).sort_values("year")


def create_ev_growth_figure(csv_path: str | Path) -> go.Figure:
    vehicle_fuel_df = _load_vehicle_fuel_df(csv_path)

    fig = px.line(
        vehicle_fuel_df,
        x="year",
        y="electric",
        markers=True,
        title="Electric Vehicles in Turkey Over Time",
        labels={"year": "Year", "electric": "Number of Electric Vehicles"},
    )

    fig.update_traces(
        line={"color": ACCENT, "width": 3},
        marker={"size": 8, "color": ACCENT_ALT},
        hovertemplate="Year=%{x}<br>Electric vehicles=%{y:,.0f}<extra></extra>",
    )
    fig.update_xaxes(dtick=5)
    fig.update_yaxes(tickformat="~s")
    fig.update_layout(height=450)
    return apply_base_layout(fig)


def create_ev_share_figure(csv_path: str | Path) -> go.Figure:
    vehicle_fuel_df = _load_vehicle_fuel_df(csv_path)

    fig = px.line(
        vehicle_fuel_df,
        x="year",
        y="electric_pct",
        markers=True,
        title="Electric Vehicle Share of Total Vehicles (%)",
        labels={"year": "Year", "electric_pct": "Electric Vehicle Share (%)"},
    )

    fig.update_traces(
        line={"color": ACCENT, "width": 3},
        marker={"size": 8, "color": ACCENT_ALT},
        hovertemplate="Year=%{x}<br>EV share=%{y:.2f}%<extra></extra>",
    )
    fig.update_xaxes(dtick=5)
    fig.update_yaxes(ticksuffix="%")
    fig.update_layout(height=450)
    return apply_base_layout(fig)


def create_top_brands_figure(csv_path: str | Path) -> go.Figure:
    stations_df = pd.read_csv(csv_path)
    brand_counts = (
        stations_df.groupby("brand", dropna=False)["station_id"]
        .nunique()
        .reset_index(name="station_count")
        .fillna({"brand": "Unknown"})
        .sort_values("station_count", ascending=False)
        .head(10)
    )

    fig = px.bar(
        brand_counts.sort_values("station_count"),
        x="station_count",
        y="brand",
        orientation="h",
        text="station_count",
        title="Top 10 Brands by Number of Stations in Istanbul",
        labels={"brand": "", "station_count": "Number of Stations"},
    )

    fig.update_traces(
        textposition="outside",
        marker_color=ACCENT,
        hovertemplate="Brand=%{y}<br>Stations=%{x:,.0f}<extra></extra>",
        cliponaxis=False,
    )
    fig.update_xaxes(tickformat="~s")
    fig.update_layout(height=450)
    return apply_base_layout(fig)


def create_socket_current_type_pie(csv_path: str | Path) -> go.Figure:
    ev_sockets_df = pd.read_csv(csv_path)
    current_type_counts = (
        ev_sockets_df["current_type"].fillna("Unknown").value_counts().reset_index()
    )
    current_type_counts.columns = ["current_type", "socket_count"]

    fig = px.pie(
        current_type_counts,
        names="current_type",
        values="socket_count",
        title="Socket Distribution by Current Type",
        color_discrete_sequence=PIE_COLORS,
    )

    fig.update_traces(
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>Sockets: %{value}<br>pct: %{percent}<extra></extra>",
    )
    fig.update_layout(height=450)
    return apply_base_layout(fig)


def create_station_type_map(stations_csv_path: str | Path, merged_csv_path: str | Path) -> go.Figure:
    ev_stations_df = pd.read_csv(stations_csv_path)
    ev_merged_df = pd.read_csv(merged_csv_path)

    station_current_type = (
        ev_merged_df.groupby("station_id")["current_type"]
        .apply(lambda x: "DC" if "DC" in x.values else "AC")
        .reset_index(name="station_current_type")
    )

    station_map_df = ev_stations_df.merge(
        station_current_type,
        on="station_id",
        how="left",
    )

    station_map_df = station_map_df.dropna(subset=["latitude", "longitude"])
    station_map_df["station_current_type"] = station_map_df["station_current_type"]

    fig = px.scatter_map(
        station_map_df,
        lat="latitude",
        lon="longitude",
        color="station_current_type",
        hover_name="name",
        hover_data={
            "brand": True,
            "operator": True,
            "station_current_type": True,
            "latitude": False,
            "longitude": False,
        },
        zoom=9,
        center={"lat": 41.05, "lon": 28.98},
        title="Locations of EV Charging Stations by Charging Type (AC vs DC)",
        color_discrete_map={"AC": ACCENT_ALT, "DC": ACCENT},
        map_style="carto-darkmatter",
    )

    fig.update_layout(height=500, margin={"l": 0, "r": 0, "t": 56, "b": 0})
    return apply_base_layout(fig)


def create_power_by_current_box(csv_path: str | Path) -> go.Figure:
    ev_sockets_df = pd.read_csv(csv_path)
    ev_sockets_df = ev_sockets_df.dropna(subset=["current_type", "power_kw"])

    fig = px.box(
        ev_sockets_df,
        x="current_type",
        y="power_kw",
        title="Charging Power by Current Type",
        labels={"current_type": "Current Type", "power_kw": "Charging Power (kW)"},
        color="current_type",
        color_discrete_sequence=BOX_COLORS,
        points="outliers",
    )

    fig.update_layout(height=450, showlegend=False)
    return apply_base_layout(fig)
