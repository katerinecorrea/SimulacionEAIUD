# Simulación del estado emocional de un estudiante en modelo oculto de Markov (HMM)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ESTADOS OCULTOS
estados = ["Motivado", "Estresado"]

# OBSERVACIONES VISIBLES
# A partir de estas acciones se intenta inferir el estado emocional.
observaciones = [
    "Participa en clase",
    "Entrega tareas",
    "Falta a clases",
    "Bajo rendimiento"
]

# PROBABILIDADES INICIALES
prob_inicial = [0.5, 0.5]

# MATRIZ DE TRANSICIÓN
# Define cómo cambian los estados emocionales.

#Si hoy el estudiante está motivado: 85% de probabilidad de seguir motivado mañana y 15% de pasar a estresado.
#Si hoy el estudiante está estresado: 25% de probabilidad de pasar a motivado mañana y 75% de seguir estresado.
matriz_transicion = [
    [0.85, 0.15],
    [0.25, 0.75]
]

# MATRIZ DE EMISIÓN
# Relaciona los estados ocultos con las observaciones visibles.
matriz_emision = [
    [0.45, 0.45, 0.05, 0.05], #motivado
    [0.05, 0.10, 0.35, 0.50]  #estresado
]
# FUNCIÓN DE SIMULACIÓN

def simular_hmm(dias):

    # listas de resultados
    estados_generados = []
    observaciones_generadas = []

    # ESTADO INICIAL
    estado_actual = np.random.choice(estados, p=prob_inicial)

    # SIMULACIÓN DÍA POR DÍA
    for dia in range(dias):

        # Guardar el estado emocional actual
        estados_generados.append(estado_actual)

        # Obtener la posición del estado actual
        indice_estado = estados.index(estado_actual)

        # Se genera una acción observable según el estado.
        observacion = np.random.choice(
            observaciones,
            p=matriz_emision[indice_estado]
        )

        # Guardar observación generada
        observaciones_generadas.append(observacion)

        # CAMBIO DE ESTADO
        # El modelo decide el estado del siguiente día usando la matriz de transición

        estado_actual = np.random.choice(
            estados,
            p=matriz_transicion[indice_estado]
        )

    # Se organiza toda la simulación en una tabla.
    tabla = pd.DataFrame({
        "Día": range(1, dias + 1),
        "Estado Oculto": estados_generados,
        "Observación": observaciones_generadas
    })

    return tabla

dias_simulacion = 20

# Ejecutar simulación
resultado = simular_hmm(dias_simulacion)

#resultados
print("\nRESULTADOS DE LA SIMULACIÓN\n")
print(resultado)

# Cuenta cuántas veces apareció cada estado emocional.
conteo_estados = resultado["Estado Oculto"].value_counts()

print("\nFRECUENCIA DE ESTADOS\n")
print(conteo_estados)

# Grafico que muestra visualmente la frecuencia de cada estado.
conteo_estados.plot(kind="bar")

plt.title("Frecuencia de Estados Ocultos")
plt.xlabel("Estados")
plt.ylabel("Cantidad")

plt.xticks(rotation=0)

plt.show()