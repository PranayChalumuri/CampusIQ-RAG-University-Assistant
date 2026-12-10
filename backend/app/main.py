"""FastAPI application entry point for CampusIQ."""

from fastapi import FastAPI

from app.api.routes.health import router as health_router

app = FastAPI(
    title="CampusIQ API",
    description="A university knowledge assistant API. RAG features are under development.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api/v1")


@app.get("/", tags=["root"])
async def root() -> dict[str, str]:
    """Return basic API information."""
    return {
        "name": "CampusIQ API",
        "status": "running",
        "docs": "/docs",
    }
