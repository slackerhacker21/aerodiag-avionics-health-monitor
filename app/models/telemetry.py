"""Pydantic models for simulated aircraft telemetry."""

from datetime import datetime, timezone

from pydantic import BaseModel, Field


class ElectricalTelemetry(BaseModel):
    """Electrical-system measurements."""

    main_bus_voltage: float = Field(
        ...,
        description="Main electrical bus voltage in volts.",
    )
    battery_voltage: float = Field(
        ...,
        description="Battery terminal voltage in volts.",
    )
    generator_current: float = Field(
        ...,
        description="Generator output current in amperes.",
    )
    battery_current: float = Field(
        ...,
        description=(
            "Battery current in amperes. Positive means charging; "
            "negative means discharging."
        ),
    )


class EngineTelemetry(BaseModel):
    """Engine-health measurements."""

    oil_pressure_psi: float = Field(
        ...,
        ge=0,
        description="Engine oil pressure in pounds per square inch.",
    )
    oil_temperature_f: float = Field(
        ...,
        description="Engine oil temperature in degrees Fahrenheit.",
    )
    vibration_ips: float = Field(
        ...,
        ge=0,
        description="Engine vibration velocity in inches per second.",
    )


class NavigationTelemetry(BaseModel):
    """Navigation and pitot-static measurements."""

    indicated_altitude_ft: float
    gps_altitude_ft: float
    indicated_airspeed_kts: float = Field(..., ge=0)
    heading_deg: float = Field(..., ge=0, lt=360)


class AircraftTelemetry(BaseModel):
    """Complete telemetry message for one simulated aircraft."""

    aircraft_id: str = Field(
        default="N123GD",
        min_length=2,
        max_length=12,
    )
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
    )
    electrical: ElectricalTelemetry
    engine: EngineTelemetry
    navigation: NavigationTelemetry

class StoredTelemetryRecord(BaseModel):
    """Telemetry record returned from the database."""

    model_config = {
        "from_attributes": True,
    }

    id: int
    aircraft_id: str
    timestamp: datetime

    main_bus_voltage: float
    battery_voltage: float
    generator_current: float
    battery_current: float

    oil_pressure_psi: float
    oil_temperature_f: float
    vibration_ips: float

    indicated_altitude_ft: float
    gps_altitude_ft: float
    indicated_airspeed_kts: float
    heading_deg: float