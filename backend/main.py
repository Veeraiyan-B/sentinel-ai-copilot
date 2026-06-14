from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.api.routes import router

APP_VERSION = "0.8.0"

app = FastAPI(
    title="Sentinel AI - Predictive Escalation Agent",
    version=APP_VERSION,
    description=(
        "End-to-end MVP for Microsoft 365 enterprise escalation risk prediction. "
        "Includes backend APIs, business-value dashboard UI, final submission readiness view, Teams card payloads, monitoring-cycle logic, "
        "Microsoft Graph/Azure integration scaffolding, and submission-readiness evidence, Microsoft integration readiness, and enterprise trust controls."
    ),
)

import os

_origins_raw = os.environ.get("ALLOWED_ORIGINS", "*").strip()
_allow_origins = ["*"] if _origins_raw == "*" else [o.strip() for o in _origins_raw.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STATIC_DIR = Path(__file__).resolve().parent / "static"


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "sentinel-ai", "version": APP_VERSION}


@app.get("/")
def root_dashboard() -> FileResponse:
    return FileResponse(STATIC_DIR / "dashboard.html")


@app.get("/demo")
def demo_dashboard() -> FileResponse:
    return FileResponse(STATIC_DIR / "dashboard.html")


@app.get("/dashboard")
def dashboard() -> FileResponse:
    return FileResponse(STATIC_DIR / "dashboard.html")


@app.get("/presentation")
def presentation_mode() -> FileResponse:
    return FileResponse(STATIC_DIR / "presentation.html")


@app.get("/submission")
def submission_readiness_page() -> FileResponse:
    return FileResponse(STATIC_DIR / "submission.html")


@app.get("/judge")
def judge_mode() -> FileResponse:
    return FileResponse(STATIC_DIR / "judge.html")


@app.get("/microsoft")
def microsoft_readiness_mode() -> FileResponse:
    return FileResponse(STATIC_DIR / "microsoft.html")


@app.get("/final")
def final_submission_mode() -> FileResponse:
    return FileResponse(STATIC_DIR / "final.html")


app.include_router(router)
