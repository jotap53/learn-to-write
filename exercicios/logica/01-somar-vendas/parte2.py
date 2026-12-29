"""
PARTE 2 (dia seguinte)

# 01 — Somar vendas

## Problema
Dada uma lista de vendas, some apenas as vendas **maiores que 100** e mostre o total.

## Entrada e saída esperadas
**Parte 2**
- Tarefa: some apenas as vendas entre 50 e 200, incluindo os dois limites, e mostre o total.
- Entrada: `[45, 120, 200, 210, 50, 199]`
- Saída: `Total das vendas entre 50 e 200: 569`

## Onde procurar
- Página: [Mais ferramentas de controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- Seção: 4.2. Instruções `for`
- Pergunta: em que ordem o `for` do Python percorre os itens de uma lista, e o que a variável do laço guarda a cada volta?

Meu plano (antes do código):

1. Colocar todas as vendas dentro de um array;

2. Para cada venda dentro da lista de vendas, o laço for irá pegar apenas os valores que estão entre 50 e 200.

3. Dentro do for, haverá um "if", dentro desse if terá as condições.

4. Por fim mostrará o valor.
"""

vendas = [45, 120, 200, 210, 50, 199]
total = 0

for venda in vendas:
    if venda >= 50 and venda <= 200:
        total = total + venda

print(f"Total das vendas entre 50 e 200: {total}")
