"""Core package for the AI Resume Analyzer."""

from .analyzer import analyze_resume
from .models import AnalysisResult

__all__ = ["AnalysisResult", "analyze_resume"]

