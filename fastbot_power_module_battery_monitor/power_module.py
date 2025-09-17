def voltage_divider(vin: float, r1_kohm: float, r2_kohm: float) -> float:
    return vin * (r2_kohm / (r1_kohm + r2_kohm))

def voltage_input(vout: float, r1_kohm: float, r2_kohm: float) -> float:
    return vout * (1 + r1_kohm / r2_kohm)

def voltage_to_current(vout: float, r_shunt_ohms: float = 0.030, gain: int = 50) -> float:
    return vout / (r_shunt_ohms * gain)
