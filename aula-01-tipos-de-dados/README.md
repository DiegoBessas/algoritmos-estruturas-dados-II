# Aula 01 — Tipos de Dados

## Contexto

Primeira aula da disciplina de **Algoritmos e Estruturas de Dados II** (2º período, FANS). O material é puramente teórico — não há exercícios práticos de código associados a esta aula — e tem como objetivo revisar e aprofundar o conceito de **tipos de dados**, agora sob uma perspectiva comparativa entre diferentes linguagens de programação (Python, Java, C, C#, JavaScript, Kotlin, Swift, C/C++, Ruby), servindo de base conceitual para os tópicos de estruturas de dados que serão trabalhados ao longo do período.

O PDF original da aula está preservado em [`material-apoio/tipos-de-dados.pdf`](material-apoio/tipos-de-dados.pdf).

## Conceitos teóricos abordados

### 1. Representação de dados em linguagem de máquina

A aula parte da unidade mais básica de informação (o bit) até unidades de armazenamento maiores, estabelecendo a escala usada para dimensionar os tipos de dados que vêm a seguir:

| Unidade | Tamanho | Equivalência prática |
|---|---|---|
| 1 bit | 1 bit | Valor booleano (true/false) |
| 1 byte | 8 bits | Uma letra em ASCII (ex: `A` = `01000001`) |
| 1 kilobyte | 8.192 bits | 1.024 bytes — ex: um texto com ~1000 caracteres |
| 1 megabyte | 8.388.608 bits | 1.048.576 bytes — ex: uma foto de 2MP |
| 1 gigabyte | ~8,59 bi. de bits | ~1 bi. de bytes — ex: um filme em HD (720p) |
| 1 terabyte | ~8,80 tri. de bits | ~1 tri. de bytes — ex: 250 mil músicas ou 500 filmes |

### 2. Tipos inteiros (Integer)

Usados para representar números sem casas decimais. A aula destaca que, enquanto Python abstrai tudo em um único tipo `int` (de tamanho arbitrário, sem limite fixo de bits), linguagens como Java e C# expõem variações de tamanho fixo (`byte`, `short`, `int`, `long`), cada uma com uma faixa de valores representáveis diferente — uma decisão de *trade-off* entre economia de memória e abrangência de valores.

| Tipo | Linguagens comuns | Alocação típica | Faixa de valores |
|---|---|---|---|
| `byte` | Java, C#, Kotlin | 8 bits (1 byte) | -128 a 127 |
| `short` | Java, C# | 16 bits (2 bytes) | -32.768 a 32.767 |
| `int` | Python, Java, C, C#, JavaScript | 32 bits (4 bytes) | valor padrão na maioria das linguagens |
| `long` | Java, C#, Kotlin, C/C++ | 64 bits (8 bytes) | valores muito grandes |

Exemplos de declaração:
```python
# Python — tipagem dinâmica, sem necessidade de especificar o tamanho
idade = 30
```
```java
// Java — tipagem estática, com tamanho explícito
int idade = 30;
byte nota = 100;
short ano = 2024;
long populacao = 8000000000L;
```

### 3. Tipos reais / ponto flutuante (Floating Point)

Representam números com casas decimais, usando o padrão IEEE 754 de ponto flutuante.

| Tipo | Linguagens comuns | Alocação típica | Precisão |
|---|---|---|---|
| `float` | Python, Java, C, C# | 32 bits (4 bytes) | ~7 dígitos |
| `double` | Java, C, C#, C++ | 64 bits (8 bytes) | ~15 dígitos |
| `decimal` | C#, Swift (como `Decimal`) | 128 bits (16 bytes) | alta precisão, usado em cálculos financeiros |

```python
altura = 1.75   # float — Python não possui um tipo "double" separado
```
```java
float altura = 1.75;
double pi = 3.14159;
```

> **Observação técnica:** o slide afirma que "não existe double em Python", o que é verdade no sentido de que a linguagem expõe apenas o tipo `float` — não há um tipo `double` com nome próprio. Vale registrar, como complemento, que internamente o `float` do Python **é** implementado em double precision (64 bits, padrão IEEE 754), ou seja, equivale em precisão ao `double` de Java/C/C#, e não ao `float` (32 bits) dessas linguagens. É uma nuance importante para quem for comparar precisão numérica entre Python e linguagens com tipos de ponto flutuante explícitos.

### 4. Tipo booleano (Boolean)

Representa valores lógicos — verdadeiro ou falso — normalmente alocados em 1 byte, mesmo armazenando apenas 1 bit de informação útil (por restrições de endereçamento de memória).

| Tipo | Linguagens comuns |
|---|---|
| `bool` | Python, C#, Swift |
| `boolean` | Java |

```python
ativo = True
```
```java
boolean ativo = true;
```

### 5. Tipos textuais (String e Char)

Usados para representar caracteres isolados ou cadeias de caracteres (texto).

| Tipo | Linguagens comuns |
|---|---|
| `char` | Java, C, C#, C++ |
| `string` / `str` | Python (`str`), Java (`String`), C# (`string`), JavaScript |

```python
letra = 'A'      # str com um único caractere — Python não distingue char de string
nome = "Ana"     # str
```
```java
char letra = 'A';
String nome = "Ana";
```

> **Observação técnica:** diferente de Java/C/C#, Python não possui um tipo `char` dedicado — um único caractere é apenas uma `str` de tamanho 1.

### 6. Tipos especiais (ausência de valor)

Representam a ausência de valor ou servem como tipo-base para os demais.

| Tipo | Linguagens comuns |
|---|---|
| `None` | Python |
| `null` | Java, JavaScript, Kotlin |
| `nil` | Swift, Ruby |
| `object` | Java, C# (tipo base para todos os tipos) |
| `var` / `auto` | Java (a partir do Java 10), C# (`var`), C++ (`auto`) — inferência de tipo, não ausência de valor |

```python
nada = None   # ausência de valor
```
```java
String texto = null;        // ausência de valor
Object obj = new Object();  // tipo base
```

### 7. Tipos compostos e estruturados

Estruturas que agrupam múltiplos dados em uma única variável — o ponto de partida conceitual para as estruturas de dados que serão aprofundadas no restante da disciplina (listas, pilhas, filas, árvores etc.).

| Tipo | Linguagens comuns |
|---|---|
| `list`, `tuple`, `dict` | Python |
| `array` | Java, JavaScript, C, C++ |
| `Map`, `List`, `Set` | Java, Kotlin |
| `class`, `struct` | Java, C#, C++ |

```python
lista = [1, 2, 3]                 # list
tupla = (4, 5, 6)                 # tuple
dicionario = {"nome": "Ana"}       # dict

class Pessoa:
    def __init__(self, nome):
        self.nome = nome
```
```java
int[] numeros = {1, 2, 3};                     // array
List<Integer> lista = new ArrayList<>();       // List
Map<String, String> mapa = new HashMap<>();    // Map

class Pessoa {
    String nome;
    Pessoa(String nome) {
        this.nome = nome;
    }
}
```

### 8. Tamanho de alocação em memória

Resumo comparativo de quantos bits/bytes cada tipo primitivo ocupa tipicamente em memória:

| Tipo | Tamanho comum | Observações |
|---|---|---|
| `byte` | 8 bits (1 byte) | -128 a 127 |
| `short` | 16 bits (2 bytes) | -32.768 a 32.767 |
| `int` | 32 bits (4 bytes) | valor padrão em muitas linguagens |
| `long` | 64 bits (8 bytes) | valores muito grandes |
| `float` | 32 bits (4 bytes) | precisão de ~7 dígitos |
| `double` | 64 bits (8 bytes) | precisão de ~15 dígitos |
| `decimal` | 128 bits (16 bytes) | alta precisão, cálculos financeiros |
| `boolean` | 1 byte (em geral) | zero/um ou verdadeiro/falso |
| `string` | variável | aloca conforme o número de caracteres |

### 9. Tipos especiais em bancos de dados

A aula encerra com uma observação sobre como valores nulos se comportam em bancos de dados: um campo `None`/`null`/`nil` não significa "tamanho zero" — o espaço ocupado depende do tipo da coluna e de ela ser de tamanho fixo ou variável, e alguns SGBDs podem manter em cache o tamanho de um valor anterior que foi removido antes de o campo se tornar nulo.

## Como executar

Esta aula não possui exercícios de código — é conteúdo teórico de apoio. O PDF original está disponível em [`material-apoio/tipos-de-dados.pdf`](material-apoio/tipos-de-dados.pdf) para consulta.

## Referência

Material de aula "Tipos de dados" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
