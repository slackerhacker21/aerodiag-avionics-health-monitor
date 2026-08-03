"""Tests for the AeroDiag API."""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_endpoint() -> None:
    """The health endpoint should report a healthy service."""

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "aerodiag-api",
    }


def test_latest_telemetry_endpoint() -> None:
    """The telemetry endpoint should return valid aircraft data."""

    response = client.get("/api/telemetry/latest")
    payload = response.json()

    assert response.status_code == 200
    assert payload["aircraft_id"] == "N123GD"

    assert "timestamp" in payload
    assert "electrical" in payload
    assert "engine" in payload
    assert "navigation" in payload

    assert 27.0 <= payload["electrical"]["main_bus_voltage"] <= 29.0
    assert payload["engine"]["oil_pressure_psi"] >= 0
    assert payload["navigation"]["indicated_airspeed_kts"] >= 0