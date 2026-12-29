import unittest
import json
import zlib
from src.packet import encode_packet, decode_packet


class TestPacketEncoder(unittest.TestCase):
    def test_encode_packet(self):
        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
        }
        result = encode_packet("SAT-001", 1, telemetry)
        result_dict = json.loads(result)


        self.assertEqual(result_dict["satellite_id"], "SAT-001")
        self.assertEqual(result_dict["sequence"], 1)
        self.assertEqual(result_dict["temperature"], telemetry["temperature"])
        self.assertEqual(result_dict["battery"], telemetry["battery"])
        self.assertEqual(result_dict["solar_output"], telemetry["solar_output"])
        self.assertEqual(result_dict["signal_strength"], telemetry["signal_strength"])
        self.assertIn("checksum", result_dict)

    def test_packet_checksum(self):
        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
        }
        result = encode_packet("SAT-001", 1, telemetry)
        result_dict = json.loads(result)

        stored_checksum = result_dict["checksum"]
        packet_without_checksum = result_dict.copy()
        packet_without_checksum.pop("checksum")

        encoded_data = json.dumps(packet_without_checksum)
        calculated_checksum = zlib.crc32(encoded_data.encode("utf-8"))

        self.assertEqual(stored_checksum, calculated_checksum)



    def test_decode_packet(self):
        telemetry = {
            "temperature" :28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
        }

        encoded_packet = encode_packet("SAT-001", 1, telemetry)
        decoded_packet = decode_packet(encoded_packet)
        self.assertEqual(decoded_packet["satellite_id"], "SAT-001")
        self.assertEqual(decoded_packet["sequence"], 1)
        self.assertEqual(decoded_packet["temperature"], telemetry["temperature"])
        self.assertEqual(decoded_packet["battery"], telemetry["battery"])
        self.assertEqual(decoded_packet["solar_output"], telemetry["solar_output"])
        self.assertEqual(decoded_packet["signal_strength"], telemetry["signal_strength"])

    def test_corrupted_packet(self):
        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
        }

        encoded_packet = encode_packet("SAT-001", 1, telemetry)
        packet_dict = json.loads(encoded_packet)
        packet_dict["battery"] = 15.2
        corrupted_packet = json.dumps(packet_dict)
        with self.assertRaises(ValueError):
            decode_packet(corrupted_packet)


if __name__ == "__main__":
    unittest.main()

