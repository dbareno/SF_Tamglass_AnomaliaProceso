from execute_models import ExecuteModels
from logic_anomaly import LogicAnomaly
from plc_utilities import PlcUtilities
from sql_utilities import SqlUtilities
from mongo_connector import MongoConnector, logging


self = ExecuteModels()
ExecuteModels.set_up(self)
entrada_plc, prediction_concat = ExecuteModels.execute_model(self)


# Enviar Seguimiento falsos Positivos
try:
    LogicAnomaly.send_email_tg_anomaly(
        entrada_plc, prediction_concat, variable={}, dato={}, setpoint={}, i=0
    )
except Exception as e:
    logging.error(
        f"Se ha detectado el siguiente problema en send_email_tg_anomaly: {e}",
        exc_info=True,
    )

# Modificar registro PLC
try:
    credenciales_plc = r"data_loader/credenciales_plc.env"
    direccion_modbus_anomaly = PlcUtilities.set_up(self=PlcUtilities())
    client = PlcUtilities.conect_plc(credenciales_plc)
    PlcUtilities.write_plc(client, int(direccion_modbus_anomaly))
except Exception as e:
    logging.error(
        f"Se ha detectado el siguiente problema en la escritura del registro en PLC: {e}",
        exc_info=True,
    )

# Cargar Mongos
anomalia_mongos, dato, variable = LogicAnomaly.send_email_tg_anomaly(
    entrada_plc, prediction_concat, variable={}, dato={}, setpoint={}, i=0
)
if anomalia_mongos == 1:
    try:
        query = (
            "SELECT TOP 4 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
        )
        time = SqlUtilities.get_database(query).iloc[0][0]
        dict = {"timestamp": time, "dato": dato, "ubicación": variable}
        MongoConnector.insert_single_document(dict, collection=None)
    except Exception as e:
        logging.error(
            f"Se ha detectado el siguiente problema en MongoDB: {e}", exc_info=True
        )
else:
    print("Funcionamiento normal")
