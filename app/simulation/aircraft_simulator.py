"""Synthetic aircraft telemetry generator."""

import random

from app.models.telemetry import (
    AircraftTelemetry,
    ElectricalTelemetry,
    EngineTelemetry,
    NavigationTelemetry,
)


class AircraftSimulator:
    """Generate realistic educational aircraft telemetry."""

    def __init__(self, aircraft_id: str = "N123GD") -> None:
        self.aircraft_id = aircraft_id
        self._heading_deg = 90.0
        self._altitude_ft = 8_500.0

    @staticmethod
    def _vary(center: float, spread: float) -> float:
        """Return a random value near the supplied center."""

        return round(
            random.uniform(center - spread, center + spread),
            2,
        )

    def generate_normal_sample(self) -> AircraftTelemetry:
        """Generate one normal cruise telemetry sample."""

        self._heading_deg = (
            self._heading_deg + random.uniform(-1.0, 1.0)
        ) % 360

        self._altitude_ft += random.uniform(-8.0, 8.0)

        gps_altitude_ft = (
            self._altitude_ft + random.uniform(-25.0, 25.0)
        )

        return AircraftTelemetry(
            aircraft_id=self.aircraft_id,
            electrical=ElectricalTelemetry(
                main_bus_voltage=self._vary(28.2, 0.25),
                battery_voltage=self._vary(27.4, 0.20),
                generator_current=self._vary(42.0, 3.0),
                battery_current=self._vary(2.5, 1.0),
            ),
            engine=EngineTelemetry(
                oil_pressure_psi=self._vary(72.0, 2.5),
                oil_temperature_f=self._vary(184.0, 4.0),
                vibration_ips=self._vary(0.28, 0.04),
            ),
            navigation=NavigationTelemetry(
                indicated_altitude_ft=round(
                    self._altitude_ft,
                    1,
                ),
                gps_altitude_ft=round(
                    gps_altitude_ft,
                    1,
                ),
                indicated_airspeed_kts=self._vary(
                    121.0,
                    2.0,
                ),
                heading_deg=round(
                    self._heading_deg,
                    1,
                ),
            ),
        )


if __name__ == "__main__":
    simulator = AircraftSimulator()

    for _ in range(5):
        sample = simulator.generate_normal_sample()
        print(sample.model_dump_json(indent=2))