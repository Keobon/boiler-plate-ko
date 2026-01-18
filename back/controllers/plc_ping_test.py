from pymodbus.client import ModbusTcpClient

# ======================
# PLC 설정
# ======================
PLC_IP = "192.168.1.245"   # 네 PLC IP
PLC_PORT = 502
UNIT_ID = 1

print("▶ 스크립트 시작")

client = ModbusTcpClient(
    host=PLC_IP,
    port=PLC_PORT,
    timeout=3
)

print("▶ PLC 연결 시도 중...")

if not client.connect():
    print("❌ PLC 연결 실패")
    exit()

print("✅ PLC 연결 성공")

# Input Register 0번 하나 읽기 (Voltage R)
result = client.read_input_registers(
    address=0,
    count=1,
    unit=UNIT_ID
)

if result.isError():
    print("❌ 레지스터 읽기 실패:", result)
else:
    raw = result.registers[0]
    print("📊 RAW 값:", raw)
    print("📊 실제 값:", raw / 10)

client.close()
print("▶ PLC 연결 종료")
