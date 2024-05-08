from conect_sql import conn
import pandas as pd 

# bd_tg = pd.read_sql(sql='SELECT * FROM Hornos_Tamglass_TemperaturaSetpoint_zona36', con=conn)
bd_tg = pd.read_sql(sql='SELECT TOP 10 * FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC', con=conn)
bd_tg['TIEMPO CICLO'] = pd.read_sql(sql='SELECT TOP 10 DATO FROM Hornos_Tamglass_Tiempo_Ciclo ORDER BY TIEMPO DESC', con=conn)
print(bd_tg)

