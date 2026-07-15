import pytest

from resume_analyzer import analyze_resume


RESUME = """
SUMMARY
AI engineer focused on reliable machine learning products.
SKILLS
Python, FastAPI, Docker, PostgreSQL, machine learning, PyTorch, AWS.
EXPERIENCE
Built and deployed a FastAPI service used by 1,200 users.
Automated model evaluation and reduced review time by 35%.
Designed monitoring that improved incident response by 2x.
PROJECTS
Developed a RAG assistant with Python and LangChain.
EDUCATION
Bachelor of Computer Applications.
""" + " Delivered tested production software." * 35

JOB = "We need a Python AI engineer with FastAPI, Docker, AWS, PostgreSQL, PyTorch, machine learning, Kubernetes, and CI/CD experience."


def test_analysis_is_explainable_and_bounded():
    result = analyze_resume(RESUME, JOB)
    assert 0 <= result.score <= 100
    assert result.score == result.breakdown.total
    assert "python" in result.detected_skills
    assert "kubernetes" in result.missing_keywords
    assert "python" in result.matched_keywords


def test_stronger_resume_scores_above_sparse_resume():
    strong = analyze_resume(RESUME, JOB)
    sparse = analyze_resume("Python developer.", JOB)
    assert strong.score > sparse.score


@pytest.mark.parametrize("resume,job", [("", JOB), (RESUME, "   ")])
def test_empty_inputs_are_rejected(resume, job):
    with pytest.raises(ValueError):
        analyze_resume(resume, job)

