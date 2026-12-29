"""
PARTE 2 (dia seguinte)

# 02 — Contar pedidos atrasados

## Problema
Uma lista guarda há quantos dias cada pedido foi feito. Pedido com **mais de 30 dias** está atrasado. Conte quantos estão atrasados e quantos estão no prazo.

## Entrada e saída esperadas
**Parte 2**
- Tarefa: a lista agora traz saldos de clientes. Conte quantos são negativos, quantos estão zerados e quantos são positivos.
- Entrada: `[150, -20, 0, -300, 80, -1]`
- Saída, uma por linha: `Negativos: 3`, `Zerados: 1` e `Positivos: 2`

## Onde procurar
- Página: [Tipos embutidos](https://docs.python.org/pt-br/3/library/stdtypes.html)
- Seção: Comparações
- Pergunta: qual é a diferença entre `>` e `>=`, e que tipo de valor uma comparação devolve?

Meu plano (antes do código):

"""

valores = [150, -20, 0, -300, 80, -1]
negativos, positivos, zerados = 0, 0, 0

for valor in valores:
    if valor < 0:
        negativos = negativos + 1
    elif valor > 0:
        positivos = positivos + 1
    else:
        zerados = zerados + 1

print(f'Negativos: {negativos}, Zerados: {zerados}, Positivos: {positivos}')
