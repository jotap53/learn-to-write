# 04 — Faixas de frete

## Problema
O frete depende do peso do pacote:

| Peso | Frete |
|------|-------|
| até 1 kg | 10 |
| acima de 1 kg até 5 kg | 25 |
| acima de 5 kg | 40 |

Para cada peso de uma lista, mostre o peso e o frete.

1. Leia o `exemplo.py` e escreva na seção "Minha previsão", mais abaixo, qual saída você espera. Só depois rode.
2. Feche o exemplo e reescreva o programa do zero em `reconstrucao.py`.

## Conceito treinado
`if` / `elif` / `else`: escolher **uma** entre várias faixas.

## Entrada e saída esperadas
Teste a sua reconstrução trocando a lista por esta:

- Entrada: `[1, 1.01, 5, 5.5]`
- Saída esperada:
  ```
  1 kg -> frete 10
  1.01 kg -> frete 25
  5 kg -> frete 25
  5.5 kg -> frete 40
  ```

## Onde procurar
- Página: [Mais ferramentas de controle de fluxo](https://docs.python.org/pt-br/3/tutorial/controlflow.html)
- Seção: 4.1. Instruções `if`
- Pergunta: quando mais de uma condição de um `if`/`elif` seria verdadeira, quantos blocos são executados?

## Minha previsão

## Lógica em português

## O que achei na documentação

## Onde travei

## Variação (para o dia seguinte)
Resolva em `variacao.py`.

As notas de uma turma são `[9.5, 7, 6.9, 5, 3]`. Classifique cada nota: **A** se for 9 ou mais, **B** se for 7 ou mais, **C** se for 5 ou mais e **D** nos outros casos. Mostre cada nota com a sua letra e, no final, quantas notas ficaram com **A**.
