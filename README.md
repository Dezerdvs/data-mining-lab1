# FleetTrack Pro — Vehicle Fuel Telemetry & Anomaly Detection

![CI](https://github.com/Dezerdvs/data-mining-lab1/actions/workflows/ci.yml/badge.svg)

A minimal simulation of an IoT fleet-tracking pipeline: a vehicle sensor emits telemetry (speed, fuel level) as JSON, and a "server" processes each reading to detect a likely fuel theft/leak event.

## What it does

- `VehicleIoTDevice` simulates a truck's onboard sensor: it reports speed and fuel level every tick, with fuel dropping normally most of the time but occasionally dropping sharply (simulating a leak or theft)
- `server_process_data()` plays the role of a backend ingestion service: it parses the incoming JSON payload and raises an alert if fuel dropped more than 5 liters between two readings
- The demo run streams 5 telemetry events for one truck (`TRUCK-AA1234`), printing each reading and any triggered alerts

## Tech stack

Pure Python (`json`, `random`, `datetime`) — no external dependencies.

## Running

```bash
python P1.py
```

## Why it matters

This is a compact example of an **IoT data pipeline pattern**: device → JSON payload → server-side processing → rule-based anomaly detection — the same shape used in real fleet-management and asset-monitoring systems, just simplified for a data-mining/IoT coursework assignment.
