import random
from collections import Counter

CATEGORIAS = [
    "Ases", "Doses", "Treses", "Cuatros", "Cincos", "Seises",
    "Escalera Corta", "Escalera Larga", "Full House",
    "Poker (4 iguales)", "Yahtzee (5 iguales)", "Chance"
]

#funcion que calcula el puntaje (recibe dos cosas una categoria y los dados)
#en las categorias numericas -ases-seises- suma los dados que coincidadn con ese numero
#en la otras categorias verifica si se cumplen ciertas combianciones y retorna el puntaje sino retorna 0
def calcular_puntaje(categoria, dados):
    c = Counter(dados)
    frecuencias = sorted(c.values(), reverse=True)

    numericas = {"Ases": 1, "Doses": 2, "Treses": 3, "Cuatros": 4, "Cincos": 5, "Seises": 6}
    if categoria in numericas:
        return dados.count(numericas[categoria]) * numericas[categoria]

# verifica si  de las tres posibles secuencias de 4 números consecutivos esta  entre los dados si sí, retorna 25
    if categoria == "Escalera Corta":
        for seq in [{1,2,3,4}, {2,3,4,5}, {3,4,5,6}]:
            if seq.issubset(set(dados)):
                return 25
        return 0

#Verifica si los 5 dados forman una de las dos secuencias completas (1-2-3-4-5 o 2-3-4-5-6) retorna 40 si da
    if categoria == "Escalera Larga":
        return 40 if set(dados) in [{1,2,3,4,5}, {2,3,4,5,6}] else 0

# verifica si las frecuencias de los dados son exactamente un par y un trío 
    if categoria == "Full House":
        return 25 if sorted(frecuencias) == [2, 3] else 0

# Verifica si el valor que más se repite aparece 4 o más veces sí es retorna la suma de todos los dados.
    if categoria == "Poker (4 iguales)":
        return sum(dados) if frecuencias[0] >= 4 else 0

# Verifica si el valor que más se repite aparece exactamente 5 veces
    if categoria == "Yahtzee (5 iguales)":
        return 50 if frecuencias[0] == 5 else 0

#simplemente retorna la suma de los 5 dados.
    if categoria == "Chance":
        return sum(dados)

    return 0
#lanzamiento de los dados (simula el lanzamiento de 5 dados con 6 caras)
def lanzar_dados(n=5):
    return [random.randint(1, 6) for _ in range(n)]

#simula relanzaamiento completamente al azar
def relanzar_algunos(dados):
    n_relanzar = random.randint(0, 5)
    if n_relanzar == 0:
        return dados
    indices = random.sample(range(5), n_relanzar)
    nuevos = dados[:]
    for i in indices:
        nuevos[i] = random.randint(1, 6)
    return nuevos

#aqui simula un turno lanza los dados y relanza y al final calcula el puntaje
def jugar_turno(categorias_disponibles):
    dados = lanzar_dados()
    dados = relanzar_algunos(dados)
    dados = relanzar_algunos(dados)
    categoria = random.choice(categorias_disponibles)
    puntaje = calcular_puntaje(categoria, dados)
    return categoria, puntaje

#simula 12 turnos por partida una de cada categoria y retorna los puntajes finales
def jugar_partida():
    disponibles = [list(CATEGORIAS), list(CATEGORIAS)]
    puntajes = [0, 0]
    for _ in range(len(CATEGORIAS)):
        for jugador in range(2):
            cat, pts = jugar_turno(disponibles[jugador])
            disponibles[jugador].remove(cat)
            puntajes[jugador] += pts
    return puntajes[0], puntajes[1]

# simula 1.000 veces y saca las estadisticas

def simular(n_partidas=1000):
    victorias = [0, 0]
    empates   = 0
    puntajes  = [[], []]

    for _ in range(n_partidas):
        p1, p2 = jugar_partida()
        puntajes[0].append(p1)
        puntajes[1].append(p2)
        if p1 > p2:   victorias[0] += 1
        elif p2 > p1: victorias[1] += 1
        else:         empates += 1

    promedios = [sum(puntajes[j]) / n_partidas for j in range(2)]
    maximos   = [max(puntajes[j]) for j in range(2)]
    minimos   = [min(puntajes[j]) for j in range(2)]
    difs      = [abs(a - b) for a, b in zip(puntajes[0], puntajes[1])]

    print()
    print("=" * 50)
    print("   SIMULACIÓN YAHTZEE — MÉTODO MONTECARLO")
    print(f"          {n_partidas} partidas simuladas")
    print("=" * 50)

    for j in range(2):
        print(f"\nJugador {j+1}:")
        print(f"  Victorias     : {victorias[j]} ({victorias[j]/n_partidas*100:.1f}%)")
        print(f"  Puntaje promedio : {promedios[j]:.1f} pts")
        print(f"  Mejor partida    : {maximos[j]} pts")
        print(f"  Peor partida     : {minimos[j]} pts")

    print(f"\nEmpates: {empates} ({empates/n_partidas*100:.1f}%)")

    print(f"\nDiferencia de puntaje entre jugadores:")
    print(f"  Promedio  : {sum(difs)/n_partidas:.1f} pts")
    print(f"  Mínima    : {min(difs)} pts  (partida más pareja)")
    print(f"  Máxima    : {max(difs)} pts  (partida más desigual)")

    print("\n" + "=" * 50)
    if victorias[0] > victorias[1]:
        print(f"  GANADOR: Jugador 1  (ganó {victorias[0]-victorias[1]} partidas más)")
    elif victorias[1] > victorias[0]:
        print(f"  GANADOR: Jugador 2  (ganó {victorias[1]-victorias[0]} partidas más)")
    else:
        print("  RESULTADO: Empate estadístico.")
    print("=" * 50)

if __name__ == "__main__":
    simular(1000)