# Aula 03 — Classes

## Contexto

Terceira aula da disciplina de **Algoritmos e Estruturas de Dados II**. Marca a transição do conteúdo da disciplina em direção à **Programação Orientada a Objetos (POO)** em Python — introduzindo os conceitos de classe, objeto, atributo e método, que servirão de base para a implementação das estruturas de dados (pilhas, filas, listas encadeadas, árvores etc.) que tipicamente são construídas como classes ao longo do restante do curso.

O material enviado é majoritariamente teórico, trazendo um único exemplo de código — reproduzido em [`exemplo_classe_animal.py`](exemplo_classe_animal.py) e testado nesta documentação. O PDF original está preservado em [`material-apoio/classes.pdf`](material-apoio/classes.pdf).

## Conceitos teóricos abordados

### O que é uma classe

Em Python, uma **classe** é um modelo (ou "molde") para criar objetos. Ela define um tipo de objeto, especificando seus **atributos** (dados) e **métodos** (comportamentos/ações) — determinando como os objetos serão criados e como vão se comportar.

- **Objetos:** são instâncias individuais de uma classe. Cada objeto pode ter seus próprios valores para os atributos, mas todos os objetos de uma mesma classe compartilham os mesmos métodos.
- **Métodos:** são as ações/funções que um objeto pode realizar (ex: um carro pode ter métodos como `acelerar()`, `frear()`, `ligar()`).
- **Atributos:** são as características/dados que um objeto possui (ex: um carro pode ter atributos como `cor`, `marca`, `modelo`).

### Atributos x Métodos

| | Representa | Exemplos de tipo |
|---|---|---|
| **Atributos** | Características (dados) | `string`, listas, tuplas |
| **Métodos** | Ações (comportamento) | Funções |

O material ilustra essa distinção com dois exemplos de objeto:

**Objeto "Carro":**
| Características (atributos) | Ações (métodos) |
|---|---|
| Cor | Somar |
| Marca | Subtrair |
| Tamanho | Dividir |
| Data de fabricação | Multiplicar |

**Objeto "Cachorro":**
| Características (atributos) | Ações (métodos) |
|---|---|
| Cor | Latir |
| Raça | Correr |
| Porte | Morder |
| | Brincar |

> Vale notar que, nos exemplos acima, as "ações" listadas para o carro (somar, subtrair, dividir, multiplicar) são apenas ilustrativas da ideia geral de "comportamento" — elas não correspondem literalmente a métodos que um carro realizaria no mundo real; o exemplo do cachorro (latir, correr, morder, brincar) é o que de fato ilustra comportamentos coerentes com o objeto representado.

### Composição da classe: `__init__` e `self`

- **`__init__`** é um **método especial** do Python, chamado automaticamente sempre que um novo objeto da classe é criado (instanciado). É usado para **inicializar os atributos** do objeto.
- **`self`** é a convenção em Python para se referir ao **próprio objeto** dentro de um método da classe — funciona como uma referência à instância específica que está sendo criada ou manipulada. É por meio de `self.atributo` que um método acessa os dados daquele objeto específico.

### Exemplo completo: a classe `Animal`

```python
class Animal:
    def __init__(self, nome, raca):
        self.nome = nome
        self.raca = raca

    def exibir_informacoes(self):
        print(f"Nome: {self.nome}, Raça: {self.raca}")


# Criando uma instância da classe Animal (instanciando a classe)
meu_animal = Animal("Rex", "Cachorro")
meu_animal.exibir_informacoes()  # Saída: Nome: Rex, Raça: Cachorro
```

Nesse exemplo:
- `Animal` é a **classe** (o molde).
- `nome` e `raca` são os **atributos**, inicializados pelo `__init__` no momento da criação do objeto.
- `exibir_informacoes` é um **método**, que usa `self.nome` e `self.raca` para acessar os dados daquele objeto específico.
- `meu_animal` é um **objeto** (instância) da classe `Animal`, criado com os valores `"Rex"` e `"Cachorro"`.

Testado e confirmado: a execução imprime exatamente `Nome: Rex, Raça: Cachorro`, como indicado no material da aula.

## Como executar

```bash
python3 exemplo_classe_animal.py
```

Saída esperada:
```
Nome: Rex, Raça: Cachorro
```

## Referência

Material de aula "Classes" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
