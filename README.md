# Simple Satellite — Satellite Telemetry & Fault Monitoring Simulator

This is my first Python based Main Project to demonstrate my python skills  and so i have made  a  satellite telemetry simulation system designed to explore software engineering concepts used in aerospace and embedded systems.

Simple Satellite simulates three satellites transmitting telemetry to a ground station that detects corrupted, missing, duplicate and out-of-order packets.

Built entirely in Python, this project explores software engineering concepts relevant to aerospace and embedded systems, including telemetry processing, packet validation, data integrity, fault monitoring and communication logging.

## Features

- **Satellite simulation:** Simulates three independent satellites with temperature, battery, solar output and signal strength readings.
- **Telemetry generation:** Generates evolving telemetry readings across simulation cycles.
- **Health monitoring:** Detects overheating and low-battery conditions.
- **Fault injection:** Simulates overheating, low battery and weak signal scenarios.
- **Fault management:** Registers, tracks and resolves active satellite faults.
- **Packet communication:** Encodes telemetry into JSON packets and simulates transmission to a ground station.
- **Data integrity:** Uses CRC32 checksums to detect accidental packet corruption.
- **Ground station validation:** Checks packet structure, data types, telemetry ranges and sequence numbers.
- **Communication monitoring:** Detects duplicate, out-of-order and missing packets.
- **Persistent logging:** Records telemetry in CSV format and communication events in a timestamped log.
- **Unit testing:** Includes 46 passing unit tests.

## Project Architecture

```text
simple-satellite/
├── data/
│   └── telemetry/
├── docs/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── satellite.py
│   ├── telemetry.py
│   ├── monitoring.py
│   ├── fault_manager.py
│   ├── packet.py
│   ├── ground_station.py
│   └── logger.py
├── tests/
│   ├── test_fault_manager.py
│   ├── test_ground_station.py
│   ├── test_logger.py
│   ├── test_monitoring.py
│   ├── test_packet.py
│   ├── test_satellite.py
│   └── test_telemetry.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- No external Python packages required

## Installation

Clone the repository:

```bash
git clone https://github.com/zakir-ahmed0/simple-satellite.git
cd simple-satellite
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

## Run the Simulation

```bash
python -m src.main
```

The simulation runs five cycles across three satellites.

During cycle two, one packet is corrupted. 
During cycle three, satellite faults are injected. 
During cycle four, normal telemetry is restored.

## Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

**Latest test result:** 46 tests passed.

## Generated Data

The simulation generates:

- `data/telemetry/telemetry.csv` — satellite telemetry readings and health status.
- `data/telemetry/communication.log` — timestamped packet reception and rejection events.

These runtime files are excluded from Git.

## Current Limitations

- This is a software simulation, not a real satellite communication system.
- Telemetry values are simulated rather than obtained from physical hardware.
- CRC32 detects accidental corruption but does not provide cryptographic security.
- Weak-signal injection is demonstrated, but weak signal is not currently included in health-status evaluation.
- No real radio, satellite hardware or ground-station connection is implemented.

## Technologies

- Python
- Object-oriented programming
- JSON
- CSV
- CRC32
- Unit testing
- Git and GitHub

## Project Goal

This project is part of my journey towards embedded software engineering, with a particular interest in aerospace and satellite systems. This is purely written in python cause i wanted one big project for my python proficiency

It provides a foundation for exploring lower-level programming, embedded C, hardware interfaces, communication protocols and real-time systems.

---

**Status:** Completed initial simulation and unit-testing implementation.

**PS** : In Future i would love to develop a small and cute interface displaying satellites in a small space-y themed home 🚀 :) 

Thank you For Reading!!