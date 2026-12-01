import numpy as np

# Cargar los valores numéricos de cierres.csv
# (Si el archivo no tiene cabecera, elimina skiprows=1)
datos = np.loadtxt("data/cierres.csv", delimiter=",", skiprows=1)

# 1. Recortar los valores fuera del rango [95.0, 105.0]
datos_acotados = np.clip(datos, 95.0, 105.0)

# 2. Redondear a céntimos (2 decimales) con numpy.rint
datos_centimos = np.rint(datos_acotados * 100) / 100

# 3. Guardar el resultado en el nuevo fichero CSV
np.savetxt("data/cierre_aceptable.csv", datos_centimos, delimiter=",", fmt="%.2f")
print("Fichero 'data/cierre_aceptable.csv' generado correctamente.")

# numpy.clip(a, a_min, a_max): Acota los valores de un array dentro de un rango cerrado 
#    [a_min, a_max]. Cualquier número menor que 95.0 pasa a valer 95.0, cualquier número 
#    mayor que 105.0 pasa a valer 105.0, y los que están dentro del rango se quedan igual.
#
# numpy.rint(x): Redondea cada elemento del array al número entero más cercano manteniendo 
#    el formato decimal (float). Si un número queda exactamente a la mitad (.5), redondea 
#    al entero par más próximo. Para redondear a céntimos (2 decimales), se multiplica por 100,
#    se aplica np.rint y se vuelve a dividir entre 100.