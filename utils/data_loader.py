"""Helpers for locating and loading CSV data files for dashboard pages."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
EV_DATA_DIR = DATA_DIR / "ev_data"
TRAFFIC_DATA_DIR = DATA_DIR / "traffic_data"

# Fallback support for CSVs stored directly under data/.
EV_FALLBACK_PATTERNS = ("ev_*.csv", "*vehicle*.csv")
TRAFFIC_FALLBACK_PATTERNS = ("traffic_*.csv",)


def ensure_data_directories() -> None:
    """Ensure the expected data directories exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    EV_DATA_DIR.mkdir(parents=True, exist_ok=True)
    TRAFFIC_DATA_DIR.mkdir(parents=True, exist_ok=True)


def list_csv_files(folder: Path) -> list[Path]:
    """Return CSV files from a data directory in sorted order."""
    if not folder.exists():
        return []
    return sorted(folder.glob("*.csv"))


def list_ev_csv_files() -> list[Path]:
    """Return EV-related CSVs from the preferred folder or root data fallback."""
    files = list_csv_files(EV_DATA_DIR)
    if files:
        return files

    fallback: set[Path] = set()
    for pattern in EV_FALLBACK_PATTERNS:
        fallback.update(DATA_DIR.glob(pattern))
    return sorted(fallback)


def list_traffic_csv_files() -> list[Path]:
    """Return traffic-related CSVs from the preferred folder or root data fallback."""
    files = list_csv_files(TRAFFIC_DATA_DIR)
    if files:
        return files

    fallback: set[Path] = set()
    for pattern in TRAFFIC_FALLBACK_PATTERNS:
        fallback.update(DATA_DIR.glob(pattern))
    return sorted(fallback)


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV file into a DataFrame."""
    return pd.read_csv(path)
