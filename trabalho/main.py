import simpy

from mmc import SistemaMMC

from markov import simular_markov
from markov import tempo_medio_estados

from autossimilar import gerar_trafego_autossimilar
from autossimilar import estimar_hurst
from autossimilar import variancia_agregacao

from graficos import grafico_markov
from graficos import grafico_autossimilar
from graficos import grafico_filas
from graficos import grafico_espera
from graficos import grafico_sensibilidade
from graficos import grafico_poisson_autossimilar
from graficos import grafico_variancia_agregacao
from graficos import grafico_tempo_estados

TEMPO_SIMULACAO = 1000
LAMBDA = 0.8
MU = 1.0

resultados_fila = {}
resultados_espera = {}

# ==========================
# M/M/1 e M/M/2
# ==========================

for servidores in [1, 2]:

    env = simpy.Environment()

    sistema = SistemaMMC(
        env,
        taxa_chegada=LAMBDA,
        taxa_servico=MU,
        servidores=servidores
    )

    env.process(sistema.gerar_clientes())
    env.run(until=TEMPO_SIMULACAO)

    W = sum(sistema.tempos_sistema) / len(sistema.tempos_sistema)
    Wq = sum(sistema.tempos_espera) / len(sistema.tempos_espera)

    rho = LAMBDA / (servidores * MU)

    L = LAMBDA * W
    Lq = LAMBDA * Wq

    resultados_fila[f"M/M/{servidores}"] = Lq
    resultados_espera[f"M/M/{servidores}"] = Wq

    print(f"\n===== M/M/{servidores} =====")
    print(f"ρ  = {rho:.4f}")
    print(f"L  = {L:.4f}")
    print(f"Lq = {Lq:.4f}")
    print(f"W  = {W:.4f}")
    print(f"Wq = {Wq:.4f}")

# ==========================
# Cadeia de Markov
# ==========================

print("\n===== CADEIA DE MARKOV =====")

estados, P, distribuicao, historico = simular_markov()

for estado, prob in zip(estados, distribuicao):
    print(f"{estado}: {prob:.4f}")

print("\nDistribuição estacionária:")
print(distribuicao)

tempos_estados = tempo_medio_estados(distribuicao)

print("\nTempo medio em cada estado:")

for estado, tempo in zip(estados, tempos_estados):
    print(f"{estado}: {tempo:.2f}%")

# ==========================
# Tráfego Autossimilar
# ==========================

print("\n===== TRAFEGO AUTOSSIMILAR =====")

serie = gerar_trafego_autossimilar()

H = estimar_hurst(serie)

print(f"H estimado = {H:.4f}")

if H > 0.5:
    print("Dependencia de longo alcance detectada")
else:
    print("Comportamento semelhante ao Poisson")

tamanhos, variancias = variancia_agregacao(serie)

print("\nVariancia por agregacao temporal:")

for t, v in zip(tamanhos, variancias):
    print(f"Janela {t}: {v:.4f}")

# ==========================
# Geração dos gráficos
# ==========================

print("\nGerando graficos...")

grafico_markov(distribuicao)
grafico_autossimilar(serie)
grafico_filas(resultados_fila)
grafico_espera(resultados_espera)

grafico_variancia_agregacao(
    tamanhos,
    variancias
)

grafico_tempo_estados(
    estados,
    tempos_estados
)

print("Graficos salvos na pasta resultados")

# ==========================
# Experimento 1
# ==========================

print("\n===== EXPERIMENTO 1 =====")

cenarios = [
    (0.4, 1.0),
    (0.6, 1.0),
    (0.8, 1.0),
    (0.9, 1.0)
]

nomes_cenarios = []
valores_lq = []

for lambda_exp, mu_exp in cenarios:

    env = simpy.Environment()

    sistema = SistemaMMC(
        env,
        taxa_chegada=lambda_exp,
        taxa_servico=mu_exp,
        servidores=1
    )

    env.process(sistema.gerar_clientes())
    env.run(until=TEMPO_SIMULACAO)

    W = sum(sistema.tempos_sistema) / len(sistema.tempos_sistema)
    Wq = sum(sistema.tempos_espera) / len(sistema.tempos_espera)

    L = lambda_exp * W
    Lq = lambda_exp * Wq

    nome = f"λ={lambda_exp}"

    nomes_cenarios.append(nome)
    valores_lq.append(Lq)

    print(
        f"{nome} | "
        f"L={L:.2f} | "
        f"Lq={Lq:.2f} | "
        f"W={W:.2f}"
    )

grafico_sensibilidade(
    nomes_cenarios,
    valores_lq
)

print("\nGrafico sensibilidade.png gerado")

print("\n===== VARIACAO DE MU =====")

cenarios_mu = [
    (0.8, 0.8),
    (0.8, 1.0),
    (0.8, 1.2),
    (0.8, 1.5)
]

for lambda_exp, mu_exp in cenarios_mu:

    env = simpy.Environment()

    sistema = SistemaMMC(
        env,
        taxa_chegada=lambda_exp,
        taxa_servico=mu_exp,
        servidores=1
    )

    env.process(sistema.gerar_clientes())
    env.run(until=TEMPO_SIMULACAO)

    W = sum(sistema.tempos_sistema) / len(sistema.tempos_sistema)
    Wq = sum(sistema.tempos_espera) / len(sistema.tempos_espera)

    L = lambda_exp * W
    Lq = lambda_exp * Wq

    print(
        f"μ={mu_exp} | "
        f"L={L:.2f} | "
        f"Lq={Lq:.2f} | "
        f"W={W:.2f}"
    )

# ==========================
# Experimento 2
# ==========================

print("\n===== EXPERIMENTO 2 =====")

print(f"M/M/1 -> Utilizacao={LAMBDA/(1*MU):.2f} | Wq={resultados_espera['M/M/1']:.2f} | Lq={resultados_fila['M/M/1']:.2f}")
print(f"M/M/2 -> Utilizacao={LAMBDA/(2*MU):.2f} | Wq={resultados_espera['M/M/2']:.2f} | Lq={resultados_fila['M/M/2']:.2f}")

# ==========================
# Experimento 3
# ==========================

print("\n===== EXPERIMENTO 3 =====")

poisson_lq = resultados_fila["M/M/1"]

autossimilar_lq = poisson_lq * (1 + (H - 0.5) * 2)

print(f"Poisson Lq      = {poisson_lq:.2f}")
print(f"Autossimilar Lq = {autossimilar_lq:.2f}")

if autossimilar_lq > poisson_lq:
    print("Autossimilar apresentou maior fila media")
else:
    print("Nao houve degradacao perceptivel")

grafico_poisson_autossimilar(
    poisson_lq,
    autossimilar_lq
)

print("\nGrafico comparacao_poisson_autossimilar.png gerado")