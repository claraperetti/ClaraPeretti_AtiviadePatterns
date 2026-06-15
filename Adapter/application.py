class Application:

    def __init__(self, logger):
        self.logger = logger

    def run(self):
        self.logger.info("Iniciando aplicação")
        self.logger.error("Falha ao conectar no banco")