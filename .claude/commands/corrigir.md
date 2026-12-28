---
description: Mostra no terminal a correção mínima do meu código, só depois do /revisar e de uma nova tentativa minha
argument-hint: "[exercício] [reconstrucao | variacao | solucao]"
---

Argumento recebido: $ARGUMENTS

Siga as regras do `CLAUDE.md`. Cumpra os passos na ordem e pare quando um deles mandar parar.

## 1. Identificar o arquivo
- Exercício do repositório: `exercicios/<fase>/<NN-nome>/`. Questão do beecrowd: `plataformas/beecrowd/NUMERO.py`.
- Se o argumento estiver vazio, se o número existir em mais de um lugar ou se mais de um arquivo da pasta tiver código meu, pergunte qual é.
- Se o arquivo estiver vazio (ou só com o comentário do link), diga que não há o que corrigir e pare.

## 2. Conferir se posso receber a correção
- **Beecrowd:** veja a coluna "Aceita?" da tabela "Plataformas" do `PROGRESSO.md`. Se a questão não estiver marcada como aceita, não corrija nem dê pistas: me direcione para o `/travei` e pare.
- **Todos:** só continue se eu já tiver passado pelo `/revisar` neste arquivo **e** alterado o código depois disso.
  - Confirme pela conversa atual, comparando o código revisado com o de agora. O histórico do git mostra que o arquivo mudou, mas não prova que houve revisão.
  - Se não tiver como confirmar, me pergunte e espere a resposta.
  - Se faltar uma das duas coisas, diga qual falta e pare, sem adiantar o que está errado.

## 3. Executar
- Execute meu código e mostre, lado a lado, o que ele produz e o que deveria produzir, usando a entrada e a saída esperadas do `exercicio.md` (ou os exemplos do `NUMERO.md`).
- Se o enunciado não trouxer a saída esperada, como na variação, calcule-a a partir das regras dele, executando uma solução fora do repositório. Não me mostre essa solução.
- Para testar outra entrada, use uma cópia fora do repositório. Nunca edite meu arquivo.
- Se o código estiver certo, diga isso e não invente correção. Pule o "Erros" do passo 4 e só cite melhoria de estilo se houver uma que valha a pena.

## 4. Corrigir
- Parta do meu código, com o mínimo de mudanças. Mantenha minha estrutura e meus nomes. Não reescreva do seu jeito.
- Não use recursos que ainda não estudei. Considere estudado o que aparece nos exercícios até este e nos meus próprios códigos. Na dúvida, use o recurso mais simples.
- Mostre a correção só no terminal. Nunca edite meu arquivo.
- Separe em duas partes, e omita a que estiver vazia:
  - **Erros:** o que faz o programa falhar ou dar resultado errado.
  - **Melhorias de estilo:** o que funciona, mas pode ficar mais claro. Diga que são opcionais.
- Mostre cada trecho neste formato:
  - **Antes:** meu trecho, com o número da linha.
  - **Depois:** o trecho com a mudança mínima.
  - **Por quê:** o motivo e o conceito envolvido, em uma ou duas frases.
- Antes de mostrar, aplique as mudanças em uma cópia fora do repositório e execute, para confirmar que a saída fica certa.
- Em questão aceita do beecrowd, comente só clareza e nomes de variáveis.

## 5. Registrar em "Refazer"
- Só registre se você mostrou a correção de algum erro. Se o código já estava certo, não registre.
- No `PROGRESSO.md`, use a seção abaixo. Se ela não existir, crie-a no fim do arquivo:

  ```
  ## Refazer

  | Exercício | Refazer em |
  |-----------|------------|
  ```

- Acrescente uma linha com o exercício e o arquivo (por exemplo, `01-somar-vendas (variacao.py)`) e a data de hoje mais 3 dias, no formato AAAA-MM-DD. Consulte a data no sistema. Se já houver uma linha para o mesmo arquivo, atualize a data em vez de duplicar.
- Não altere mais nada no `PROGRESSO.md`.
- Termine dizendo a data registrada.
