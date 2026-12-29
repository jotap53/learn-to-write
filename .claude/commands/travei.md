---
description: Dá uma ajuda por vez quando eu travo, da pista conceitual ao exemplo de um problema diferente
argument-hint: "[exercício ou questão] [1 | 2] [o que já tentei]"
---

Argumento recebido: $ARGUMENTS

Siga as regras do `CLAUDE.md`.

## 1. Entender onde travei
- Descubra o exercício e a parte (1 ou 2), ou a questão, pelo argumento ou pela conversa. Se não der, pergunte.
- Leia o `.enunciado.md` e, no arquivo da parte (`parte1.py` ou `parte2.py`), meu código e o que escrevi em "Meu plano (antes do código)". Em questão do beecrowd sem `NUMERO.md`, peça o print pelo `/questao` e pare.
- Se o plano da parte estiver vazio, peça que eu o escreva e pare, mesmo que já haja código. Se eu disser que não consigo planejar, dê a ajuda 1. Isso não vale para questões do beecrowd.
- Se eu ainda não disse o que tentei, pergunte e pare. Não dê ajuda junto com a pergunta. Código na parte ou texto em "Meu plano (antes do código)" já conta como resposta.

## 2. Dar uma única ajuda
Siga esta ordem, um nível por vez:
1. **Pista conceitual:** uma ideia ou pergunta que me faça enxergar o próximo passo, sem código.
2. **Documentação:** a página oficial em português, no nível de detalhe que o `CLAUDE.md` define para o número do exercício. Em questão do beecrowd, só a página. Confirme que ela existe e nunca diga qual trecho resolve o problema.
3. **Pseudocódigo:** os passos em português, sem sintaxe de Python.
4. **Exemplo de um problema diferente:** código curto que usa o mesmo conceito, com outro enunciado. Não pode virar a resposta só trocando nomes e valores.

- Comece pelo nível 1. Só avance se eu voltar dizendo que tentei e continuo travado, um nível por vez, mesmo que eu peça para pular.
- Se a conversa não mostrar em que nível paramos, pergunte qual foi a última ajuda que recebi.
- Se eu travar em outro ponto do mesmo exercício, recomece do nível 1.
- Diga qual nível está dando (por exemplo, "Ajuda 1 de 4: pista conceitual") e pare. Peça que eu tente antes de voltar.

## 3. Depois do nível 4
- **Exercício do repositório:** só mostre a solução se eu pedir, e só no terminal. Depois registre o exercício e a parte na seção "Refazer" do `PROGRESSO.md`, do mesmo jeito que o passo 5 do `/corrigir`: data de hoje mais 3 dias, sem duplicar linha.
- **Questão do beecrowd ainda não aceita:** nunca mostre a solução, mesmo que eu peça. Dê outro exemplo de um problema diferente ou me ajude a dividir a questão em partes menores.

## Limites
- Nunca edite meus arquivos. No `PROGRESSO.md`, só mexa na lista "Refazer", e só no caso acima.
- Se perceber um erro que não tem a ver com o ponto em que travei, não conte: sugira o `/revisar` depois.
