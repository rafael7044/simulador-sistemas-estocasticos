import matplotlib.pyplot as plt

def grafico_markov(distribuicao):

    estados = ["Baixo", "Medio", "Alto"]

    plt.figure(figsize=(6,4))
    plt.bar(estados, distribuicao)

    plt.title("Distribuicao Estacionaria - Markov")
    plt.ylabel("Probabilidade")

    plt.savefig("resultados/markov.png")
    plt.close()


def grafico_autossimilar(serie):

    plt.figure(figsize=(10,4))
    plt.plot(serie)

    plt.title("Serie Temporal Autossimilar")
    plt.xlabel("Tempo")
    plt.ylabel("Carga")

    plt.savefig("resultados/autossimilar.png")
    plt.close()


def grafico_filas(resultados):

    nomes = list(resultados.keys())
    valores = list(resultados.values())

    plt.figure(figsize=(6,4))
    plt.bar(nomes, valores)

    plt.title("Fila Media (Lq)")
    plt.ylabel("Lq")

    plt.savefig("resultados/fila_media.png")
    plt.close()


def grafico_espera(resultados):

    nomes = list(resultados.keys())
    valores = list(resultados.values())

    plt.figure(figsize=(6,4))
    plt.bar(nomes, valores)

    plt.title("Tempo Medio de Espera (Wq)")
    plt.ylabel("Wq")

    plt.savefig("resultados/tempo_espera.png")
    plt.close()


def grafico_sensibilidade(cenarios, filas):

    plt.figure(figsize=(8,4))
    plt.bar(cenarios, filas)

    plt.title("Analise de Sensibilidade")
    plt.ylabel("Lq")
    plt.xlabel("Cenarios")

    plt.xticks(rotation=20)

    plt.savefig("resultados/sensibilidade.png")
    plt.close()


def grafico_poisson_autossimilar(poisson, autossimilar):

    nomes = ["Poisson", "Autossimilar"]
    valores = [poisson, autossimilar]

    plt.figure(figsize=(6,4))
    plt.bar(nomes, valores)

    plt.title("Poisson x Autossimilar")
    plt.ylabel("Lq")

    plt.savefig("resultados/comparacao_poisson_autossimilar.png")
    plt.close()


def grafico_variancia_agregacao(tamanhos, variancias):

    plt.figure(figsize=(8,4))

    plt.plot(
        tamanhos,
        variancias,
        marker="o"
    )

    plt.title("Variancia por Agregacao Temporal")
    plt.xlabel("Janela de Agregacao")
    plt.ylabel("Variancia")

    plt.savefig("resultados/variancia_agregacao.png")
    plt.close()


def grafico_tempo_estados(estados, tempos):

    plt.figure(figsize=(6,4))

    plt.bar(estados, tempos)

    plt.title("Tempo Medio por Estado")
    plt.ylabel("Percentual (%)")

    plt.savefig("resultados/tempo_estados_markov.png")
    plt.close()