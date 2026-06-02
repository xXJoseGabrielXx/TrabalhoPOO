import sys
sys.path.insert(0, '.')

from services.cliente_service import cadastrar_cliente, listar_clientes, buscar_cliente
from services.pedido_service import criar_pedido, listar_pedidos, atualizar_status
from services.entrega_service import cadastrar_entregador, listar_entregadores
from modelos.entrega import EntregaComum, EntregaExpressa, EntregaPremium
from util.menu import menu_principal, menu_clientes, menu_entregadores, menu_pedidos, menu_tipo_entrega, menu_status
from util.validador import cpf_valido, valor_positivo
from util.formatador import formatar_titulo

# --- fluxos de clientes ---

def fluxo_clientes():
    while True:
        opcao = menu_clientes()
        if opcao == '1':
            formatar_titulo('Cadastrar Cliente')
            nome = input('Nome: ')
            cpf = input('CPF (somente numeros): ')
            if not cpf_valido(cpf):
                print('CPF invalido.')
                continue
            telefone = input('Telefone: ')
            endereco = input('Endereco: ')
            cadastrar_cliente(nome, telefone, cpf, endereco)
        elif opcao == '2':
            formatar_titulo('Listar Clientes')
            listar_clientes()
        elif opcao == '3':
            formatar_titulo('Buscar Cliente')
            cpf = input('CPF: ')
            cliente = buscar_cliente(cpf)
            if cliente:
                print(f'Nome: {cliente.get_nome()} | Tel: {cliente.get_telefone()} | End: {cliente.get_endereco()}')
            else:
                print('Cliente nao encontrado.')
        elif opcao == '0':
            break

# --- fluxos de entregadores ---

def fluxo_entregadores():
    while True:
        opcao = menu_entregadores()
        if opcao == '1':
            formatar_titulo('Cadastrar Entregador')
            nome = input('Nome: ')
            telefone = input('Telefone: ')
            veiculo = input('Veiculo: ')
            cnh = input('CNH: ')
            cadastrar_entregador(nome, telefone, veiculo, cnh)
        elif opcao == '2':
            formatar_titulo('Listar Entregadores')
            listar_entregadores()
        elif opcao == '0':
            break

# --- fluxos de pedidos ---

def fluxo_pedidos():
    while True:
        opcao = menu_pedidos()
        if opcao == '1':
            formatar_titulo('Criar Pedido')
            cpf = input('CPF do cliente: ')
            cliente = buscar_cliente(cpf)
            if not cliente:
                print('Cliente nao encontrado.')
                continue
            try:
                peso = float(input('Peso (kg): '))
                distancia = float(input('Distancia (km): '))
            except ValueError:
                print('Valor invalido.')
                continue
            if not valor_positivo(peso) or not valor_positivo(distancia):
                print('Peso e distancia devem ser positivos.')
                continue
            tipo = menu_tipo_entrega()
            if tipo == '1':
                entrega = EntregaComum()
            elif tipo == '2':
                entrega = EntregaExpressa()
            elif tipo == '3':
                entrega = EntregaPremium()
            else:
                print('Tipo invalido.')
                continue
            criar_pedido(cliente, peso, distancia, entrega)
        elif opcao == '2':
            formatar_titulo('Listar Pedidos')
            listar_pedidos()
        elif opcao == '3':
            formatar_titulo('Atualizar Status')
            try:
                codigo = int(input('Codigo do pedido: '))
            except ValueError:
                print('Codigo invalido.')
                continue
            opcao_status = menu_status()
            status_opcoes = {
                '1': 'Em preparacao',
                '2': 'Saiu para entrega',
                '3': 'Entregue',
                '4': 'Cancelado'
            }
            if opcao_status in status_opcoes:
                atualizar_status(codigo, status_opcoes[opcao_status])
            else:
                print('Opcao invalida.')
        elif opcao == '0':
            break

# --- programa principal ---

def main():
    while True:
        opcao = menu_principal()
        if opcao == '1':
            fluxo_clientes()
        elif opcao == '2':
            fluxo_entregadores()
        elif opcao == '3':
            fluxo_pedidos()
        elif opcao == '0':
            print('Saindo...')
            break
        else:
            print('Opcao invalida.')

main()
