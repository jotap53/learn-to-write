"""
PARTE 1

# 02 — Contar pedidos atrasados

## Problema
Uma lista guarda há quantos dias cada pedido foi feito. Pedido com **mais de 30 dias** está atrasado. Conte quantos estão atrasados e quantos estão no prazo.

## Entrada e saída esperadas
**Parte 1**
- Tarefa: conte quantos pedidos estão atrasados (mais de 30 dias) e quantos estão no prazo.
- Entrada: `[31, 30, 90, 1]`
- Saída: `Atrasados: 2` e, na linha seguinte, `No prazo: 2`

## Onde procurar
- Página: [Tipos embutidos](https://docs.python.org/pt-br/3/library/stdtypes.html)
- Seção: Comparações
- Pergunta: qual é a diferença entre `>` e `>=`, e que tipo de valor uma comparação devolve?

Meu plano (antes do código):

"""

prazos = [31, 30, 90, 1]
atrasados = 0
no_prazo = 0

for dias in prazos:
    if dias > 30:
        atrasados = atrasados + 1
    else:
        no_prazo = no_prazo + 1

print(f'Atrasados: {atrasados}')
print(f'No prazo: {no_prazo}')
