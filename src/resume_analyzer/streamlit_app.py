import os

import streamlit as st

from .analyzer import analyze_resume
from .pdf_text import extract_pdf_text
from .report import build_pdf_report


def _pills(items: tuple[str, ...], empty: str) -> None:
    if not items:
        st.caption(empty)
        return
    st.markdown(" ".join(f"`{item}`" for item in items))


def run() -> None:
    st.set_page_config(page_title="AI Resume Analyzer", page_icon="◎", layout="wide")
    st.markdown("""
        <style>
        .stApp {background: #f5f7fb; color: #172033;}
        [data-testid="stHeader"] {background: transparent;}
        .hero {padding: 2rem; border-radius: 22px; color: white;
          background: linear-gradient(125deg,#111827,#3730a3 58%,#06b6d4); margin-bottom: 1.2rem;}
        .hero h1 {font-size: 2.55rem; margin: 0 0 .45rem;}
        .hero p {font-size: 1.08rem; color: #dbeafe; max-width: 760px;}
        [data-testid="stMetric"] {background:white;border:1px solid #dbe2ea;padding:1rem;border-radius:16px;box-shadow:0 8px 24px rgba(15,23,42,.05);}
        [data-testid="stMetric"] * {color:#172033 !important;}
        [data-testid="stAlert"] p {color:#172033 !important;}
        code {color:#312e81 !important;background:#e0e7ff !important;border:1px solid #c7d2fe;border-radius:7px;padding:.18rem .38rem;}
        </style>
    """, unsafe_allow_html=True)
    title = os.getenv("APP_TITLE", "AI Resume Analyzer")
    st.markdown(f'<section class="hero"><h1>{title}</h1><p>Compare a resume with a real job description. Get an explainable ATS score, skill detection, keyword gaps, and a downloadable improvement report—without uploading data to an AI provider.</p></section>', unsafe_allow_html=True)

    left, right = st.columns([1, 1], gap="large")
    with left:
        st.subheader("1 · Add your resume")
        uploaded = st.file_uploader("PDF resume", type=["pdf"], help="Text-based PDF, up to 10 MB")
        fallback = st.text_area("Or paste resume text", height=210, placeholder="Paste resume text here…")
    with right:
        st.subheader("2 · Add the target role")
        job_description = st.text_area("Job description", height=275, placeholder="Paste the complete job description here…")

    if not st.button("Analyze resume", type="primary", use_container_width=True):
        st.info("Your document is processed in memory and is never saved by the application.")
        return

    try:
        resume_text = extract_pdf_text(uploaded.getvalue()) if uploaded else fallback
        result = analyze_resume(resume_text, job_description)
    except ValueError as exc:
        st.error(str(exc))
        return

    st.divider()
    st.subheader("ATS readiness snapshot")
    metrics = st.columns(5)
    metrics[0].metric("Overall", f"{result.score}/100")
    metrics[1].metric("Keywords", f"{result.breakdown.keyword_match}/45")
    metrics[2].metric("Structure", f"{result.breakdown.structure}/15")
    metrics[3].metric("Impact", f"{result.breakdown.impact}/25")
    metrics[4].metric("Readability", f"{result.breakdown.readability}/15")
    st.progress(result.score / 100)

    a, b = st.columns(2, gap="large")
    with a:
        st.subheader("Detected skills")
        _pills(result.detected_skills, "No skills from the current taxonomy were detected.")
        st.subheader("What already works")
        for item in result.strengths:
            st.success(item)
    with b:
        st.subheader("Missing role keywords")
        _pills(result.missing_keywords, "Great—no high-priority keyword gaps detected.")
        st.subheader("Priority improvements")
        for item in result.suggestions:
            st.warning(item)

    report = build_pdf_report(result)
    st.download_button("Download PDF report", report, "resume-analysis-report.pdf", "application/pdf", use_container_width=True)
    st.caption("This score is a decision-support signal, not a guarantee of recruiter or ATS outcomes.")
