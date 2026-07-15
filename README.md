# AI Resume Analyzer

[![CI](https://github.com/mayanksingh-GIT-CODER/ai-resume-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/mayanksingh-GIT-CODER/ai-resume-analyzer/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.46-FF4B4B?logo=streamlit&logoColor=white)
![Privacy](https://img.shields.io/badge/resume%20storage-none-0f766e)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A privacy-first resume review dashboard that compares a candidate's PDF with a target job description and returns an explainable ATS readiness score, detected skills, keyword gaps, prioritized improvements, and a downloadable PDF report.

![AI Resume Analyzer results dashboard](assets/dashboard.png)

![Architecture](assets/architecture.svg)

## Why this project

Many resume tools return a single opaque number. This project makes every point traceable across four dimensions and works without sending personal documents to an external AI provider.

## Features

- Text-based PDF parsing or direct text input
- Job-specific keyword matching and missing-keyword detection
- AI, programming, backend, data, cloud, and DevOps skill detection
- 100-point score split across keywords, structure, measured impact, and readability
- Concrete strengths and prioritized resume improvements
- Downloadable recruiter-ready PDF report
- In-memory document processing with no database or file retention
- Responsive Streamlit dashboard, Docker support, tests, linting, and GitHub Actions CI

## Tech stack

| Layer | Technology |
|---|---|
| Interface | Streamlit |
| Analysis | Python, regex, frequency analysis, curated skill taxonomy |
| PDF input | pypdf |
| PDF reports | ReportLab |
| Quality | Pytest, Ruff, GitHub Actions |
| Packaging | Docker, Docker Compose |

## Quick start

```bash
git clone https://github.com/mayanksingh-GIT-CODER/ai-resume-analyzer.git
cd ai-resume-analyzer
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501`, upload a text-based resume PDF (or paste resume text), paste a job description, and select **Analyze resume**.

### Docker

```bash
docker compose up --build
```

## Scoring model

| Dimension | Maximum | What it checks |
|---|---:|---|
| Keyword match | 45 | Important technical phrases and repeated job-post terms found in the resume |
| Structure | 15 | Summary, experience, skills, education, and projects headings |
| Measured impact | 25 | Strong action verbs and quantified outcomes |
| Readability | 15 | A practical resume-length range |

The model is an explainable heuristic, not a guarantee of ATS or hiring outcomes.

## Project structure

```text
ai-resume-analyzer/
├── .github/workflows/ci.yml
├── assets/                  # Architecture and product visuals
├── docs/architecture.md
├── examples/                # Safe demo inputs
├── scripts/demo_analyze.py
├── src/resume_analyzer/     # Analysis, PDF adapters, and UI
├── tests/
├── app.py
├── Dockerfile
└── pyproject.toml
```

## Development

```bash
pip install -r requirements-dev.txt
ruff check .
python -m pytest
```

Run the non-UI example with `python scripts/demo_analyze.py` after installing the package in editable mode (`pip install -e .`).

## Privacy and limitations

- Uploaded files are processed in memory and are not intentionally persisted.
- Scanned/image-only PDFs require OCR, which is not included in v1.
- Skill matching uses a transparent curated taxonomy; synonyms and context can still be missed.
- Never use this score as the sole basis for an employment decision.

## Roadmap

- Optional OCR for scanned PDFs
- Configurable industry-specific skill taxonomies
- Resume-to-role comparison history with explicit user opt-in
- Optional local-LLM bullet rewriting behind a pluggable provider interface
- End-to-end browser tests and hosted demo

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please avoid committing real resumes or personal information in fixtures.

## License

MIT — see [LICENSE](LICENSE).

## Author

**Mayank Singh** · [GitHub](https://github.com/mayanksingh-GIT-CODER) · [Portfolio](https://github.com/mayanksingh-GIT-CODER/mayank-portfolio)
