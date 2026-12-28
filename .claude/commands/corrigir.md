---
description: Mostra no terminal a correção mínima do meu código, só depois do /revisar e de uma nova tentativa minha
argument-hint: "[exercício] [1 | 2]"
---

Argumento recebido: $ARGUMENTS

Siga as regras do `CLAUDE.md`. Cumpra os passos na ordem e pare quando um deles mandar parar.

## 1. Identificar o código
- Exercício do repositório: `exercicios/<fase>/<NN-nome>/codigo.py`, Parte 1 ou Parte 2 (o segundo argumento). Questão do beecrowd: `plataformas/beecrowd/NUMERO.py`.
- Se o argumento estiver vazio, se o número existir em mais de um lugar ou se as duas partes tiverem código meu e eu não disser qual, pergunte.
- Se a parte só tiver comentários (ou o arquivo do beecrowd, só o link), diga que não há o que corrigir e pare.

## 2. Conferir se posso receber a correção
- **Beecrowd:** veja a coluna "Aceita?" da tabela "Plataformas" do `PROGRESSO.md`. Se a questão não estiver marcada como aceita, não corrija nem dê pistas: me direcione para o `/travei` e pare.
- **Todos:** só continue se eu já tiver passado pelo `/revisar` nesta parte **e** alterado o código depois disso.
  - Confirme pela conversa atual, comparando o código revisado com o de agora. O histórico do git mostra que o arquivo mudou, mas não prova que houve revisão.
  - Se não tiver como confirmar, me pergunte e espere a resposta.
  - Se faltar uma das duas coisas, diga qual falta e pare, sem adiantar o que está errado.

## 3. Executar
- Execute meu código e mostre, lado a lado, o que ele produz e o que deveria produzir, usando a entrada e a saída esperadas da parte, no `.enunciado.md` (ou os exemplos do `NUMERO.md`).
- Execute o `codigo.py` inteiro e separe a saída de cada parte. Se uma parte atrapalhar a outra, execute só a parte pedida, em uma cópia fora do repositório, e me avise.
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

- Acrescente uma linha com o exercício e a parte (por exemplo, `01-somar-vendas (Parte 2)`) e a data de hoje mais 3 dias, no formato AAAA-MM-DD. Consulte a data no sistema. Se já houver uma linha para a mesma parte, atualize a data em vez de duplicar.
- Não altere mais nada no `PROGRESSO.md`.
- Termine dizendo a data registrada.
