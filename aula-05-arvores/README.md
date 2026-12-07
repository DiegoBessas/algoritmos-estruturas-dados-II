# Aula 05 — Árvores

## Contexto

Quinta aula da disciplina de **Algoritmos e Estruturas de Dados II**. É a aula mais extensa do curso até aqui: introduz a estrutura de dados **árvore** em profundidade — conceitos fundamentais, os principais tipos (genérica, binária, BST, balanceada/AVL, B, Heap, Trie), suas aplicações práticas, e traz **dez implementações diferentes** em Python cobrindo praticamente todos esses tipos, incluindo uma pesquisa dedicada sobre Árvores AVL com rotações de balanceamento.

Os materiais originais estão preservados em [`material-apoio/`](material-apoio/): [`arvores.pdf`](material-apoio/arvores.pdf) (conceitos gerais, operações e implementação de BST com dicionários), [`tipos-de-arvores.pdf`](material-apoio/tipos-de-arvores.pdf) (tipos de árvores e implementação de BST orientada a objetos) e [`pesquisa-arvores-avl.docx`](material-apoio/pesquisa-arvores-avl.docx) (pesquisa dedicada sobre Árvores AVL).

> **Nota de segurança:** o material original enviado incluía um arquivo `testebanco.py` contendo credenciais reais de acesso a um banco de dados PostgreSQL (usuário, senha, IP do host e porta, em texto puro). Esse arquivo **não foi incluído neste repositório** — subir credenciais reais de banco de dados para o GitHub (mesmo em repositório privado) é um risco de segurança sério, pois podem ser indexadas por bots que varrem o GitHub em busca exatamente desse tipo de informação. Recomendo fortemente trocar a senha desse banco o quanto antes, já que ela foi compartilhada neste processo.

## Conceitos teóricos abordados

### O que é uma árvore

Uma **árvore** é uma estrutura de dados não linear que consiste em nós conectados por arestas. Um nó contém um valor, e as arestas representam o relacionamento entre eles.

**Componentes principais:**

| Termo | Definição |
|---|---|
| Raiz (Root) | O nó superior da árvore, que não possui um nó pai |
| Nó (Node) | Um elemento que contém dados e pode ter filhos |
| Aresta (Edge) | A conexão entre dois nós |
| Folha (Leaf) | Um nó que não possui filhos |
| Pai (Parent) | Um nó que tem um ou mais filhos |
| Filho (Child) | Um nó descendente de outro nó |
| Subárvore (Subtree) | Uma árvore composta por um nó e todos os seus descendentes |
| Altura (Height) | A distância da raiz até a folha mais distante |
| Profundidade (Depth) | A distância da raiz até um nó específico |

### Tipos de árvores

| Tipo | Característica | Aplicações |
|---|---|---|
| **Genérica** | Cada nó pode ter qualquer número de filhos, sem restrição de ordem | Sistema de arquivos (pastas/subpastas), organogramas, categorias de e-commerce |
| **Binária** | Cada nó tem no máximo 2 filhos (esquerda e direita) | Estrutura base para BST, heaps e árvores balanceadas |
| **BST (Binary Search Tree)** | Árvore binária ordenada: filhos à esquerda < pai < filhos à direita | Busca rápida (O(log n) em média), índices simples, autocomplete ordenado |
| **Balanceada (ex: AVL)** | Árvore binária onde a altura das subárvores esquerda e direita de qualquer nó difere no máximo por 1 | Garante O(log n) mesmo no pior caso, evitando degeneração em lista |
| **Árvore B** | Árvore balanceada geral, cada nó pode ter mais de 2 filhos | Sistemas de gerenciamento de banco de dados e sistemas de arquivos |
| **Heap** | Árvore binária quase completa que mantém a propriedade de máximo ou mínimo no topo | Filas de prioridade, HeapSort, algoritmo de Dijkstra |
| **Trie (Árvore de Prefixos)** | Cada nível representa uma letra; caminhos formam palavras | Autocomplete, busca por prefixo, verificação ortográfica, roteamento de redes |

### Operações básicas em árvores

- **Inserção:** adicionar um novo nó (em uma BST, mantendo a propriedade de ordem).
- **Busca:** localizar um nó, começando pela raiz e seguindo para a esquerda/direita conforme a comparação.
- **Remoção:** remover um nó, podendo envolver o rearranjo de subárvores.
- **Percurso (Traversal):** visitar todos os nós em uma ordem específica:
  - **Pré-Ordem:** Raiz → Esquerda → Direita.
  - **Em Ordem:** Esquerda → Raiz → Direita (em uma BST, resulta em ordem crescente).
  - **Pós-Ordem:** Esquerda → Direita → Raiz.
  - **Largura Primeiro (Level-Order):** nível por nível, a partir da raiz.

### Exemplo de BST

Inserindo os números `15, 10, 20, 8, 12, 16, 25` em uma árvore binária de busca:
```
                15
               /  \
             10    20
            / \    / \
           8  12  16  25
```

## Implementação de uma BST orientada a objetos

