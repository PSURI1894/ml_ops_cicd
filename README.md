# MLOps CI/CD Pipeline with GitHub Actions, Docker & Vercel

Lightweight demo project that shows a full **MLOps-style CI/CD pipeline**:

- ✅ FastAPI app serving a tiny ML model (Iris classifier)
- ✅ Automated **unit tests**
- ✅ Automated **model retraining** script
- ✅ **Docker** image build on every push
- ✅ Optional **Vercel deploy hook** integrated in CI
- ✅ No JSON config files in the repo
- ✅ Small, under-250MB-friendly project (no large data or models committed)

The idea is to simulate a realistic workflow without being heavy or complex.


## Project Structure

```bash
.
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # GitHub Actions CI/CD pipeline
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app (API + docs UI)
│   ├── model.py             # Training, loading, prediction helpers
│   ├── retrain.py           # Script used in CI for retraining
│   ├── requirements.txt     # Python dependencies
│   └── tests/
│       └── test_model.py    # Pytest-based unit tests
├── artifacts/               # Model artifacts (created at runtime, gitignored)
├── Dockerfile               # Container image for local / Vercel (Docker) deploy
├── .gitignore
└── README.md
```


## What Happens in CI/CD?

GitHub Actions workflow: **`.github/workflows/ci-cd.yml`**

On every push (or PR) to `main` / `master`:

1. Check out the repo
2. Set up Python 3.11
3. Install dependencies from `app/requirements.txt`
4. Run **unit tests** with `pytest`
5. Run **`python -m app.retrain`** to retrain the model and save it to `artifacts/model.joblib`
6. Build a **Docker image**: `docker build -t mlops-ci-cd-demo .`
7. Optionally **trigger a Vercel Deploy Hook** (if you configure it as a secret)

This gives you:
- Confidence that the ML pipeline still works
- A fresh model artifact produced in CI
- A container image that can be used anywhere


## Running the Project Locally

### 1. Create and activate a virtualenv (recommended)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r app/requirements.txt
```

### 3. Run tests

```bash
pytest app/tests -q
```

### 4. Retrain the model manually

```bash
python -m app.retrain
```

This will create `artifacts/model.joblib` (directory is already gitignored).

### 5. Run the FastAPI app

```bash
uvicorn app.main:app --reload
```

Now visit:

- `http://127.0.0.1:8000/` → Basic JSON message
- `http://127.0.0.1:8000/docs` → Interactive Swagger UI for testing `/predict`


## Example Prediction Request

From the Swagger UI (`/docs`) or via `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d "{\"features\": [5.1, 3.5, 1.4, 0.2]}"
```

Response:

```json
{ "prediction": 0 }
```

The numeric label corresponds to the predicted Iris class (0, 1 or 2).


## Docker: Build & Run Locally

Build:

```bash
docker build -t mlops-ci-cd-demo .
```

Run:

```bash
docker run -p 8000:8000 mlops-ci-cd-demo
```

Then open `http://127.0.0.1:8000/docs` to play with the API.


## Vercel Deployment (Using Docker)

This project is designed to be **deployable on Vercel** using the `Dockerfile`.

High-level steps:

1. Push this project to a **GitHub repository**.
2. In the Vercel dashboard:
   - Create a **New Project**
   - Import your GitHub repo
   - Vercel will detect the `Dockerfile` automatically
   - No JSON config is required; defaults are enough
3. Deploy.

The `Dockerfile` starts `uvicorn app.main:app` and binds to:

```bash
--host 0.0.0.0 --port ${PORT:-8000}
```

which is compatible with typical Vercel Docker deployments.

### Optional: Vercel Deploy Hook + GitHub Actions

If you want CI to **automatically trigger a Vercel deployment** after tests, retraining and Docker build:

1. In Vercel, create a **Deploy Hook** for your project.
2. Copy the hook URL.
3. In GitHub, go to:
   - **Settings → Secrets and variables → Actions → New repository secret**
   - Name: `VERCEL_DEPLOY_HOOK_URL`
   - Value: your Vercel deploy hook URL
4. The existing workflow step:

   ```yaml
   - name: Trigger Vercel Deploy (optional)
     if: success() && env.VERCEL_DEPLOY_HOOK_URL != ''
     env:
       VERCEL_DEPLOY_HOOK_URL: ${{ secrets.VERCEL_DEPLOY_HOOK_URL }}
     run: |
       curl -X POST "$VERCEL_DEPLOY_HOOK_URL"
   ```

   will then notify Vercel automatically.

This gives you a full chain:

> Commit → GitHub Actions (test + retrain + Docker build) → Vercel deployment


## Keeping the Project Lightweight

- No large datasets are committed.
- The only model is a tiny Iris classifier saved via `joblib`.
- Dependencies are standard but not huge (FastAPI, scikit-learn, etc.).
- `artifacts/` is ignored by Git so model binaries don't bloat the repo size.


## Extending the Project

To make it more "real world", you could:

- Swap the Iris dataset with your own CSV/Parquet data source
- Add data validation steps before training
- Log metrics to MLflow or a tracking system
- Publish the Docker image to a container registry
- Add more CI jobs (linting, security checks, etc.)

For now, this repo gives you a clean, minimal, **MLOps-ready** starting point with:

- Automated tests
- Automated model retraining
- Docker build
- Vercel-compatible deployment pipeline
