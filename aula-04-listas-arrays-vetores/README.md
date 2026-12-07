# Aula 04 — Listas, Arrays e Vetores

## Contexto

Quarta aula da disciplina de **Algoritmos e Estruturas de Dados II**. Aprofunda o conceito de **vetores** (arrays) como estrutura de dados fundamental — cobrindo a diferença entre listas e arrays em Python, a distinção entre vetores **ordenados** e **não ordenados**, e a análise de complexidade (Big-O) das operações de inserção, busca e remoção em cada caso. Encerra com uma lista de exercícios prática que pede a implementação de um gerenciador de lista de números com contagem de passos de busca/ordenação.

O PDF original da aula está preservado em [`material-apoio/vetores.pdf`](material-apoio/vetores.pdf).

## Conceitos teóricos abordados

### 1. Listas vs. Arrays em Python

**Lista:** uma coleção ordenada de elementos, cada um com uma posição (índice). É uma estrutura de dados abstrata — importa mais o que ela faz do que como é implementada internamente.

Características principais:
- Mantém a ordem dos elementos;
- Permite inserir, remover e acessar elementos;
- Cresce ou diminui dinamicamente;
- Pode armazenar tipos diferentes de dados na mesma lista.

```python
lista = [10, 20, 30]
lista.append(40)
lista.pop(1)       # remove o elemento na posição 1
print(lista[2])    # 30
```

**Array (`array.array`):** uma implementação específica de lista usada para armazenar números do **mesmo tipo**, de forma mais eficiente em memória.

```python
import array
vetor = array.array('i', [1, 2, 3, 4])
vetor.append(5)
vetor.pop(1)
print(vetor[2])   # 3
```

> O módulo `array` não permite armazenar strings. Para strings, usa-se uma lista Python comum ou, quando performance é necessária, um array do NumPy (`np.array([...])`).

### 2. Vetores não ordenados

Armazenam uma coleção de elementos sem seguir nenhum critério de ordem pré-definido. Podem ser representados em Python como lista (mantém ordem de inserção), `set` (ordem arbitrária) ou `collections.deque` (fila com inserção em ambas as pontas).

**Características de complexidade:**

| Operação | Complexidade | Motivo |
|---|---|---|
| Inserção | **O(1)** | O novo item é inserido diretamente na primeira posição livre (final do vetor); o algoritmo já sabe quantos itens existem |
| Busca | **O(n)** | Sem ordem, é preciso percorrer o vetor inteiro no pior caso |
| Remoção | **O(2n) → O(n)** | Precisa localizar o elemento (pesquisa linear, ~N passos) e depois deslocar os elementos seguintes para fechar o "buraco" (~N passos). Na notação Big-O, constantes são ignoradas — `O(2N)` e `O(N)` crescem da mesma forma quando N é muito grande |

Com **duplicatas**, a busca não pode parar na primeira ocorrência (se o objetivo for encontrar todas) e a remoção completa continua sendo O(N) + O(N) → O(N).

**Vetores não ordenados são úteis quando:**
- A ordem dos elementos não é relevante;
- A inserção de novos elementos é frequente;
- Não há necessidade de buscas otimizadas, ou o volume de dados é pequeno.

Exemplos práticos discutidos: lista de compras (adicionar/verificar/remover item), controle de estoque simples (cadastrar produto, verificar disponibilidade, dar baixa), sistema de inscrições para evento (inscrever, verificar inscrição, cancelar).

> A aula também traz uma analogia com bancos de dados: pesquisar sem índice é O(N) (ler linha por linha), enquanto pesquisar com um índice (chave única, como ID ou código) pode chegar a O(log N) ou melhor — reforçando por que criar índices em colunas de busca frequente é uma boa prática.

### 3. Vetores ordenados

Os dados ficam organizados em ordem ascendente de valores-chave (menor valor no índice 0).

| Operação | Complexidade | Motivo |
|---|---|---|
| Inserção | **O(n)** | Pesquisa linear para achar a posição correta (~N/2 em média, N no pior caso) + deslocamento dos elementos seguintes (~N/2 passos) |
| Busca linear | **O(n)** | Mas pode parar assim que encontra o primeiro item maior que o valor buscado — não precisa necessariamente varrer tudo |
| Busca binária | **O(log n)** | Divide o espaço de busca pela metade a cada comparação (ex: encontrar o número 47 entre 1 e 100 leva apenas 5 comparações) |
| Remoção | **O(n)** | Mesma lógica da inserção: localizar (até N/2 passos em média) + deslocar os elementos seguintes |

**Comparação geral:**
- A principal vantagem do vetor ordenado é que a **pesquisa** é muito mais rápida (especialmente com busca binária).
- Em compensação, a **inserção** é mais lenta, pois os itens precisam ser deslocados para abrir espaço na posição correta.
- A **remoção** é igualmente lenta em ambos os tipos (ordenado e não ordenado), pois sempre exige deslocar elementos para fechar o espaço vazio.
- Vetores ordenados compensam quando **pesquisas são frequentes** e inserções/remoções são raras.

