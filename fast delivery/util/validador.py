# Funcoes de validacao

def cpf_valido(cpf):
    return cpf.isdigit() and len(cpf) == 11

def valor_positivo(valor):
    return valor > 0
