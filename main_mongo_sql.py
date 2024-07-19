from utilities.mongo_connector import MongoConnector
from utilities.sql_utilities import SqlUtilities
from utilities.time_utilities import TimeUtilities
import pandas as pd
import json

with open("data_loader/credentials_mongos.json", "r") as file:
    credentials = json.load(file)
self = MongoConnector(credentials)
db = MongoConnector.get_database(self, "SmartFactory")
collection = MongoConnector.get_collection(self, "AlertasTamglass", db)
documents_list = []
doc_filter = {"Tipo" : "Verdadero Positivo"}
last_id = None
while True:
    if last_id:
        doc_filter["_id"] = {"$gt": last_id}
    document = collection.find_one(doc_filter)
    if not document:
        break
    documents_list.append(document)
    last_id = document["_id"]
df = pd.DataFrame(documents_list)
df = df.drop(df.columns[1], axis = 1)
df = df.drop(df.columns[4], axis = 1)


for index, row in df.iterrows():
    
    # Construye la consulta INSERT INTO
    table_name = 'SF_alertas_tamglass'  
    columns = ', '.join(row.index)
    values = ', '.join([f"'{value}'" if isinstance(value, str) else str(value) for value in row.values])
    query = f"INSERT INTO {table_name} ({columns}) VALUES ({values});"
    print(query)


