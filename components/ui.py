"""Reusable UI rendering helpers for Streamlit pages."""

from __future__ import annotations

from contextlib import contextmanager
from typing import Iterable, Sequence

import plotly.graph_objects as go
import streamlit as st


def render_page_header(title: str, subtitle: str, eyebrow: str, meta: Sequence[tuple[str, str]]) -> None:
    """Render the shared hero section shown at the top of each page."""
    meta_html = "".join(
        f'<div class="meta-chip"><div class="meta-chip-label">{label}</div><div class="meta-chip-value">{value}</div></div>'
        for label, value in meta
    )
    st.markdown(
        f"""
        <section class="hero-panel">
            <div class="hero-kicker">{eyebrow}</div>
            <h1 class="hero-title">{title}</h1>
            <p class="hero-subtitle">{subtitle}</p>
            <div class="hero-meta-grid">{meta_html}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_section_title(title: str, description: str, eyebrow: str = "Section") -> None:
    """Render a page section heading with consistent spacing."""
    st.markdown(
        f"""
        <div class="section-title">
            <div class="section-eyebrow">{eyebrow}</div>
            <div class="section-heading">{title}</div>
            <div class="section-description">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@contextmanager
def glass_card(class_name: str = "") -> Iterable[None]:
    """Context manager for a glass-style card container."""
    classes = f"glass-card {class_name}".strip()
    st.markdown(f'<div class="{classes}">', unsafe_allow_html=True)
    try:
        yield
    finally:
        st.markdown("</div>", unsafe_allow_html=True)


def render_kpi_placeholder(title: str, value: str, caption: str) -> None:
    """Render a styled KPI placeholder card."""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{title}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-caption">{caption}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_placeholder_block(title: str, copy: str, bullets: Sequence[str] | None = None, height: str = "16rem") -> None:
    """Render a future-content placeholder for charts, maps, or narrative modules."""
    list_html = ""
    if bullets:
        items = "".join(f"<li>{item}</li>" for item in bullets)
        list_html = f'<ul class="placeholder-list">{items}</ul>'

    st.markdown(
        f"""
        <div class="placeholder-block" style="min-height: {height};">
            <div class="placeholder-title">{title}</div>
            <div class="placeholder-copy">{copy}</div>
            {list_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_text_panel(title: str, body: str, eyebrow: str | None = None) -> None:
    """Render a rich text panel for descriptive content."""
    eyebrow_html = f'<div class="content-panel-eyebrow">{eyebrow}</div>' if eyebrow else ""
    paragraphs = "".join(f"<p>{paragraph.strip()}</p>" for paragraph in body.split("\n\n") if paragraph.strip())
    st.markdown(
        f"""
        <div class="content-panel">
            {eyebrow_html}
            <div class="content-panel-title">{title}</div>
            <div class="content-panel-body">{paragraphs}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_source_card(index: int, title: str, source: str, url: str, description: str) -> None:
    """Render a structured dataset/source card."""
    st.markdown(
        f"""
        <div class="source-card">
            <div class="source-index">0{index}</div>
            <div class="source-title">{title}</div>
            <div class="source-meta">Source</div>
            <div class="source-link"><a href="{url}" target="_blank">{source}</a></div>
            <div class="source-description">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_person_card(name: str, role: str, split_name: bool = False) -> None:
    """Render a clean team or professor profile placeholder."""
    initials = "".join(part[0] for part in name.split()[:2]).upper()
    if split_name and len(name.split()) > 1:
        first_name, remaining = name.split()[0], " ".join(name.split()[1:])
        name_html = f'<div class="person-name"><span class="person-name-line">{first_name}</span><span class="person-name-line">{remaining}</span></div>'
    else:
        name_html = f'<div class="person-name">{name}</div>'

    st.markdown(
        f"""
        <div class="person-card">
            <div class="person-avatar">{initials}</div>
            {name_html}
            <div class="person-role">{role}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_visualization_description(title: str, body: str, bullets: Sequence[str] | None = None, data_hint: str | None = None) -> None:
    """Render the descriptive text panel next to a Plotly chart."""
    bullets_html = ""
    if bullets:
        bullets_html = '<ul class="viz-description-list">' + "".join(f"<li>{item}</li>" for item in bullets) + "</ul>"
    hint_html = f'<div class="viz-data-hint">{data_hint}</div>' if data_hint else ""
    st.markdown(
        f"""
        <div class="viz-description-card">
            <div class="viz-description-title">{title}</div>
            <div class="viz-description-copy">{body}</div>
            {bullets_html}
            {hint_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_visualization_row(
    figure: go.Figure,
    description_title: str,
    description_body: str,
    bullets: Sequence[str] | None = None,
    data_hint: str | None = None,
) -> None:
    """Render a chart on the left and descriptive content on the right."""
    chart_col, description_col = st.columns([1.55, 1], gap="large")
    with chart_col:
        with glass_card("viz-card"):
            st.plotly_chart(figure, use_container_width=True, config={"displayModeBar": False}, theme=None)
    with description_col:
        with glass_card("viz-copy-card"):
            render_visualization_description(description_title, description_body, bullets=bullets, data_hint=data_hint)


def render_note_area(title: str, copy: str) -> None:
    """Render the shared bottom interpretation placeholder."""
    st.markdown(
        f"""
        <div class="note-panel">
            <div class="note-title">{title}</div>
            <div class="note-copy">{copy}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
