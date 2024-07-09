from pycaret.anomaly import *
import pandas as pd
from utilities.sql_utilities import SqlUtilities
from utilities.send_email import SendEmail
from utilities.plc_utilities import PlcUtilities
from utilities.time_utilities import TimeUtilities


class LogicAnomaly:
    def ejecutar_modelo(
        receta_modelo,
        ultimo_nombre_receta,
        i,
        data_prediccion_DB,
        df_ultimo_dato_real,
        df_ultimo_dato_set_point,
        prediction_concat,
    ):
        # Seleccion automatica de modelo segun excel de relacion
        modelo_correspondiente = receta_modelo.loc[
            receta_modelo["Hornos_Tamglass_Nombre_Receta"] == ultimo_nombre_receta
        ].iloc[0][i + 1]
        # print(modelo_correspondiente)

        # cargar y ejecutar modelo
        detector_anomalias = load_model(f"modelos_entrenados/{modelo_correspondiente}")
        new_prediction = predict_model(detector_anomalias, data=data_prediccion_DB)

        if (new_prediction["Anomaly"][0] == 0) & (
            abs(df_ultimo_dato_real.iloc[0][i] - df_ultimo_dato_set_point.iloc[0][i])
            < 5
        ):
            new_prediction["Anomaly"][0] = 0
        # elif (new_prediction["Anomaly"][0]==1) & (abs(df_ultimo_dato_real.iloc[0][i]-df_ultimo_dato_set_point.iloc[0][i]) < 4):
        #     new_prediction['Anomaly'][0] = 0
        else:
            new_prediction["Anomaly"][0] = 1
            print(
                f"anomalia en {modelo_correspondiente}"
            )  # if para evitar problemas con el concat de df vacios

        # concatenar en nuevo df el valor de mis anomalías
        prediction_concat = pd.concat([prediction_concat, new_prediction], axis=0)
        prediction_concat = prediction_concat.reset_index(drop=True)
        return prediction_concat

    def salida_anomalia(prediction_concat):
        if 1 in prediction_concat["Anomaly"].values:
            return 1
        else:
            return 0

    def send_email_tg_anomaly(
        entrada_plc, prediction_concat, variable, dato, setpoint, i
    ):
        if entrada_plc == 1:
            mongos=1
            self=TimeUtilities()
            TimeUtilities.diferencia_tiempo(self)
            query = "SELECT TOP 4 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
            ultimo_SQL_id = SqlUtilities.get_database(query)
            if ultimo_SQL_id.iloc[0].equals(ultimo_SQL_id.iloc[3]):
                for i in prediction_concat.index:
                    if prediction_concat.iloc[i][3] == 1:
                        variable[f"Horno Tamglass zona {36+i}"] = (
                            f"Temperatura piso zona {36+i}"
                        )
                        dato[f"TEMPERATURA REAL ZONA {36+i}"] = prediction_concat[
                            f"REAL TEMPERATURE ZONE {36+i}"
                        ][i]
                        setpoint[f"TEMPERATURA SET POINT ZONA {36+i}"] = (
                            prediction_concat[f"RECIPE TEMPERATURE ZONE {36+i}"][i]
                        )
                        query = "SELECT TOP 1 TIEMPO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
                        tiempo = SqlUtilities.get_database(query).iloc[0][0]
                query = "SELECT TOP 1 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
                receta = SqlUtilities.get_database(query).iloc[0][0]
                valores_dato = list(dato.values())
                valores_setpoint = list(setpoint.values())
                resultado = [
                    abs(v1 - v2) for v1, v2 in zip(valores_dato, valores_setpoint)
                ]
                credenciales_plc = r"data_loader/credenciales_plc.env"
                credenciales_testigo = r"data_loader/credenciales_testigo.env"
                self = PlcUtilities()
                direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
                direccion_modbus_testigo= PlcUtilities.set_up(self, credenciales_testigo)
                client = PlcUtilities.conect_plc(self)
                registro_coil_plc = PlcUtilities.read_coil_plc(
                    self, int(direccion_modbus_anomaly)
                )

                if any(valor < 5 for valor in resultado) and registro_coil_plc == 0:
                    mongos = 1
                    tipo = "Falso Positivo"
                    PlcUtilities.write_coil_plc_true(
                        self, int(direccion_modbus_anomaly)
                    )
<<<<<<< HEAD
                    PlcUtilities.write_coil_plc_true(
                        self, int(direccion_modbus_testigo)
                    )
=======
>>>>>>> 77d18b1cd265813e1dce6205de3ca8c629b9f9e6
                    SendEmail.enviar_mail(variable, dato, tiempo, receta, setpoint)
                elif (valor < 5 for valor in resultado) and registro_coil_plc == 1:
                    mongos = 0
                    tipo = "Anomalia ya reportada"
                elif registro_coil_plc == 0:
                    mongos = 1
                    tipo = "Verdadero Positivo"
                    PlcUtilities.write_coil_plc_true(
                        self, int(direccion_modbus_anomaly)
<<<<<<< HEAD
                    )
                    PlcUtilities.write_coil_plc_false(
                        self, int(direccion_modbus_testigo)
=======
>>>>>>> 77d18b1cd265813e1dce6205de3ca8c629b9f9e6
                    )
                elif registro_coil_plc == 1:
                    mongos = 0
                    tipo = "Verdadero Positivo ya reportado"
            else:
                mongos = 0
                tipo = "No se han dado los 3 ciclos de estabilizacion"
                resultado = None
                credenciales_plc = r"data_loader/credenciales_plc.env"
<<<<<<< HEAD
                credenciales_testigo = r"data_loader/credenciales_testigo.env"
                self = PlcUtilities()
                direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
                direccion_modbus_testigo= PlcUtilities.set_up(self, credenciales_testigo)
=======
                self = PlcUtilities()
                direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
>>>>>>> 77d18b1cd265813e1dce6205de3ca8c629b9f9e6
                client = PlcUtilities.conect_plc(self)
                PlcUtilities.write_coil_plc_false(self, int(direccion_modbus_anomaly))
        else:
            mongos = 0
            resultado = None
            tipo = "No hay Anomalia"
            credenciales_plc = r"data_loader/credenciales_plc.env"
            credenciales_testigo = r"data_loader/credenciales_testigo.env"
            self = PlcUtilities()
            direccion_modbus_anomaly = PlcUtilities.set_up(self, credenciales_plc)
            direccion_modbus_testigo= PlcUtilities.set_up(self, credenciales_testigo)
            client = PlcUtilities.conect_plc(self)
            PlcUtilities.write_coil_plc_false(self, int(direccion_modbus_anomaly))
<<<<<<< HEAD
            PlcUtilities.write_coil_plc_true(self, int(direccion_modbus_testigo))
=======
>>>>>>> 77d18b1cd265813e1dce6205de3ca8c629b9f9e6

        return mongos, dato, variable, setpoint, tipo, resultado
