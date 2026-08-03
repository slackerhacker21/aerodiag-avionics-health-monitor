"""Database operations for aircraft telemetry."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import TelemetryRecord
from app.models.telemetry import AircraftTelemetry


def save_telemetry(
    database: Session,
    telemetry: AircraftTelemetry,
) -> TelemetryRecord:
    """Save one aircraft telemetry sample."""

    record = TelemetryRecord(
        aircraft_id=telemetry.aircraft_id,
        timestamp=telemetry.timestamp,
        main_bus_voltage=telemetry.electrical.main_bus_voltage,
        battery_voltage=telemetry.electrical.battery_voltage,
        generator_current=telemetry.electrical.generator_current,
        battery_current=telemetry.electrical.battery_current,
        oil_pressure_psi=telemetry.engine.oil_pressure_psi,
        oil_temperature_f=telemetry.engine.oil_temperature_f,
        vibration_ips=telemetry.engine.vibration_ips,
        indicated_altitude_ft=telemetry.navigation.indicated_altitude_ft,
        gps_altitude_ft=telemetry.navigation.gps_altitude_ft,
        indicated_airspeed_kts=telemetry.navigation.indicated_airspeed_kts,
        heading_deg=telemetry.navigation.heading_deg,
    )

    database.add(record)
    database.commit()
    database.refresh(record)

    return record


def get_recent_telemetry(
    database: Session,
    limit: int = 20,
) -> list[TelemetryRecord]:
    """Return the newest stored telemetry records."""

    statement = (
        select(TelemetryRecord)
        .order_by(TelemetryRecord.timestamp.desc())
        .limit(limit)
    )

    return list(database.scalars(statement).all())