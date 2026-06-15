from logger import Logger


class LegacyLoggerAdapter(Logger):

    def __init__(self, legacy_logger):
        self._legacy_logger = legacy_logger

    def info(self, message):
        self._legacy_logger.log("INFO", message)

    def error(self, message):
        self._legacy_logger.log("ERROR", message)