import unittest
from src.telemetry import inject_fault

class TestTelemetry(unittest.TestCase):

    def test_overheating_injection(self):
        telemetry = {
            "temperature": 30,
            "battery": 90,
            "solar_output": 70,
            "signal_strenght": 80
        }

        result = inject_fault(telemetry, "OVERHEATING")

        self.assertEqual(result["temperature"], 47.0)
        self.assertEqual(telemetry["temperature"], 30)

    def test_low_battery_injection(self):
        telemetry = {
            "temperature": 30,
            "battery": 90,
            "solar_output": 70,
            "signal_strength": 80
        }

        result = inject_fault(telemetry, "LOW_BATTERY")

        self.assertEqual(result["battery"], 20.0)

    def test_weak_signal_injection(self):
        telemetry = {
                "temperature": 30,
                "battery": 90,
                "solar_output": 70,
                "signal_strength": 80
            } 

        result = inject_fault(telemetry, "WEAK_SIGNAL")

        self.assertEqual(result["signal_strength"], 10.0)

    def test_unknown_fault_type(self):
        telemetry = {"temperature": 30}

        with self.assertRaises(ValueError):
            inject_fault(telemetry, "UNKNOWN_FAULT")


