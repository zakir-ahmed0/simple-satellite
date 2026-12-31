import json
from src.satellite import Satellite
from src.monitoring import evaluate_satellite_health
from src.telemetry import generate_telemetry, inject_fault
from src.fault_manager import FaultManager
from src.packet import encode_packet
from src.ground_station import GroundStation
from src.logger import SatelliteLogger



satellite_1 = Satellite("SAT-001")
satellite_2 = Satellite("SAT-002")
satellite_3 = Satellite("SAT-003")


satellites = [satellite_1, satellite_2, satellite_3]


fault_manager = FaultManager()
ground_station = GroundStation()
satellite_logger = SatelliteLogger()

fault_schedule = {
    "SAT-001": "OVERHEATING",
    "SAT-002": "LOW_BATTERY",
    "SAT-003": "WEAK_SIGNAL"
}


sequence_numbers = {
    satellite.satellite_id: 0
    for satellite in satellites
}


for cycle in range(1, 6):

    print(f"\n{'=' * 45}")
    print(f"SIMULATION CYCLE: {cycle}")
    print(f"{'=' * 45}")

    for satellite in satellites:
        telemetry_data = generate_telemetry(satellite)

        if cycle == 3:
            fault_type = fault_schedule[satellite.satellite_id]
            telemetry_data = inject_fault(telemetry_data, fault_type)

            print(f"FAULT INJECTED: {fault_type}")

        if cycle == 4:
            if satellite.satellite_id == "SAT-001":
                telemetry_data["temperature"] = 35.0
            elif satellite.satellite_id == "SAT-002":
                telemetry_data["battery"] = 70.0

            elif satellite.satellite_id == "SAT-003":
                telemetry_data["signal_strength"] = 80.0

            print("FAULT RECOVERY: Normal telemetry restored")

        
        satellite.update_telemetry(**telemetry_data)

        sequence_numbers[satellite.satellite_id] += 1

        encoded_packet = encode_packet(
            satellite.satellite_id,
            sequence_numbers[satellite.satellite_id],
            telemetry_data
        )

        packet_to_send = encoded_packet

        if cycle == 2 and satellite.satellite_id == "SAT-003":
            corrupted_packet = json.loads(encoded_packet)

            corrupted_packet["battery"] = 12.3

            packet_to_send = json.dumps(corrupted_packet)

            print(
                f"COMMUNICATION FAULT: Corrupted packet from "
                f"{satellite.satellite_id}"
            )

        received = ground_station.receive_packet(packet_to_send)

        if received:
            print("Ground Station: Packet accepted")
        else:
            print("Ground Station: Packet rejected")

        if received:
            satellite_logger.log_communication(
                f"Packet received: {satellite.satellite_id}, "
                f"Sequence: {sequence_numbers[satellite.satellite_id]}" 
            )
        else:
           satellite_logger.log_communication(
                f"Packet rejected: {satellite.satellite_id}, "
                f"Sequence: {sequence_numbers[satellite.satellite_id]}"
        )

        

        health_report = evaluate_satellite_health(satellite)


        if received:

            satellite_logger.log_telemetry(satellite, cycle)

        fault_definitions = {
            "LOW_BATTERY": (
                "CRITICAL",
                "Battery level below 30%"
            ),
            "OVERHEATING": (
                "CRITICAL",
                "Temperature reached 45°C or above"
            )
        }

        for fault_code, (severity, description) in fault_definitions.items():
            fault_key = (satellite.satellite_id, fault_code)

            if fault_code in health_report["fault_events"]:
                fault_manager.register_fault(
                    satellite.satellite_id,
                    fault_code,
                    severity,
                    description
                )
            elif fault_key in fault_manager.active_faults:
                fault_manager.resolve_fault(*fault_key)


        print(f"\nSatellite ID: {satellite.satellite_id}")
        print(f"Temperature: {satellite.temperature}°C")
        print(f"Battery: {satellite.battery} %")
        print(f"Solar_Output: {satellite.solar_output} W")
        print(f"Signal_Strength: {satellite.signal_strength} %")
        print(f"Status: {health_report['status']}")

        if health_report['alerts']:
            print("Alerts:")
            for alert in health_report["alerts"]:
                print(f"- {alert}")


        if health_report['fault_events']:
            print("Fault Events:")
            for event in health_report["fault_events"]:
                print(f"- {event}")

print("\n========== FAULT MANAGER ==========")

print("Active faults:", len(fault_manager.active_faults))
print("Fault history:", len(fault_manager.fault_history))

for fault in fault_manager.active_faults.values():
    print("\nSatellite:", fault["satellite_id"])
    print("Fault:", fault["fault_code"])
    print("Severity:", fault["severity"])
    print("Status:", fault["status"])
    print("First seen:", fault["first_seen"])
    print("Last seen:", fault["last_seen"])


print("\n=============GROUND STATION ============")

print("Total satellites:", len(ground_station.received_packets))

for satellite_id, packets in ground_station.received_packets.items():
    print(f"{satellite_id}: {len(packets)} packets received")

print("Communication errors:", len(ground_station.communication_errors))

for error in ground_station.communication_errors:
    print("-", error)