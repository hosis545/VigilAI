# VigilAI — user guide

## Streamlit dashboard

URL: http://localhost:8501

1. **KPIs** — volume, critical alerts, open items, average confidence.  
2. **Filters** — severity, type, status, minimum confidence.  
3. **Alerts** — table view and CSV export.  
4. **Charts** — severity mix, attack types, hourly volume.  
5. **Explainability** — calls the ML `/explain` endpoint (SHAP).  
6. **Health** — service up/down status.

## Flask command center

```powershell
python dashboard/app.py
```

Opens http://localhost:5050 and proxies the microservices.

## Interactive APIs

Open each service’s `/docs` page (Swagger) to try `predict`, `explain`, `analyze`, and `retrieve`.
