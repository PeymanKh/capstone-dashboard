"""Plotly figure helpers for the dashboard."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.i18n import get_language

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


def _is_turkish() -> bool:
    return get_language() == "tr"


def create_ev_growth_figure(csv_path: str | Path) -> go.Figure:
    vehicle_fuel_df = _load_vehicle_fuel_df(csv_path)
    is_tr = _is_turkish()

    fig = px.line(
        vehicle_fuel_df,
        x="year",
        y="electric",
        markers=True,
        title="Türkiye’de Elektrikli Araçların Yıllara Göre Gelişimi" if is_tr else "Electric Vehicles in Turkey Over Time",
        labels={"year": "Yıl" if is_tr else "Year", "electric": "Elektrikli Araç Sayısı" if is_tr else "Number of Electric Vehicles"},
    )

    fig.update_traces(
        line={"color": ACCENT, "width": 3},
        marker={"size": 8, "color": ACCENT_ALT},
        hovertemplate="Yıl=%{x}<br>Elektrikli araç sayısı=%{y:,.0f}<extra></extra>" if is_tr else "Year=%{x}<br>Electric vehicles=%{y:,.0f}<extra></extra>",
    )
    fig.update_xaxes(dtick=5)
    fig.update_yaxes(tickformat="~s")
    fig.update_layout(height=500)
    return apply_base_layout(fig)


def create_ev_share_figure(csv_path: str | Path) -> go.Figure:
    vehicle_fuel_df = _load_vehicle_fuel_df(csv_path)
    is_tr = _is_turkish()

    fig = px.line(
        vehicle_fuel_df,
        x="year",
        y="electric_pct",
        markers=True,
        title="Elektrikli Araçların Toplam Araçlar İçindeki Payı (%)" if is_tr else "Electric Vehicle Share of Total Vehicles (%)",
        labels={"year": "Yıl" if is_tr else "Year", "electric_pct": "Elektrikli Araç Payı (%)" if is_tr else "Electric Vehicle Share (%)"},
    )

    fig.update_traces(
        line={"color": ACCENT, "width": 3},
        marker={"size": 8, "color": ACCENT_ALT},
        hovertemplate="Yıl=%{x}<br>EA payı=%{y:.2f}%<extra></extra>" if is_tr else "Year=%{x}<br>EV share=%{y:.2f}%<extra></extra>",
    )
    fig.update_xaxes(dtick=5)
    fig.update_yaxes(ticksuffix="%")
    fig.update_layout(height=500)
    return apply_base_layout(fig)


def create_top_brands_figure(csv_path: str | Path) -> go.Figure:
    stations_df = pd.read_csv(csv_path)
    is_tr = _is_turkish()
    brand_counts = (
        stations_df.groupby("brand", dropna=False)["station_id"]
        .nunique()
        .reset_index(name="station_count")
        .fillna({"brand": "Bilinmiyor" if is_tr else "Unknown"})
        .sort_values("station_count", ascending=False)
        .head(10)
    )

    fig = px.bar(
        brand_counts.sort_values("station_count"),
        x="station_count",
        y="brand",
        orientation="h",
        text="station_count",
        title="İstanbul’da İstasyon Sayısına Göre İlk 10 Marka" if is_tr else "Top 10 Brands by Number of Stations in Istanbul",
        labels={"brand": "", "station_count": "İstasyon Sayısı" if is_tr else "Number of Stations"},
    )

    fig.update_traces(
        textposition="outside",
        marker_color=ACCENT,
        hovertemplate="Marka=%{y}<br>İstasyon=%{x:,.0f}<extra></extra>" if is_tr else "Brand=%{y}<br>Stations=%{x:,.0f}<extra></extra>",
        cliponaxis=False,
    )
    fig.update_xaxes(tickformat="~s")
    fig.update_layout(height=500)
    return apply_base_layout(fig)


def create_socket_current_type_pie(csv_path: str | Path) -> go.Figure:
    ev_sockets_df = pd.read_csv(csv_path)
    is_tr = _is_turkish()
    current_type_counts = (
        ev_sockets_df["current_type"].fillna("Bilinmiyor" if is_tr else "Unknown").value_counts().reset_index()
    )
    current_type_counts.columns = ["current_type", "socket_count"]

    fig = px.pie(
        current_type_counts,
        names="current_type",
        values="socket_count",
        title="Akım Türüne Göre Soket Dağılımı" if is_tr else "Socket Distribution by Current Type",
        color_discrete_sequence=PIE_COLORS,
    )

    fig.update_traces(
        textinfo="percent+label",
        hovertemplate="<b>%{label}</b><br>Soket: %{value}<br>oran: %{percent}<extra></extra>" if is_tr else "<b>%{label}</b><br>Sockets: %{value}<br>pct: %{percent}<extra></extra>",
    )
    fig.update_layout(height=500)
    return apply_base_layout(fig)


def create_station_type_map(stations_csv_path: str | Path, merged_csv_path: str | Path) -> go.Figure:
    ev_stations_df = pd.read_csv(stations_csv_path)
    ev_merged_df = pd.read_csv(merged_csv_path)
    is_tr = _is_turkish()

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
        title="Şarj Türüne Göre Elektrikli Araç İstasyonlarının Konumları (AC / DC)" if is_tr else "Locations of EV Charging Stations by Charging Type (AC vs DC)",
        color_discrete_map={"AC": ACCENT_ALT, "DC": ACCENT},
        map_style="carto-darkmatter",
    )

    fig.update_layout(height=500, margin={"l": 0, "r": 0, "t": 56, "b": 0})
    return apply_base_layout(fig)


def create_power_by_current_box(csv_path: str | Path) -> go.Figure:
    ev_sockets_df = pd.read_csv(csv_path)
    ev_sockets_df = ev_sockets_df.dropna(subset=["current_type", "power_kw"])
    is_tr = _is_turkish()

    fig = px.box(
        ev_sockets_df,
        x="current_type",
        y="power_kw",
        title="Akım Türüne Göre Şarj Gücü" if is_tr else "Charging Power by Current Type",
        labels={"current_type": "Akım Türü" if is_tr else "Current Type", "power_kw": "Şarj Gücü (kW)" if is_tr else "Charging Power (kW)"},
        color="current_type",
        color_discrete_sequence=BOX_COLORS,
        points="outliers",
    )

    fig.update_layout(height=500, showlegend=False)
    return apply_base_layout(fig)


def create_traffic_hourly_figure(csv_path: str | Path) -> go.Figure:
    traffic_hourly_summary_df = pd.read_csv(csv_path).sort_values("hour")
    is_tr = _is_turkish()

    fig = px.line(
        traffic_hourly_summary_df,
        x="hour",
        y="avg_vehicles",
        markers=True,
        title="Günün Saatlerine Göre Sensör Başına Ortalama Trafik Hacmi" if is_tr else "Average Traffic Volume per Sensor by Hour of Day",
        labels={
            "hour": "Günün Saati" if is_tr else "Hour of Day",
            "avg_vehicles": "Ortalama Araç Sayısı" if is_tr else "Average Number of Vehicles",
        },
    )

    fig.update_traces(
        line={"color": ACCENT, "width": 3},
        marker={"size": 8, "color": ACCENT_ALT},
        hovertemplate="Saat=%{x}<br>Ortalama araç=%{y:.1f}<extra></extra>" if is_tr else "Hour=%{x}<br>Average vehicles=%{y:.1f}<extra></extra>",
    )
    fig.update_xaxes(dtick=5)
    fig.update_layout(height=500)
    return apply_base_layout(fig)


def create_traffic_weekday_figure(csv_path: str | Path) -> go.Figure:
    traffic_weekday_summary_df = pd.read_csv(csv_path)
    is_tr = _is_turkish()
    weekday_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    traffic_weekday_summary_df["day_of_week"] = pd.Categorical(
        traffic_weekday_summary_df["day_of_week"],
        categories=weekday_order,
        ordered=True,
    )
    traffic_weekday_summary_df = traffic_weekday_summary_df.sort_values("day_of_week")
    if is_tr:
        traffic_weekday_summary_df["day_of_week"] = traffic_weekday_summary_df["day_of_week"].map(
            {
                "Monday": "Pazartesi",
                "Tuesday": "Salı",
                "Wednesday": "Çarşamba",
                "Thursday": "Perşembe",
                "Friday": "Cuma",
                "Saturday": "Cumartesi",
                "Sunday": "Pazar",
            }
        )

    fig = px.bar(
        traffic_weekday_summary_df,
        x="day_of_week",
        y="avg_vehicles",
        text="avg_vehicles",
        title="1 Saatlik Aralıkta Sensör Başına Gözlenen Ortalama Araç Sayısı" if is_tr else "Average Number of Vehicles Observed per Sensor in 1 Hour Interval",
        labels={
            "day_of_week": "Gün" if is_tr else "Day",
            "avg_vehicles": "Sensör Okuması Başına Ortalama Araç" if is_tr else "Average Vehicles per Sensor Reading",
        },
    )

    fig.update_traces(
        texttemplate="%{text:.1f}",
        textposition="outside",
        marker_color=ACCENT,
        hovertemplate="Gün=%{x}<br>Ortalama araç=%{y:.1f}<extra></extra>" if is_tr else "Day=%{x}<br>Average vehicles=%{y:.1f}<extra></extra>",
        cliponaxis=False,
    )
    fig.update_layout(height=500)
    return apply_base_layout(fig)


def create_traffic_monthly_figure(csv_path: str | Path) -> go.Figure:
    traffic_monthly_summary_df = pd.read_csv(csv_path)
    is_tr = _is_turkish()
    traffic_monthly_summary_df["year_month"] = pd.to_datetime(
        traffic_monthly_summary_df["year"].astype(str)
        + "-"
        + traffic_monthly_summary_df["month"].astype(str).str.zfill(2)
    )
    traffic_monthly_summary_df = traffic_monthly_summary_df.sort_values("year_month")

    fig = px.bar(
        traffic_monthly_summary_df,
        x="year_month",
        y="total_vehicles",
        title="Aylara Göre Toplam Trafik Hacmi" if is_tr else "Total Traffic Volume by Month",
        labels={
            "year_month": "Ay" if is_tr else "Month",
            "total_vehicles": "Toplam Gözlenen Araç" if is_tr else "Total Observed Vehicles",
        },
    )

    fig.update_traces(
        marker_color=ACCENT_ALT,
        hovertemplate="Ay=%{x|%b %Y}<br>Toplam araç=%{y:,.0f}<extra></extra>" if is_tr else "Month=%{x|%b %Y}<br>Total vehicles=%{y:,.0f}<extra></extra>",
    )
    fig.update_yaxes(tickformat="~s")
    fig.update_layout(height=500, xaxis_title="Ay" if is_tr else "Month", yaxis_title="Toplam Gözlenen Araç" if is_tr else "Total Observed Vehicles")
    return apply_base_layout(fig)


def create_traffic_hotspots_map(csv_path: str | Path) -> go.Figure:
    traffic_location_summary_df = pd.read_csv(csv_path).dropna(
        subset=["latitude", "longitude", "total_vehicles"]
    )
    is_tr = _is_turkish()

    fig = px.scatter_map(
        traffic_location_summary_df,
        lat="latitude",
        lon="longitude",
        size="total_vehicles",
        color="total_vehicles",
        color_continuous_scale="Turbo",
        zoom=9,
        center={"lat": 41.05, "lon": 28.98},
        hover_data={
            "latitude": False,
            "longitude": False,
            "total_vehicles": ":,.0f",
            "avg_vehicles": ":.2f",
            "avg_speed": ":.2f",
        },
        title="Araç Sayılarına Göre Trafik Yoğunluk Noktaları" if is_tr else "Traffic Hotspots Based on Vehicle Counts",
        map_style="carto-darkmatter",
    )

    fig.update_layout(height=500, margin={"l": 0, "r": 0, "t": 56, "b": 0})
    return apply_base_layout(fig)
