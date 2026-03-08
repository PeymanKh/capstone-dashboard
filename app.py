"""Streamlit entrypoint for the EV Charging Stations dashboard skeleton."""

from __future__ import annotations

import streamlit as st

from components.layout import render_top_nav
from utils.i18n import DEFAULT_LANGUAGE, PAGE_LABELS, get_page_label, initialize_language
from utils.page_renderer import render_page
from utils.theme import configure_page, load_css


configure_page(PAGE_LABELS[DEFAULT_LANGUAGE]["about"])
initialize_language()
load_css()


def about_page() -> None:
    render_page("about")


pages = [
    st.Page(about_page, title=get_page_label("about"), default=True),
    st.Page("pages/1_EV_Adoption_Analysis.py", title=get_page_label("ev_data")),
    st.Page("pages/3_Traffic_Analysis.py", title=get_page_label("traffic_data")),
]

navigation = st.navigation(pages=pages, position="hidden")
render_top_nav(pages, navigation)
navigation.run()
