from execute_models import entrada_plc, prediction_concat
from logic_anomaly import send_email_tg_anomaly
import pandas as pd 

prediction_concat = prediction_concat.reset_index(drop=True)
send_email_tg_anomaly(entrada_plc, prediction_concat,variable={},dato={},setpoint={}, i=0)