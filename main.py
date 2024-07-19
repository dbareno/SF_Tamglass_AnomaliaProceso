from execute_models import ExecuteModels
from logic_anomaly import LogicAnomaly
from utilities.plc_utilities import PlcUtilities
from utilities.sql_utilities import SqlUtilities
from utilities.mongo_connector import MongoConnector, logging
import json
import sys

query = "SELECT TOP 1 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
receta_actual = SqlUtilities.get_database(query).iloc[0][0]
if receta_actual == 'PARO CURTO':
    print("El Tamglass está en PARO CURTO")
    sys.exit()    

self = ExecuteModels()
ExecuteModels.set_up(self)
entrada_plc, prediction_concat = ExecuteModels.execute_model(self)

 # Modificar registro PLC
try:
     credenciales_plc = r"data_loader/credenciales_testigo.env"
     self = PlcUtilities()
     direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
     client = PlcUtilities.conect_plc(self)
     if entrada_plc == 1:
         PlcUtilities.write_coil_plc_false(self,int(direccion_modbus_anomaly))
     else:
         PlcUtilities.write_coil_plc_true(self, int(direccion_modbus_anomaly))

     registro_coil_plc = PlcUtilities.read_coil_plc(self, int(direccion_modbus_anomaly))
     print(
         f"El registro de la direccion modbus: {direccion_modbus_anomaly} es {registro_coil_plc} (true es no anomalia, false es anomalia)"
     )
except Exception as e:
     logging.error(
         f"Se ha detectado el siguiente problema en la escritura del registro en PLC: {e}",
         exc_info=True,
     )


# Enviar Seguimiento falsos Positivos

try:
    mongos, dato, variable, setpoint, tipo, resultado = (
        LogicAnomaly.send_email_tg_anomaly(
            entrada_plc, prediction_concat, variable={}, dato={}, setpoint={}, i=0
        )
    )
except Exception as e:
    logging.error(
        f"Se ha detectado el siguiente problema en send_email_tg_anomaly: {e}",
        exc_info=True,
    )

if mongos == 1:
    try:
        query = "SELECT TOP 1 TIEMPO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
        time_mongos = SqlUtilities.get_database(query).iloc[0][0]
        
        with open("data_loader/credentials_mongos.json", "r") as file:
            credentials = json.load(file)
        self = MongoConnector(credentials)
        for clave_variable, clave_dato, clave_setpoint, elemento in zip(
            variable.keys(), dato.keys(), setpoint.keys(), resultado
        ):
            dato_mongos = dato[clave_dato]
            dato_mongos = dato_mongos.item()
            setpoint_mongos = setpoint[clave_setpoint]
            setpoint_mongos = setpoint_mongos.item()
            variable_mongos = variable[clave_variable]
            descripcion = f"Se ha detectado una diferencia de temperatura de {elemento}°C"
            if elemento < 5:
                tipo_mongos='Falso Positivo'
            else: 
                tipo_mongos='Verdadero Positivo'
            print(dato_mongos)
            print(variable_mongos)
            dict = {
                "Inicio del ciclo": time_mongos,
                "Ubicación": variable_mongos,
                "Temperatura real": dato_mongos,
                "Temperatura SetPoint": setpoint_mongos,
                "Tipo": tipo_mongos,
                "Descripción": descripcion,
                'Nombre Receta':receta_actual
            }
            MongoConnector.insert_single_document(self, dict)
    except Exception as e:
        logging.error(
            f"Se ha detectado el siguiente problema en MongoDB: {e}", exc_info=True
        )
        db = MongoConnector.get_database(self, "SmartFactory")
        collection = MongoConnector.get_collection(self, "AlertasTamglass", db)
        doc_filter = {"Tipo" : "Verdadero Positivo"}
        last_document = MongoConnector.get_last_document(self, doc_filter)
        last_sql = SqlUtilities.get_database("SELECT TOP 1 _id FROM SF_Alertas_Temperatur>_Tamglass ORDER BY Inicio del ciclo DESC")
        if last_document["_id"] == last_sql["_id"]:
            print("No hay nuevo id")
        else: 
            SqlUtilities.get_database("""f"I N S E R T INTO SF_ALERTAS_TEMPERATURA_TAMGLASS (Inicio del ciclo, Ubicación, Temperatura real, Temperatura SetPoint, Descripción, Nombre Receta) VALUES ({time_mongos}, {variable_mongos},
                                      {dato_mongos}, {setpoint_mongos}. {tipo_mongos}. {descripcion}, {receta_actual})"""
                                      )
