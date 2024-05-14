from execute_models import entrada_plc, prediction_concat
from logic_anomaly import send_email_tg_anomaly
from plc_utilities import conect_plc, write_plc
import pandas as pd 

plc_ip = "172.16.50.190"  # Dirección IP del PLC Delta
plc_port = 502  # Puerto Modbus TCP/IP
direccion_modbus_anomaly = 4141 # Dirección Modbus M501 ISPSOFT = 2550 DIRECCION MODBUS PLC

client = conect_plc(plc_ip, plc_port, direccion_modbus_anomaly)
write_plc(client, direccion_modbus_anomaly)
send_email_tg_anomaly(entrada_plc, prediction_concat,variable={},dato={},setpoint={}, i=0)