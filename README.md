# Multilingual Query Handler

A small scaffold for a multilingual retrieval and query-handling system. The
project contains a FastAPI backend, ingestion and embedding scripts, a
lightweight Streamlit UI, and simple infrastructure manifests for local
development (Docker) and cluster deployment (Kubernetes).

This README documents how to set up and run the main components.

Repository layout (important files/folders)
- `backend/` — FastAPI application, API endpoints, and service modules
- `backend/requirements.txt` — Python dependencies for the backend
- `ingestion/` — loaders, chunking, and index-building helpers
- `ui/` — Streamlit app and frontend pieces
- `scripts/` — helper scripts: `build_index.py` and `scripts/eval/run_eval.py`
- `infra/docker/` — example Dockerfile and docker-compose for local dev
- `infra/k8s/` — simple Kubernetes manifests for deployment

Prerequisites
- Python 3.10+ (3.11 recommended)
- pip
- (Optional) Docker and docker-compose for local containerized dev
- (Optional) kubectl and a Kubernetes cluster for k8s manifests

Quick start — Backend (Windows PowerShell)

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install backend dependencies:

```powershell
pip install -r backend\requirements.txt
```

3. Run the FastAPI app (development):

```powershell
uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

Visit http://127.0.0.1:8000/docs for the OpenAPI UI.

Streamlit UI

Run the Streamlit app (from repo root):

```powershell
pip install streamlit
streamlit run ui\streamlit_app.py
```

Evaluation harness

`scripts/eval/run_eval.py` contains a small evaluation harness that computes
Recall@K and MRR. You can run it without arguments to exercise its example
dataset, or provide a JSONL file with one JSON object per line containing
`preds` (list) and `truth` (string) fields:

Example JSONL line:

```json
{"preds": ["doc1", "doc2", "doc3"], "truth": "doc2"}
```

Run the script:

```powershell
python scripts\eval\run_eval.py --predictions path\to\preds.jsonl --k 5
```

Docker (local development)

An example `infra/docker/Dockerfile` and `infra/docker/docker-compose.yml`
are included to help you containerize the backend.

Build and run with docker-compose (from `infra/docker`):

```powershell
# from repo root
cd infra\docker
docker-compose up --build
```

Kubernetes (example)

Simple manifests are available in `infra/k8s/`:

```powershell
kubectl apply -f infra\k8s\deployment.yaml
kubectl apply -f infra\k8s\service.yaml
```

Replace the example image name and add config maps or secrets as required by
your deployment environment.

Development notes and next steps
- `backend/app.py` contains the FastAPI application and routes; expand
   `backend/api/` and `backend/services/` with real implementations.
- Improve the evaluation harness to accept richer ground-truths (e.g., sets
   of relevant docs per query) and CSV/TSV inputs if needed.
- Add unit tests for ingestion, retriever, and eval scripts; integrate with
   CI.

Contributing

Contributions are welcome. Open an issue first to describe larger changes.

License

Add a LICENSE file to declare the project license.
