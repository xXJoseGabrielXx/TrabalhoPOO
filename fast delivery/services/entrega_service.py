# Regras de negocio das entregas

from modelos.entregador import Entregador

entregadores = []

def cadastrar_entregador(nome, telefone, veiculo, cnh):
    entregador = Entregador(nome, telefone, veiculo, cnh)
    entregadores.append(entregador)
    print('Entregador cadastrado com sucesso.')

def listar_entregadores():
    if len(entregadores) == 0:
        print('Nenhum entregador cadastrado.')
        return
    for e in entregadores:
        print(f'Nome: {e.get_nome()} | Veiculo: {e.get_veiculo()} | CNH: {e.get_cnh()}')
