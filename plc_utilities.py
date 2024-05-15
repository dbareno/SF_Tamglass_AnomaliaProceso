from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ConnectionException
import time
from execute_models import entrada_plc
import struct

class PlcUtilities:
    def conect_plc(plc_ip, plc_port, direccion_modbus_anomaly):
        client = ModbusTcpClient(plc_ip, port=plc_port, source_address=None)
        client.connect()
        return client

    def write_plc(client, direccion_modbus_anomaly):
        if entrada_plc == 1:
            client.write_coil(direccion_modbus_anomaly, 0) #Registro M tipo contact (no necesariamente solo coils)
        else:
            client.write_coil(direccion_modbus_anomaly,1) #Activa el regsitro cuando no hay anomalia

        # resultado1 = client.read_holding_registers(4141, 2) # MARCAS M
        # raw_values = resultado1.registers
        # combined_value = (raw_values[0] << 16) | raw_values[1]
        # valor = struct.unpack('>f', struct.pack('>I', combined_value))[0]
        
        # print("Float value:", valor)
        # valor = resultado1.registers[:]
        # print(valor)
