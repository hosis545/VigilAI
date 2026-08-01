"""
VigilAI — Streamlit Analyst Dashboard
=====================================
Visualise les alertes, filtres, graphiques et stats "temps réel".

Lancer :
    pip install streamlit plotly pandas requests
    streamlit run dashboard/streamlit/app.py
"""

from __future__ import annotations

import random
import time
from datetime import datetime, timedelta
from typing import Any, Dict, List

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import streamlit as st

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="VigilAI — Centre d'alertes",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

FEEDBACK_URL = st.sidebar.text_input("Feedback API", "http://localhost:8400")
TRIAGE_URL = st.sidebar.text_input("Triage API", "http://localhost:8100")
ML_URL = st.sidebar.text_input("ML Inference API", "http://localhost:8500")
REFRESH_SEC = st.sidebar.slider("Auto-refresh (sec)", 5, 120, 30)


SEVERITIES = ["critical", "high", "medium", "low", "info"]
ATTACK_TYPES = [
    "Brute Force",
    "DDoS",
    "Port Scan",
    "Web Attack",
    "Botnet",
    "Infiltration",
    "BENIGN",
]


def _demo_alerts(n: int = 80) -> pd.DataFrame:
    """Synthetic alerts when backend APIs are unreachable (offline demo mode)."""
    now = datetime.utcnow()
    rows = []
    for i in range(n):
        atk = random.choice(ATTACK_TYPES)
        sev = random.choice(SEVERITIES) if atk != "BENIGN" else "info"
        rows.append(
            {
                "id": f"ALT-{1000 + i}",
                "timestamp": (now - timedelta(minutes=random.randint(0, 720))).isoformat() + "Z",
                "source_ip": f"10.0.{random.randint(0, 20)}.{random.randint(1, 254)}",
                "dest_ip": f"192.168.{random.randint(1, 5)}.{random.randint(1, 254)}",
                "severity": sev,
                "attack_type": atk,
                "confidence": round(random.uniform(0.55, 0.99), 3),
                "status": random.choice(["open", "triaged", "closed"]),
                "agent": random.choice(["wazuh-1", "suricata-1", "zeek-1"]),
            }
        )
    return pd.DataFrame(rows)


@st.cache_data(ttl=15)
def load_alerts() -> pd.DataFrame:
    try:
        r = requests.get(f"{FEEDBACK_URL}/alerts", timeout=3)
        if r.ok:
            data = r.json()
            items = data if isinstance(data, list) else data.get("alerts", data.get("items", []))
            if items:
                return pd.DataFrame(items)
    except Exception:
        pass
    return _demo_alerts()


def kpi_row(df: pd.DataFrame) -> None:
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Alertes", len(df))
    c2.metric("Critiques", int((df["severity"] == "critical").sum()) if "severity" in df else 0)
    c3.metric("Ouvertes", int((df["status"] == "open").sum()) if "status" in df else 0)
    c4.metric("Confiance moy.", f"{df['confidence'].mean():.2f}" if "confidence" in df and len(df) else "—")
    attacks = df[df.get("attack_type", pd.Series(dtype=str)) != "BENIGN"] if "attack_type" in df else df
    c5.metric("Attaques", len(attacks))


