from utilities.sql_utilities import SqlUtilities

query = "SELECT TOP 5 * FROM Hornos_Tamglass_Nombre_Receta ORDER BY TIEMPO DESC"
bd_tg = SqlUtilities.get_database(query)
print(bd_tg)
