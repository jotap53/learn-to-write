---
description: Executa meu código, diz se funciona e aponta o problema e o conceito, sem mostrar a correção
argument-hint: "[exercício ou questão] [1 | 2]"
---

Argumento recebido: $ARGUMENTS

Siga as regras do `CLAUDE.md`.

## 1. Identificar o código
- Exercício do repositório: `exercicios/<fase>/<NN-nome>/codigo.py`, Parte 1 ou Parte 2 (o segundo argumento). Questão do beecrowd: `plataformas/beecrowd/NUMERO.py`.
- Se o argumento estiver vazio, se o número existir em mais de um lugar ou se as duas partes tiverem código meu e eu não disser qual, pergunte.
- Se a parte só tiver comentários (ou o arquivo do beecrowd, só o link), diga que não há o que revisar e pare. Se eu não souber como começar, o caminho é o `/travei`.

## 2. Executar
- Execute meu código antes de dizer qualquer coisa sobre ele.
- Compare o resultado com a entrada e a saída esperadas da parte, no `.enunciado.md`, ou com os exemplos do `NUMERO.md`. Se o `NUMERO.md` não existir, peça o print da questão pelo `/questao` e pare.
- Execute o `codigo.py` inteiro e separe a saída de cada parte. Se uma parte atrapalhar a outra, execute só a parte pedida, em uma cópia fora do repositório, e me avise.
- Teste também os casos de limite do enunciado (valor igual ao limite, lista com um item só), em uma cópia fora do repositório. Só cobre o que o enunciado pede.

## 3. Responder
- **Plano** (não vale para questões do beecrowd): se "Meu plano (antes do código)" estiver vazio na parte revisada, avise na primeira linha da resposta e revise normalmente. Se houver plano, diga onde o código se afastou dele, sem mostrar a correção.
- **Funciona?** Sim, não ou em parte. Mostre o que o código produziu e o que deveria produzir.
- **Problemas**, do mais grave para o menos grave. Para cada um: a linha, o que acontece de errado e o conceito envolvido.
- **Estilo**, separado dos problemas e só se valer a pena: no máximo dois pontos sobre clareza ou nomes.
- Se estiver certo, diga isso e não invente problema.

## Limites
- Não mostre a correção: nem código corrigido, nem pseudocódigo, nem a frase que entrega a mudança (por exemplo, "troque X por Y").
- Nunca edite meus arquivos nem o `PROGRESSO.md`.
- Não elogie código ruim nem diga que está certo sem executar.
- Em questão do beecrowd, passar nos exemplos não garante que ela será aceita. Diga isso. Se ela já foi aceita, comente só clareza e nomes de variáveis.

## Próximo passo
- Se houver problema, termine pedindo que eu altere o código e tente de novo. Se eu não souber o que fazer, indique o `/travei`. O `/corrigir` só vale depois de uma nova tentativa minha.
- Se estiver certo, lembre que falta eu preencher a linha no `PROGRESSO.md`, caso ela ainda não exista.
