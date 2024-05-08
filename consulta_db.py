import pandas as pd 
from sql_utilities import get_database

query='SELECT TOP 10 * FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC'
bd_tg=get_database(query).iloc[0][0]
print(bd_tg)