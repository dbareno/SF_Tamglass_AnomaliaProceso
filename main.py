from execute_models import ExecuteModels
from logic_anomaly import LogicAnomaly
from plc_utilities import PlcUtilities
from sql_utilities import SqlUtilities
from mongo_connector import MongoConnector, logging


self = ExecuteModels()
ExecuteModels.set_up(self)
entrada_plc, prediction_concat = ExecuteModels.execute_model(self)

# # Modificar registro PLC
# try:
#     credenciales_plc = r"data_loader/credenciales_plc.env"
#     self = PlcUtilities()
#     direccion_modbus_anomaly = int(PlcUtilities.set_up(self, credenciales_plc))
#     client = PlcUtilities.conect_plc(self)
#     if entrada_plc == 1:
#         PlcUtilities.write_coil_plc_false(self, direccion_modbus_anomaly)
#     else: 
#         PlcUtilities.write_coil_plc_true(self, direccion_modbus_anomaly)
    
#     registro_coil_plc = PlcUtilities.read_coil_plc(self, direccion_modbus_anomaly)
#     print(
#         f"El registro de la direccion modbus: {direccion_modbus_anomaly} es {registro_coil_plc} (true es no anomalia, false es anomalia)"
#     )
# except Exception as e:
#     logging.error(
#         f"Se ha detectado el siguiente problema en la escritura del registro en PLC: {e}",
#         exc_info=True,
#     )


# Enviar Seguimiento falsos Positivos

try:
    anomalia_mongos, dato, variable = LogicAnomaly.send_email_tg_anomaly(
        entrada_plc, prediction_concat, variable={}, dato={}, setpoint={}, i=0
    )
except Exception as e:
    logging.error(
        f"Se ha detectado el siguiente problema en send_email_tg_anomaly: {e}",
        exc_info=True,
    )


if anomalia_mongos == 1:
    try:
        query = (
            "SELECT TOP 4 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
        )
        time = SqlUtilities.get_database(query).iloc[0][0]
        dict = {"timestamp": time, "dato": dato, "ubicación": variable}
        #self=MongoConnector() #en parametros añadir credenctials, revisar el mongo conneLctor para modificar inits de clases
        #MongoConnector.insert_single_document(self, dict, collection=None)
    except Exception as e:
        logging.error(
            f"Se ha detectado el siguiente problema en MongoDB: {e}", exc_info=True
        )
else:
    print("Funcionamiento normal")


