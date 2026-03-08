"""Theme and layout bootstrapping helpers."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from utils.config import APP_ICON, APP_TITLE, PAGE_LAYOUT
from utils.i18n import get_language

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
CSS_PATH = ASSETS_DIR / "styles.css"


def configure_page(page_title: str | None = None) -> None:
    """Apply shared Streamlit page configuration."""
    app_title = "Elektrikli Araç Şarj İstasyonları" if get_language() == "tr" else APP_TITLE
    resolved_title = page_title or app_title
    st.set_page_config(
        page_title=f"{resolved_title} | {app_title}",
        page_icon=APP_ICON,
        layout=PAGE_LAYOUT,
        initial_sidebar_state="expanded",
    )


def load_css() -> None:
    """Inject the shared stylesheet into the current Streamlit page."""
    st.markdown(f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