## Atividades práticas

A "Lista de exercícios" pede um programa que gerencia uma lista de números inteiros digitada pelo usuário, permitindo inserir ou remover um número e contando quantos "passos de pesquisa linear" foram necessários (cada comparação conta como 1 passo; a inserção soma +1 passo adicional). Uma segunda parte do exercício (itens 8–9) pede para, após a inserção/remoção, ordenar a lista e somar os passos de ordenação aos passos de pesquisa.

### `gerenciador_lista_insercao_remocao.py` (exercícios 1 a 7)

Implementa o fluxo completo pedido nos itens 1–7:
1. Lê uma lista de inteiros digitada pelo usuário (aceita separação por espaço ou vírgula, via `entrada.replace(',', ' ').split()`);
2. Pergunta se o usuário quer inserir ou remover um número (com validação de entrada em loop até receber uma resposta válida);
3. Lê o número a inserir/remover;
4. **Inserção:** usa `pesquisa_linear()` para verificar se o número já existe; se não existir, insere no final da lista (`append`) e soma +1 passo pela inserção;
5. **Remoção:** usa `pesquisa_linear()` para localizar o número; se encontrado, remove pelo índice (`pop(idx)`);
6. A função `pesquisa_linear()` conta um passo por comparação feita, até encontrar o elemento (ou esgotar a lista);
7. Exibe a nova lista e o total de passos realizados.

**Teste:** reproduzindo o exemplo do PDF (lista `4 2 8 5`, remover o número `8`):
```
Lista atual: [4, 2, 8, 5]
Número 8 removido da lista.
Nova lista: [4, 2, 5]
Total de passos realizados: 3
```
Resultado idêntico ao esperado no material da aula (3 passos de pesquisa, já que o 8 está na 3ª posição).

### `gerenciador_lista_com_ordenacao.py` (exercícios 8 e 9)

Estende o programa anterior adicionando a função `ordenar_lista()`, que implementa um **Selection Sort** (busca o menor elemento restante a cada iteração e o troca de posição, quando necessário). Ao final da inserção/remoção, a lista é ordenada e os passos de pesquisa + ordenação são somados e exibidos juntos.

**Teste:** reproduzindo o exemplo do PDF (lista `1,2,3,4,5,6`, remover o número `6`):
```
Lista atual: [1, 2, 3, 4, 5, 6]
Número 6 removido da lista.
Lista ordenada: [1, 2, 3, 4, 5]
Passos totais (pesquisa + ordenação): 10
```
Resultado idêntico ao esperado no material da aula.

> **Investigação do critério de contagem de passos:** a primeira versão do código contava 1 passo por *comparação* feita dentro do Selection Sort (mais 1 por troca efetivamente realizada). Rodando o exemplo do PDF com esse critério, o resultado batia (10 passos só de ordenação), mas **somado** aos 6 passos da busca linear que localiza o `6` (último elemento de uma lista de 6, exigindo 6 comparações), o total dava 16 — e não os 10 informados no enunciado.
>
> Investigando as possibilidades de critério que fariam a soma "busca + ordenação" fechar em 10, a que se mostrou consistente foi contar **1 passo por passada do laço externo do Selection Sort** (cada passada = uma busca pelo menor elemento restante entre as posições ainda não ordenadas, com troca se necessário), em vez de 1 passo por comparação individual. Para uma lista de 5 elementos restantes após a remoção, isso dá `5 - 1 = 4` passadas (a última posição não precisa de passada própria, pois sobra só 1 elemento). Somando aos 6 passos de busca: `6 + 4 = 10` — batendo exatamente com o exemplo do PDF.
>
> A função `ordenar_lista()` foi ajustada para essa contagem por passada (`for i in range(n - 1): passos += 1`), mantendo a lógica de ordenação em si inalterada — apenas a unidade do que conta como "1 passo" de ordenação mudou, de "uma comparação" para "uma passada completa do laço externo". Reconfirmado com um segundo teste (lista desordenada `[5, 3, 1, 4, 2]`, inserindo o número `9`), a ordenação continua correta.

## Como executar

Ambos os scripts pedem entrada interativa via terminal:

```bash
python3 gerenciador_lista_insercao_remocao.py
# Digite uma lista de números inteiros separados por espaço ou vírgula: 4 2 8 5
# Deseja inserir ou remover um número da lista? (inserir/remover): remover
# Digite o número que deseja inserir ou remover: 8
```

```bash
python3 gerenciador_lista_com_ordenacao.py
# Digite uma lista de números inteiros separados por espaço ou vírgula: 1,2,3,4,5,6
# Deseja inserir ou remover um número da lista? (inserir/remover): remover
# Digite o número que deseja inserir ou remover: 6
```

## Referência

Material de aula "Vetores" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
