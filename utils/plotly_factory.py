"""Plotly figure helpers for the dashboard."""

from __future__ import annotations

import plotly.graph_objects as go

PLOT_BG = "rgba(255,255,255,0)"
PAPER_BG = "rgba(255,255,255,0)"
GRID = "rgba(255,255,255,0.08)"
TEXT = "#f4f7fb"
TEXT_MUTED = "rgba(232, 239, 247, 0.68)"
ACCENT = "#5eead4"
ACCENT_ALT = "#7dd3fc"


def apply_base_layout(fig: go.Figure, title: str | None = None) -> go.Figure:
    """Apply a shared dark Plotly layout consistent with the dashboard theme."""
    fig.update_layout(
        title=title,
        template="plotly_dark",
        paper_bgcolor=PAPER_BG,
        plot_bgcolor=PLOT_BG,
        font={"color": TEXT, "family": '"Avenir Next", "Segoe UI", sans-serif'},
        margin={"l": 28, "r": 18, "t": 56, "b": 32},
        xaxis={"gridcolor": GRID, "zerolinecolor": GRID},
        yaxis={"gridcolor": GRID, "zerolinecolor": GRID},
        legend={"bgcolor": "rgba(0,0,0,0)", "font": {"color": TEXT_MUTED}},
        hoverlabel={"bgcolor": "#10233d", "font": {"color": TEXT}},
    )
    return fig


def create_placeholder_figure(title: str, subtitle: str, mode: str = "bar") -> go.Figure:
    """Create a styled placeholder Plotly figure until real CSV data is wired in."""
    if mode == "line":
        fig = go.Figure(
            data=[
                go.Scatter(
                    x=["Q1", "Q2", "Q3", "Q4"],
                    y=[18, 34, 29, 47],
                    mode="lines+markers",
                    line={"color": ACCENT, "width": 3},
                    marker={"size": 8, "color": ACCENT_ALT},
                    name="Placeholder",
                )
            ]
        )
    elif mode == "scatter":
        fig = go.Figure(
            data=[
                go.Scatter(
                    x=[1, 2, 3, 4, 5, 6],
                    y=[12, 22, 19, 36, 31, 44],
                    mode="markers",
                    marker={"size": [14, 18, 16, 22, 20, 24], "color": [1, 2, 3, 4, 5, 6], "colorscale": [[0, ACCENT], [1, ACCENT_ALT]], "opacity": 0.85},
                    name="Placeholder",
                )
            ]
        )
    else:
        fig = go.Figure(
            data=[
                go.Bar(
                    x=["A", "B", "C", "D"],
                    y=[22, 31, 27, 38],
                    marker={"color": [ACCENT, ACCENT_ALT, "#38bdf8", "#34d399"]},
                    name="Placeholder",
                )
            ]
        )

    fig.add_annotation(
        text=subtitle,
        xref="paper",
        yref="paper",
        x=0,
        y=1.14,
        xanchor="left",
        showarrow=False,
        font={"size": 12, "color": TEXT_MUTED},
    )

    fig.update_xaxes(title=None)
    fig.update_yaxes(title=None)
    return apply_base_layout(fig, title=title)
