"""Tests for the initial CampusIQ API endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_api_information() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["name"] == "CampusIQ API"
    assert response.json()["status"] == "running"


def test_health_endpoint_returns_healthy() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "campusiq-api",
    }
