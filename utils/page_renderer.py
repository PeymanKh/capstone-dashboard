"""Shared page renderer for the dashboard."""

from __future__ import annotations

import streamlit as st

from components.ui import (
    render_note_area,
    render_page_header,
    render_person_card,
    render_section_title,
    render_source_card,
    render_text_panel,
    render_visualization_row,
)
from utils.page_content import PAGE_CONTENT
from utils.plotly_factory import create_placeholder_figure


def _render_about_page(page: dict) -> None:
    render_text_panel(page["overview"]["title"], page["overview"]["body"], eyebrow="Dashboard Overview")

    render_section_title(
        title=page["data_description"]["title"],
        description=page["data_description"]["description"],
        eyebrow="Dashboard Data Sources",
    )
    source_columns = st.columns(3, gap="medium")
    for index, (column, source) in enumerate(zip(source_columns, page["data_description"]["sources"]), start=1):
        with column:
            render_source_card(index, source["title"], source["source"], source["url"], source["description"])

    render_section_title(
        title=page["team"]["title"],
        description=page["team"]["description"],
        eyebrow="People",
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


def _render_analysis_page(page: dict) -> None:
    render_page_header(
        title=page["title"],
        subtitle=page["subtitle"],
        eyebrow=page["eyebrow"],
        meta=page["meta"],
    )

    for section in page["sections"]:
        render_section_title(
            title=section["title"],
            description=section["description"],
            eyebrow=section.get("eyebrow", "Section"),
        )
        for visualization in section["visualizations"]:
            fig = create_placeholder_figure(
                title=visualization["chart_title"],
                subtitle=visualization["chart_subtitle"],
                mode=visualization.get("mode", "bar"),
            )
            render_visualization_row(
                figure=fig,
                description_title=visualization["description_title"],
                description_body=visualization["description_body"],
                bullets=visualization.get("bullets"),
                data_hint=visualization.get("data_hint"),
            )
            st.markdown('<div class="viz-row-spacing"></div>', unsafe_allow_html=True)

    render_note_area(title=page["note"]["title"], copy=page["note"]["copy"])


def render_page(page_key: str) -> None:
    """Render a complete page based on the registered content key."""
    page = PAGE_CONTENT[page_key]

    if page_key == "about":
        _render_about_page(page)
        return

    _render_analysis_page(page)
