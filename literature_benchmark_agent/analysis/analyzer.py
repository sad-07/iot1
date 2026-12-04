"""Research paper analysis interfaces (implementation pending)."""

from __future__ import annotations

from dataclasses import dataclass, field

from pdf_processing.extractor import ExtractedPaper


@dataclass
class PaperAnalysis:
    """Structured research findings extracted by an LLM from a paper."""

    paper_id: str
    title: str
    methodology: str = ""
    datasets: list[str] = field(default_factory=list)
    metrics: dict[str, str] = field(default_factory=dict)
    key_findings: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)


class PaperAnalyzer:
    """Extracts structured methodology, datasets, metrics, and limitations from papers."""

    def analyze(self, extracted: ExtractedPaper) -> PaperAnalysis:
        """Run structured AI analysis on an extracted research paper."""
        raise NotImplementedError(
            "AI paper analysis is not implemented yet. "
            "Implement structured LLM extraction in analysis/analyzer.py after PDF extraction."
        )


def analyze_paper(extracted: ExtractedPaper) -> PaperAnalysis:
    """Convenience wrapper around PaperAnalyzer.analyze."""
    return PaperAnalyzer().analyze(extracted)
