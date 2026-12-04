"""Sidebar navigation and workspace summary for Literature Benchmark Agent."""

from __future__ import annotations

import streamlit as st

from state import NAV_PAGES, PaperStage, get_papers


def render_sidebar() -> str:
    """Render sidebar navigation and return the selected page name."""
    papers = get_papers()
    extracted_count = sum(1 for p in papers if p.stage != PaperStage.UPLOADED)

    with st.sidebar:
        st.markdown(
            """
            <div class="lba-brand">
                <div class="lba-brand-title">Literature Benchmark Agent</div>
                <div class="lba-brand-sub">Research Paper Analysis &amp; Benchmarking</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        selected = st.radio(
            "Navigation",
            options=list(NAV_PAGES),
            index=list(NAV_PAGES).index(st.session_state.active_page),
            label_visibility="collapsed",
        )
        st.session_state.active_page = selected

        st.markdown(
            f"""
            <div class="lba-sidebar-card">
                <div style="font-weight:600;color:#e2e8f0;margin-bottom:0.45rem;">Session Status</div>
                <div>Uploaded PDFs: <strong style="color:#f8fafc;">{len(papers)}</strong></div>
                <div>Extracted / Analyzed: <strong style="color:#f8fafc;">{extracted_count}</strong></div>
                <div style="margin-top:0.55rem;">
                    <span class="lba-badge lba-badge-pending">AI Pipeline: Not Wired</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    return selected
