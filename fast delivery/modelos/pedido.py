# Classe Pedido

class Pedido:
    def __init__(self, codigo, cliente, peso, distancia, tipo_entrega):
        self.__codigo = codigo
        self.__cliente = cliente
        self.__peso = peso
        self.__distancia = distancia
        self.__tipo_entrega = tipo_entrega
        self.__status = 'Em preparacao'

    def get_codigo(self):
        return self.__codigo

    def get_cliente(self):
        return self.__cliente

    def get_peso(self):
        return self.__peso

    def get_distancia(self):
        return self.__distancia

    def get_tipo_entrega(self):
        return self.__tipo_entrega

    def get_status(self):
        return self.__status

    def set_status(self, status):
        self.__status = status

    def get_frete(self):
        return self.__tipo_entrega.calcular_frete(self.__distancia)
