"""FastAPI application entry point for CampusIQ."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from mangum import Mangum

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


# Local checkout: repository-root/frontend. Lambda ZIP: /var/task/frontend.
_here = Path(__file__).resolve()
_frontend_candidates = (_here.parents[2] / "frontend", _here.parents[1] / "frontend")
FRONTEND_DIR = next((path for path in _frontend_candidates if path.is_dir()), _frontend_candidates[-1])


@app.get("/ui/", include_in_schema=False)
async def frontend_index() -> FileResponse:
    """Serve the frontend entry point without StaticFiles directory redirects."""
    return FileResponse(FRONTEND_DIR / "index.html")


app.mount(
    "/ui",
    StaticFiles(directory=FRONTEND_DIR, html=True),
    name="frontend",
)

# AWS Lambda handler. Lifespan is disabled because this app has no lifespan hooks.
handler = Mangum(app, lifespan="off")
