"""Streamlit entrypoint for Literature Benchmark Agent."""

from __future__ import annotations

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

import streamlit as st

from frontend.sidebar import render_sidebar
from frontend.styles import inject_custom_styles
from frontend.views.benchmark_analysis import render_benchmark_analysis
from frontend.views.dashboard import render_dashboard
from frontend.views.research_assistant import render_research_assistant
from frontend.views.upload_papers import render_upload_papers
from state import init_session_state

PAGE_RENDERERS = {
    "Dashboard": render_dashboard,
    "Upload Papers": render_upload_papers,
    "Benchmark Analysis": render_benchmark_analysis,
    "Research Assistant": render_research_assistant,
}


def main() -> None:
    st.set_page_config(
        page_title="Literature Benchmark Agent",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_session_state()
    inject_custom_styles()
    selected_page = render_sidebar()
    PAGE_RENDERERS[selected_page]()


if __name__ == "__main__":
    main()
