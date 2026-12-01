import numpy as np
from tqdm import tqdm

# 1. Generar 100 matrices aleatorias cuadradas (por ejemplo, de 50x50)
num_matrices = 100
dimension = 50
matrices = [np.random.rand(dimension, dimension) for _ in range(num_matrices)]

resultados = []

# 2. Multiplicar cada matriz por todas las siguientes usando numpy.dot
for i in tqdm(range(num_matrices), desc="Multiplicando matrices"):
    for j in range(i + 1, num_matrices):
        producto = np.dot(matrices[i], matrices[j])
        resultados.append(producto)

print("Total de multiplicaciones realizadas:", len(resultados))