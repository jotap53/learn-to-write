"""
PARTE 1

# 01 — Somar vendas

## Problema
Dada uma lista de vendas, some apenas as vendas **maiores que 100** e mostre o total.

## Entrada e saída esperadas
**Parte 1**
- Tarefa: some apenas as vendas maiores que 100 e mostre o total.
- Entrada: `[150, 100, 99, 500]`
- Saída: `Total das vendas acima de 100: 650`

## Onde procurar
- Página: [Mais ferramentas de controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- Seção: 4.2. Instruções `for`
- Pergunta: em que ordem o `for` do Python percorre os itens de uma lista, e o que a variável do laço guarda a cada volta?

Meu plano (antes do código):

Para cada venda em Vendas
Se a venda foi maior que 100
o total vai ser o total atual (que é 0) + venda (valor que for maior que 100)
"""

vendas = [150, 100, 99, 500]
total = 0

for venda in vendas:
    if venda > 100:
        total = total + venda

print(f'Total das vendas acima de 100: {total}')

"""
Minha previsão:
Minha previsão é que o rsultado será 250 + 320 = 570.

Onde travei:
Por hora, não travei em nada.
"""
