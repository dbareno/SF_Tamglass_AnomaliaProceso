from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ConnectionException
from execute_models import ExecuteModels
from dotenv import dotenv_values
import time
import struct


class PlcUtilities:

    def set_up(self, credenciales_plc):
        self.credenciales = dotenv_values(credenciales_plc)
        self.plc_ip = self.credenciales["IP"]
        self.plc_port = self.credenciales["PUERTO"]
        self.direccion_modbus_anomaly = self.credenciales["DIRECCION_MODBUS"]
        return self.direccion_modbus_anomaly

    def conect_plc(self):
        self.client = ModbusTcpClient(
            self.plc_ip, port=self.plc_port, source_address=None
        )
        self.client.connect()
        return self.client

    def write_plc(self):
        self.entrada_plc, self.prediction_concat = ExecuteModels.execute_model()
        if self.entrada_plc == 1:
            self.client.write_coil(
                self.direccion_modbus_anomaly, 0
            )  # Registro M tipo contact (no necesariamente solo coils)
        else:
            self.client.write_coil(
                self.direccion_modbus_anomaly, 1
            )  # Activa el regsitro cuando no hay anomalia

        # resultado1 = client.read_holding_registers(4141, 2) # MARCAS M
        # raw_values = resultado1.registers
        # combined_value = (raw_values[0] << 16) | raw_values[1]
        # valor = struct.unpack('>f', struct.pack('>I', combined_value))[0]

        # print("Float value:", valor)
        # valor = resultado1.registers[:]
        # print(valor)
