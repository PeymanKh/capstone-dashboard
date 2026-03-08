"""Layout primitives used across dashboard pages."""

from __future__ import annotations

from collections.abc import Sequence

import streamlit as st


def render_sidebar(pages: Sequence[st.Page], current_page: st.Page | None = None) -> None:
    """Render sidebar navigation only."""
    current_title = getattr(current_page, "title", None)

    with st.sidebar:
        st.markdown('<div class="sidebar-shell">', unsafe_allow_html=True)
        for index, page in enumerate(pages):
            with st.container(key=f"sidebar-link-{index}"):
                if page.title == current_title:
                    st.markdown('<span class="sidebar-active-marker"></span>', unsafe_allow_html=True)
                st.page_link(page, label=page.title, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
