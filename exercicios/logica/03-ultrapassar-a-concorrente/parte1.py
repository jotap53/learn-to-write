"""
PARTE 1

# 03 — Ultrapassar a concorrente

## Problema
A loja A tem menos clientes que a loja B, mas ganha mais clientes por mês. Descubra em quantos meses a loja A **passa** a loja B e quantos clientes cada uma tem nesse mês. Empatar não é passar.

## Entrada e saída esperadas
**Parte 1**
- Tarefa: descubra em quantos meses a loja A passa a loja B e quantos clientes cada uma tem nesse mês.
- Entrada: loja A com `100` clientes, ganhando `30` por mês; loja B com `220`, ganhando `10` por mês
- Saída, uma por linha: `Meses: 7`, `Loja A: 310` e `Loja B: 290`

## Onde procurar
- Página: [Uma introdução informal ao Python](https://docs.python.org/pt-br/3/tutorial/introduction.html)
- Seção: 3.2. Primeiros passos para a programação
- Pergunta: em que momento a condição do `while` é verificada, e o que faz o laço parar?

Meu plano (antes do código):

"""

meses = 0
loja_a = 100
loja_b = 220

while loja_b >= loja_a:
    meses = meses + 1
    loja_a = loja_a + 30
    loja_b = loja_b + 10

print(f"Meses: {meses}\nLoja A: {loja_a}\nLoja B: {loja_b}")

"""
Por que funciona:

1. O laço continua quando a loja empata por que o ele está condicionado a duas questões: ser maior ou ser igual. No mês 6, as lojas empatam, obrigando o laço iterar mais uma vez.

2. No mês 7, a A ultrapassa a B, dessa maneira o algoritmo "se livra" do laço.
"""
