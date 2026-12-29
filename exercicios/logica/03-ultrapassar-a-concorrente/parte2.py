"""
PARTE 2 (dia seguinte)

# 03 — Ultrapassar a concorrente

## Problema
A loja A tem menos clientes que a loja B, mas ganha mais clientes por mês. Descubra em quantos meses a loja A **passa** a loja B e quantos clientes cada uma tem nesse mês. Empatar não é passar.

## Entrada e saída esperadas
**Parte 2**
- Tarefa: agora a loja B perde clientes. Descubra em quantos meses a loja A chega ao dobro de clientes da loja B, ou mais, e quantos cada uma tem.
- Entrada: loja A com `100` clientes, ganhando `30` por mês; loja B com `220`, perdendo `15` por mês
- Saída, uma por linha: `Meses: 6`, `Loja A: 280` e `Loja B: 130`

## Onde procurar
- Página: [Uma introdução informal ao Python](https://docs.python.org/pt-br/3/tutorial/introduction.html)
- Seção: 3.2. Primeiros passos para a programação
- Pergunta: em que momento a condição do `while` é verificada, e o que faz o laço parar?

Meu plano (antes do código):

1. a variável meses começará zerada, e as variáveis de cada loja começará com os números atuais, 100 e 220, respectivamente.

2. As iterações do laço agora continuarão sendo a soma para a loja A e a subtração para a loja B.
"""

meses = 0
loja_a = 100
loja_b = 220

while pow(2, loja_a) >= loja_b:
    meses = meses + 1
    loja_a = loja_a + 30
    loja_b = loja_b - 15
    
print(f"Meses: {meses}\nLoja A: {loja_a}\nLoja B: {loja_b}")
