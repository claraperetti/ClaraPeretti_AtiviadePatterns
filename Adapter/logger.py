from abc import ABC, abstractmethod


class Logger(ABC):

    @abstractmethod
    def info(self, message):
        pass

    @abstractmethod
    def error(self, message):
        pass