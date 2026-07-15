from pathlib import Path

from resume_analyzer import analyze_resume


root = Path(__file__).resolve().parents[1]
resume = (root / "examples/sample-resume.txt").read_text(encoding="utf-8")
job = (root / "examples/job-description.txt").read_text(encoding="utf-8")
result = analyze_resume(resume, job)
print(f"ATS readiness: {result.score}/100")
print("Detected skills:", ", ".join(result.detected_skills))
print("Missing keywords:", ", ".join(result.missing_keywords))

