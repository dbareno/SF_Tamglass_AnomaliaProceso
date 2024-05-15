from sqlalchemy import  text
import sqlalchemy
import pyodbc
import struct
import warnings
from dotenv import dotenv_values
import time
import os
import pandas as pd 
from faker import Faker
import unittest

fake=Faker()
server=fake.aba()
db_c=fake.name()
diver_c=fake.name()
user_c=fake.name()
password_c=fake.aba()


def connect_sql(credenciales):
  #Credeciales base de datos
  credenciales = dotenv_values(credenciales)
  #print(credenciales)
  
  server_c=credenciales['SERVER']
  db_c=credenciales['DB']
  driver_c=credenciales['DRIVER']
  user_c=credenciales['USER']
  password_c=credenciales['PASSWORD']
    
  # Conexión SQL para recibir datos
  conn=pyodbc.connect(
      f"Driver={driver_c};"
      f"Server={server_c};"
      f"Database={db_c};"
      f"UID={user_c};"
      f"PWD={password_c};"
      "Trusted_Connections=yes"
    )

  # Conexión SQL para enviar datos
  connection_url = sqlalchemy.URL.create("mssql+pyodbc",username=user_c,password=password_c,
                                host=server_c, database=db_c, port=1433,
                                query={"driver": driver_c, "TrustServerCertificate": "yes",})
  engine = sqlalchemy.create_engine(connection_url)
  connection = engine.connect()
  return conn

def get_database(query):
    credenciales = r'data_loader/datosplanta.env'
    conn=connect_sql(credenciales)
    bd = pd.read_sql(sql=query, con=conn)
    return bd




class Testing(unittest.TestCase):
    def test_string(self):
        a = 'some'
        b = 'some'
        self.assertEqual(a, b)

    def test_boolean(self):
        a = True
        b = True
        self.assertEqual(a, b)

if __name__ == '__main__':
    unittest.main()