from __future__ import annotations

from httpx import AsyncClient

from src.app.schemas.health import ReadyResponse


async def test_health_returns_200(client: AsyncClient) -> None:
    """Health endpoint should return app liveness metadata."""
    response = await client.get("/api/v1/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "healthy"
    assert payload["version"] == "0.1.0"


async def test_ready_returns_200(client: AsyncClient) -> None:
    """Ready endpoint should report DB connectivity."""
    response = await client.get("/api/v1/ready")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ready"
    assert payload["checks"]["database"] == "ok"


async def test_ready_response_structure(client: AsyncClient) -> None:
    """Ready endpoint JSON should match the ReadyResponse schema."""
    response = await client.get("/api/v1/ready")

    parsed = ReadyResponse.model_validate(response.json())
    assert parsed.status == "ready"
    assert parsed.checks["database"] == "ok"
