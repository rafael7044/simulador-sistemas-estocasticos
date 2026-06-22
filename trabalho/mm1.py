import simpy
import random

class SistemaMM1:
    def __init__(self, env, taxa_chegada, taxa_servico):
        self.env = env
        self.servidor = simpy.Resource(env, capacity=1)

        self.taxa_chegada = taxa_chegada  # λ
        self.taxa_servico = taxa_servico  # μ

        self.tempos_espera = []
        self.tempos_sistema = []

    def atender(self, cliente):
        tempo_servico = random.expovariate(self.taxa_servico)
        yield self.env.timeout(tempo_servico)

    def processo_cliente(self, nome):
        chegada = self.env.now

        with self.servidor.request() as req:
            yield req

            inicio_atendimento = self.env.now

            self.tempos_espera.append(
                inicio_atendimento - chegada
            )

            yield self.env.process(
                self.atender(nome)
            )

            saida = self.env.now

            self.tempos_sistema.append(
                saida - chegada
            )

    def gerar_clientes(self):
        cliente = 0

        while True:
            intervalo = random.expovariate(
                self.taxa_chegada
            )

            yield self.env.timeout(intervalo)

            cliente += 1

            self.env.process(
                self.processo_cliente(
                    f"Cliente {cliente}"
                )
            )