# PLC랑 직접 통신하는 파일

from pymodbus.client import ModbusTcpClient
import struct
from config import PLC_CONFIG

class PLCClient:
    def __init__(self):
        self.client = ModbusTcpClient(
            host=PLC_CONFIG["ip"],
            port=PLC_CONFIG["port"]
        )

    def connect(self):
        return self.client.connect()

    def close(self):
        self.client.close()

    def read_int32(self, address, unit_id):
        result = self.client.read_holding_registers(
            address=address,
            count=2,
            unit=unit_id
        )

        if result.isError():
            return None

        regs = result.registers
        return struct.unpack(">i", struct.pack(">HH", regs[0], regs[1]))[0]
