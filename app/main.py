"""GeoDataFlow AeroDiag FastAPI application."""

import asyncio
from typing import Annotated

from fastapi import Depends, FastAPI, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session

from app.database.connection import (
    Base,
    engine,
    get_database_session,
)
from app.database.repository import (
    get_recent_telemetry,
    save_telemetry,
)
from app.models.telemetry import (
    AircraftTelemetry,
    StoredTelemetryRecord,
)
from app.simulation.aircraft_simulator import AircraftSimulator


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="GeoDataFlow AeroDiag",
    version="0.2.0",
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
async def latest_telemetry(
    database: Annotated[
        Session,
        Depends(get_database_session),
    ],
) -> AircraftTelemetry:
    """Generate, save, and return one telemetry sample."""

    sample = simulator.generate_normal_sample()

    save_telemetry(
        database=database,
        telemetry=sample,
    )

    return sample


@app.get(
    "/api/telemetry/history",
    response_model=list[StoredTelemetryRecord],
)
async def telemetry_history(
    database: Annotated[
        Session,
        Depends(get_database_session),
    ],
    limit: int = 20,
) -> list[StoredTelemetryRecord]:
    """Return the newest stored telemetry records."""

    safe_limit = min(max(limit, 1), 100)

    return get_recent_telemetry(
        database=database,
        limit=safe_limit,
    )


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