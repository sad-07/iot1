# Literature Benchmark Agent

AI-powered research paper analysis and benchmarking platform built with Python and Streamlit.

## Current Scope

This initial release sets up the **frontend shell, dark-theme UI, multi-PDF upload queue, and modular project architecture**. PDF text extraction, LLM-based analysis, and cross-paper benchmarking modules are defined as typed interfaces ready for step-by-step implementation—no placeholder or fake AI results are generated.

## Project Structure

```text
literature_benchmark_agent/
├── .streamlit/
│   └── config.toml            # Dark theme configuration
├── app.py                     # Streamlit entrypoint
├── state.py                   # Session state & uploaded paper registry
├── requirements.txt
├── README.md
├── frontend/
│   ├── __init__.py
│   ├── styles.py              # Dark-theme CSS & UI helpers
│   ├── sidebar.py             # Sidebar navigation & session status
│   └── views/
│       ├── __init__.py
│       ├── dashboard.py           # Uploaded Papers, Analysis Status, Comparison Results
│       ├── upload_papers.py       # Multi-PDF upload & queue management
│       ├── benchmark_analysis.py  # Benchmark dimension config & pipeline readiness
│       └── research_assistant.py  # Chat UI shell (backend pending)
├── pdf_processing/
│   ├── __init__.py
│   └── extractor.py           # PDF text & section extraction interfaces
├── analysis/
│   ├── __init__.py
│   └── analyzer.py            # Structured paper analysis interfaces
└── benchmarking/
    ├── __init__.py
    └── comparator.py          # Cross-paper comparison interfaces
```

## Run Locally

1. Create and activate a Python virtual environment (Python 3.11+ recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Start the Streamlit application:

```powershell
cd literature_benchmark_agent
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.