O segundo PDF (`tipos-de-arvores.pdf`) detalha, passo a passo, a construção de uma BST usando classes:

- **Classe `No`:** representa um nó, guardando uma `chave` e referências `esquerda`/`direita` (inicializadas como `None`). O material discute por que `esquerda`/`direita` **não** são passadas como parâmetros obrigatórios do construtor (diferente de `chave`): deixá-las com valor padrão `None` permite que a árvore seja construída dinamicamente, elemento por elemento, através do método `inserir` — em vez de exigir a estrutura inteira de antemão.
- **Classe `ArvoreBST`:** guarda a `raiz` (inicialmente `None`) e expõe os métodos:
  - `inserir(chave)`: cria a raiz se a árvore estiver vazia; senão, delega ao método auxiliar recursivo `_inserir`, que desce a árvore comparando a chave até achar a posição correta.
  - `buscar(chave)`: delega a `_buscar`, que retorna `True`/`False` conforme a chave é encontrada, descendo à esquerda ou à direita conforme a comparação.
  - `em_ordem(no)`: percorre esquerda → nó → direita, produzindo a saída em ordem crescente (ou alfabética, no caso de strings).

**Exemplo de uso do PDF:** inserindo os produtos `["Arroz", "Feijão", "Macarrão", "Leite", "Açúcar", "Café"]` em uma `ArvoreBST`, buscando por `"Leite"` (encontrado) e `"Pão"` (não encontrado), e exibindo o percurso em ordem.

## Árvore AVL (pesquisa dedicada)

Uma árvore AVL é uma **BST balanceada**: a diferença de altura entre as subárvores esquerda e direita de qualquer nó (o **fator de balanceamento**) nunca passa de 1. Quando uma inserção ou remoção desbalanceia a árvore, **rotações** restauram o balanceamento. Existem quatro tipos:

- **Rotação simples à direita (LL):** corrige desbalanceamento à esquerda-esquerda.
- **Rotação simples à esquerda (RR):** corrige desbalanceamento à direita-direita.
- **Rotação dupla esquerda-direita (LR):** corrige desbalanceamento à esquerda com filho pesado à direita.
- **Rotação dupla direita-esquerda (RL):** corrige desbalanceamento à direita com filho pesado à esquerda.

A implementação (`NoAVL` + `AVLTree`) mantém um atributo `altura` em cada nó, recalculado a cada inserção/remoção; o fator de balanceamento é a diferença entre as alturas das subárvores esquerda e direita. Após cada inserção ou remoção, os quatro casos de desbalanceamento (LL, RR, LR, RL) são verificados e a rotação apropriada é aplicada. A classe também implementa as três travessias (pré-ordem, em-ordem, pós-ordem) e uma função `imprimir_arvore` que exibe a estrutura hierárquica com a altura de cada nó.

Essa implementação garante operações de inserção e remoção em **O(log n)**, mesmo no pior caso — ao contrário de uma BST comum, que pode degenerar para O(n) se os dados forem inseridos em ordem (crescente ou decrescente).

## Atividades práticas

Esta aula trouxe dez arquivos de implementação, cobrindo diferentes tipos de árvore e variações de uma mesma BST:

### `arvore_bst_dicionario.py`
Implementação **funcional** (sem classes) de uma BST, usando dicionários Python (`{'valor':, 'esquerda':, 'direita':}`) para representar cada nó — reflete exatamente as funções `criar_no`, `inserir`, `buscar`, `ordenar` e `imprimir_arvore` descritas passo a passo no PDF `arvores.pdf`. Testado com a inserção de `50, 30, 20, 40, 70, 60, 80`:
```
Árvore em ordem:  [20, 30, 40, 50, 60, 70, 80]
Busca por 60:  True
Busca por 25:  False
```

### `arvore_generica.py`
Implementação de uma **árvore genérica** (cada nó pode ter qualquer número de filhos, armazenados em uma lista `filhos`). Testado com uma pequena hierarquia (A como raiz, com filhos B e C, e D como filho de B), imprimindo a estrutura com indentação por nível.

### `arvore_binaria_generica.py`
Uma **árvore binária simples**, sem a regra de ordenação de uma BST (os filhos são atribuídos manualmente, não por um método `inserir`). Demonstra apenas o percurso em-ordem. Testado: saída `4 2 1 3`, conforme o comentário do próprio arquivo.

### `arvore_binaria_busca.py`
BST orientada a objetos armazenando **números inteiros**, com os métodos `inserir`/`_inserir`, `buscar`/`_buscar` e `em_ordem`/`_em_ordem`. Testado com a inserção de `50, 30, 70, 20, 40, 60, 80`:
```
Busca por 40: True
Busca por 25: False
Elementos em ordem: [20, 30, 40, 50, 60, 70, 80]
```

### `arvore_bst_produtos_classes_en.py`
Mesma lógica de BST, mas com nomes de classes/métodos em inglês (`Node`, `BST`, `key`, `insert`, `search`, `inorder`) armazenando os mesmos produtos do exemplo do PDF (`Arroz, Feijão, Macarrão, Leite, Açúcar, Café`). Testado:
```
True
False
Produtos em ordem (BST): Arroz Açúcar Café Feijão Leite Macarrão
```

