from dataclasses import dataclass


@dataclass(frozen=True)
class ScoreBreakdown:
    keyword_match: int
    structure: int
    impact: int
    readability: int

    @property
    def total(self) -> int:
        return self.keyword_match + self.structure + self.impact + self.readability


@dataclass(frozen=True)
class AnalysisResult:
    score: int
    breakdown: ScoreBreakdown
    detected_skills: tuple[str, ...]
    matched_keywords: tuple[str, ...]
    missing_keywords: tuple[str, ...]
    strengths: tuple[str, ...]
    suggestions: tuple[str, ...]
    word_count: int
