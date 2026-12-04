"""PDF text and metadata extraction interfaces (implementation pending)."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ExtractedPaper:
    """Structured output produced once PDF extraction is implemented."""

    paper_id: str
    filename: str
    page_count: int = 0
    full_text: str = ""
    sections: dict[str, str] = field(default_factory=dict)


class PDFExtractor:
    """Extracts clean text, sections, and metadata from uploaded PDF bytes."""

    def extract(self, paper_id: str, filename: str, raw_bytes: bytes) -> ExtractedPaper:
        """Parse PDF bytes into structured text and section chunks."""
        raise NotImplementedError(
            "PDF extraction is not implemented yet. "
            "Wire a PDF parser (e.g., pypdf or PyMuPDF) in pdf_processing/extractor.py."
        )


def extract_pdf(paper_id: str, filename: str, raw_bytes: bytes) -> ExtractedPaper:
    """Convenience wrapper around PDFExtractor.extract."""
    return PDFExtractor().extract(paper_id=paper_id, filename=filename, raw_bytes=raw_bytes)
