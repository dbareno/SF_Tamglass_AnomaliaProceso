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