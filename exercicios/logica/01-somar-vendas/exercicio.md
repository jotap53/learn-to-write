# 01 — Somar vendas

## Problema
Dada uma lista de vendas, some apenas as vendas **maiores que 100** e mostre o total.

1. Leia o `exemplo.py` e escreva em `plano.md` qual saída você espera. Só depois rode.
2. Feche o exemplo e reescreva o programa do zero em `reconstrucao.py`.

## Conceito treinado
Laço `for` sobre uma lista + `if` dentro do laço + variável acumuladora.

## Entrada e saída esperadas
Teste a sua reconstrução trocando a lista por esta:

- Entrada: `[150, 100, 99, 500]`
- Saída esperada: `Total das vendas acima de 100: 650`

## Onde procurar
- Página: [Mais ferramentas de controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- Seção: 4.2. Instruções `for`
- Pergunta: em que ordem o `for` do Python percorre os itens de uma lista, e o que a variável do laço guarda a cada volta?

## Minha previsão
Minha previsão é que o rsultado será 250 + 320 = 570.

## Lógica em português
Para cada venda em Vendas
Se a venda foi maior que 100
o total vai ser o total atual (que é 0) + venda (valor que for maior que 100)

## O que achei na documentação


## Onde travei
Por hora, não travei em nada.

## Variação (para o dia seguinte)
Resolva em `variacao.py`.

Uma loja tem as vendas `[45, 120, 200, 210, 50, 199]`. Some apenas as vendas **entre 50 e 200, incluindo os dois limites**, e mostre o total.
