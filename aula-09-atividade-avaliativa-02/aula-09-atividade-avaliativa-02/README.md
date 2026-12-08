# Aula 09 — Atividade Avaliativa 02 (Prova de Árvores Binárias de Busca)

## Contexto

Esta aula corresponde à **segunda atividade avaliativa** da disciplina, aplicada em 09/10/2025 (2ª etapa), com 5 questões sobre **Árvores Binárias de Busca (ABB)**: construção a partir de entrada do usuário, cálculo de altura, cálculo de nível de um valor, combinação de duas árvores e visualização gráfica com PyQt6. O enunciado completo está em [`desafio.pdf`](desafio.pdf).

O material enviado contém **duas versões de resposta**, preservadas em pastas separadas:

- [`respostas/`](respostas/) — um conjunto mais completo e corrigido de soluções, cobrindo as 5 questões, incluindo uma versão alternativa da Questão 4 e a interface gráfica da Questão 5.
- [`prova-diego/`](prova-diego/) — os arquivos organizados questão a questão como aparentam ter sido efetivamente respondidos na prova, cada um nomeado conforme a questão correspondente.

Testei todos os scripts executáveis via terminal (Questões 1 a 4) com entradas de exemplo para confirmar o comportamento descrito abaixo. A Questão 5 depende da biblioteca `PyQt6` e de um ambiente gráfico, então não pôde ser executada de ponta a ponta neste ambiente (sem display); nesse caso, validei a sintaxe (`py_compile`) e revisei a lógica manualmente — mais detalhes na seção da Questão 5.

## Atividades práticas

### Questão 1 — Construção da ABB a partir da entrada do usuário

O enunciado pede para modificar o código-base (com `class No`) de forma a ler uma sequência de inteiros do console e montar a árvore, usando o primeiro valor como raiz. A solução usa dicionários Python (`{"valor": ..., "esquerda": ..., "direita": ...}`) em vez de uma classe — uma escolha de implementação válida e equivalente, só muda a estrutura de dados usada para representar o nó.

Arquivo de referência: [`respostas/questao_01_construir_abb.py`](respostas/questao_01_construir_abb.py) (também presente, de forma consolidada, em `questao_01_a_04_arvore_completa.py`).

Testado com a entrada `50 30 70 20 40 60 80`:

```
Raiz: 50

├ 30
    ├ 20
    ├ 40
├ 70
    ├ 60
    ├ 80
```

A árvore é montada corretamente, com 50 como raiz e os demais valores posicionados segundo a regra de ABB (menor à esquerda, maior ou igual à direita).

### Questão 2 — Altura da árvore

Implementada em `altura()` (ou `altura_arvore()`, conforme o arquivo), de forma recursiva: altura de uma subárvore vazia + 1 + maior altura entre as subárvores esquerda e direita.

**Correção aplicada — convenção de "altura" uniformizada entre os arquivos.** Originalmente, os arquivos usavam duas convenções diferentes para a altura de uma árvore vazia, o que fazia a mesma árvore ter "alturas" diferentes dependendo do arquivo: em `respostas/questao_01_a_04_arvore_completa.py`, árvore vazia tinha altura `-1` (conta o número de *arestas* no caminho mais longo até uma folha); já em `prova-diego/` (todos os arquivos), árvore vazia tinha altura `0` (conta o número de *nós* no caminho). Com a mesma árvore de exemplo, isso dava altura `2` em um estilo e `3` no outro.

Padronizei todos os arquivos de `prova-diego/` (`questao_02.py`, `questao_03.py` e `prova_completa.py`) para a convenção de contagem por arestas (vazia = -1, folha = 0), já usada em `respostas/questao_01_a_04_arvore_completa.py`. Testei novamente a árvore `50 30 70 20 40 60 80` em todos os arquivos: agora todos retornam **altura 2**, de forma consistente.

### Questão 3 — Nível de um valor na árvore

O enunciado pede uma função que retorne **o nível (distância em relação à raiz)** em que um valor se encontra, com **nível da raiz = 0**.

**Correção aplicada — `prova-diego/questao_03.py` e `prova_completa.py` respondiam uma pergunta diferente da que foi pedida.** Em vez de calcular o nível/profundidade do valor em relação à raiz, a função original (`altura_do_no_por_valor()`) retornava a **altura da subárvore** que começa naquele nó (ou seja, a distância até a folha mais distante *abaixo* dele, não a distância até a raiz *acima* dele). Testando com a árvore do exemplo anterior e buscando o valor `60` (que está no nível 2, pois 60 é filho de 70, que é filho da raiz 50), a versão original respondia "Altura da subárvore com raiz em 60: 1" — uma resposta a uma pergunta diferente da que o enunciado fez.

