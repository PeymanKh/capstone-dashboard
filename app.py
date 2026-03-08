"""Streamlit entrypoint for the EV Charging Stations dashboard skeleton."""

from __future__ import annotations

import streamlit as st

from components.layout import render_top_nav
from utils.page_renderer import render_page
from utils.theme import configure_page, load_css


configure_page("About")
load_css()


def about_page() -> None:
    render_page("about")


pages = [
    st.Page(about_page, title="About", default=True),
    st.Page("pages/1_EV_Adoption_Analysis.py", title="EV Adoption Analysis"),
    st.Page("pages/2_EV_Infrastructure_Analysis.py", title="EV Infrastructure Analysis"),
    st.Page("pages/3_Traffic_Analysis.py", title="Traffic Analysis"),
]

navigation = st.navigation(pages=pages, position="hidden")
render_top_nav(pages, navigation)
navigation.run()
