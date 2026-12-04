"""Session state models and management for Literature Benchmark Agent."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Iterable

import streamlit as st


class PaperStage(str, Enum):
    """Real processing stages for an uploaded PDF."""

    UPLOADED = "Uploaded (Not Extracted)"
    EXTRACTED = "Text Extracted"
    ANALYZED = "Analyzed"
    BENCHMARKED = "Benchmarked"


@dataclass
class PaperRecord:
    """Metadata and raw bytes for a single uploaded research paper PDF."""

    paper_id: str
    filename: str
    size_bytes: int
    uploaded_at: str
    raw_bytes: bytes = field(repr=False)
    stage: PaperStage = PaperStage.UPLOADED

    @property
    def size_label(self) -> str:
        if self.size_bytes < 1024:
            return f"{self.size_bytes} B"
        if self.size_bytes < 1024 * 1024:
            return f"{self.size_bytes / 1024:.1f} KB"
        return f"{self.size_bytes / (1024 * 1024):.2f} MB"


NAV_PAGES = (
    "Dashboard",
    "Upload Papers",
    "Benchmark Analysis",
    "Research Assistant",
)


def init_session_state() -> None:
    """Initialize required Streamlit session_state keys once."""
    if "active_page" not in st.session_state:
        st.session_state.active_page = "Dashboard"
    if "uploaded_papers" not in st.session_state:
        st.session_state.uploaded_papers: dict[str, PaperRecord] = {}
    if "assistant_messages" not in st.session_state:
        st.session_state.assistant_messages: list[dict[str, str]] = []
    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0
    if "upload_feedback" not in st.session_state:
        st.session_state.upload_feedback: tuple[int, int] | None = None


def reset_uploader() -> None:
    """Rotate file_uploader key so removed/cleared files are not re-ingested on rerun."""
    init_session_state()
    st.session_state.uploader_key += 1


def add_uploaded_files(files: Iterable[object]) -> tuple[int, int]:
    """Store uploaded Streamlit PDF files in session state, deduplicated by SHA-256.

    Returns (added_count, skipped_duplicates_count).
    """
    init_session_state()
    added = 0
    skipped = 0
    registry: dict[str, PaperRecord] = st.session_state.uploaded_papers

    for uploaded in files:
        raw = uploaded.getvalue()
        digest = hashlib.sha256(raw).hexdigest()[:12]
        if digest in registry:
            skipped += 1
            continue
        registry[digest] = PaperRecord(
            paper_id=digest,
            filename=uploaded.name,
            size_bytes=len(raw),
            uploaded_at=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
            raw_bytes=raw,
            stage=PaperStage.UPLOADED,
        )
        added += 1

    return added, skipped


def remove_paper(paper_id: str) -> None:
    """Remove a single uploaded paper from session state."""
    init_session_state()
    st.session_state.uploaded_papers.pop(paper_id, None)
    reset_uploader()


def clear_papers() -> None:
    """Remove all uploaded papers from session state."""
    init_session_state()
    st.session_state.uploaded_papers.clear()
    reset_uploader()


def get_papers() -> list[PaperRecord]:
    """Return uploaded papers in insertion order."""
    init_session_state()
    return list(st.session_state.uploaded_papers.values())