def main() -> None:
    st.title("VigilAI — Tableau de bord analyste")
    st.caption("VigilAI · Alert triage, analytics, and model explainability")

    df = load_alerts()

    # ---- Sidebar filters ----
    st.sidebar.header("Filtres")
    sev_f = st.sidebar.multiselect("Sévérité", SEVERITIES, default=SEVERITIES)
    type_f = st.sidebar.multiselect("Type", ATTACK_TYPES, default=ATTACK_TYPES)
    status_f = st.sidebar.multiselect("Statut", ["open", "triaged", "closed"], default=["open", "triaged", "closed"])
    min_conf = st.sidebar.slider("Confiance min.", 0.0, 1.0, 0.0, 0.05)

    filtered = df.copy()
    if "severity" in filtered:
        filtered = filtered[filtered["severity"].isin(sev_f)]
    if "attack_type" in filtered:
        filtered = filtered[filtered["attack_type"].isin(type_f)]
    if "status" in filtered:
        filtered = filtered[filtered["status"].isin(status_f)]
    if "confidence" in filtered:
        filtered = filtered[filtered["confidence"] >= min_conf]

    kpi_row(filtered)

    tab1, tab2, tab3, tab4 = st.tabs(["📋 Alertes", "📊 Graphiques", "🔬 Explicabilité", "❤️ Santé services"])

    with tab1:
        st.subheader("Table des alertes")
        st.dataframe(filtered.sort_values("timestamp", ascending=False) if "timestamp" in filtered else filtered,
                     use_container_width=True, height=420)
        st.download_button(
            "Exporter CSV",
            filtered.to_csv(index=False).encode("utf-8"),
            file_name=f"vigilai_alerts_{datetime.utcnow():%Y%m%d_%H%M}.csv",
            mime="text/csv",
        )

    with tab2:
        left, right = st.columns(2)
        if "severity" in filtered and len(filtered):
            fig_sev = px.pie(filtered, names="severity", title="Répartition par sévérité", hole=0.35)
            left.plotly_chart(fig_sev, use_container_width=True)
        if "attack_type" in filtered and len(filtered):
            counts = filtered["attack_type"].value_counts().reset_index()
            counts.columns = ["attack_type", "count"]
            fig_atk = px.bar(counts, x="attack_type", y="count", title="Types d'attaque", color="count")
            right.plotly_chart(fig_atk, use_container_width=True)
        if "timestamp" in filtered and len(filtered):
            tmp = filtered.copy()
            tmp["timestamp"] = pd.to_datetime(tmp["timestamp"], errors="coerce")
            ts = tmp.set_index("timestamp").resample("1h").size().reset_index(name="alerts")
            fig_ts = px.line(ts, x="timestamp", y="alerts", title="Volume d'alertes / heure", markers=True)
            st.plotly_chart(fig_ts, use_container_width=True)

    with tab3:
        st.subheader("Expliquer une prédiction ML (SHAP)")
        st.write("Envoie 77 features au endpoint `/explain` de l'API ML.")
        model_name = st.selectbox("Modèle", ["random_forest", "xgboost", "decision_tree"])
        if st.button("Expliquer un flux démo (zéros)"):
            payload = {"features": [0.0] * 77, "model_name": model_name, "method": "shap", "top_k": 10}
            try:
                r = requests.post(f"{ML_URL}/explain", json=payload, timeout=30)
                if r.ok:
                    data = r.json()
                    st.json(data)
                    feats = data.get("explanation", {}).get("top_features", [])
                    if feats:
                        edf = pd.DataFrame(feats)
                        fig = go.Figure(go.Bar(x=edf["shap_value"], y=edf["feature"], orientation="h"))
                        fig.update_layout(title="Top contributions SHAP", yaxis=dict(autorange="reversed"))
                        st.plotly_chart(fig, use_container_width=True)
                else:
                    st.error(f"API error {r.status_code}: {r.text}")
            except Exception as e:
                st.warning(f"API ML injoignable ({e}). Lance `ml-inference` ou utilise le mode démo.")

    with tab4:
        services = {
            "ML Inference": f"{ML_URL}/health",
            "Alert Triage": f"{TRIAGE_URL}/health",
            "Feedback": f"{FEEDBACK_URL}/health",
        }
        cols = st.columns(len(services))
        for col, (name, url) in zip(cols, services.items()):
            try:
                ok = requests.get(url, timeout=2).ok
            except Exception:
                ok = False
            col.metric(name, "UP" if ok else "DOWN")

    st.sidebar.info(f"Dernière MAJ : {datetime.now():%H:%M:%S}")
    time.sleep(0.01)  # yields UI
    st.sidebar.caption(f"Refresh conseillé toutes les {REFRESH_SEC}s (Rerun).")


if __name__ == "__main__":
    main()
