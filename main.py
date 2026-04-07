import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from backend.routes.vote import router as vote_router

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "frontend" / "dist"

app = FastAPI(title="ms-act-GymIA-landing", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vote_router, prefix="/api", tags=["vote"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


if DIST.is_dir():
    app.mount("/", StaticFiles(directory=DIST, html=True), name="static")
