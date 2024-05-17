import pandas as pd
from sql_utilities import SqlUtilities
from logic_anomaly import LogicAnomaly


class ExecuteModels:

    def set_up(self):
        self.receta_modelo = pd.read_excel(
            "modelos_entrenados/receta_modelos.xlsx"
        )  # Lectura de archivo excel que contiene el nombre de los modelos segun el nombre de la receta
        self.zonas = pd.read_excel(
            "modelos_entrenados/zonas.xlsx"
        )  # Lectura de las zonas del tamglass con nombres según necesita el modelo
        query = (
            f"SELECT * FROM DIRECCIONES_MODBUS where ZONA='TAMGLASS' and METODO='EVN'"
        )
        self.lectura_BD = SqlUtilities.get_database(
            query
        )  # Lectura de las variables en el DB
        self.lectura_BD.fillna(
            0, inplace=True
        )  # Reemplazar NaN o None por 0 en el DataFrame
        self.ultimo_dato_set_point = {}
        self.ultimo_dato_real = {}
        self.prediction_concat = pd.DataFrame()
        self.prediction_concat["ubicacion"] = ()

    def execute_model(self):

        for i in range(8):

            # String de las variables a evaluar en la DB
            self.variable_set_point = self.lectura_BD["VARIABLE"][2 + (i * 2)]
            self.variable_real = self.lectura_BD["VARIABLE"][3 + (i * 2)]

            # String del nombre de la zona a evaluar tanto set point como real
            self.zona_set_point = self.zonas["ZONAS"][i * 2]
            self.zona_real = self.zonas["ZONAS"][1 + (i * 2)]

            # Lectura de ultimos datos con SQL
            query = (
                f"SELECT TOP 1 DATO FROM {self.variable_set_point} ORDER BY TIEMPO DESC"
            )
            self.ultimo_dato_set_point[self.zona_set_point] = SqlUtilities.get_database(
                query
            ).iloc[0][0]
            query = f"SELECT TOP 1 DATO FROM {self.variable_real} ORDER BY TIEMPO DESC"
            self.ultimo_dato_real[self.zona_real] = SqlUtilities.get_database(
                query
            ).iloc[0][0]

            # Convertir mi diccionario de SQL en un dataFrame
            self.df_ultimo_dato_set_point = pd.DataFrame([self.ultimo_dato_set_point])
            self.df_ultimo_dato_real = pd.DataFrame([self.ultimo_dato_real])

            # Concatenar dato set point y dato real para ajustar datos a entrada de modelo
            self.data_prediccion_DB = pd.concat(
                [
                    self.df_ultimo_dato_real[self.zona_real],
                    self.df_ultimo_dato_set_point[self.zona_set_point],
                ],
                axis=1,
            )

            # Lectura del nombre de la ultima receta ingresada en el DB
            query = f"SELECT TOP 1 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
            self.ultimo_nombre_receta = SqlUtilities.get_database(query).iloc[0][0]

            self.prediction_concat = LogicAnomaly.ejecutar_modelo(
                self.receta_modelo,
                self.ultimo_nombre_receta,
                i,
                self.data_prediccion_DB,
                self.df_ultimo_dato_real,
                self.df_ultimo_dato_set_point,
                self.prediction_concat,
            )
        self.entrada_plc = LogicAnomaly.salida_anomalia(self.prediction_concat)
        print(f"la salida digital para la anomalia es {self.entrada_plc}")

        return self.entrada_plc, self.prediction_concat
