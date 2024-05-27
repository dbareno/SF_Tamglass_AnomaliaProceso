import pycaret
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from pycaret.anomaly import *
from pycaret.anomaly import AnomalyExperiment
from sklearn.manifold import TSNE
from matplotlib import colormaps


# Lectura de datos tamglass
archivo_csv = "//DATOS-AGPCOL/Mantenimiento/DatosTamglass/log1032.evn"
datos_csv = pd.read_csv(archivo_csv, sep=",", encoding="latin1")

#parametros para entrenamiento
espesor_cristal=120
nombre_receta="12MM GJ-PEQUEÑAS"
zona_horno='37'

# Filtro por espesor
data = datos_csv[
    (datos_csv["GLASS THICKNESS"] == espesor_cristal)
    & (datos_csv["OVEN RECIPE NAME"] == nombre_receta)
]
# data = datos_csv[(datos_csv["OVEN RECIPE NAME"] == "5MM CRISTAL GRIS")]
zona_analisis_real = f"REAL TEMPERATURE ZONE {zona_horno}"
zona_analisis_setpoint = f"RECIPE TEMPERATURE ZONE {zona_horno}"
# Añadir columna de fecha completa
data["fecha completa"] = data["Date"] + "" + data["Time"]

# corregir el valor real del grosor
data["GLASS THICKNESS"] = data["GLASS THICKNESS"] / 10
data_temperatura_real_zona = data[zona_analisis_real]
data_temperatura_setpoint_zona = data[zona_analisis_setpoint]
data = pd.concat([data_temperatura_real_zona, data_temperatura_setpoint_zona], axis=1)

#Manipulación de cantidad de datos para cuando una zona cambia de setpoint
#data = data[101:]

# Multiplicar la cantidad de datos y concatenar cada uno para terminos de entrenamiento
data_replicada = [data] * 1
data_concatenada = pd.concat(data_replicada, ignore_index=True)



# iniciar detección de anomalías
s = setup(data_concatenada, session_id=123)
print(s)

# import AnomalyExperiment and init the class
exp = AnomalyExperiment()

# check the type of exp
type(exp)

# init setup on exp
exp.setup(data, session_id=123)

# asignar el modelo
ensayo = "svm"
modelo = create_model(
    ensayo,
    cache_size=3072,
    coef0=0.0,
    contamination=0.5,
    degree=3,
    gamma='auto',
    kernel="rbf",
    nu=0.08,
    tol=0.1,
    shrinking=False,
)  # original
anomalias = assign_model(modelo)

# evaluar el modelo
# plot_model(modelo, plot = 'umap') #tsne 3D umap


# resultados del modelo
result = assign_model(modelo)

# predicciones del modelo
predictions = predict_model(modelo, data=data_concatenada)

# plot de las anomalías

plt.figure(figsize=(100, 50))
plt.scatter(
    predictions.index,
    predictions[zona_analisis_real],
    c=predictions["Anomaly"],
    cmap="rainbow",
)
plt.plot(
    predictions.index,
    predictions[zona_analisis_setpoint],
    linewidth=4,
    color="black",
    label="Setpoint",
)
plt.legend(loc="upper left", bbox_to_anchor=(1.15, 1))
plt.xlabel("Index")
plt.ylabel("Temperatura promedio real")
plt.title("Gráfico de anomalías")
plt.colorbar(label="Anomalia")
plt.show()


# save pipeline
save_model(modelo, f"modelos_entrenados/12mm_gj_pequenas_zona_{zona_horno}")
# save_model(modelo, 'modelos_entrenados/entrenamiento_prueba')
