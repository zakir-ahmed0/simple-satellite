
import unittest
import csv
import tempfile

from pathlib import Path
from src.logger import SatelliteLogger
from src.satellite import Satellite


class TestSatelliteLogger(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_directory.cleanup)

        self.data_directory = Path(self.temp_directory.name) / "telemetry"
        self.logger = SatelliteLogger(self.data_directory)

        self.satellite = Satellite("SAT-001")
        self.satellite.update_telemetry(
            temperature=30,
            battery=85,
            solar_output=70,
            signal_strength=90
        )
        self.satellite.status = "HEALTHY"

    def test_create_data_directory(self):
        self.assertTrue(self.data_directory.exists())
        self.assertTrue(self.data_directory.is_dir())

    def test_log_telemetry(self):
        self.logger.log_telemetry(self.satellite, 1)

        telemetry_file = self.data_directory / "telemetry.csv"

        self.assertTrue(telemetry_file.exists())

        with open(telemetry_file, newline="") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["satellite_id"], "SAT-001")
        self.assertEqual(rows[0]["temperature"], "30")
        self.assertEqual(rows[0]["status"], "HEALTHY")

    def test_multiple_telemetry_entries(self):
        self.logger.log_telemetry(self.satellite, 1)

        self.satellite.temperature = 35
        self.logger.log_telemetry(self.satellite, 2)

        telemetry_file = self.data_directory / "telemetry.csv"

        with open(telemetry_file, newline="") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["cycle"], "1")
        self.assertEqual(rows[1]["cycle"], "2")

    def test_log_communication(self):
        message = "Packet rejected: SAT-001, Sequence: 2"

        self.logger.log_communication(message)

        communication_file = self.data_directory / "communication.log"

        self.assertTrue(communication_file.exists())

        with open(communication_file, encoding="utf-8") as file:
            content = file.read()

        self.assertIn(message, content)
        self.assertIn(" - ", content)


if __name__ == "__main__":
    unittest.main()
