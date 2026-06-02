# Regras de negocio dos clientes

from modelos.cliente import Cliente

clientes = []

def cadastrar_cliente(nome, telefone, cpf, endereco):
    cliente = Cliente(nome, telefone, cpf, endereco)
    clientes.append(cliente)
    print('Cliente cadastrado com sucesso.')

def listar_clientes():
    if len(clientes) == 0:
        print('Nenhum cliente cadastrado.')
        return
    for c in clientes:
        print(f'Nome: {c.get_nome()} | CPF: {c.get_cpf()} | Tel: {c.get_telefone()} | End: {c.get_endereco()}')

def buscar_cliente(cpf):
    for c in clientes:
        if c.get_cpf() == cpf:
            return c
    return None
