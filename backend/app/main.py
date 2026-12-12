
"""FastAPI application entry point for CampusIQ."""

from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes.health import router as health_router
from app.api.routes.chat import router as chat_router


app = FastAPI(
    title="CampusIQ API",
    description="A RAG-powered university knowledge assistant.",
    version="0.2.0",
)

app.include_router(health_router, prefix="/api/v1")
app.include_router(chat_router, prefix="/api/v1")


@app.get("/", tags=["root"])
async def root() -> dict[str, str]:
    """Return basic API information."""
    return {
        "name": "CampusIQ API",
        "status": "running",
        "docs": "/docs",
    }


FRONTEND_DIR = Path(__file__).resolve().parents[2] / "frontend"

app.mount(
    "/ui",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend",
)
