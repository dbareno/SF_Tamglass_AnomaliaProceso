import pandas as pd
from sql_utilities import SqlUtilities

query = "SELECT TOP 10 * FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
bd_tg = SqlUtilities.get_database(query)
print(bd_tg)
