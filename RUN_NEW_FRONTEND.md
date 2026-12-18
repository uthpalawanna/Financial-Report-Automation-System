## New front end (Next.js) - optional, runs beside the Streamlit app

The Streamlit app is unchanged. `api/` is a thin FastAPI layer over `fsgen/` and `recon/`; `frontend/` is a Next.js 14 + TypeScript + Tailwind UI that calls it.

Terminal 1 (project root):
    pip install fastapi uvicorn python-multipart
    python -m uvicorn api.main:app --port 8000

Terminal 2:
    cd frontend
    npm install
    npm run dev          (open http://localhost:3000)

If the API runs elsewhere, set FRAS_API_URL before starting Next.js.
