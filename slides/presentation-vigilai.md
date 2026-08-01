# VigilAI — presentation outline (20 minutes)

Use this as a slide script (Marp, PowerPoint, or Google Slides).

---

## Slide 1 — Title
**VigilAI**  
AI-Augmented Security Operations Center  
Houssem Klouz · github.com/hosis545/VigilAI

---

## Slide 2 — Agenda
1. Context  
2. Goals  
3. Architecture  
4. Demo  
5. Results  
6. Conclusion  

---

## Slide 3 — Problem
- High alert volume in SOC workflows  
- False positives and analyst fatigue  
- Need for context (MITRE, CVE, runbooks)  
- Sensitive data → prefer local processing  

---

## Slide 4 — Goals
- Detect (ML IDS)  
- Prioritize (LLM triage)  
- Contextualize (RAG)  
- Explain (SHAP)  
- Run on a 16 GB workstation (light profile)  

---

## Slide 5 — Architecture
Events → SIEM → Triage ↔ RAG → ML + `/explain` → Correlation → Response → Dashboards

---

## Slide 6 — Key capabilities
- `/explain` (SHAP / LIME)  
- MLflow tracking and drift (PSI)  
- Streamlit analyst dashboard  
- Light Docker profile + CI/CD  
- NIST / OWASP knowledge in RAG  

---

## Slide 7 — Demo
Streamlit → alerts → SHAP explanation → service health

---

## Slide 8 — Results
| Metric | Value |
|---|---|
| IDS F1 | *(your measured value)* |
| `/predict` latency | target &lt; 100 ms |
| Light stack RAM | roughly 6–10 GB for core services |

---

## Slide 9 — Limits
- Some firewall/EDR adapters are stubs  
- LLM triage is not hard real-time  
- Lab dataset ≠ production enterprise traffic  

---

## Slide 10 — Conclusion
VigilAI delivers an explainable, local SOC pipeline that is demo-ready.  
Next steps: real EDR/firewall connectors, fine-tuning, multi-tenant ops.

---

## Slide 11 — Contact
Houssem Klouz · https://github.com/hosis545/VigilAI
