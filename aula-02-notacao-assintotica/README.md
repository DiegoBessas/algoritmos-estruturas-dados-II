# Aula 02 — Notação Assintótica (Big-O)

## Contexto

Segunda aula da disciplina de **Algoritmos e Estruturas de Dados II**. Introduz a **notação assintótica** (Big-O, Ômega e Theta), ferramenta fundamental para classificar e comparar o desempenho de algoritmos de forma independente de hardware ou linguagem — a base teórica que sustenta toda a análise de eficiência que será feita ao longo da disciplina, à medida que estruturas de dados mais complexas forem introduzidas.

O PDF original da aula está preservado em [`material-apoio/notacao-assintotica.pdf`](material-apoio/notacao-assintotica.pdf).

## Conceitos teóricos abordados

### O que é notação assintótica

No contexto de análise de algoritmos, a notação assintótica é usada para **classificar o desempenho de um algoritmo à medida que o tamanho da entrada cresce**. Ela descreve o comportamento de uma função quando seu argumento (`n`) se torna muito grande (tende ao infinito), simplificando a análise ao focar no *padrão de crescimento* em vez de detalhes específicos de implementação, hardware ou constantes.

Quando `n` é pequeno, fatores como otimizações, constantes e até o computador usado influenciam bastante no tempo real de execução. Mas quando `n` cresce indefinidamente, o que importa é entender se o tempo de execução:
- permanece constante;
- cresce devagar (como uma reta ou um logaritmo);
- dobra a cada elemento adicional (exponencial);
- ou cresce ainda mais rápido (fatorial).

### As três notações principais

| Notação | Nome | Representa |
|---|---|---|
| **O (O-grande / Big O)** | Limite superior | O **pior caso** — o tempo de execução nunca é pior que isso |
| **Ω (Ômega)** | Limite inferior | O **melhor caso** — o tempo de execução nunca é melhor que isso |
| **Θ (Theta)** | Limite superior e inferior simultâneos | O **caso médio** — quando o algoritmo se comporta de forma consistente entre o melhor e o pior caso |

Na prática, no dia a dia da programação, a notação mais usada é o **Big-O**, por representar o cenário de pior caso — o mais relevante para garantir que um algoritmo escale bem.

### Classes de complexidade estudadas

| Notação | Nome | Exemplo típico |
|---|---|---|
| O(1) | Constante | Acesso direto a uma posição de uma lista pelo índice |
| O(log n) | Logarítmica | Busca binária |
| O(n) | Linear | Percorrer uma lista inteira |
| O(n log n) | Log-linear | Algoritmos de ordenação eficientes (Merge Sort, Quick Sort) |
| O(n²) | Quadrática | Algoritmos de ordenação simples com laços aninhados (Bubble Sort) |
| O(2ⁿ) | Exponencial | Algoritmos de força bruta (ex: problema da mochila, geração de subsequências) |
| O(n!) | Fatorial | Geração de todas as permutações de n elementos |

### Analogias e exemplos discutidos em aula

- **O(1):** pegar um livro específico em uma estante numerada — você vai direto ao local, sem precisar procurar.
- **O(n):** percorrer uma lista de `n` nomes e imprimir cada um — o `print()` executa exatamente `n` vezes, proporcional ao tamanho da entrada.
- **O(n²):** dois laços `for` aninhados sobre a mesma lista de `n` elementos geram `n × n = n²` execuções (ex: com `n=10`, são 100 chamadas; com `n=100`, são 10.000).
- **O(log n) — busca binária:** a cada iteração, o espaço de busca é reduzido pela metade. Para uma lista de 1024 elementos, no pior caso são necessárias apenas `log₂(1024) = 10` comparações — muito mais eficiente que uma busca linear O(n), mas só funciona em listas **já ordenadas**.
- **O(n log n) — Merge Sort:** a lista é dividida ao meio recursivamente (`log n` níveis de divisão) e, em cada nível, as sublistas são mescladas em tempo O(n) — resultando em `O(n log n)` no total. Analogia: separar cartas de baralho em pilhas menores, ordenar cada uma e depois juntá-las.
- **O(n!) — permutações:** gerar todas as `n!` ordens possíveis de uma lista de `n` elementos (ex: para `[1, 2, 3]`, existem `3! = 6` permutações).
- **O(2ⁿ) — subsequências:** uma função recursiva que, para cada caractere de uma string, decide incluí-lo ou não na subsequência atual, gera uma árvore de chamadas que dobra de tamanho a cada caractere — totalizando `2ⁿ` chamadas.

## Atividades práticas

