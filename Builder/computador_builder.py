from computador import Computador


class ComputadorBuilder:
    def __init__(self):
        self.processador = None
        self.memoria_ram = None
        self.armazenamento = None
        self.placa_video = "N/A"
        self.sistema_operacional = "N/A"

    def set_processador(self, processador):
        self.processador = processador
        return self

    def set_memoria_ram(self, memoria_ram):
        self.memoria_ram = memoria_ram
        return self

    def set_armazenamento(self, armazenamento):
        self.armazenamento = armazenamento
        return self

    def set_placa_video(self, placa_video):
        self.placa_video = placa_video
        return self

    def set_sistema_operacional(self, sistema_operacional):
        self.sistema_operacional = sistema_operacional
        return self

    def build(self):
        return Computador(
            self.processador,
            self.memoria_ram,
            self.armazenamento,
            self.placa_video,
            self.sistema_operacional
        )