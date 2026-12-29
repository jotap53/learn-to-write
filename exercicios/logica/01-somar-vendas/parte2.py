"""
PARTE 2 (dia seguinte)

Tarefa: some apenas as vendas entre 50 e 200, incluindo os dois limites,
e mostre o total.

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