Troquei a função por `nivel_do_valor()`, que conta a distância a partir da raiz (parando quando encontra o valor buscado, com a raiz no nível 0), igual à que já existia em `respostas/questao_01_a_04_arvore_completa.py`. Testei novamente os dois arquivos corrigidos com o mesmo valor (`60`): ambos agora respondem **"O valor 60 está no nível 2."**, de forma consistente com o restante do material. Vale lembrar a diferença entre **nível** (distância até a raiz, subindo) e **altura** (distância até a folha mais funda, descendo) antes de uma próxima prova, já que são conceitos opostos e fáceis de confundir.

### Questão 4 — Combinação de duas árvores

O enunciado define três regras específicas: (1) a raiz da nova árvore é o primeiro valor da segunda sequência; (2) a segunda árvore é usada como base, e todos os nós da primeira são inseridos nela; (3) a combinação deve ser uma função separada, chamada ao final.

Os três arquivos que resolvem essa questão (`respostas/questao_01_a_04_arvore_completa.py`, `respostas/questao_04_variante_combinacao.py` e `prova-diego/questao_04.py`) seguem a regra (1) e (3) da mesma forma, mas interpretam a regra (2) de maneiras diferentes:

- **`questao_01_a_04_arvore_completa.py`** constrói a segunda árvore *inteira*, a partir de toda a segunda sequência, exatamente como ela ficaria se fosse construída sozinha — e só depois insere nela, um a um, os nós da primeira árvore. Essa é a leitura mais literal de "a nova árvore será usada como base": a base já existe, pronta, antes de receber a primeira árvore.
- **`questao_04_variante_combinacao.py`** e **`prova-diego/questao_04.py`** criam a nova árvore apenas com o primeiro valor da segunda sequência como raiz, inserem nela todos os nós da primeira árvore, e só por último inserem o restante da segunda sequência.

Testei as duas abordagens com as mesmas entradas (`50 30 70 20 40 60 80` seguida de `10 90`) e confirmei que o **conjunto de valores final é o mesmo nos dois casos, mas o formato da árvore resultante é diferente** — porque a ordem de inserção afeta a estrutura de uma ABB:

```
questao_01_a_04_arvore_completa.py:        prova-diego/questao_04.py (e variante):
Raiz: 10                                   Raiz: 10
├ 90                                       |-50
    ├ 50                                       |-30
        ├ 30                                       |-20
            ├ 20                                       |-40
            ├ 40                                   |-70
        ├ 70                                           |-60
            ├ 60                                           |-80
            ├ 80                                               |-90
```

Nenhuma das duas está "errada" no sentido de deixar de ser uma ABB válida contendo todos os valores — mas, como o enunciado diz explicitamente que a segunda árvore "será usada como base", a abordagem de `questao_01_a_04_arvore_completa.py` (construir a segunda árvore por completo antes de inserir a primeira) segue essa frase de forma mais direta.

### Questão 5 — Visualização gráfica com PyQt6

Arquivo: [`respostas/questao_05_visualizacao_pyqt6.py`](respostas/questao_05_visualizacao_pyqt6.py). É uma aplicação de janela (PyQt6) com dois campos de texto (para as duas sequências), um botão "Combinar Árvores e Desenhar" e uma área gráfica (`QGraphicsScene`/`QGraphicsView`) que desenha os nós como círculos conectados por linhas, calculando a posição de cada nó recursivamente a partir do espaçamento horizontal disponível.

A lógica de combinação usada aqui (`combinar_arvores`/`inserir_todos`) segue a mesma abordagem de `prova-diego/questao_04.py` (insere o conteúdo da primeira árvore na segunda, mantendo a segunda como base da chamada — mas sem pré-construir a segunda árvore inteira antes, já que aqui as duas árvores já chegam prontas dos campos de texto antes da combinação).

**Sobre os testes:** o ambiente usado aqui não tem a biblioteca `PyQt6` instalada nem um display gráfico, então não foi possível rodar a interface de ponta a ponta. O que foi verificado:
- A sintaxe do arquivo é válida (`python3 -m py_compile` sem erros).
- A lógica de construção, combinação e cálculo de posições dos nós foi revisada manualmente e é consistente com o restante do código já testado nas questões anteriores.

Para testar visualmente, basta instalar a dependência (`pip install PyQt6`) e rodar o script em uma máquina com ambiente gráfico.

## Como executar

As Questões 1 a 4 (terminal) podem ser executadas diretamente:

```bash
python3 respostas/questao_01_construir_abb.py
python3 respostas/questao_01_a_04_arvore_completa.py
python3 respostas/questao_04_variante_combinacao.py
python3 prova-diego/questao_01.py
python3 prova-diego/questao_02.py
python3 prova-diego/questao_03.py
python3 prova-diego/questao_04.py
python3 prova-diego/prova_completa.py
```

A Questão 5 exige a instalação prévia do PyQt6:

```bash
pip install PyQt6
python3 respostas/questao_05_visualizacao_pyqt6.py
```

## Referência

- `desafio.pdf` — enunciado oficial da Atividade Avaliativa 02 (Algoritmos e Estruturas de Dados II, FANS, 2º período).
