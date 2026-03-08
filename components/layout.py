"""Layout primitives used across dashboard pages."""

from __future__ import annotations

from collections.abc import Sequence

import streamlit as st

from utils.i18n import LANGUAGE_OPTIONS, get_language, set_language


def render_top_nav(pages: Sequence[st.Page], current_page: st.Page | None = None) -> None:
    """Render the top navigation tabs."""
    current_title = getattr(current_page, "title", None)
    current_language = get_language()

    st.markdown('<div class="top-nav-shell">', unsafe_allow_html=True)
    nav_col, lang_col = st.columns([5.5, 1.6], gap="medium", vertical_alignment="center")

    with nav_col:
        columns = st.columns(len(pages), gap="small")
        for index, (column, page) in enumerate(zip(columns, pages)):
            state = "active" if page.title == current_title else "inactive"
            with column:
                with st.container(key=f"top-nav-{state}-{index}"):
                    st.page_link(page, label=page.title, use_container_width=True)

    with lang_col:
        st.markdown('<div class="lang-switch-shell">', unsafe_allow_html=True)
        lang_buttons = st.columns(2, gap="small")
        for index, (language_code, language_meta) in enumerate(LANGUAGE_OPTIONS.items()):
            state = "active" if language_code == current_language else "inactive"
            with lang_buttons[index]:
                with st.container(key=f"lang-button-{state}-{language_code}"):
                    if st.button(language_meta["label"], use_container_width=True, key=f"lang-{language_code}"):
                        set_language(language_code)
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
