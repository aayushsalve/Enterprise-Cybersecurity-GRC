from __future__ import annotations

from pathlib import Path

from streamlit.testing.v1 import AppTest

from dashboard.app import PAGES


def test_all_seventeen_pages_registered() -> None:
    assert len(PAGES) == 17
    assert "Reporting Center" in PAGES


def test_application_starts() -> None:
    app = AppTest.from_file(
        str(Path(__file__).resolve().parents[1] / "dashboard" / "app.py"), default_timeout=30
    )
    app.run()
    assert not app.exception
    assert app.title
