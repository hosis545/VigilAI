# VigilAI

**AI-Augmented Security Operations Center**

VigilAI is a local-first security operations platform that combines machine-learning intrusion detection, LLM-assisted alert triage, retrieval-augmented security knowledge, incident correlation, and analyst-facing dashboards.

Built by [Houssem Klouz](https://github.com/hosis545).

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue)](https://docs.docker.com/compose/)

---

## Overview

Security teams deal with high alert volume, limited context, and slow triage. VigilAI addresses that with a modular pipeline:

- **ML inference** on CICIDS2017-style network flows (Random Forest, XGBoost, Decision Tree)
- **Explainability** via SHAP / LIME (`POST /explain`)
- **Alert triage** with a local LLM (Ollama) and structured JSON output
- **RAG** over MITRE ATT&CK, CVE notes, NIST, OWASP, and response runbooks
- **Correlation** and response planning services
- **Streamlit dashboard** for alerts, filters, charts, and model explanations
- **Light profile** for machines with ~16 GB RAM

All inference can run on your machine—no cloud LLM API required for the core path.

---

## Architecture

```text
Security events
      │
      ▼
 Detection / SIEM ingestion
      │
      ├──► Alert triage (LLM) ◄──► RAG (ChromaDB)
      ├──► ML inference + /explain (SHAP)
      ├──► Feedback & retraining (MLflow)
      ├──► Correlation → response orchestration
      └──► Dashboards (Streamlit / Grafana)
```

---

## Quick start

```bash
git clone https://github.com/hosis545/VigilAI.git
cd VigilAI

cp config/light/env.example config/light/.env   # Windows: copy config\light\env.example config\light\.env

docker compose -f docker-compose/vigilai-light.yml --env-file config/light/.env up -d --build

pip install streamlit plotly pandas requests
streamlit run dashboard/streamlit/app.py
```

| Service | URL |
|---|---|
| Streamlit dashboard | http://localhost:8501 |
| ML API | http://localhost:8500/docs |
| Triage API | http://localhost:8100/docs |
| RAG API | http://localhost:8300/docs |

Optional full stack: `docker-compose/vigilai-stack.yml`  
Bootstrap script: `bash setup.sh`

More detail: [docs/guides/installation.md](docs/guides/installation.md)

---

## Repository layout

```text
services/           FastAPI microservices (triage, RAG, correlation, …)
ml_training/        Model training, inference API, XAI helpers
dashboard/          Flask proxy + Streamlit analyst UI
notebooks/          Exploratory analysis (CICIDS2017)
docker-compose/     Light and full Compose stacks
config/             Service and light-mode configuration
docs/               Architecture, APIs, and user guides
tests/              Unit, integration, load, and security tests
```

---

## Stack

Python · FastAPI · scikit-learn · XGBoost · SHAP · MLflow · Ollama · ChromaDB · Streamlit · Docker Compose · Prometheus / Grafana / Loki · GitHub Actions

---

## License

Apache License 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
