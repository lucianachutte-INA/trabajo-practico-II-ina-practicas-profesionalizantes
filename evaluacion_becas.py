# Decidir si a un estudiante se le otorga o no una Beca
# Nota académica, Inglés y Participación en Proyectos

# Datos de entrada - Estudiante
nota = 10
ingles = 1
proyectos = 2

# Pesos
w1 = 0.8
w2 = 0.1
w3 = 0.1

# Suma ponderada
resultado = (nota * w1 + ingles * w2 + proyectos * w3)
print("Resultado de la suma ponderada:", resultado)

# Agregar una función de activación
# Función escalón
print('\n--- Función Escalón ---')
if resultado >= 6:
    salida = 1
else:
    salida = 0

print('¿Lograste la beca? ', salida)

# Usando Sigmoide - Probabilidad
print('\n--- Utilizando la Función Sigmoide ---')
import math

def sigmoid(valor):
    return 1 / (1 + math.exp(-valor))

probabilidad = sigmoid(resultado)
print("Probabilidad obtenida:", probabilidad)