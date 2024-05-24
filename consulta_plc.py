from utilities.plc_utilities import PlcUtilities

credenciales_plc = r"data_loader/credenciales_plc.env"
self = PlcUtilities()
direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
client = PlcUtilities.conect_plc(self)
registro_coil_plc = PlcUtilities.read_coil_plc(
    self, int(direccion_modbus_anomaly)
)

print(registro_coil_plc)