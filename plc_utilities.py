from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ConnectionException
from dotenv import dotenv_values
import time
import struct


class PlcUtilities:

    def set_up(self, credenciales_plc):
        self.credenciales = dotenv_values(credenciales_plc)
        self.plc_ip = self.credenciales["IP"]
        self.plc_port = self.credenciales["PUERTO"]
        direccion_modbus_anomaly = self.credenciales["DIRECCION_MODBUS"]
        return direccion_modbus_anomaly

    def conect_plc(self):
        self.client = ModbusTcpClient(
            self.plc_ip, port=self.plc_port, source_address=None
        )
        self.client.connect()
        return self.client

    def write_coil_plc(self, entrada_plc, direccion_modbus_anomaly):
        if entrada_plc == 1:
            self.client.write_coil(direccion_modbus_anomaly, 0)
        else:
            self.client.write_coil(
                direccion_modbus_anomaly, 1
            )  # Activa el regsitro cuando no hay anomalia

    def read_holding_registers_plc(self, direccion_modbus_anomaly):
        self.resultado1 = self.client.read_holding_registers(
            direccion_modbus_anomaly, 2
        )  # MARCAS M
        self.raw_values = self.resultado1.registers
        self.combined_value = (self.raw_values[0] << 16) | self.raw_values[1]
        self.valor = struct.unpack(">f", struct.pack(">I", self.combined_value))[0]
        print("Float value:", self.valor)
        self.valor = self.resultado1.registers[:]
        print(self.valor)

    def read_coil_plc(self, direccion_modbus_anomaly):
        self.resultado = self.client.read_coils(direccion_modbus_anomaly, 1)
        self.valor_actual = self.resultado.bits[0]
        return self.valor_actual

        # self.resultado1 = self.client.read_holding_registers(
        #     direccion_modbus_anomaly, 2
        # )  # MARCAS M
        # self.raw_values = self.resultado1.registers
        # self.combined_value = (self.raw_values[0] << 16) | self.raw_values[1]
        # self.valor = struct.unpack(">f", struct.pack(">I", self.combined_value))[0]
        # # print("Float value:", self.valor)
        # self.valor = self.resultado1.registers[:]
        # # print(self.valor)
        # return self.valor
