"""Minimal language state helpers for the dashboard."""

from __future__ import annotations

import streamlit as st


DEFAULT_LANGUAGE = "en"
LANGUAGE_OPTIONS = {
    "en": {"label": "🇬🇧 EN", "name": "English"},
    "tr": {"label": "🇹🇷 TR", "name": "Turkish"},
}
PAGE_LABELS = {
    "en": {
        "about": "About",
        "ev_data": "EV Data Analysis",
        "traffic_data": "Traffic Data Analysis",
    },
    "tr": {
        "about": "Hakkında",
        "ev_data": "Elektrikli Araç Veri Analizi",
        "traffic_data": "Trafik Veri Analizi",
    },
}
UI_TEXT = {
    "en": {
        "source": "Source",
        "dashboard_overview": "Dashboard Overview",
        "dashboard_data_sources": "Dashboard Data Sources",
        "people": "People",
    },
    "tr": {
        "source": "Kaynak",
        "dashboard_overview": "Genel Bakış",
        "dashboard_data_sources": "Veri Kaynakları",
        "people": "Kişiler",
    },
}


def initialize_language() -> None:
    """Ensure a default language exists in session state."""
    if "language" not in st.session_state:
        st.session_state.language = DEFAULT_LANGUAGE


def get_language() -> str:
    """Return the currently selected language code."""
    initialize_language()
    return st.session_state.language


def set_language(language_code: str) -> None:
    """Update the selected language if it is supported."""
    if language_code in LANGUAGE_OPTIONS:
        st.session_state.language = language_code


def get_page_label(page_key: str) -> str:
    """Return a localized page label."""
    language = get_language()
    return PAGE_LABELS.get(language, PAGE_LABELS[DEFAULT_LANGUAGE]).get(
        page_key,
        PAGE_LABELS[DEFAULT_LANGUAGE].get(page_key, page_key),
    )


def ui_text(key: str) -> str:
    """Return a localized UI string."""
    language = get_language()
    return UI_TEXT.get(language, UI_TEXT[DEFAULT_LANGUAGE]).get(
        key,
        UI_TEXT[DEFAULT_LANGUAGE].get(key, key),
    )
