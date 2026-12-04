"""Research Assistant view (chat UI shell prior to RAG/LLM wiring)."""

from __future__ import annotations

import streamlit as st

from frontend.styles import render_hero
from state import get_papers


def render_research_assistant() -> None:
    """Render an honest Research Assistant chat interface without fake AI answers."""
    papers = get_papers()

    render_hero(
        eyebrow="Interactive Q&A",
        title="Research Assistant",
        subtitle=(
            "Ask questions across your uploaded research papers once PDF text extraction, "
            "chunk indexing, and LLM Q&A are connected."
        ),
    )

    if papers:
        paper_names = ", ".join(p.filename for p in papers)
        st.info(f"Session papers queued ({len(papers)}): {paper_names} — not yet extracted or indexed.")
    else:
        st.info("No papers uploaded yet. Upload PDFs in the Upload Papers section first.")

    for msg in st.session_state.assistant_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input("Ask a question about your uploaded papers...")
    if prompt:
        st.session_state.assistant_messages.append({"role": "user", "content": prompt})
        reply = (
            "The AI Research Assistant backend is not implemented yet, so I have not read or analyzed "
            f"any PDF content. ({len(papers)} paper(s) currently in your session queue.) "
            "Once PDF extraction and AI analysis are wired, responses will be grounded directly in your uploaded papers."
        )
        st.session_state.assistant_messages.append({"role": "assistant", "content": reply})
        st.rerun()
