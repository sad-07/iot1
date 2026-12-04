"""Cross-paper benchmark comparison interfaces (implementation pending)."""

from __future__ import annotations

from dataclasses import dataclass, field

from analysis.analyzer import PaperAnalysis


@dataclass
class BenchmarkMatrix:
    """Structured cross-paper comparison across shared evaluation dimensions."""

    dimensions: list[str] = field(default_factory=list)
    rows: list[dict[str, str]] = field(default_factory=list)
    summary: str = ""


class BenchmarkComparator:
    """Builds cross-paper comparison matrices from analyzed research papers."""

    def compare(self, analyses: list[PaperAnalysis], dimensions: list[str]) -> BenchmarkMatrix:
        """Compare analyzed papers along the requested benchmark dimensions."""
        raise NotImplementedError(
            "Benchmark comparison is not implemented yet. "
            "Implement cross-paper alignment and scoring in benchmarking/comparator.py."
        )


def compare_papers(analyses: list[PaperAnalysis], dimensions: list[str]) -> BenchmarkMatrix:
    """Convenience wrapper around BenchmarkComparator.compare."""
    return BenchmarkComparator().compare(analyses=analyses, dimensions=dimensions)
