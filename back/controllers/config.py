# =========================
# PLC (TMC3) Modbus TCP 설정
# =========================

PLC_CONFIG = {
    "ip": "192.168.1.245",
    "port": 502,
    "unit_id": 1,
    "timeout": 3
}

# =========================
# Coil Registers (Read:01 / Write:05)
# 제어 명령용
# =========================

COILS = {
    "stop":          {"address": 0},
    "reset":         {"address": 1},
    "motor_start":   {"address": 3},
    "mode_toggle":   {"address": 4},
    "yaw_cw":        {"address": 5},
    "yaw_ccw":       {"address": 6},
    "restart_ctrl":  {"address": 13}
}

# ⚠️ 주의
# Coil은 1을 Write 한 뒤 반드시 0으로 복귀시켜야 함

# =========================
# Input Registers (Read:04)
# 계측 데이터
# =========================

INPUT_REGISTERS = {
    # Voltage
    "voltage_r": {"address": 0, "type": "uint16", "scale": 10, "unit": "V"},
    "voltage_s": {"address": 1, "type": "uint16", "scale": 10, "unit": "V"},
    "voltage_t": {"address": 2, "type": "uint16", "scale": 10, "unit": "V"},

    # Current
    "current_r": {"address": 3, "type": "uint16", "scale": 10, "unit": "A"},
    "current_s": {"address": 4, "type": "uint16", "scale": 10, "unit": "A"},
    "current_t": {"address": 5, "type": "uint16", "scale": 10, "unit": "A"},

    # Power / Energy
    "power": {"address": 13, "type": "int16", "scale": 10, "unit": "kW"},
    "energy_total_hi": {"address": 25, "type": "int16", "scale": 10},
    "energy_total_lo": {"address": 26, "type": "uint16", "scale": 10, "unit": "kWh"},

    # RPM / Wind
    "generator_rpm": {"address": 38, "type": "uint16", "scale": 10, "unit": "RPM"},
    "rotor_rpm":     {"address": 39, "type": "uint16", "scale": 10, "unit": "RPM"},
    "wind_speed":    {"address": 40, "type": "uint16", "scale": 10, "unit": "m/s"},

    # Temperature
    "generator_temp": {"address": 48, "type": "int16", "scale": 10, "unit": "°C"},
    "gearbox_temp":   {"address": 49, "type": "int16", "scale": 10, "unit": "°C"},
    "ambient_temp":   {"address": 50, "type": "int16", "scale": 10, "unit": "°C"},

    # Digital / Status
    "digital_input_0": {"address": 60, "type": "uint16"},
    "digital_input_1": {"address": 61, "type": "uint16"},
    "relay_output_0":  {"address": 62, "type": "uint16"},

    "mode":  {"address": 87, "type": "uint16"},
    "state": {"address": 88, "type": "uint16"},
    "error": {"address": 89, "type": "uint16"}
}

# =========================
# MongoDB 설정
# =========================

MONGO_CONFIG = {
    "uri": "mongodb://localhost:27017",
    "db_name": "wind_monitoring",
    "collection": "plc_measurements"
}
