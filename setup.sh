#!/usr/bin/env bash
# =============================================================================
# VigilAI-SOC — setup.sh
# Automatise clone / deps / datasets / services (mode light par défaut)
# Auteur : Houssem Klouz
# Usage  : bash setup.sh [--full] [--skip-datasets] [--skip-docker]
# =============================================================================
set -euo pipefail

PROJECT_NAME="VigilAI"
REPO_URL="${VIGILAI_REPO_URL:-https://github.com/hosis545/VigilAI.git}"
INSTALL_DIR="${VIGILAI_DIR:-$HOME/VigilAI}"
LIGHT_MODE=1
SKIP_DATASETS=0
SKIP_DOCKER=0

for arg in "$@"; do
  case "$arg" in
    --full) LIGHT_MODE=0 ;;
    --skip-datasets) SKIP_DATASETS=1 ;;
    --skip-docker) SKIP_DOCKER=1 ;;
    --help|-h)
      echo "Usage: bash setup.sh [--full] [--skip-datasets] [--skip-docker]"
      exit 0
      ;;
  esac
done

echo "==> VigilAI setup (light=$LIGHT_MODE)"

# --- Clone -------------------------------------------------------------------
if [ ! -d "$INSTALL_DIR/.git" ]; then
  echo "==> Cloning $REPO_URL -> $INSTALL_DIR"
  git clone "$REPO_URL" "$INSTALL_DIR"
else
  echo "==> Repo already present: $INSTALL_DIR"
fi
cd "$INSTALL_DIR"

# --- Python venv -------------------------------------------------------------
if [ ! -d ".venv" ]; then
  python3 -m venv .venv || python -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip

echo "==> Installing Python dependencies"
pip install -r services/alert-triage/requirements.txt || true
pip install -r services/rag-service/requirements.txt || true
pip install -r ml_training/requirements.txt || true
pip install streamlit plotly pandas seaborn matplotlib scikit-learn shap mlflow lime locust pytest pytest-cov black flake8 || true

# --- Env files ---------------------------------------------------------------
mkdir -p config/light
if [ ! -f config/light/.env ]; then
  cp config/light/env.example config/light/.env 2>/dev/null || cat > config/light/.env <<'EOF'
VIGILAI_LIGHT=1
VIGILAI_SAMPLE_FRAC=0.05
VIGILAI_MAX_ROWS=150000
TRIAGE_PRIMARY_MODEL=llama3.2:1b
OLLAMA_MODEL=llama3.2:1b
COMPOSE_PROFILES=light
EOF
fi
export $(grep -v '^#' config/light/.env | xargs) || true

# --- Datasets ----------------------------------------------------------------
if [ "$SKIP_DATASETS" -eq 0 ]; then
  echo "==> Dataset notes"
  echo "Place CICIDS2017 CSVs in datasets/CICIDS2017/"
  echo "Or run the EDA notebook to build datasets/CICIDS2017/samples/cicids2017_sample_light.csv"
  mkdir -p datasets/CICIDS2017/samples
  if [ ! -f datasets/CICIDS2017/samples/README.md ]; then
    cat > datasets/CICIDS2017/samples/README.md <<'EOF'
# Samples light

Génère `cicids2017_sample_light.csv` via :
`jupyter notebook notebooks/eda/cicids2017_eda.ipynb`
EOF
  fi
fi

# --- Docker services ---------------------------------------------------------
if [ "$SKIP_DOCKER" -eq 0 ]; then
  if command -v docker >/dev/null 2>&1; then
    echo "==> Starting Docker stack"
    if [ "$LIGHT_MODE" -eq 1 ]; then
      docker compose -f docker-compose/vigilai-light.yml --env-file config/light/.env up -d --build
    else
      docker compose -f docker-compose/vigilai-stack.yml --env-file config/light/.env up -d --build
    fi
  else
    echo "Docker non trouvé — skip. Installe Docker Desktop puis relance."
  fi
fi

cat <<EOF

================================================================
VigilAI prêt.

Ouvrir le projet :
  cd $INSTALL_DIR
  code .          # VS Code / Cursor
  # ou
  cursor .

Dashboard Streamlit :
  source .venv/bin/activate
  streamlit run dashboard/streamlit/app.py

EDA notebook :
  jupyter notebook notebooks/eda/cicids2017_eda.ipynb

API docs (si stack up) :
  ML     http://localhost:8500/docs
  Triage http://localhost:8100/docs
  RAG    http://localhost:8300/docs

Dashboard Flask existant :
  python dashboard/app.py  -> http://localhost:5050
================================================================
EOF
