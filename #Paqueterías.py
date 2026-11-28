#Paqueterías
import pandas as pd
import matplotlib.pyplot as plt

from scipy.stats import spearmanr
from google.colab import files

uploaded = files.upload()
#Lectura de datos
norte = pd.read_excel(
    "base de datos pmc.xlsx",
    sheet_name="norte"
)

sur = pd.read_excel(
    "base de datos pmc.xlsx",
    sheet_name="sur"
)

#Unir datos
norte["Ladera"] = "Norte"
sur["Ladera"] = "Sur"

datos = pd.concat([norte, sur])
datos.head()

#Eliminar datos que marquen cero
datos = datos[
    ~(
        (datos["Altura"] == 0) &
        (datos["Diametro"] == 0) &
        (datos["Distancia"] == 0)
    )
]

#Calcuar estadísticos descriptivos
descripcion = datos.groupby("Ladera") [
    ["Altura", "Diametro", "Distancia"]
].describe()

print(descripcion)

#Histograma con las distancias
plt.hist(datos["Distancia"])
plt.xlabel("Distancia al tetecho (cm)")
plt.ylabel("Frecuencia")
plt.title("Distribución de las distancias")

plt.show()

#Comparación de las laderas norte y sur
plt.hist(norte["Distancia"])
plt.xlabel("Distancia al tetecho (cm)")
plt.ylabel("Frecuencia")
plt.title("Ladera Norte")

plt.show()

plt.hist(sur["Distancia"])
plt.xlabel("Distancia al tetecho (cm)")
plt.ylabel("Frecuencia")
plt.title("Ladera Sur")

plt.show()

#Relación entre la distancia y la altura con gráfico de dispersión
plt.scatter(
    datos["Distancia"],
    datos["Altura"]
)
plt.xlabel("Distancia al tetecho (cm)")
plt.ylabel("Altura (cm)")
plt.title("Relación entre la distancia y la altura")

plt.show()

#Correlación entre la distancia y la altura con método de Spearman
rho, p = spearmanr(
    datos["Distancia"],
    datos["Altura"]
)
print("Coeficiente de Spearman:", rho)
print("Valor p:", p)

#Relación entre distancia y diámetro con diagrama de dispersión
plt.scatter(
    datos["Distancia"],
    datos["Diametro"]
)
plt.xlabel("Distancia al tetecho (cm)")
plt.ylabel("Diametro (cm)")
plt.title("Relación entre la distancia y el diámetro")

plt.show()

#Correlación entre la distancia y el diametro con método de Spearman
rho, p = spearmanr(
    datos["Distancia"],
    datos["Diametro"]
)
print("Coeficiente de Spearman:", rho)
print("Valor p:", p)

#Medir las distancias por cuadrante
promedios = datos.groupby(
    ["Ladera", "Cuadrante"]
)["Distancia"].mean()

print(promedios)