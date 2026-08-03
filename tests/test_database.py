"""Tests for AeroDiag telemetry persistence."""

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.database.connection import Base
from app.database.repository import (
    get_recent_telemetry,
    save_telemetry,
)
from app.simulation.aircraft_simulator import AircraftSimulator


def test_save_and_retrieve_telemetry() -> None:
    """A telemetry sample should persist and be retrievable."""

    test_engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )

    Base.metadata.create_all(bind=test_engine)

    simulator = AircraftSimulator()
    sample = simulator.generate_normal_sample()

    with Session(test_engine) as database:
        saved_record = save_telemetry(
            database=database,
            telemetry=sample,
        )

        records = get_recent_telemetry(
            database=database,
            limit=10,
        )

        assert saved_record.id is not None
        assert saved_record.aircraft_id == "N123GD"
        assert len(records) == 1
        assert records[0].main_bus_voltage == (
            sample.electrical.main_bus_voltage
        )