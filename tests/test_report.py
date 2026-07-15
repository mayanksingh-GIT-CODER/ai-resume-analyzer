from resume_analyzer import analyze_resume
from resume_analyzer.report import build_pdf_report

from .test_analyzer import JOB, RESUME


def test_pdf_report_is_generated():
    report = build_pdf_report(analyze_resume(RESUME, JOB))
    assert report.startswith(b"%PDF")
    assert len(report) > 1_000

