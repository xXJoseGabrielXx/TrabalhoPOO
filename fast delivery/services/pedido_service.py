# Regras de negocio dos pedidos

from modelos.pedido import Pedido

pedidos = []
contador_codigo = 1

def criar_pedido(cliente, peso, distancia, tipo_entrega):
    global contador_codigo
    pedido = Pedido(contador_codigo, cliente, peso, distancia, tipo_entrega)
    pedidos.append(pedido)
    contador_codigo += 1
    print(f'Pedido {pedido.get_codigo()} criado. Frete: R${pedido.get_frete():.2f}')

def listar_pedidos():
    if len(pedidos) == 0:
        print('Nenhum pedido cadastrado.')
        return
    for p in pedidos:
        print(f'Cod: {p.get_codigo()} | Cliente: {p.get_cliente().get_nome()} | Status: {p.get_status()} | Frete: R${p.get_frete():.2f}')

def atualizar_status(codigo, novo_status):
    for p in pedidos:
        if p.get_codigo() == codigo:
            p.set_status(novo_status)
            print('Status atualizado.')
            return
    print('Pedido nao encontrado.')
