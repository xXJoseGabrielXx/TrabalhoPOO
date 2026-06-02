# Classes de entrega implementam a interface de calculo de frete

from interfaces.calculo_frete_interface import CalculoFreteInterface

class EntregaComum(CalculoFreteInterface):
    def calcular_frete(self, distancia):
        return distancia * 1.5

class EntregaExpressa(CalculoFreteInterface):
    def calcular_frete(self, distancia):
        return distancia * 3

class EntregaPremium(CalculoFreteInterface):
    def calcular_frete(self, distancia):
        return distancia * 5 + 20
