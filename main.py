from execute_models import entrada_plc, prediction_concat
from logic_anomaly import LogicAnomaly
from plc_utilities import PlcUtilities
from sql_utilities import SqlUtilities
from mongo_connector import MongoConnector, logging
import pandas as pd 


#Credeciales_PLC
credenciales_plc = r'data_loader/credenciales_plc.env'

#conexión PLC
client, direccion_modbus_anomaly = PlcUtilities.conect_plc(credenciales_plc)
#Enviar Seguimiento falsos Positivos
LogicAnomaly.send_email_tg_anomaly(entrada_plc, prediction_concat,variable={},dato={},setpoint={}, i=0)
"""
#Modificar registro PLC
PlcUtilities.write_plc(client, direccion_modbus_anomaly)
"""
#Cargar Mongos
anomalia_mongos, dato, variable=LogicAnomaly.send_email_tg_anomaly(entrada_plc, prediction_concat,variable={},dato={},setpoint={}, i=0)
if anomalia_mongos == 1:
    try:
        query='SELECT TOP 4 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC'
        time=SqlUtilities.get_database(query).iloc[0][0]
        dict={"timestamp":time,
             "dato":dato,
             "ubicación": variable}
        MongoConnector.insert_single_document(self, dict, collection=None)
    except Exception as e:
            logging.error(
                f"Se ha detectado el siguiente problema en MongoDB: {e}", exc_info=True
            )    
else:
    print("Funcionamiento normal")