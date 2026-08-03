"""GeoDataFlow AeroDiag FastAPI application."""

import asyncio

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from app.models.telemetry import AircraftTelemetry
from app.simulation.aircraft_simulator import AircraftSimulator


app = FastAPI(
    title="GeoDataFlow AeroDiag",
    version="0.1.0",
    description=(
        "Educational aircraft telemetry and avionics-health "
        "simulation platform."
    ),
)

simulator = AircraftSimulator()


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "project": "GeoDataFlow AeroDiag",
        "status": "online",
        "mode": "educational simulation",
    }


@app.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "aerodiag-api",
    }


@app.get(
    "/api/telemetry/latest",
    response_model=AircraftTelemetry,
)
async def latest_telemetry() -> AircraftTelemetry:
    return simulator.generate_normal_sample()


@app.websocket("/ws/telemetry")
async def telemetry_websocket(websocket: WebSocket) -> None:
    await websocket.accept()

    try:
        while True:
            sample = simulator.generate_normal_sample()

            await websocket.send_json(
                sample.model_dump(mode="json")
            )

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        print("Telemetry client disconnected.")