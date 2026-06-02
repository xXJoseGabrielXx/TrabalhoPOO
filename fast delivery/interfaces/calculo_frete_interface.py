# Interface que obriga todas as entregas a implementar calcular_frete

from abc import ABC, abstractmethod

class CalculoFreteInterface(ABC):
    @abstractmethod
    def calcular_frete(self, distancia):
        pass
