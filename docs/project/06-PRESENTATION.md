# VigilAI — 20-minute talk structure

| Section | Time | Focus |
|---|---|---|
| Introduction | 3 min | Product one-liner + who you are |
| Problem | 2 min | Alert noise, need for local AI assist |
| Architecture | 5 min | Services diagram and key choices |
| Demo | 5 min | Streamlit + `/explain` + triage |
| Results | 3 min | Metrics you measured |
| Conclusion | 2 min | Limits and next steps |

### Demo checklist
1. Streamlit up — KPIs, filters, alert table  
2. `POST /predict` then `/explain` — top SHAP features  
3. Optional LLM triage sample  
4. Offline backup: screenshots + EDA notebook  

### Closing line
> VigilAI turns a noisy alert stream into prioritized, explainable decisions—running locally on a workstation.
