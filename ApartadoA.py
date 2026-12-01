import time
import numpy as np
import matplotlib.image as mpimg

inicio = time.time()

# Cargar la imagen como un array de NumPy
img = mpimg.imread("data/cria-leopardo-nieves.png")

# Restructurar la imagen a una tabla de píxeles
pixeles = img.reshape(-1, img.shape[2])

# 1. Obtener los colores únicos y cuántas veces aparece cada uno
colores, conteos = np.unique(pixeles, axis=0, return_counts=True)

# Ordenar los índices de mayor a menor frecuencia
indices_ordenados = np.argsort(conteos)[::-1]

color_mas_frecuente = colores[indices_ordenados[0]]
frecuencia_max = conteos[indices_ordenados[0]]
print("1. Color RGB más frecuente:", color_mas_frecuente, "con", frecuencia_max, "píxeles")

# 2. Reemplazar los 10 colores más frecuentes por azul RGB (0, 0, 255)
top_10_colores = colores[indices_ordenados[:10]]
img_modificada = img.copy()

for color in top_10_colores:
    mascara = (
        (img[:, :, 0] == color[0]) &
        (img[:, :, 1] == color[1]) &
        (img[:, :, 2] == color[2])
    )
    img_modificada[mascara] = [0, 0, 1]

# Guardar la imagen modificada para comprobar el resultado
mpimg.imsave("data/cria-leopardo-azul.png", img_modificada)

# 3. Calcular el tiempo de ejecución
fin = time.time()
print("Tiempo de ejecución:", round(fin - inicio, 4), "segundos")