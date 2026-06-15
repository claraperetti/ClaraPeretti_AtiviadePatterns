class Computador:
    def __init__(self, processador, memoria_ram, armazenamento,
                 placa_video="N/A", sistema_operacional="N/A"):
        self.processador = processador
        self.memoria_ram = memoria_ram
        self.armazenamento = armazenamento
        self.placa_video = placa_video
        self.sistema_operacional = sistema_operacional

    def exibir(self):
        print(f"Processador: {self.processador}")
        print(f"RAM: {self.memoria_ram}")
        print(f"Armazenamento: {self.armazenamento}")
        print(f"Placa de vídeo: {self.placa_video}")
        print(f"Sistema operacional: {self.sistema_operacional}")