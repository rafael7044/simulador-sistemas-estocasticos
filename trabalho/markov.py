import numpy as np

def simular_markov(iteracoes=50):

    estados = ["Baixo", "Medio", "Alto"]

    P = np.array([
        [0.7, 0.2, 0.1],
        [0.3, 0.4, 0.3],
        [0.2, 0.3, 0.5]
    ])

    pi = np.array([1.0, 0.0, 0.0])

    historico = [pi.copy()]

    for _ in range(iteracoes):
        pi = np.dot(pi, P)
        historico.append(pi.copy())

    return estados, P, pi, historico


def tempo_medio_estados(distribuicao):

    return distribuicao * 100