### `arvore_bst_produtos_construcao_manual.py`
Constrói a árvore de produtos **manualmente**, passando `esquerda`/`direita` diretamente no construtor do `No`, em vez de usar um método `inserir` — demonstrando a variação de construtor com valores padrão (`esquerda=None, direita=None`) discutida no PDF. Testado:
```
Produtos em ordem (BST): Arroz Feijão Café Macarrão Leite Açúcar
```
> **Observação:** diferente dos demais arquivos desta aula, a árvore aqui **não é construída seguindo a regra de uma BST válida** (os filhos foram atribuídos manualmente, sem respeitar "esquerda < pai < direita" — por exemplo, `"Café"` foi colocado como filho à direita de `"Feijão"`, mas `"Café" < "Feijão"` alfabeticamente). Por isso, o percurso em-ordem resultante **não sai em ordem alfabética**, ao contrário dos outros arquivos de BST desta aula. Isso é esperado dado como a árvore foi montada, e não um erro de execução — mas vale a ressalva para quem for comparar as saídas.

### `arvore_bst_produtos_pt.py`
BST com nomes em português (`No`, `ArvoreBST`, `chave`, `inserir`, `buscar`, `em_ordem`), armazenando os mesmos produtos — a implementação que mais de perto reflete o exemplo "Execução" do PDF `tipos-de-arvores.pdf`. Diferença notável: o método `buscar` aqui retorna uma **string formatada** (`"Leite está na lista"` / `"Pão não está na lista"`) em vez do `True`/`False` bruto mostrado no PDF. Testado:
```
Leite está na lista
Pão não está na lista
Produtos em ordem: Arroz Açúcar Café Feijão Leite Macarrão
```

> **Observação técnica (comum aos três arquivos de BST com produtos):** a ordem alfabética resultante (`Arroz, Açúcar, Café, Feijão, Leite, Macarrão`) segue a comparação padrão de strings do Python, que compara pelo valor numérico (code point Unicode) de cada caractere — e não pela ordem alfabética "humana" do dicionário em português. Como o caractere `ç` (code point 231) tem valor numérico maior que `r` (114), `"Arroz"` é considerado "menor" que `"Açúcar"` nessa comparação, mesmo que na ordenação alfabética tradicional em português `"Açúcar"` viesse antes de `"Arroz"` (já que "Ac" vem antes de "Ar"). Para ordenação alfabética "correta" em português, seria necessário usar um critério de comparação com reconhecimento de localidade (ex: módulo `locale` do Python).

### `heap.py`
Demonstra um **heap de mínimo** usando o módulo nativo `heapq` (sem implementação manual). Insere `[5, 3, 8, 1, 2]` com `heappush` e depois remove todos com `heappop`, sempre retornando o menor valor restante. Testado:
```
Heap: [1, 2, 8, 5, 3]
1 2 3 5 8
```
> A lista interna do heap (`[1, 2, 8, 5, 3]`) não aparenta estar "ordenada" visualmente — isso é esperado: um heap garante apenas que o menor elemento está sempre na raiz (índice 0), não que a lista inteira esteja ordenada. A ordem correta só aparece ao remover elemento por elemento com `heappop`, como a segunda linha da saída demonstra.

### `trie.py`
Implementação de uma **Trie (árvore de prefixos)**, com `TrieNode` guardando um dicionário de `filhos` e uma flag `fim_palavra`. Insere as palavras `"casa"` e `"carro"` (o mesmo exemplo do PDF sobre autocomplete) e testa a busca exata (não por prefixo). Testado:
```
True   # buscar("casa")
False  # buscar("car") -- "car" não foi inserida como palavra completa
```

### `arvore_avl.py`
Implementação completa da **Árvore AVL** discutida na pesquisa (idêntica ao código do documento `pesquisa-arvores-avl.docx`). Insere os valores `[10, 20, 30, 40, 50, 25]` (sequência que força rotações de balanceamento), imprime a árvore final com as alturas de cada nó, exibe as três travessias (pré-ordem, em-ordem, pós-ordem) e remove o valor `10`, reequilibrando a árvore novamente. Testado e confirmado — a árvore se mantém balanceada após a inserção e após a remoção, conforme esperado de uma AVL.

## Como executar

Todos os scripts desta aula são autocontidos e podem ser executados diretamente, sem necessidade de entrada do usuário:

```bash
python3 arvore_bst_dicionario.py
python3 arvore_generica.py
python3 arvore_binaria_generica.py
python3 arvore_binaria_busca.py
python3 arvore_bst_produtos_classes_en.py
python3 arvore_bst_produtos_construcao_manual.py
python3 arvore_bst_produtos_pt.py
python3 heap.py
python3 trie.py
python3 arvore_avl.py
```

## Referência

Materiais de aula "Árvores", "Tipos de Árvores" e "Pesquisa sobre Árvores AVL" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
