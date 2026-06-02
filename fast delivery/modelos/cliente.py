# Cliente herda de Pessoa

from modelos.pessoa import Pessoa

class Cliente(Pessoa):
    def __init__(self, nome, telefone, cpf, endereco):
        super().__init__(nome, telefone)
        self.__cpf = cpf
        self.__endereco = endereco

    def get_cpf(self):
        return self.__cpf

    def get_endereco(self):
        return self.__endereco

    def set_endereco(self, endereco):
        self.__endereco = endereco
