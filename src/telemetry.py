import random

def clamp(value, low, high):
    return max(low, min(value, high))


def generate_telemetry(satellite):
    #fist simulation cycles
    if satellite.temperature is None:
        temperature = random.uniform(25, 35)
        battery = random.uniform(70, 100)
        solar_output = random.uniform(30, 90)
        signal_strength = random.uniform(60, 100)
    else:
        #start from previous readings add a small change then clamp
        temperature = clamp(
            satellite.temperature + random.uniform(-1.5, 1.5), 20, 48
        )

        solar_output = clamp(
            satellite.solar_output + random.uniform(-15, 15), 0, 100
        )

        signal_strength = clamp(
            satellite.signal_strength + random.uniform(-5, 5), 40, 100
        )

        battery_change = (solar_output / 100 * 0.5) - 0.4
        battery = clamp(
            satellite.battery + battery_change, 0, 100
        )


    return {
        "temperature" : round(temperature , 1),
        "battery" : round(battery , 1),
        "solar_output" : round(solar_output , 1),
        "signal_strength" : round(signal_strength, 1)
    }