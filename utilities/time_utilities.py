import datetime
import time
from utilities.sql_utilities import SqlUtilities
from utilities.plc_utilities import PlcUtilities


class TimeUtilities:

    def diferencia_tiempo(self):
        query = "SELECT TOP 1 TIEMPO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
        time_mongos = SqlUtilities.get_database(query).iloc[0][0]
        tiempo_actual = time.time()
        fecha_hora_local = datetime.datetime.fromtimestamp(tiempo_actual)
        diferencia = fecha_hora_local - time_mongos
        if diferencia.total_seconds() < 120:
            credenciales_plc = r"data_loader/credenciales_plc.env"
            self = PlcUtilities()
            direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
            client = PlcUtilities.conect_plc(self)
            PlcUtilities.write_coil_plc_false(self, int(direccion_modbus_anomaly))

