# VigilAI — CV & interview notes

## CV (EN) — ~140 words

**VigilAI — AI-Augmented Security Operations Center.** Designed and delivered a local-first SOC platform combining ML intrusion detection (CICIDS2017, Random Forest / XGBoost), LLM alert triage (Ollama), security RAG (MITRE, CVE, NIST, OWASP), and response orchestration. Added model explainability (SHAP/LIME via `/explain`), MLflow experiment tracking with drift detection, an analyst Streamlit dashboard, a 16 GB RAM light deployment profile, and GitHub Actions CI/CD. Impact: faster understanding of noisy alerts through triage and XAI, reproducible ML workflows, and an end-to-end SOC demo path on a workstation. Tech: Python, FastAPI, Docker, ChromaDB, Streamlit, scikit-learn, SHAP, MLflow.

## CV (FR) — ~140 mots

**VigilAI — SOC augmenté par l’IA.** Conception et livraison d’une plateforme SOC locale combinant détection d’intrusions ML (CICIDS2017, Random Forest / XGBoost), triage d’alertes par LLM (Ollama), RAG sécurité (MITRE, CVE, NIST, OWASP) et orchestration de réponse. Ajout de l’explicabilité (SHAP/LIME, endpoint `/explain`), du suivi MLflow avec détection de drift, d’un dashboard Streamlit, d’un profil Docker light (16 Go RAM) et d’une CI/CD GitHub Actions. Impact : compréhension plus rapide des alertes, expériences ML reproductibles, démonstration bout-en-bout. Stack : Python, FastAPI, Docker, ChromaDB, Streamlit, scikit-learn, SHAP, MLflow.

---

## Strong technical choices

1. **Local LLM (Ollama)** — keeps alert content on-prem and works offline.  
2. **TreeSHAP on RF/XGBoost** — fast, faithful explanations for tabular IDS.  
3. **Microservices + light Compose profile** — realistic SOC shape without a 64 GB server.

## Challenges

- CICIDS2017 size on 16 GB RAM → chunked loading and sampling.  
- LLM latency vs triage UX → smaller models and async workers.  
- Partial integrations → honest stubs plus a reliable light demo path.

## Interview answers (short)

Full Q&A set: keep explaining architecture (ML → triage → RAG → correlation), metrics (F1, latency, PSI drift), and deployment (Compose healthchecks, local-first). Prefer concrete numbers from your own runs.
