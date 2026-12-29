---
description: Transcreve o print de uma questão do beecrowd para plataformas/beecrowd/NUMERO.md, ou indica a próxima questão quando chamado sem print e sem número
argument-hint: "[NUMERO | pular] (anexe o print da questão)"
---

Argumento recebido: $ARGUMENTS

Escolha o modo:
- **Modo A (próxima questão):** não anexei print **e** o argumento está vazio ou é só `pular`.
- **Modo B (transcrição):** anexei um print, ou passei um número.

## Modo A: indicar a próxima questão

1. Leia a tabela "Plataformas" do `PROGRESSO.md` e liste os arquivos em `plataformas/beecrowd/`.
2. A **última questão** é a da última linha preenchida da tabela. Se houver um `NUMERO.py` em `plataformas/beecrowd/` que ainda não está na tabela, a última é esse número, e ele conta como **não aceito**.
3. Se a última questão **não foi aceita**, me lembre dela (número e link) e pare. Não indique outra.
   Exceção: se o argumento for `pular`, siga para o passo 4. A questão pulada continua pendente.
4. Se a última foi aceita, se pedi para pular ou se não há nenhuma, a **próxima** é o maior número que aparece na tabela ou em `plataformas/beecrowd/`, mais 1. Se não houver nenhum, a próxima é a **1001**.
5. Se `plataformas/beecrowd/NUMERO.py` da próxima ainda não existir, crie-o contendo apenas esta linha:
   `"""https://judge.beecrowd.com/pt/problems/view/NUMERO"""`
6. Me passe o link e pare.
   - Não acesse o site.
   - Não crie o `NUMERO.md`: ele só nasce quando eu mandar o print.
   - Não diga nada sobre o conteúdo da questão.

## Modo B: transcrever o print

1. Descubra o NUMERO pelo argumento acima ou pelo print. Se não houver nenhum dos dois, ou se eles divergirem, pergunte antes de criar qualquer arquivo. Se veio um número mas nenhum print, peça o print.
2. Crie `plataformas/beecrowd/NUMERO.md` com a transcrição fiel do print, nestas seções:
   - `# NUMERO - <título da questão>`
   - `## Enunciado`
   - `## Entrada`
   - `## Saída`
   - `## Exemplos`: cada exemplo de entrada e de saída em bloco de código, preservando espaços e quebras de linha.
   Copie o texto como está no print. Não resuma, não reescreva e não corrija.
3. Se algo estiver cortado, ilegível ou faltando (uma seção, uma linha, um exemplo), não complete por conta própria. Marque o ponto no arquivo com `[ILEGÍVEL]` ou `[CORTADO]` e me avise do que faltou, para eu mandar outro print.
4. Se `plataformas/beecrowd/NUMERO.md` já existir, me mostre o que mudaria e pergunte antes de sobrescrever.
5. Se `plataformas/beecrowd/NUMERO.py` ainda não existir, crie-o contendo apenas esta linha:
   `"""https://judge.beecrowd.com/pt/problems/view/NUMERO"""`
   Se já existir, não toque nele.
6. Não acrescente dicas, conceito envolvido, estratégia nem código, nem no `.md`, nem no `.py`, nem na resposta.
7. Ao terminar, diga só quais arquivos foram criados e se houve trechos cortados ou ilegíveis.

## Nos dois modos
- Nunca edite um `NUMERO.py` que já existe.
- Nunca preencha o `PROGRESSO.md`: quem preenche sou eu.
