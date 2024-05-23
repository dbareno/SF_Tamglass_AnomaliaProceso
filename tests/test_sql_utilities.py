from sqlalchemy import text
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


def connect_sql(credenciales):
    # Credeciales base de datos
    credenciales = dotenv_values(credenciales)
    # print(credenciales)

    server_c = credenciales["SERVER"]
    db_c = credenciales["DB"]
    driver_c = credenciales["DRIVER"]
    user_c = credenciales["USER"]
    password_c = credenciales["PASSWORD"]

    # Conexión SQL para recibir datos
    conn = pyodbc.connect(
        f"Driver={driver_c};"
        f"Server={server_c};"
        f"Database={db_c};"
        f"UID={user_c};"
        f"PWD={password_c};"
        "Trusted_Connections=yes"
    )

    # Conexión SQL para enviar datos
    connection_url = sqlalchemy.URL.create(
        "mssql+pyodbc",
        username=user_c,
        password=password_c,
        host=server_c,
        database=db_c,
        port=1433,
        query={
            "driver": driver_c,
            "TrustServerCertificate": "yes",
        },
    )
    engine = sqlalchemy.create_engine(connection_url)
    connection = engine.connect()
    return conn


def get_database(query):
    credenciales = r"data_loader/datosplanta.env"
    conn = connect_sql(credenciales)
    bd = pd.read_sql(sql=query, con=conn)
    return bd


class TestingSqlUtilities(unittest.TestCase):

    def set_up(self):
        self.fake = Faker()

    def test_faker_connect_sql(self):
        server = self.fake.random_int(0, 2000000000)
        db_c = self.fake.random_letters()
        diver_c = self.fake.random_letters()
        user_c = self.fake.random_letters()
        password_c = self.fake.random_letters()
        self.assertEqual(server="192.168.2.1")

    def test_faker_get_database(self):
        conn = self.fake.random_int(0, 100)
        query = self.fake.random_letters()
        self.assertEqual(conn, 50, "valor no esperado para conn")
        self.assertEqual(
            query,
            "SELECT * FROM Hornos_Tamglass_Espesor",
            "valor no esperado para query",
        )


if __name__ == "__main__":
    unittest.main()


# python -m unittest tests/test_sql_utilities.py
