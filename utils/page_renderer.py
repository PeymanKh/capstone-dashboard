"""Shared page renderer for the dashboard."""

from __future__ import annotations

import streamlit as st

from components.ui import (
    glass_card,
    render_kpi_placeholder,
    render_note_area,
    render_page_header,
    render_person_card,
    render_placeholder_block,
    render_section_title,
    render_source_card,
    render_text_panel,
)
from utils.page_content import PAGE_CONTENT


def _render_section(layout: str, items: list[dict]) -> None:
    if layout == "kpis":
        columns = st.columns(len(items), gap="large")
        for column, item in zip(columns, items):
            with column:
                render_kpi_placeholder(item["title"], item["value"], item["caption"])
        return

    if layout == "two_up":
        columns = st.columns(2, gap="large")
        for column, item in zip(columns, items):
            with column:
                with glass_card():
                    render_placeholder_block(
                        title=item["title"],
                        copy=item["copy"],
                        bullets=item.get("bullets"),
                        height=item.get("height", "16rem"),
                    )
        return

    if layout == "three_up":
        columns = st.columns(3, gap="large")
        for column, item in zip(columns, items):
            with column:
                with glass_card():
                    render_placeholder_block(title=item["title"], copy=item["copy"], height=item.get("height", "16rem"))
        return

    if layout == "stacked_split":
        primary, secondary = st.columns([1.45, 1], gap="large")
        with primary:
            with glass_card():
                render_placeholder_block(
                    title=items[0]["title"],
                    copy=items[0]["copy"],
                    bullets=items[0].get("bullets"),
                    height=items[0].get("height", "22rem"),
                )
        with secondary:
            for item in items[1:]:
                with glass_card():
                    render_placeholder_block(
                        title=item["title"],
                        copy=item["copy"],
                        bullets=item.get("bullets"),
                        height=item.get("height", "10rem"),
                    )
                st.write("")
        return

    raise ValueError(f"Unsupported section layout: {layout}")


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


def _render_empty_page(page: dict) -> None:
    render_page_header(
        title=page["title"],
        subtitle=page["subtitle"],
        eyebrow=page["eyebrow"],
        meta=(("Status", "Not built yet"),),
    )
    render_text_panel(page["empty_state"]["title"], page["empty_state"]["copy"], eyebrow="Workspace Status")


def render_page(page_key: str) -> None:
    """Render a complete page based on the registered content key."""
    page = PAGE_CONTENT[page_key]

    if page_key == "about":
        _render_about_page(page)
        return

    if "empty_state" in page:
        _render_empty_page(page)
        return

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
        _render_section(layout=section["layout"], items=section["items"])

    render_note_area(title=page["note"]["title"], copy=page["note"]["copy"])
