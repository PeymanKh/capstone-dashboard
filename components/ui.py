"""Reusable UI rendering helpers for Streamlit pages."""

from __future__ import annotations

from contextlib import contextmanager
from typing import Iterable, Sequence

import plotly.graph_objects as go
import streamlit as st

from utils.i18n import ui_text


def render_page_header(title: str, subtitle: str, eyebrow: str, meta: Sequence[tuple[str, str]]) -> None:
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
    classes = f"glass-card {class_name}".strip()
    st.markdown(f'<div class="{classes}">', unsafe_allow_html=True)
    try:
        yield
    finally:
        st.markdown("</div>", unsafe_allow_html=True)


def render_kpi_placeholder(title: str, value: str, caption: str) -> None:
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


def render_stat_card(title: str, value: str, accent: str = "") -> None:
    accent_class = f"stat-card--{accent}" if accent else ""
    st.markdown(
        f"""
        <div class="stat-card {accent_class}">
            <div class="stat-card-title">{title}</div>
            <div class="stat-card-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_placeholder_block(title: str, copy: str, bullets: Sequence[str] | None = None, height: str = "16rem") -> None:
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
    st.markdown(
        f"""
        <div class="source-card">
            <div class="source-index">0{index}</div>
            <div class="source-title">{title}</div>
            <div class="source-meta">{ui_text("source")}</div>
            <div class="source-link"><a href="{url}" target="_blank">{source}</a></div>
            <div class="source-description">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_person_card(name: str, role: str, split_name: bool = False) -> None:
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


def render_visualization_description(
    title: str,
    body: str,
    data_hint: str | None = None,
    source_name: str | None = None,
    source_url: str | None = None,
) -> None:
    if source_name and source_url:
        hint_html = (
            '<div class="viz-data-hint">'
            f'<div class="viz-data-source-label">{ui_text("source")}</div>'
            f'<div class="viz-data-source-link"><a href="{source_url}" target="_blank">{source_name}</a></div>'
            "</div>"
        )
    else:
        hint_html = f'<div class="viz-data-hint">{data_hint}</div>' if data_hint else ""
    st.markdown(
        f"""
        <div class="viz-description-card">
            <div class="viz-description-title">{title}</div>
            <div class="viz-description-copy">{body}</div>
            {hint_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_visualization_row(
    figure: go.Figure,
    description_title: str,
    description_body: str,
    data_hint: str | None = None,
    source_name: str | None = None,
    source_url: str | None = None,
) -> None:
    chart_col, description_col = st.columns([1.55, 1], gap="large", vertical_alignment="center")
    with chart_col:
        st.plotly_chart(figure, use_container_width=True, config={"displayModeBar": False}, theme=None)
    with description_col:
        render_visualization_description(
            description_title,
            description_body,
            data_hint=data_hint,
            source_name=source_name,
            source_url=source_url,
        )


def render_full_width_visualization(figure: go.Figure) -> None:
    st.plotly_chart(figure, use_container_width=True, config={"displayModeBar": False}, theme=None)


def render_note_area(title: str, copy: str) -> None:
    st.markdown(
        f"""
        <div class="note-panel">
            <div class="note-title">{title}</div>
            <div class="note-copy">{copy}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
