"""Shared page renderer for the dashboard."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from components.ui import (
    render_full_width_visualization,
    render_note_area,
    render_page_header,
    render_person_card,
    render_section_title,
    render_source_card,
    render_stat_card,
    render_text_panel,
    render_visualization_row,
)
from utils.i18n import ui_text
from utils.page_content import get_page_content
from utils.plotly_factory import (
    create_ev_growth_figure,
    create_ev_share_figure,
    create_placeholder_figure,
    create_power_by_current_box,
    create_socket_current_type_pie,
    create_station_type_map,
    create_traffic_hourly_figure,
    create_traffic_hotspots_map,
    create_traffic_monthly_figure,
    create_traffic_weekday_figure,
    create_top_brands_figure,
)


STAT_ACCENTS = ("teal", "blue", "emerald")


def _render_about_page(page: dict) -> None:
    render_text_panel(page["overview"]["title"], page["overview"]["body"], eyebrow=ui_text("dashboard_overview"))

    render_section_title(
        title=page["data_description"]["title"],
        description=page["data_description"]["description"],
        eyebrow=ui_text("dashboard_data_sources"),
    )
    source_columns = st.columns(3, gap="medium")
    for index, (column, source) in enumerate(zip(source_columns, page["data_description"]["sources"]), start=1):
        with column:
            render_source_card(index, source["title"], source["source"], source["url"], source["description"])

    render_section_title(
        title=page["team"]["title"],
        description=page["team"]["description"],
        eyebrow=ui_text("people"),
    )
    member_columns = st.columns(4, gap="medium")
    for column, member in zip(member_columns, page["team"]["members"]):
        with column:
            render_person_card(member["name"], member["role"], split_name=True)

    st.markdown('<div class="people-row-spacing"></div>', unsafe_allow_html=True)

    professor_columns = st.columns(2, gap="medium")
    for column, professor in zip(professor_columns, page["team"]["professors"]):
        with column:
            render_person_card(professor["name"], professor["role"])



def _render_stats_grid(stats: list[dict]) -> None:
    for start in range(0, len(stats), 3):
        cols = st.columns(3, gap="medium")
        for idx, (col, stat) in enumerate(zip(cols, stats[start:start + 3])):
            with col:
                render_stat_card(
                    title=stat["title"],
                    value=stat["value"],
                    accent=stat.get("accent", STAT_ACCENTS[idx % len(STAT_ACCENTS)]),
                )
        if start + 3 < len(stats):
            st.markdown('<div class="stats-row-spacing"></div>', unsafe_allow_html=True)



def _build_figure(visualization: dict):
    kind = visualization.get("kind")
    if kind == "ev_growth_turkey":
        return create_ev_growth_figure(Path(visualization["data_file"]))
    if kind == "ev_share_turkey":
        return create_ev_share_figure(Path(visualization["data_file"]))
    if kind == "top_brands_istanbul":
        return create_top_brands_figure(Path(visualization["data_file"]))
    if kind == "socket_current_type_pie":
        return create_socket_current_type_pie(Path(visualization["data_file"]))
    if kind == "station_type_map":
        return create_station_type_map(
            Path(visualization["stations_file"]),
            Path(visualization["merged_file"]),
        )
    if kind == "power_by_current_box":
        return create_power_by_current_box(Path(visualization["data_file"]))
    if kind == "traffic_hourly_volume":
        return create_traffic_hourly_figure(Path(visualization["data_file"]))
    if kind == "traffic_weekday_volume":
        return create_traffic_weekday_figure(Path(visualization["data_file"]))
    if kind == "traffic_monthly_volume":
        return create_traffic_monthly_figure(Path(visualization["data_file"]))
    if kind == "traffic_hotspots_map":
        return create_traffic_hotspots_map(Path(visualization["data_file"]))
    return create_placeholder_figure(
        title=visualization["chart_title"],
        subtitle=visualization["chart_subtitle"],
        mode=visualization.get("mode", "bar"),
    )



def _render_analysis_page(page: dict) -> None:
    if not page.get("hide_header"):
        render_page_header(
            title=page["title"],
            subtitle=page["subtitle"],
            eyebrow=page["eyebrow"],
            meta=page["meta"],
        )

    if page.get("stats"):
        _render_stats_grid(page["stats"])
        st.markdown('<div class="analysis-section-spacing"></div>', unsafe_allow_html=True)

    for section in page["sections"]:
        render_section_title(
            title=section["title"],
            description=section["description"],
            eyebrow=section.get("eyebrow", "Section"),
        )
        for visualization in section["visualizations"]:
            fig = _build_figure(visualization)
            if visualization.get("full_width"):
                render_full_width_visualization(fig)
            else:
                render_visualization_row(
                    figure=fig,
                    description_title=visualization["description_title"],
                    description_body=visualization["description_body"],
                    data_hint=visualization.get("data_hint"),
                    source_name=visualization.get("source_name"),
                    source_url=visualization.get("source_url"),
                )
            st.markdown('<div class="viz-row-spacing"></div>', unsafe_allow_html=True)

    if page.get("note"):
        render_note_area(title=page["note"]["title"], copy=page["note"]["copy"])



def render_page(page_key: str) -> None:
    """Render a complete page based on the registered content key."""
    page = get_page_content(page_key)

    if page_key == "about":
        _render_about_page(page)
        return

    _render_analysis_page(page)
