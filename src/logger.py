import csv
from pathlib import Path
from datetime import datetime, timezone



class SatelliteLogger:

    def __init__(self, data_directory="data/telemetry"):
        self.data_directory = Path(data_directory)
        self.data_directory.mkdir(parents=True, exist_ok=True)

        self.telemetry_file = self.data_directory / "telemetry.csv"

    def log_telemetry(self, satellite, cycle):
        file_exists = self.telemetry_file.exists()

        with open(self.telemetry_file, "a", newline="") as file:
            fieldnames = [
                "cycle",
                "satellite_id",
                "temperature",
                "battery",
                "solar_output",
                "signal_strength",
                "status"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not file_exists or self.telemetry_file.stat().st_size == 0:
                writer.writeheader()

            writer.writerow({
                "cycle": cycle,
                "satellite_id": satellite.satellite_id,
                "temperature": satellite.temperature,
                "battery": satellite.battery,
                "solar_output": satellite.solar_output,
                "signal_strength": satellite.signal_strength,
                "status": satellite.status
            })

    def log_communication(self, message):
        timestamp = datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        )

        with open(
            self.data_directory / "communication.log",
            "a",
            encoding="utf-8"
        ) as file:
            file.write(f"{timestamp} - {message}\n")
