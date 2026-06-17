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

# Dos neuronas trabajando juntas (Capas ocultas)
print('\n--- Agregando capas ocultas ---')
n1 = (nota * 0.7 + ingles * 0.3)
n2 = (proyectos * 0.8 + ingles * 0.2)

print('Neurona 1 (Académica):', n1)
print('Neurona 2 (Proyectos e Inglés):', n2)

# Agregar una neurona de salida
neuronaSalida = (n1 * 0.6 + n2 * 0.4)
print('Resultado final de la red:', neuronaSalida)

# Aplicando la función de activación ReLU
print('\n--- Aplicando la función ReLU ---')
def relu(valor):
    return max(0, valor)

n3 = relu(nota * 0.7 + ingles * 0.3)
n4 = relu(proyectos * 0.8 + ingles * 0.2)

salidaRelu = relu(n3 * 0.6 + n4 * 0.4)
print("Salida final con ReLU:", salidaRelu)