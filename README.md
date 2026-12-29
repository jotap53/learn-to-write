# Learn to Write

## O que é
Meu repositório de estudo para voltar a escrever Python com autonomia. Reúne exercícios em três fases, nesta ordem: lógica, programação orientada a objetos e estruturas de dados. Também guarda minhas soluções de questões do [beecrowd](https://judge.beecrowd.com/pt).

## Por que existe
Entendo código quando leio, mas minha escrita está enferrujada: ainda preciso consultar até para escrever um `for` com `if` ou uma função com `return`. Aqui eu treino escrever do zero, 1 hora por dia.

## Como funciona
Cada exercício fica em `exercicios/<fase>/<NN-nome>/` e tem três arquivos:

- `.enunciado.md`: o problema, a entrada e a saída esperadas e onde procurar na documentação.
- `parte1.py` e `parte2.py`: meu plano (antes do código) e meu código de cada parte.

Todo exercício tem duas partes. A Parte 2 fica para o dia seguinte e muda ao menos uma regra da Parte 1.

O Claude Code atua como mentor: cria os enunciados, revisa e dá uma ajuda por vez, só quando eu peço. O código dos exercícios sou eu que escrevo. Os comandos são:

| Comando | Para que serve |
|---------|----------------|
| `/hoje` | Diz o que estudar no dia |
| `/questao` | Indica a próxima questão do beecrowd ou transcreve o print de uma |
| `/travei` | Dá uma ajuda por vez, sem entregar a solução |
| `/revisar` | Executa meu código e aponta o problema, sem mostrar a correção |
| `/corrigir` | Mostra a correção mínima, só depois de uma revisão e de uma nova tentativa |

As regras da mentoria estão no [CLAUDE.md](CLAUDE.md), e o que já fiz está no [PROGRESSO.md](PROGRESSO.md).
