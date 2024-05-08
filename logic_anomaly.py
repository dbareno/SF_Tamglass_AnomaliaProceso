from pycaret.anomaly import *
from conect_sql import *
import pandas as pd


def ejecutar_modelo(receta_modelo, ultimo_nombre_receta,i, data_prediccion_DB,df_ultimo_dato_real,df_ultimo_dato_set_point,prediction_concat):

    #Seleccion automatica de modelo segun excel de relacion
    modelo_correspondiente = receta_modelo.loc[receta_modelo['Hornos_Tamglass_Nombre_Receta'] == ultimo_nombre_receta].iloc[0][i+1]
    # print(modelo_correspondiente)
    
    #cargar y ejecutar modelo
    detector_anomalias = load_model(f'modelos_entrenados/{modelo_correspondiente}')
    new_prediction = predict_model(detector_anomalias, data = data_prediccion_DB)
    
    if (new_prediction["Anomaly"][0]==0) & (abs(df_ultimo_dato_real.iloc[0][i]-df_ultimo_dato_set_point.iloc[0][i]) < 5):
        new_prediction['Anomaly'][0] = 0
    # elif (new_prediction["Anomaly"][0]==1) & (abs(df_ultimo_dato_real.iloc[0][i]-df_ultimo_dato_set_point.iloc[0][i]) < 4):
    #     new_prediction['Anomaly'][0] = 0
    else:
        new_prediction['Anomaly'][0]=1
        print(f'anomalia en {modelo_correspondiente}') #if para evitar problemas con el concat de df vacios
        
    #concatenar en nuevo df el valor de mis anomalías    
    prediction_concat= pd.concat([prediction_concat,new_prediction],axis=0)   
    return prediction_concat

def salida_anomalia(prediction_concat):    
    if 1 in prediction_concat['Anomaly'].values:
        return 1 
    else:
        return 0
