import simpy
import random

class SistemaMMC:
    def __init__(self, env, taxa_chegada, taxa_servico, servidores):
        self.env = env
        self.servidor = simpy.Resource(env, capacity=servidores)

        self.taxa_chegada = taxa_chegada
        self.taxa_servico = taxa_servico

        self.tempos_espera = []
        self.tempos_sistema = []

    def atender(self):
        tempo_servico = random.expovariate(self.taxa_servico)
        yield self.env.timeout(tempo_servico)

    def processo_cliente(self):
        chegada = self.env.now

        with self.servidor.request() as req:
            yield req

            inicio = self.env.now
            self.tempos_espera.append(inicio - chegada)

            yield self.env.process(self.atender())

            saida = self.env.now
            self.tempos_sistema.append(saida - chegada)

    def gerar_clientes(self):
        while True:
            intervalo = random.expovariate(self.taxa_chegada)
            yield self.env.timeout(intervalo)

            self.env.process(self.processo_cliente())