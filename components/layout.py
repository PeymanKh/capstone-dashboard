"""Layout primitives used across dashboard pages."""

from __future__ import annotations

from collections.abc import Sequence

import streamlit as st


def render_top_nav(pages: Sequence[st.Page], current_page: st.Page | None = None) -> None:
    """Render the top navigation tabs."""
    current_title = getattr(current_page, "title", None)

    st.markdown('<div class="top-nav-shell">', unsafe_allow_html=True)
    columns = st.columns(len(pages), gap="small")
    for index, (column, page) in enumerate(zip(columns, pages)):
        state = "active" if page.title == current_title else "inactive"
        with column:
            with st.container(key=f"top-nav-{state}-{index}"):
                st.page_link(page, label=page.title, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
