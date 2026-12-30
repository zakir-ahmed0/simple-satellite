import unittest
import json
import zlib
from src.ground_station import GroundStation
from src.packet import encode_packet , decode_packet


class TestGroundStation(unittest.TestCase):
    def test_receive_valid_packet(self):
        station = GroundStation()

        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
        }

        encoded_packet = encode_packet("SAT-001", 1, telemetry)

        result = station.receive_packet(encoded_packet)

        self.assertTrue(result)
        self.assertEqual(len(station.received_packets["SAT-001"]), 1)
        self.assertEqual(station.last_sequence["SAT-001"], 1)

    def test_reject_corrupted_packet(self):
        station = GroundStation()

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

        result = station.receive_packet(corrupted_packet)

        self.assertFalse(result)
        self.assertEqual(len(station.communication_errors), 1)
        self.assertNotIn("SAT-001", station.received_packets)

    def test_multiple_satellites(self):
        station = GroundStation()

        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
        }

        packet_1 = encode_packet("SAT-001", 1 , telemetry)
        packet_2 = encode_packet("SAT-002", 1, telemetry)

        station.receive_packet(packet_1)
        station.receive_packet(packet_2)

        self.assertIn("SAT-001", station.received_packets)
        self.assertIn("SAT-002", station.received_packets)
        self.assertEqual(len(station.received_packets), 2)

    def test_missing_packet_detection(self):
        station = GroundStation()

        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
         }

        packet_1 = encode_packet("SAT-001", 1, telemetry)
        packet_2 = encode_packet("SAT-001", 4, telemetry)

        station.receive_packet(packet_1)
        station.receive_packet(packet_2)

        self.assertIn("2 packet(s) missing", station.communication_errors[0])
        self.assertEqual(len(station.communication_errors), 1)

    def test_duplicate_packet(self):
        station = GroundStation()

        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
         }

        packet = encode_packet("SAT-001", 1 , telemetry)

        station.receive_packet(packet)
        result = station.receive_packet(packet)

        self.assertFalse(result)
        self.assertEqual(len(station.received_packets["SAT-001"]), 1)

    def test_out_of_order_packet(self):
        station = GroundStation()

        telemetry = {
            "temperature": 28.5,
            "battery": 85.2,
            "solar_output": 72.4,
            "signal_strength": 91.0
         }

        packet_1 = encode_packet("SAT-001", 5, telemetry)
        packet_2 = encode_packet("SAT-001", 3, telemetry)

        station.receive_packet(packet_1)
        result = station.receive_packet(packet_2)

        self.assertFalse(result)
        self.assertEqual(station.last_sequence["SAT-001"], 5)


    def test_missing_required_fields(self):
        station = GroundStation()

        packet = {
            "satellite_id": "SAT-001",
            "sequence": 1
        }

        with self.assertRaises(ValueError):
            station.validate_packet(packet)

    def test_invalid_satellite_id(self):
        station = GroundStation()

        packet = {
                "satellite_id": "",
                "sequence": 1,
                "temperature": 25,
                "battery": 90,
                "solar_output": 70,
                "signal_strength": 80
            }

        with self.assertRaises(ValueError):
            station.validate_packet(packet)

    def test_invalid_sequence_number(self):
        station = GroundStation()

        packet = {
                "satellite_id": "SAT-001",
                "sequence": True,
                "temperature": 25,
                "battery": 90,
                "solar_output": 70,
                "signal_strength": 80
            }

        with self.assertRaises(ValueError):
            station.validate_packet(packet)

    def test_invalid_telemetry_value(self):
        station = GroundStation()


        packet = {
                "satellite_id": "SAT-001",
                "sequence": 1,
                "temperature": 25,
                "battery": 150,
                "solar_output": 70,
                "signal_strength": 80
            }

        with self.assertRaises(ValueError):
            station.validate_packet(packet)

    def test_reject_malformed_json(self):
        station = GroundStation()

        malformed_packet = "{this is not valid JSON}"

        result = station.receive_packet(malformed_packet)

        self.assertFalse(result)
        self.assertEqual(len(station.communication_errors), 1)
        self.assertEqual(len(station.received_packets), 0)

    def test_reject_packet_with_missing_fields(self):
        station = GroundStation()

        packet = {
            "satellite_id": "SAT-001",
            "sequence":1
        }

        encoded_packet = json.dumps(packet)

        checksum = zlib.crc32(encoded_packet.encode("utf-8"))
        packet["checksum"] = checksum

        encoded_packet = json.dumps(packet)

        result = station.receive_packet(encoded_packet)

        self.assertFalse(result)
        self.assertEqual(len(station.communication_errors), 1)
        self.assertNotIn("SAT-001", station.received_packets)


    def test_reject_packet_with_invalid_telemetry(self):
        station = GroundStation()


        telemetry = {
                "temperature": 25,
                "battery": 150,
                "solar_output": 70,
                "signal_strength": 80
            }

        encoded_packet = encode_packet("SAT-001", 1 , telemetry)

        #Rebuild the packet with a valid checksum
        packet = json.loads(encoded_packet)
        packet.pop("checksum")

        checksum = zlib.crc32(
            json.dumps(packet).encode("utf-8")

        )

        packet["checksum"] = checksum
        encoded_packet = json.dumps(packet)

        result = station.receive_packet(encoded_packet)

        self.assertFalse(result)
        self.assertEqual(len(station.communication_errors), 1)
        self.assertNotIn("SAT-001", station.received_packets)


    def test_reject_unexpected_fields(self):
        station = GroundStation()

        packet = {
        "satellite_id": "SAT-001",
        "sequence": 1,
        "temperature": 25,
        "battery": 90,
        "solar_output": 70,
        "signal_strength": 80,
        "unknown_data": "unexpected"
        }

        with self.assertRaises(ValueError):
            station.validate_packet(packet)

    def test_missing_checksum(self):
        packet = {
            "satellite_id": "SAT-001",
            "sequence": 1,
            "temperature": 25,
            "battery": 90,
            "solar_output": 70,
            "signal_strength": 80
        }

        encoded_packet = json.dumps(packet)

        with self.assertRaisesRegex(ValueError, "Packet checksum is missing"):
            decode_packet(encoded_packet)

    def test_invalid_checksum_type(self):
        packet = {
            "satellite_id": "SAT-001",
            "sequence": 1,
            "temperature": 25,
            "battery": 90,
            "solar_output": 70,
            "signal_strength": 80,
            "checksum": "not-a-number"
        }

        encoded_packet = json.dumps(packet)

        with self.assertRaises(ValueError):
            decode_packet(encoded_packet)

    def test_reject_json_array(self):
        encoded_packet = json.dumps(["SAT-001", 1, 25])

        with self.assertRaises(ValueError):
            decode_packet(encoded_packet)

    def test_reject_invalid_json(self):
        encoded_packet = "{this is not valid JSON}"

        with self.assertRaises(ValueError):
            decode_packet(encoded_packet)

    def test_missing_first_packet_detection(self):
            station = GroundStation()

            telemetry = {
                "temperature": 28.5,
                "battery": 85.2,
                "solar_output": 72.4,
                "signal_strength": 91.0
            }

            packet_2 = encode_packet("SAT-001", 2, telemetry)
            packet_3 = encode_packet("SAT-001", 3, telemetry)

            result_2 = station.receive_packet(packet_2)
            result_3 = station.receive_packet(packet_3)

            self.assertTrue(result_2)
            self.assertTrue(result_3)

            self.assertEqual(
                station.communication_errors,
                ["SAT-001: 1 packet(s) missing before sequence 2"]
            )

            self.assertEqual(station.last_sequence["SAT-001"], 3)