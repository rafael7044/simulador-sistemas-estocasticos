import numpy as np

def gerar_trafego_autossimilar(n=1000):

    serie = []

    carga = 5

    for _ in range(n):

        if np.random.rand() < 0.9:
            carga += np.random.randint(-1, 2)
        else:
            carga += np.random.randint(-10, 11)

        carga = max(1, min(30, carga))

        serie.append(carga)

    return np.array(serie)


def estimar_hurst(serie):

    serie = np.array(serie)

    tamanhos = [10, 20, 50, 100]

    variancias = []

    for m in tamanhos:

        grupos = len(serie) // m

        agregada = serie[:grupos*m].reshape(grupos, m).mean(axis=1)

        variancias.append(np.var(agregada))

    coef = np.polyfit(
        np.log(tamanhos),
        np.log(variancias),
        1
    )

    beta = coef[0]

    H = 1 + beta / 2

    return H


def variancia_agregacao(serie):

    tamanhos = [1, 2, 4, 8, 16, 32]

    variancias = []

    for m in tamanhos:

        grupos = len(serie) // m

        agregada = (
            serie[:grupos * m]
            .reshape(grupos, m)
            .mean(axis=1)
        )

        variancias.append(np.var(agregada))

    return tamanhos, variancias