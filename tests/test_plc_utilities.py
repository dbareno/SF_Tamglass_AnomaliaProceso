import unittest
from pymodbus.client import ModbusTcpClient
from pymodbus.exceptions import ConnectionException
from dotenv import dotenv_values
import time
import struct
from faker import Faker

credenciales_plc = r"data_loader/credenciales_plc.env"

fake = Faker()


def write_plc(entrada_plc, client, direccion_modbus_anomaly):
    if entrada_plc == 1:
        client.write_coil(
            direccion_modbus_anomaly, 0
        )  # Registro M tipo contact (no necesariamente solo coils)
    else:
        client.write_coil(
            direccion_modbus_anomaly, 1
        )  # Activa el regsitro cuando no hay anomalia


def conect_plc(credenciales_plc):
    credenciales = dotenv_values(credenciales_plc)
    plc_ip = credenciales["IP"]
    plc_port = credenciales["PUERTO"]
    direccion_modbus_anomaly = credenciales["DIRECCION_MODBUS"]
    client = ModbusTcpClient(plc_ip, port=plc_port, source_address=None)
    client.connect()
    return client, direccion_modbus_anomaly


class TestingPlcUtilities(unittest.TestCase):

    def setUp(self):
        self.fake = Faker()

    def test_write_plc_1(self):
        self.assertEqual(
            write_plc(
                entrada_plc=1,
                client=conect_plc(credenciales_plc),
                direccion_modbus_anomaly=4141,
            ),
            1,
        )

    def test_write_plc_0(self):
        self.assertEqual(
            write_plc(
                entrada_plc=0,
                client=conect_plc(credenciales_plc),
                direccion_modbus_anomaly=4141,
            ),
            0,
        )

    def test_plc_faker(self):
        entrada_plc = self.fake.random_int(min=2, max=100)
        client = self.fake.random_letters()
        direccion_modbus_anomaly = self.fake.random_int(1, 10000)
        self.assertEqual(
            write_plc(entrada_plc, client, direccion_modbus_anomaly),
            0,
            "Valor no esperado (entre 1 y 0)",
        )


if __name__ == "__main__":
    unittest.main()

# python -m unittest tests/test_plc_utilities.py
