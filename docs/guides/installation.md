# Installation — VigilAI

## Prerequisites

| Tool | Notes |
|---|---|
| Git | 2.40+ |
| Python | 3.10–3.12 |
| Docker Desktop | Enable WSL2 on Windows |
| RAM | 16 GB minimum (light profile) |
| Disk | 20 GB+ free |

## Clone

```powershell
git clone https://github.com/hosis545/VigilAI.git
cd VigilAI
```

## Light configuration

```powershell
mkdir config\light -Force
copy config\light\env.example config\light\.env
```

## Start services

```powershell
docker compose -f docker-compose/vigilai-light.yml --env-file config\light\.env up -d --build
docker compose -f docker-compose/vigilai-light.yml ps
```

## Pull a small Ollama model

```powershell
docker exec -it vigilai-ollama ollama pull llama3.2:1b
```

## Verify

- http://localhost:8500/health
- http://localhost:8100/health
- http://localhost:8300/health

## Dataset (optional)

Place CICIDS2017 CSV files under `datasets/CICIDS2017/`, then open `notebooks/eda/cicids2017_eda.ipynb` to build a light sample.

## Troubleshooting

| Issue | Action |
|---|---|
| Port already in use | Change port mappings in the Compose file |
| Host freezing / OOM | Stay on light stack; use the 1B model only |
| Models missing | Check the `models/` directory |
| Health check fails | `docker logs vigilai-ml` |
