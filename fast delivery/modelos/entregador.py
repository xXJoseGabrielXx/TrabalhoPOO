# Entregador herda de Pessoa

from modelos.pessoa import Pessoa

class Entregador(Pessoa):
    def __init__(self, nome, telefone, veiculo, cnh):
        super().__init__(nome, telefone)
        self.__veiculo = veiculo
        self.__cnh = cnh

    def get_veiculo(self):
        return self.__veiculo

    def get_cnh(self):
        return self.__cnh
