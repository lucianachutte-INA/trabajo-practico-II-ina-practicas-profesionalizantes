# Sistema de Evaluación de Becas mediante Redes Neuronales Simples

## Descripción General
Este proyecto implementa un modelo fundacional de red neuronal artificial para automatizar la toma de decisiones en la asignación de becas estudiantiles. El algoritmo evalúa tres variables clave de los postulantes: nota académica, nivel de inglés y participación en proyectos. A través de una estructura ponderada, el script experimenta con diferentes funciones de activación (Escalón, Sigmoide y ReLU) para determinar la viabilidad del otorgamiento de la beca o calcular su probabilidad.

Este desarrollo se presenta como el entregable práctico para el **Trabajo Práctico II** de la materia **Prácticas Profesionalizantes I** (Carrera de Ciencia de Datos e IA - Instituto Nuevos Aires).

## Tecnologías Utilizadas
* **Lenguaje:** Python 
* **Librerías nativas:** `math`
* **Control de Versiones:** Git y GitHub.

## Instrucciones para Ejecutar el Código
Al no requerir dependencias externas, el script puede ejecutarse directamente en cualquier entorno local de Python.


```
## Resultado de la suma ponderada: 8.3

--- Función Escalón ---
¿Lograste la beca?  1

--- Utilizando la Función Sigmoide ---
Probabilidad obtenida: 0.9997515449181605

--- Agregando capas ocultas ---
Neurona 1 (Académica): 7.3
Neurona 2 (Proyectos e Inglés): 1.8
Resultado final de la red: 5.1

--- Aplicando la función ReLU ---
Salida final con ReLU: 5.1 
```


A continuacion se muestra un screenshot:
![alt text](image.png)


## Conclusiones Personales
Hacer esta práctica me sirvió principalmente para dos cosas. Por un lado, armar una red neuronal (con las funciones de activación y las capas ocultas en código puro) está bueno porque te hace pisar tierra y entender la matemática real que pasa de fondo, algo que a veces se pierde cuando usás librerías automáticas donde todo sale con un solo clic. 

Por el otro, tener que estructurar el trabajo con Git, armar commits que tengan sentido y escribir esta documentación me parece clave. En el día a día te das cuenta de que escribir código es solo la mitad del trabajo; si no lo sabés ordenar, versionar y explicar para que otro lo entienda, no sirve de mucho. Adoptar estas prácticas desde la carrera suma un montón.