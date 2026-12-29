import json
import zlib


def encode_packet(satellite_id, sequence, telemetry):
    packet = {
        "satellite_id": satellite_id,
        "sequence": sequence,
        "temperature": telemetry["temperature"],
        "battery": telemetry["battery"],
        "solar_output" : telemetry["solar_output"],
        "signal_strength" : telemetry["signal_strength"]
    }

    encoded_packet = json.dumps(packet)

    checksum = zlib.crc32(encoded_packet.encode("utf-8"))
    packet["checksum"] = checksum

    encoded_packet = json.dumps(packet)

    
    return encoded_packet

def decode_packet(encoded_packet):
    try:
        packet = json.loads(encoded_packet)

    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError("Invalid JSON Packet") from error

    if not isinstance(packet,dict):
        raise ValueError("Packet must be a JSON object")

    if "checksum" not in packet:
        raise ValueError("Packet checksum is missing")

    stored_checksum = packet.pop("checksum")

    if isinstance(stored_checksum, bool) or not isinstance(stored_checksum, int):
        raise ValueError("Invalid checksum data type")

    encoded_data = json.dumps(packet)
    calculated_checksum = zlib.crc32(encoded_data.encode("utf-8"))

    if stored_checksum != calculated_checksum:
        raise ValueError("Packet checksum mismatch")

    return packet