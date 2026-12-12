"""Health-check endpoint."""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
async def health() -> dict[str, str]:
    """Report process health without depending on external services."""
    return {"status": "healthy", "service": "campusiq-api"}
