import pandas as pd 
from conect_sql import get_database

query='SELECT TOP 10 * FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC'
bd_tg=get_database(query)
print(bd_tg)

