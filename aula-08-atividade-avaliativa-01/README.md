# Aula 08 — Atividade Avaliativa 01 (Simulado de Revisão)

## Contexto

Esta aula corresponde a uma **atividade avaliativa de revisão** aplicada na disciplina de Algoritmos e Estruturas de Dados II. Diferente das aulas anteriores (que trouxeram material teórico e exercícios práticos novos), aqui o material é um **simulado de 11 questões** cobrindo os tópicos vistos até a Aula 07: notação assintótica, complexidade de algoritmos, tipos de dados e Programação Orientada a Objetos básica.

O material é composto por dois arquivos originais:

- [`simulado-revisao.docx`](simulado-revisao.docx) — o simulado com as respostas já preenchidas.
- [`gabarito-revisao.pdf`](gabarito-revisao.pdf) — o gabarito oficial, com a resposta correta e um comentário justificando cada uma.

Como o conteúdo principal aqui é teórico (questões de múltipla escolha e questões dissertativas curtas), a pasta [`scripts-verificacao/`](scripts-verificacao/) traz pequenos scripts em Python que eu escrevi para **conferir na prática** as afirmações sobre contagem de iterações e complexidade feitas nas questões que envolvem trechos de código (Questões 5, 6, 7 e 8), em vez de aceitá-las apenas por dedução teórica.

## Conferência questão a questão

A tabela abaixo cruza a resposta registrada no simulado com o gabarito oficial.

| Questão | Tópico | Resposta no simulado | Gabarito | Confere? |
|---|---|---|---|---|
| 1 | Complexidade do Merge Sort (pior caso) | c) O(n log n) | c) O(n log n) | ✅ |
| 2 | Busca em vetor não ordenado (pior caso) | c) O(n) | c) O(n) | ✅ |
| 3 | Tipo de dado booleano em Python | d) bool | d) bool | ✅ |
| 4 | O parâmetro `self` em POO | c) representa a própria instância criada | c) idem | ✅ |
| 5 | Complexidade de acessar o último elemento de uma lista | d) O(1) | d) O(1) | ✅ |
| 6 | Complexidade de um laço simples sobre uma lista | d) O(n) | d) O(n) | ✅ (ver observação) |
| 7 | Complexidade de laços aninhados (50×50) | b) O(n²), 2.500 vezes | b) O(n²), 2.500 vezes | ✅ |
| 8 | Nº máximo de comparações e complexidade da busca linear | 500 comparações, O(n log n) | **1.000 comparações, O(n)** | ❌ |
| 9 | Vantagem de um vetor ordenado | c) pesquisa mais rápida | c) idem | ✅ |
| 10 | O que o método `__str__` retorna | a) representação textual do objeto | a) idem | ✅ |
| 11 | Completar condição para filtrar múltiplos de 3 | a) `x % 3 == 0` | a) idem | ✅ |

**Resultado: 10 de 11 questões corretas**, com uma observação adicional sobre a justificativa escrita da Questão 6 (resposta final certa, mas raciocínio descrito de forma confusa).

### Observação — Questão 6 (justificativa com raciocínio impreciso)

O código analisado é:

```python
def multiplicar_elementos(lista):
    resultado = 1
    for elemento in lista:
        resultado *= elemento
    return resultado
```

A alternativa marcada (d, O(n)) está correta. Porém, a justificativa escrita no simulado foi: *"O laço será executado N vezes, pois para cada elemento da lista ele deverá sempre percorrer a lista inteira antes de mostrar o resultado."* Essa frase descreve, na prática, um laço **aninhado** (percorrer a lista inteira *para cada elemento*), o que corresponderia a O(n²) — mas o código tem apenas **um único laço `for`**, sem nenhum laço interno. O script [`scripts-verificacao/verificar_questao_06_multiplicar_elementos.py`](scripts-verificacao/verificar_questao_06_multiplicar_elementos.py) conta as iterações reais do laço em tempo de execução e confirma que ele executa exatamente **n vezes** (uma vez por elemento, sem repetição), consistente com O(n) — a resposta certa, mas por um motivo mais simples do que o descrito: o laço simplesmente visita cada elemento da lista uma única vez.

### Observação — Questão 8 (resposta divergente do gabarito)

O código analisado é:

```python
def busca_linear(lista, alvo):
    for item in lista:
        if item == alvo:
            return True
    return False
```

No simulado, a resposta registrada foi **"no máximo 500 comparações, devido às constantes divisões da lista pela metade"** e complexidade **O(n log n)**. O gabarito aponta **1.000 comparações (para uma lista de 1.000 elementos) e complexidade O(n)**, com o comentário "Busca linear no pior caso percorre toda a lista."

A resposta registrada no simulado descreve o comportamento da **busca binária** (que de fato divide a lista ao meio a cada passo, exigindo uma lista ordenada), não da **busca linear** mostrada no código. A função `busca_linear` percorre a lista item por item, sequencialmente, sem nenhuma divisão — por isso, no pior caso (quando o elemento buscado não está na lista, ou está na última posição), ela precisa comparar **todos os n elementos**, não metade deles.

O script [`scripts-verificacao/verificar_questao_08_busca_linear.py`](scripts-verificacao/verificar_questao_08_busca_linear.py) testa exatamente esse cenário com uma lista de 1.000 elementos, contando as comparações reais feitas pela função:

```
Alvo ausente da lista de 1000 elementos: encontrado=False, comparações=1000
Alvo é o último elemento da lista de 1000 elementos: encontrado=True, comparações=1000
```

Isso confirma, na prática, que o gabarito está correto: **1.000 comparações no pior caso, O(n)**. Vale a pena revisar a diferença entre busca linear (O(n), não exige lista ordenada) e busca binária (O(log n), exige lista ordenada e funciona por divisão sucessiva do intervalo de busca) antes da prova, já que essa foi a única questão divergente do gabarito.

## Confirmação das demais questões com código (5 e 7)

Embora as Questões 5 e 7 já estivessem corretas no simulado, também escrevi scripts de conferência para elas, fechando a verificação de todas as questões que envolviam análise de código:

- [`scripts-verificacao/verificar_questao_07_imprimir_pares.py`](scripts-verificacao/verificar_questao_07_imprimir_pares.py) confirma que, para uma lista de 50 elementos, os dois laços aninhados da função `imprimir_pares` resultam em exatamente 2.500 execuções (50² = 2.500), confirmando O(n²).
- A Questão 5 (`acessar_ultimo`, O(1)) não precisou de um script próprio além do raciocínio direto: Python acessa qualquer posição de uma lista, incluindo `lista[-1]`, em tempo constante, pois listas em Python são implementadas como arrays dinâmicos com acesso indexado direto — não há necessidade de percorrer elementos.

## Como executar

Os scripts de verificação são independentes e podem ser executados diretamente:

```bash
python3 scripts-verificacao/verificar_questao_06_multiplicar_elementos.py
python3 scripts-verificacao/verificar_questao_07_imprimir_pares.py
python3 scripts-verificacao/verificar_questao_08_busca_linear.py
```

Nenhuma dependência externa é necessária (apenas Python 3 padrão).

## Referência

- `simulado-revisao.docx` e `gabarito-revisao.pdf` — material fornecido pela disciplina de Algoritmos e Estruturas de Dados II (FANS).
