import re
from collections import Counter

from .models import AnalysisResult, ScoreBreakdown

SKILLS = {
    "AI & ML": {"machine learning", "deep learning", "nlp", "computer vision", "pytorch", "tensorflow", "scikit-learn", "langchain", "langgraph", "rag", "llm", "hugging face"},
    "Programming": {"python", "java", "javascript", "typescript", "sql", "c++", "react"},
    "Backend & Data": {"fastapi", "flask", "postgresql", "mongodb", "redis", "pandas", "numpy"},
    "Cloud & DevOps": {"aws", "azure", "google cloud", "docker", "kubernetes", "github actions", "ci/cd"},
}
SECTION_ALIASES = {
    "summary": ("summary", "profile", "objective"),
    "experience": ("experience", "employment", "work history"),
    "skills": ("skills", "technical skills", "technologies"),
    "education": ("education", "academic"),
    "projects": ("projects", "portfolio"),
}
ACTION_VERBS = {"built", "created", "designed", "developed", "implemented", "improved", "increased", "launched", "led", "optimized", "reduced", "automated", "deployed"}
STOP_WORDS = {"and", "the", "with", "for", "that", "this", "from", "your", "you", "our", "are", "will", "have", "has", "into", "using", "work", "role", "team", "years"}


def _normalized(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z+#./-]{1,}", text.lower())


def _job_keywords(job_description: str, limit: int = 20) -> list[str]:
    normalized = _normalized(job_description)
    phrases = sorted({skill for group in SKILLS.values() for skill in group if skill in normalized})
    counts = Counter(word for word in _tokens(job_description) if word not in STOP_WORDS and len(word) > 2)
    ordered = phrases + [word for word, _ in counts.most_common(limit) if word not in phrases]
    return list(dict.fromkeys(ordered))[:limit]


def _detect_skills(resume_text: str) -> list[str]:
    normalized = _normalized(resume_text)
    return sorted(skill for group in SKILLS.values() for skill in group if skill in normalized)


def _structure_score(resume_text: str) -> tuple[int, list[str]]:
    normalized = _normalized(resume_text)
    present = [name for name, aliases in SECTION_ALIASES.items() if any(alias in normalized for alias in aliases)]
    return round(15 * len(present) / len(SECTION_ALIASES)), present


def analyze_resume(resume_text: str, job_description: str) -> AnalysisResult:
    """Return a deterministic and explainable ATS-style resume analysis."""
    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")
    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    resume = _normalized(resume_text)
    keywords = _job_keywords(job_description)
    matched = [keyword for keyword in keywords if keyword in resume]
    missing = [keyword for keyword in keywords if keyword not in resume]
    keyword_score = round(45 * len(matched) / max(len(keywords), 1))
    structure_score, sections = _structure_score(resume_text)
    tokens = _tokens(resume_text)
    action_count = sum(tokens.count(verb) for verb in ACTION_VERBS)
    metrics_count = len(re.findall(r"\b(?:\d+(?:\.\d+)?%?|\$\d+[\d,.]*|\d+x)\b", resume_text))
    impact_score = min(25, action_count * 2 + metrics_count * 3)
    word_count = len(tokens)
    readability_score = 15 if 300 <= word_count <= 900 else 10 if 180 <= word_count <= 1100 else 5
    breakdown = ScoreBreakdown(keyword_score, structure_score, impact_score, readability_score)

    strengths: list[str] = []
    suggestions: list[str] = []
    if keyword_score >= 30:
        strengths.append("Strong alignment with the role's most frequent keywords.")
    else:
        suggestions.append("Add relevant missing keywords naturally to project and experience bullets.")
    if len(sections) >= 4:
        strengths.append("ATS-friendly structure with clearly labeled core sections.")
    else:
        absent = sorted(set(SECTION_ALIASES) - set(sections))
        suggestions.append(f"Add clearly labeled sections: {', '.join(absent)}.")
    if metrics_count >= 3:
        strengths.append("Achievements use measurable outcomes instead of duties alone.")
    else:
        suggestions.append("Quantify at least three achievements with percentages, scale, time, or cost.")
    if action_count >= 5:
        strengths.append("Experience bullets use varied, outcome-oriented action verbs.")
    else:
        suggestions.append("Start more bullets with strong verbs such as built, automated, or improved.")
    if readability_score < 15:
        suggestions.append("Keep the resume concise; 300–900 words is a useful ATS-friendly range.")

    return AnalysisResult(
        score=min(100, breakdown.total),
        breakdown=breakdown,
        detected_skills=tuple(_detect_skills(resume_text)),
        matched_keywords=tuple(matched),
        missing_keywords=tuple(missing[:12]),
        strengths=tuple(strengths),
        suggestions=tuple(suggestions),
        word_count=word_count,
    )
