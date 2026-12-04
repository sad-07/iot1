"""Benchmark Analysis view (interface shell prior to AI pipeline integration)."""

from __future__ import annotations

import streamlit as st

from frontend.styles import render_hero
from state import get_papers

DEFAULT_DIMENSIONS = [
    "Methodology & Architecture",
    "Datasets & Benchmarks",
    "Evaluation Metrics",
    "Key Findings",
    "Limitations & Assumptions",
]


def render_benchmark_analysis() -> None:
    """Render the benchmark configuration and status view without fake AI results."""
    papers = get_papers()

    render_hero(
        eyebrow="Benchmarking Workspace",
        title="Benchmark Analysis",
        subtitle=(
            "Configure cross-paper comparison dimensions. Actual extraction and AI benchmarking will run here "
            "once pdf_processing, analysis, and benchmarking modules are implemented."
        ),
    )

    col_cfg, col_status = st.columns([1.2, 1.0], gap="large")

    with col_cfg:
        with st.container(border=True):
            st.markdown(
                """
                <div class="lba-section-title">Comparison Configuration</div>
                <div class="lba-section-subtitle">
                    Select papers and evaluation dimensions for upcoming benchmark execution.
                </div>
                """,
                unsafe_allow_html=True,
            )
            selected_dims = st.multiselect(
                "Benchmark Dimensions",
                options=DEFAULT_DIMENSIONS,
                default=DEFAULT_DIMENSIONS[:4],
            )
            selected_papers = st.multiselect(
                "Target Uploaded Papers",
                options=[p.filename for p in papers],
                default=[p.filename for p in papers],
                placeholder="Upload PDFs first in Upload Papers",
            )
            run_clicked = st.button(
                "Run Benchmark Analysis",
                type="primary",
                disabled=len(papers) == 0 or len(selected_dims) == 0,
            )
            if run_clicked:
                st.warning(
                    "Benchmark execution is not implemented yet. "
                    f"Selected {len(selected_papers)} paper(s) across {len(selected_dims)} dimension(s); "
                    "wire `pdf_processing/extractor.py`, `analysis/analyzer.py`, and `benchmarking/comparator.py` next."
                )

    with col_status:
        st.markdown(
            """
            <div class="lba-panel">
                <div class="lba-section-title">Pipeline Readiness</div>
                <div class="lba-section-subtitle">
                    Real implementation status of each backend stage.
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">PDF Text Extraction</div>
                        <div class="lba-paper-meta">pdf_processing.extractor.PDFExtractor</div>
                    </div>
                    <span class="lba-badge lba-badge-pending">Pending</span>
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">Structured Paper Analysis</div>
                        <div class="lba-paper-meta">analysis.analyzer.PaperAnalyzer</div>
                    </div>
                    <span class="lba-badge lba-badge-pending">Pending</span>
                </div>
                <div class="lba-paper-row">
                    <div>
                        <div class="lba-paper-name">Cross-Paper Matrix</div>
                        <div class="lba-paper-meta">benchmarking.comparator.BenchmarkComparator</div>
                    </div>
                    <span class="lba-badge lba-badge-pending">Pending</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="lba-panel">
            <div class="lba-section-title">Benchmark Matrix Output</div>
            <div class="lba-section-subtitle">
                No extracted metrics or AI comparison scores are displayed until real analysis runs.
            </div>
            <div class="lba-empty">
                <strong>Awaiting PDF Extraction &amp; AI Analysis</strong>
                Once the extraction and LLM analysis pipeline is implemented, structured side-by-side comparisons
                will render in this panel.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
