def evaluate_satellite_health(satellite):
    status = "HEALTHY"
    alerts = []
    fault_events = []

    # Temperature monitoring
    if satellite.temperature >= 45:
        status = "CRITICAL"
        alerts.append(
            f"[CRITICAL] {satellite.satellite_id}: "
            f"Temperature has reached a critical level: "
            f"{satellite.temperature}°C"
        )
        fault_events.append("OVERHEATING")

    elif satellite.temperature > 40:
        status = "WARNING"
        alerts.append(
            f"[WARNING] {satellite.satellite_id}: "
            f"Temperature is high: {satellite.temperature}°C"
        )

    #Battery Monitoring
    if satellite.battery < 30:
        status = "CRITICAL"
        alerts.append(
            f"[CRITICAL] {satellite.satellite_id}: "
            f"Battery is low: {satellite.battery}%"
        )
        fault_events.append("LOW_BATTERY")

    satellite.status = status

    return {
        "status": status,
        "alerts": alerts,
        "fault_events": fault_events
    }
