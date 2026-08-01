# VigilAI — developer guide

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r services/alert-triage/requirements.txt
pip install -r ml_training/requirements.txt
pip install pytest black flake8 shap mlflow streamlit
```

## Conventions

- Branches: `feature/…`, `fix/…`, `docs/…`
- Format with `black`; lint with `flake8`
- Run `pytest` before opening a PR
- Do not commit `.env`, secrets, or raw full CICIDS CSV dumps

## Adding an endpoint

1. Pydantic model in `models.py`  
2. Route in `main.py`  
3. Test under `tests/`  
4. Short note under `docs/api/` when relevant  

## RAG knowledge

Add Markdown files under `services/rag-service/knowledge/`, then ingest through the RAG API.

## CI

`.github/workflows/ci-cd-vigilai.yml` runs lint, tests, Bandit, and Docker builds.
