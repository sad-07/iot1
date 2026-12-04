"""Upload Papers view supporting multiple PDF research papers."""

from __future__ import annotations

import html

import streamlit as st

from frontend.styles import render_hero
from state import add_uploaded_files, clear_papers, get_papers, remove_paper, reset_uploader


def render_upload_papers() -> None:
    """Render the multi-PDF upload and paper queue management view."""
    render_hero(
        eyebrow="Paper Ingestion",
        title="Upload Research Papers",
        subtitle=(
            "Add multiple PDF research papers to your session queue. Uploaded files are stored in memory "
            "and marked as pending until PDF extraction is implemented."
        ),
    )

    with st.container(border=True):
        st.markdown(
            """
            <div class="lba-section-title">Select PDF Files</div>
            <div class="lba-section-subtitle">
                Supports uploading multiple <code>.pdf</code> files at once. Duplicate files are skipped automatically.
            </div>
            """,
            unsafe_allow_html=True,
        )

        uploaded_files = st.file_uploader(
            "Upload one or more research papers (PDF)",
            type=["pdf"],
            accept_multiple_files=True,
            key=f"pdf_uploader_{st.session_state.uploader_key}",
            help="Select multiple PDF papers to queue them for extraction and benchmarking.",
        )

        if uploaded_files:
            added, skipped = add_uploaded_files(uploaded_files)
            st.session_state.upload_feedback = (added, skipped)
            reset_uploader()
            st.rerun()

    feedback = st.session_state.pop("upload_feedback", None)
    if feedback is not None:
        added, skipped = feedback
        if added > 0:
            st.success(f"Added {added} paper(s) to the session queue.")
        if skipped > 0:
            st.info(f"Skipped {skipped} duplicate file(s) already in the queue.")

    papers = get_papers()
    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)

    header_left, header_right = st.columns([3, 1])
    with header_left:
        st.subheader(f"Queued Papers ({len(papers)})")
    with header_right:
        if papers and st.button("Clear All", use_container_width=True):
            clear_papers()
            st.rerun()

    if not papers:
        st.markdown(
            """
            <div class="lba-empty">
                <strong>No PDFs in the upload queue</strong>
                Drag and drop research paper PDFs above to stage them for the pipeline.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    for paper in papers:
        col_info, col_action = st.columns([5, 1], vertical_alignment="center")
        with col_info:
            st.markdown(
                f"""
                <div class="lba-paper-row" style="margin-bottom:0;">
                    <div>
                        <div class="lba-paper-name">{html.escape(paper.filename)}</div>
                        <div class="lba-paper-meta">
                            SHA-256: <code>{html.escape(paper.paper_id)}</code> &bull;
                            {html.escape(paper.size_label)} &bull;
                            Uploaded {html.escape(paper.uploaded_at)}
                        </div>
                    </div>
                    <span class="lba-badge lba-badge-info">{html.escape(paper.stage.value)}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col_action:
            if st.button("Remove", key=f"remove_{paper.paper_id}", use_container_width=True):
                remove_paper(paper.paper_id)
                st.rerun()
        st.markdown("<div style='height:0.45rem'></div>", unsafe_allow_html=True)
