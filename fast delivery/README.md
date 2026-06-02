# FastDelivery Express

Sistema de gerenciamento de entregas urbanas desenvolvido em Python com POO.

## Tecnologias utilizadas

- Python 3
- Git
- GitHub

## Como executar

```
cd fast_delivery
python main.py
```

## Estrutura de pastas

```
fast_delivery/
├── main.py              - ponto de entrada do sistema
├── modelos/             - classes principais (Pessoa, Cliente, Entregador, Pedido, Entrega)
├── interfaces/          - interface de calculo de frete
├── services/            - regras de negocio (cadastro, listagem, busca)
└── util/                - funcoes auxiliares (menu, validacao, formatacao)
```

## Conceitos de POO utilizados

**Heranca**: Cliente e Entregador herdam os atributos nome e telefone da classe Pessoa.

**Interface**: CalculoFreteInterface define o metodo calcular_frete() que todas as entregas sao obrigadas a implementar.

**Polimorfismo**: EntregaComum, EntregaExpressa e EntregaPremium implementam calcular_frete() de forma diferente, cada uma com sua propria formula.

**Encapsulamento**: todos os atributos das classes sao privados (self.__atributo) e acessados por getters e setters.

## Exemplos de uso

Criar pedido para cliente com CPF 12345678901, 10kg, 5km, entrega expressa:
- frete = 5 * 3 = R$15.00

Criar pedido com entrega premium, 8km:
- frete = 8 * 5 + 20 = R$60.00
