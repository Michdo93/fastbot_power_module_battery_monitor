def lipo_3s_voltage_to_percentage(voltage: float) -> float:

    voltage_points = [
        (12.60, 1.00),
        (12.45, 0.90),
        (12.30, 0.80),
        (12.15, 0.70),
        (12.00, 0.60),
        (11.85, 0.50),
        (11.70, 0.40),
        (11.55, 0.30),
        (11.40, 0.20),
        (11.25, 0.10),
        (11.10, 0.05),
        (11.00, 0.00),
    ]

    if voltage >= voltage_points[0][0]:
        return 1.0
    if voltage <= voltage_points[-1][0]:
        return 0.0

    for i in range(len(voltage_points) - 1):
        v_high, p_high = voltage_points[i]
        v_low, p_low = voltage_points[i + 1]
        if v_low <= voltage <= v_high:
            ratio = (voltage - v_low) / (v_high - v_low)
            return p_low + ratio * (p_high - p_low)

    return 0.0
