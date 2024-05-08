from load_anomaly import entrada_plc, prediction_concat
from conect_sql import conn
from send_email import enviar_mail
import pandas as pd 
prediction_concat = prediction_concat.reset_index(drop=True)
variable={}
dato={}
setpoint={}
i=0
if entrada_plc == 1:    
   ultimo_SQL_id=pd.read_sql(sql='SELECT TOP 4 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC', con=conn)
   if ultimo_SQL_id.iloc[0].equals(ultimo_SQL_id.iloc[3]):
       anomalia_mongos = 1
       for i in prediction_concat.index:
           if prediction_concat.iloc[i][3]==1:
               variable[f'Horno Tamglass zona {36+i}'] = f'Temperatura piso zona {36+i}'
               dato[f'TEMPERATURA REAL ZONA {36+i}'] = prediction_concat[f'REAL TEMPERATURE ZONE {36+i}'][i]
               setpoint[f'TEMPERATURA SET POINT ZONA {36+i}'] = prediction_concat[f'RECIPE TEMPERATURE ZONE {36+i}'][i]
               tiempo = pd.read_sql(sql='SELECT TOP 1 TIEMPO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC', con=conn).iloc[0][0]
       receta= pd.read_sql(sql='SELECT TOP 1 DATO FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC', con=conn).iloc[0][0]
       enviar_mail(variable, dato, tiempo, receta, setpoint)                
   else: 
       anomalia_mongos = 0
else:
    anomalia = mongos = 0 
