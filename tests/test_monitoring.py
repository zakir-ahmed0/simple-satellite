
import unittest

from src.satellite import Satellite
from src.monitoring import evaluate_satellite_health


class TestMonitoring(unittest.TestCase):

    def setUp(self):
        self.satellite = Satellite("SAT-001")

        self.satellite.update_telemetry(
            temperature=30,
            battery=85,
            solar_output=70,
            signal_strength=90
        )

    def test_healthy_satellite(self):
        report = evaluate_satellite_health(self.satellite)

        self.assertEqual(report["status"], "HEALTHY")
        self.assertEqual(report["alerts"], [])
        self.assertEqual(report["fault_events"], [])

    def test_temperature_warning(self):
        self.satellite.temperature = 42

        report = evaluate_satellite_health(self.satellite)

        self.assertEqual(report["status"], "WARNING")
        self.assertIn("WARNING", report["alerts"][0])
        self.assertEqual(report["fault_events"], [])

    def test_overheating_critical(self):
        self.satellite.temperature = 47

        report = evaluate_satellite_health(self.satellite)

        self.assertEqual(report["status"], "CRITICAL")
        self.assertIn("CRITICAL", report["alerts"][0])
        self.assertIn("OVERHEATING", report["fault_events"])

    def test_temperature_boundary_is_critical(self):
        self.satellite.temperature = 45

        report = evaluate_satellite_health(self.satellite)

        self.assertEqual(report["status"], "CRITICAL")
        self.assertIn("OVERHEATING", report["fault_events"])

    def test_low_battery_critical(self):
        self.satellite.battery = 20

        report = evaluate_satellite_health(self.satellite)

        self.assertEqual(report["status"], "CRITICAL")
        self.assertIn("CRITICAL", report["alerts"][0])
        self.assertIn("LOW_BATTERY", report["fault_events"])

    def test_multiple_simultaneous_faults(self):
        self.satellite.temperature = 47
        self.satellite.battery = 20

        report = evaluate_satellite_health(self.satellite)

        self.assertEqual(report["status"], "CRITICAL")
        self.assertEqual(len(report["alerts"]), 2)
        self.assertIn("OVERHEATING", report["fault_events"])
        self.assertIn("LOW_BATTERY", report["fault_events"])


if __name__ == "__main__":
    unittest.main()
