"""Smoke test: the Streamlit playground runs (AppTest)."""

import os

import pytest

pytest.importorskip("streamlit")

from streamlit.testing.v1 import AppTest  # noqa: E402


def test_streamlit_app_runs():
    path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "streamlit_app.py"
    )
    at = AppTest.from_file(path, default_timeout=60).run()
    assert not at.exception
    assert at.title and "DSA Playground" in at.title[0].value
