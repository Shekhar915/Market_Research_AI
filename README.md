# Market Research AI

A multi-agent market research assistant built with CrewAI. Specialised agents
research a business topic on the web (Tavily), analyse competitors and
financials, draft marketing and product strategy, and audit the final report.

## Status

Early work in progress. The project structure, settings, the Tavily search tool
and the first crew definitions are in place. Several agents and the API/UI
layers are still to be written.

## Planned agents

Market researcher, competitor analyst, financial analyst, marketing
strategist, product strategist and quality auditor.

## Setup

```bash
pip install -r requirements.txt
copy .env.example market_research_ai\.env   # then add your own keys
```

## Run

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run market_research_ai\app\streamlit_app.py
```

Optional API: `.venv\Scripts\python -m uvicorn market_research_ai.app.api.main:app`
