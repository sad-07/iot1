"""Dashboard view showing uploaded papers, analysis status, and comparison results."""

from __future__ import annotations

import html

import streamlit as st

from frontend.styles import render_hero, render_metric_card
from state import PaperStage, get_papers


def _go_to_page(page: str) -> None:
    st.session_state.active_page = page


def render_dashboard() -> None:
    """Render the main Literature Benchmark Agent dashboard."""
    papers = get_papers()
    extracted_count = sum(
        1 for p in papers if p.stage in (PaperStage.EXTRACTED, PaperStage.ANALYZED, PaperStage.BENCHMARKED)
    )
    analyzed_count = sum(
        1 for p in papers if p.stage in (PaperStage.ANALYZED, PaperStage.BENCHMARKED)
    )
    benchmarked_count = sum(1 for p in papers if p.stage == PaperStage.BENCHMARKED)

    render_hero(
        eyebrow="Workspace Overview",
        title="Literature Benchmark Agent",
        subtitle=(
            "Upload research paper PDFs, inspect pipeline readiness, and compare literature benchmarks "
            "once PDF extraction and AI analysis modules are connected."
        ),
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric_card("Uploaded Papers", str(len(papers)), "PDFs in current session")
    with c2:
        render_metric_card("Text Extracted", str(extracted_count), "PDF parser pending integration")
    with c3:
        render_metric_card("Papers Analyzed", str(analyzed_count), "AI analyzer pending integration")
    with c4:
        render_metric_card("Comparison Ready", str(benchmarked_count), "No benchmark runs yet")

    st.markdown("<div style='height:1.1rem'></div>", unsafe_allow_html=True)

    left_col, right_col = st.columns([1.35, 1.0], gap="large")

    with left_col:
        with st.container(border=True):
            st.markdown(
                """
                <div class="lba-section-title">Uploaded Papers</div>
                <div class="lba-section-subtitle">
                    Research papers queued in this session. Papers remain unanalyzed until extraction is enabled.
                </div>
                """,
                unsafe_allow_html=True,
            )
            if not papers:
                st.markdown(
                    """
                    <div class="lba-empty">
                        <strong>No research papers uploaded yet</strong>
                        Use the Upload Papers view to add one or more PDF files to your workspace.
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)
                st.button(
                    "Go to Upload Papers",
                    type="primary",
                    on_click=_go_to_page,
                    args=("Upload Papers",),
                )
            else:
                for paper in papers:
                    st.markdown(
                        f"""
                        <div class="lba-paper-row">
                            <div>
                                <div class="lba-paper-name">{html.escape(paper.filename)}</div>
                                <div class="lba-paper-meta">
                                    ID: {html.escape(paper.paper_id)} &bull; {html.escape(paper.size_label)} &bull; Uploaded {html.escape(paper.uploaded_at)}
                                </div>
                            </div>
                            <span class="lba-badge lba-badge-info">{html.escape(paper.stage.value)}</span>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    with right_col:
        upload_badge = (
            f'<span class="lba-badge lba-badge-info">{len(papers)} File(s) Queued</span>'
            if papers
            else '<span class="lba-badge lba-badge-muted">Awaiting PDFs</span>'
        )
        st.markdown(
            f"""
            <div class="lba-panel">
                <div class="lba-section-title">Analysis Status</div>
                <div class="lba-section-subtitle">
                    Live module state — no simulated or placeholder AI outputs are generated.
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">1. PDF Upload Queue</div>
                        <div class="lba-paper-meta">Multi-PDF upload &amp; deduplication active</div>
                    </div>
                    {upload_badge}
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">2. PDF Text Extraction</div>
                        <div class="lba-paper-meta">Module: <code>pdf_processing/extractor.py</code></div>
                    </div>
                    <span class="lba-badge lba-badge-pending">Not Implemented</span>
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">3. AI Paper Analysis</div>
                        <div class="lba-paper-meta">Module: <code>analysis/analyzer.py</code></div>
                    </div>
                    <span class="lba-badge lba-badge-pending">Not Implemented</span>
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">4. Benchmark Matrix</div>
                        <div class="lba-paper-meta">Module: <code>benchmarking/comparator.py</code></div>
                    </div>
                    <span class="lba-badge lba-badge-pending">Not Implemented</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="lba-panel">
            <div class="lba-section-title">Comparison Results</div>
            <div class="lba-section-subtitle">
                Cross-paper methodology, dataset, and evaluation metric benchmarks will appear here after analysis runs.
            </div>
            <div class="lba-empty">
                <strong>No comparison results available yet</strong>
                Comparison tables and benchmark findings are intentionally empty until PDF text extraction
                and AI analysis are implemented and executed on your uploaded papers.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
