"""SQLAlchemy database models for AeroDiag."""

from datetime import datetime, timezone

from sqlalchemy import DateTime, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class TelemetryRecord(Base):
    """Stored aircraft telemetry sample."""

    __tablename__ = "telemetry_records"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    aircraft_id: Mapped[str] = mapped_column(
        String(12),
        index=True,
        nullable=False,
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        index=True,
        nullable=False,
    )

    main_bus_voltage: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    battery_voltage: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    generator_current: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    battery_current: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    oil_pressure_psi: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    oil_temperature_f: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    vibration_ips: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    indicated_altitude_ft: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    gps_altitude_ft: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    indicated_airspeed_kts: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    heading_deg: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )