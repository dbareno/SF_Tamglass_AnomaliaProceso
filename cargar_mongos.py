from load_anomaly import entrada_plc, prediction_concat
from conect_sql import get_database
from send_email import enviar_mail
import pandas as pd 
prediction_concat = prediction_concat.reset_index(drop=True)
variable={}
dato={}
setpoint={}
i=0
if entrada_plc == 1:
   query='SELECT TOP 4 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC'    
   ultimo_SQL_id=get_database(query)
   if ultimo_SQL_id.iloc[0].equals(ultimo_SQL_id.iloc[3]):
       anomalia_mongos = 1
       for i in prediction_concat.index:
           if prediction_concat.iloc[i][3]==1:
               variable[f'Horno Tamglass zona {36+i}'] = f'Temperatura piso zona {36+i}'
               dato[f'TEMPERATURA REAL ZONA {36+i}'] = prediction_concat[f'REAL TEMPERATURE ZONE {36+i}'][i]
               setpoint[f'TEMPERATURA SET POINT ZONA {36+i}'] = prediction_concat[f'RECIPE TEMPERATURE ZONE {36+i}'][i]
               query='SELECT TOP 1 TIEMPO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC'
               tiempo = get_database(query).iloc[0][0]
       query='SELECT TOP 1 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC'
       receta= get_database(query).iloc[0][0]
       enviar_mail(variable, dato, tiempo, receta, setpoint)                
   else: 
       anomalia_mongos = 0
else:
    anomalia = mongos = 0 
