import unittest
from src.satellite import Satellite


class TestSatellite(unittest.TestCase):

    def setUp(self):
        self.satellite = Satellite("SAT-001")

    def test_initial_state(self):
        self.assertEqual(self.satellite.satellite_id, "SAT-001")
        self.assertIsNone(self.satellite.temperature)
        self.assertIsNone(self.satellite.battery)
        self.assertIsNone(self.satellite.solar_output)
        self.assertIsNone(self.satellite.signal_strength)
        self.assertEqual(self.satellite.status, "UNKNOWN")

    def test_update_telemetry(self):
        self.satellite.update_telemetry(
            temperature = 30,
            battery=85,
            solar_output=70,
            signal_strength=90
        )

        self.assertEqual(self.satellite.temperature, 30)
        self.assertEqual(self.satellite.battery, 85)
        self.assertEqual(self.satellite.solar_output, 70)
        self.assertEqual(self.satellite.signal_strength, 90)

    def test_reject_invalid_data_type(self):
        valid_data = {
            "temperature": 30,
            "battery": 85,
            "solar_output": 70,
            "signal_strength": 90
        }

        for field in valid_data:
            for invalid_value in ("invalid", True):
                with self.subTest(field=field, value=invalid_value):
                    telemetry = valid_data.copy()
                    telemetry[field] = invalid_value

                    with self.assertRaises(TypeError):
                        self.satellite.update_telemetry(**telemetry)

    def test_reject_out_of_range_values(self):
        invalid_cases = [
            ("temperature", -101),
            ("temperature", 151),
            ("battery", -1),
            ("battery", 101),
            ("solar_output", -1),
            ("solar_output", 101),
            ("signal_strength", -1),
            ("signal_strength", 101)
        ]

        valid_data = {
            "temperature": 30,
            "battery": 85,
            "solar_output": 70,
            "signal_strength": 90
        }

        for field, invalid_value in invalid_cases:
            with self.subTest(field=field, value=invalid_value):
                telemetry = valid_data.copy()
                telemetry[field] = invalid_value

            with self.assertRaises(ValueError):
                self.satellite.update_telemetry(**telemetry)

    def test_accept_boundary_values(self):
        self.satellite.update_telemetry(
            temperature = -100,
            battery = 100,
            solar_output = 0,
            signal_strength=0
        )

        self.assertEqual(self.satellite.temperature, -100)
        self.assertEqual(self.satellite.battery, 100)
        self.assertEqual(self.satellite.solar_output, 0)
        self.assertEqual(self.satellite.signal_strength, 0)


if __name__ == "__main__":
    unittest.main()
