from src.packet import decode_packet


class GroundStation:
    def __init__(self):
        self.received_packets = {}
        self.last_sequence = {}
        self.communication_errors = []

    def validate_packet(self, packet):
        required_fields = {
            "satellite_id",
            "sequence",
            "temperature",
            "battery",
            "solar_output",
            "signal_strength"
        }

        if not isinstance(packet,dict):
            raise ValueError("Packet must be a dictionary")

        if not required_fields.issubset(packet):
            raise ValueError("Packet is missing required fields")

        unexpected_fields = set(packet) - required_fields

        if unexpected_fields:
            raise ValueError("Packet contains unexpected fields")

        satellite_id = packet["satellite_id"]
        sequence = packet["sequence"]

        if not isinstance(satellite_id, str) or not satellite_id.strip():
            raise ValueError("Invalid satellite ID")

        if isinstance(sequence,bool) or not isinstance(sequence, int) or sequence <1:
            raise ValueError("Invalid sequence number")

        telemetry_ranges = {
            "temperature": (-100, 150),
            "battery": (0, 100),
            "solar_output": (0, 100),
            "signal_strength": (0,100)
        }

        for field, (minimum, maximum) in telemetry_ranges.items():
            value = packet[field]

            if isinstance(value,bool) or not isinstance(value,(int,float)):
                raise ValueError(f"Invalid data type for {field}")

            if not minimum <= value <= maximum:
                raise ValueError(f"{field} is outside the permitted range")

        return True

    def receive_packet(self, encoded_packet):
        #try attempt to decode the packet and handle any exceptions that may arise
        try:
            packet = decode_packet(encoded_packet)
            self.validate_packet(packet)

        #except catches common packet errors , append() records the error , return False tells us reception failed
        except (ValueError, KeyError, TypeError) as error:
            self.communication_errors.append(str(error))
            return False

        satellite_id = packet["satellite_id"]
        sequence = packet["sequence"]

        if satellite_id in self.last_sequence:
            if sequence <= self.last_sequence[satellite_id]:
                self.communication_errors.append(
                    f"{satellite_id}: Duplicate or out-of-order packet {sequence}"
                )
                return False

        
        if satellite_id in self.last_sequence:
            expected_sequence = self.last_sequence[satellite_id] + 1

            if sequence > expected_sequence:
                missing_count = sequence - expected_sequence

                error_message = (
                    f"{satellite_id}: {missing_count} packet(s) missing "
                    f"before sequence {sequence}"
                )

                self.communication_errors.append(error_message)

        if satellite_id not in self.received_packets:
            self.received_packets[satellite_id] = []

        self.received_packets[satellite_id].append(packet)
        self.last_sequence[satellite_id] = sequence
        return True