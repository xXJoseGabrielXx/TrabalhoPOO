# Menus do sistema

def menu_principal():
    print('\n1 - Clientes')
    print('2 - Entregadores')
    print('3 - Pedidos')
    print('0 - Sair')
    return input('Opcao: ')

def menu_clientes():
    print('\n1 - Cadastrar cliente')
    print('2 - Listar clientes')
    print('3 - Buscar cliente')
    print('0 - Voltar')
    return input('Opcao: ')

def menu_entregadores():
    print('\n1 - Cadastrar entregador')
    print('2 - Listar entregadores')
    print('0 - Voltar')
    return input('Opcao: ')

def menu_pedidos():
    print('\n1 - Criar pedido')
    print('2 - Listar pedidos')
    print('3 - Atualizar status')
    print('0 - Voltar')
    return input('Opcao: ')

def menu_tipo_entrega():
    print('1 - Comum')
    print('2 - Expressa')
    print('3 - Premium')
    return input('Tipo de entrega: ')

def menu_status():
    print('1 - Em preparacao')
    print('2 - Saiu para entrega')
    print('3 - Entregue')
    print('4 - Cancelado')
    return input('Novo status: ')
