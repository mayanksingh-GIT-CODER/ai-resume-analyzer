# Architecture

The application deliberately separates presentation, parsing, scoring, and report generation.

```mermaid
flowchart LR
    U[Resume PDF or pasted text] --> P[In-memory PDF parser]
    P --> A[Explainable analysis engine]
    J[Job description] --> A
    A --> S[ATS score breakdown]
    A --> K[Skills and keyword gaps]
    A --> R[PDF report generator]
    S --> UI[Streamlit dashboard]
    K --> UI
    R --> UI
```

## Design decisions

- Resume files stay in memory and are not written to disk.
- Scoring is deterministic and inspectable; no external model is required.
- The four scoring dimensions total 100 points: keyword match (45), structure (15), measured impact (25), and readability (15).
- PDF extraction and report generation are adapters around a dependency-free analysis core.

## Production evolution

An opt-in LLM explanation layer can be added behind an interface without replacing the deterministic score. For public deployment, add request limits, malware scanning, observability, and a formal privacy policy.

