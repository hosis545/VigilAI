# How to run VigilAI

## Open the project

```powershell
cd C:\Users\klouz\AI_SOC
cursor .
```

## Prerequisites

- Docker Desktop (WSL2 recommended on Windows)
- Python 3.10+
- 16 GB RAM for the light stack
- Git

## Light stack

```powershell
copy config\light\env.example config\light\.env
docker compose -f docker-compose/vigilai-light.yml --env-file config\light\.env up -d --build
docker exec -it vigilai-ollama ollama pull llama3.2:1b
```

## Streamlit dashboard

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install streamlit plotly pandas requests
streamlit run dashboard\streamlit\app.py
```

## Checks

```powershell
curl http://localhost:8500/health
curl http://localhost:8100/health
```

Dashboard: http://localhost:8501

## Stop

```powershell
docker compose -f docker-compose/vigilai-light.yml down
```

## Useful paths

| Path | Role |
|---|---|
| `services/` | FastAPI services |
| `ml_training/` | Training + `/predict` + `/explain` |
| `dashboard/streamlit/` | Analyst UI |
| `notebooks/eda/` | CICIDS2017 exploration |
| `docker-compose/` | Compose stacks |
| `docs/guides/` | Install / user / developer guides |
| `docs/project/` | Roadmap and presentation notes |