A "Lista de exercícios" do PDF pede, em ordem, uma função para cada uma das sete classes de complexidade estudadas — e os arquivos enviados seguem exatamente essa correspondência (um exercício por classe de complexidade, na mesma ordem da lista):

### Exercício 01 — `exercicio_01_acesso_constante_o1.py` (O(1))
Acessa e retorna o primeiro elemento de uma lista (`lista[0]`). Complexidade **O(1) — constante**: o tempo de execução é fixo e não depende do tamanho da lista, pois o acesso por índice é direto.

### Exercício 02 — `exercicio_02_busca_binaria_ologn.py` (O(log n))
Implementa a busca binária, verificando se um valor-alvo está presente em uma lista ordenada. Complexidade **O(log n) — logarítmica**: a cada iteração do `while`, o intervalo de busca (`inicio`/`fim`) é reduzido pela metade, descartando metade dos elementos restantes sem precisar examiná-los.

### Exercício 03 — `exercicio_03_percorrer_lista_on.py` (O(n))
Percorre uma lista de números com um `for` e imprime cada elemento. Complexidade **O(n) — linear**: o `print()` é executado uma vez por elemento, logo o tempo de execução cresce proporcionalmente ao tamanho da entrada.

### Exercício 04 — `exercicio_04_merge_sort_onlogn.py` (O(n log n))
Implementa o algoritmo Merge Sort (`merge_sort` + função auxiliar `merge`) para ordenar uma lista por divisão e conquista. Complexidade **O(n log n)**: a lista é dividida ao meio recursivamente (`log n` níveis), e cada nível de mesclagem (`merge`) percorre todos os `n` elementos — resultando em `n` operações repetidas por `log n` níveis de divisão.

> **Observação:** o script define as funções `merge_sort` e `merge`, mas **não chama `merge_sort(lista)` nem imprime o resultado** — rodar o arquivo como está não produz nenhuma saída no terminal (confirmado em teste). O PDF de referência mostra o uso esperado, aplicando `merge_sort` sobre `[8, 4, 5, 2]` e obtendo `[2, 4, 5, 8]` como resultado. Para visualizar a ordenação, seria necessário adicionar algo como `print(merge_sort(lista))` ao final do arquivo.

### Exercício 05 — `exercicio_05_pares_on2.py` (O(n²))
Imprime todos os pares possíveis `(i, j)` entre os elementos de uma lista, usando dois laços `for` aninhados sobre a mesma lista. Complexidade **O(n²) — quadrática**: para cada um dos `n` elementos do laço externo, o laço interno percorre novamente os `n` elementos, totalizando `n × n` impressões (testado com `[1, 2, 3]`, gerando as 9 combinações esperadas).

### Exercício 06 — `exercicio_06_permutacoes_onfatorial.py` (O(n!))
Gera recursivamente todas as permutações possíveis de uma lista, sem usar a biblioteca `itertools` (diferente do exemplo do PDF, que usa `itertools.permutations`) — a cada chamada recursiva, um elemento é retirado da lista e testado em todas as posições restantes. Complexidade **O(n!) — fatorial**: o número de permutações de `n` elementos é `n!` (testado com `[1, 2, 3]`, gerando as 6 permutações esperadas: `3! = 6`).

### Exercício 07 — `exercicio_07_fibonacci_o2n.py` (O(2ⁿ))
Implementa a sequência de Fibonacci de forma recursiva (sem memoização), pedindo um valor `n` ao usuário via `input()` e retornando o `(n-1)`-ésimo termo da sequência (`fibonacci(n-1)`). Complexidade **O(2ⁿ) — exponencial**: cada chamada recursiva gera duas novas chamadas (`fibonacci(n-1)` e `fibonacci(n-2)`), formando uma árvore de chamadas que cresce exponencialmente, sem reaproveitar cálculos já feitos.

> Testado com entrada `4`, retornando `2` — consistente com o exemplo do enunciado ("informar o número 4, a sequência será (0, 1, 1, 2), o retorno será 2").

## Como executar

Os exercícios 01, 02, 03, 05 e 06 podem ser executados diretamente, sem necessidade de entrada do usuário:
```bash
python3 exercicio_01_acesso_constante_o1.py
```

O exercício 07 solicita um valor numérico via terminal:
```bash
python3 exercicio_07_fibonacci_o2n.py
# Informe um valor: 4
```

O exercício 04 (Merge Sort) pode ser executado normalmente, mas não produzirá saída visível no terminal pelo motivo explicado na observação acima.

## Referência

Material de aula "Notação Assintótica" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
