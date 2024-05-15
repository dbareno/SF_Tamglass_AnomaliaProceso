import pandas as pd
from sql_utilities import SqlUtilities
from logic_anomaly import LogicAnomaly

#Lectura de archivo excel que contiene el nombre de los modelos segun el nombre de la receta
receta_modelo = pd.read_excel('modelos_entrenados/receta_modelos.xlsx')

#Lectura de las zonas del tamglass con nombres según necesita el modelo
zonas = pd.read_excel('modelos_entrenados/zonas.xlsx')

#Lectura de las variables en el DB
query=f"SELECT * FROM DIRECCIONES_MODBUS where ZONA='TAMGLASS' and METODO='EVN'"
lectura_BD=SqlUtilities.get_database(query)

# Reemplazar NaN o None por 0 en el DataFrame
lectura_BD.fillna(0, inplace=True)

#Crear diccionarios vacios para mis ultimos datos de la DB
ultimo_dato_set_point={}
ultimo_dato_real={}
prediction_concat=pd.DataFrame()
prediction_concat['ubicacion']=()
for i in range(8):

    #String de las variables a evaluar en la DB
    variable_set_point=lectura_BD['VARIABLE'][2+(i*2)]
    variable_real=lectura_BD['VARIABLE'][3+(i*2)]
    
    #String del nombre de la zona a evaluar tanto set point como real
    zona_set_point = zonas["ZONAS"][i*2]
    zona_real = zonas["ZONAS"][1+(i*2)]
    
    #Lectura de ultimos datos con SQL
    query=f"SELECT TOP 1 DATO FROM {variable_set_point} ORDER BY TIEMPO DESC"
    ultimo_dato_set_point[zona_set_point]=SqlUtilities.get_database(query).iloc[0][0]
    query=f"SELECT TOP 1 DATO FROM {variable_real} ORDER BY TIEMPO DESC"
    ultimo_dato_real[zona_real]=SqlUtilities.get_database(query).iloc[0][0]
    
    #Convertir mi diccionario de SQL en un dataFrame
    df_ultimo_dato_set_point = pd.DataFrame([ultimo_dato_set_point])
    df_ultimo_dato_real = pd.DataFrame([ultimo_dato_real])
    
    #Concatenar dato set point y dato real para ajustar datos a entrada de modelo
    data_prediccion_DB = pd.concat([df_ultimo_dato_real[zona_real], df_ultimo_dato_set_point[zona_set_point]], axis=1)
    
    #Lectura del nombre de la ultima receta ingresada en el DB
    query=f"SELECT TOP 1 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
    ultimo_nombre_receta=SqlUtilities.get_database(query).iloc[0][0]
    
    prediction_concat=LogicAnomaly.ejecutar_modelo(receta_modelo, ultimo_nombre_receta, i ,data_prediccion_DB,df_ultimo_dato_real,df_ultimo_dato_set_point, prediction_concat)
entrada_plc=LogicAnomaly.salida_anomalia(prediction_concat)
print(f'la salida digital para la anomalia es {entrada_plc}')

    

    
