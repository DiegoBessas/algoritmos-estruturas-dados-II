# Algoritmos e Estruturas de Dados II

Repositório com o conteúdo das aulas, exercícios práticos e avaliações da disciplina de **Algoritmos e Estruturas de Dados II**, cursada no 2º período do curso de Engenharia de Software na FANS (Faculdade de Nova Serrana).

Este repositório dá sequência ao trabalho iniciado em [`aeds-1`](https://github.com/DiegoBessas/aeds-1), aprofundando os conceitos de algoritmos e introduzindo estruturas de dados mais elaboradas.

## Sobre a disciplina

- **Curso:** Engenharia de Software
- **Período:** 2º período
- **Instituição:** FANS (Faculdade de Nova Serrana)

> As informações de ementa, carga horária, professor(a) e bibliografia serão adicionadas assim que o plano de ensino da disciplina estiver disponível.

## Tecnologias

- Python 3
- `bcrypt`, `argon2-cffi` (Aula 07 — hashing de senhas)
- `PyQt6` (Aula 09 — visualização gráfica de árvores binárias)

> Esta seção será atualizada conforme novas aulas introduzirem bibliotecas ou ferramentas adicionais.

## Estrutura do repositório

Cada aula possui sua própria pasta, contendo um `README.md` com o contexto teórico, os exercícios práticos resolvidos (quando houver) e instruções de execução.

| Aula | Tópico | Conteúdo |
|---|---|---|
| [Aula 01](aula-01-tipos-de-dados/) | Tipos de Dados | Revisão comparativa de tipos de dados entre linguagens (Python, Java, C, C#, JavaScript, Kotlin, Swift, C/C++, Ruby); representação em memória; tipos primitivos, especiais e compostos |
| [Aula 02](aula-02-notacao-assintotica/) | Notação Assintótica (Big-O) | Big-O, Ômega e Theta; classes de complexidade (O(1) a O(n!)); exercícios práticos de análise de complexidade (acesso constante, busca binária, Merge Sort, pares, permutações, Fibonacci) |
| [Aula 03](aula-03-classes/) | Classes | Introdução à Programação Orientada a Objetos em Python: classes, objetos, atributos, métodos, `__init__` e `self` |
| [Aula 04](aula-04-listas-arrays-vetores/) | Listas, Arrays e Vetores | Listas vs. arrays em Python; vetores ordenados e não ordenados; complexidade de inserção/busca/remoção; gerenciador de lista com contagem de passos e ordenação (Selection Sort) |
| [Aula 05](aula-05-arvores/) | Árvores | Árvores genéricas, binárias, BST, Heap, Trie e AVL (com rotações de balanceamento); 10 implementações práticas em Python |
| [Aula 06](aula-06-hashing/) | Hashing | Tabelas hash, colisões, módulo `hashlib`, uso de salt; evolução de um sistema de cadastro/login de usuários (texto puro → hash → hash com salt) em 5 desafios |
| [Aula 07](aula-07-criptografia-senhas/) | Criptografia de Senhas (Bcrypt, Argon2 e Scrypt) | Bibliotecas de hashing de senhas usadas na indústria; sistema de cadastro/login com Bcrypt, Scrypt e Argon2 |
| [Aula 08](aula-08-atividade-avaliativa-01/) | Atividade Avaliativa 01 (Simulado de Revisão) | Simulado de 11 questões de revisão (notação assintótica, complexidade, tipos de dados e POO), com gabarito oficial e conferência questão a questão, incluindo scripts de verificação para os trechos de código analisados |
| [Aula 09](aula-09-atividade-avaliativa-02/) | Atividade Avaliativa 02 (Prova de Árvores Binárias de Busca) | Construção de ABB a partir de entrada do usuário, cálculo de altura e de nível de um valor, combinação de duas árvores e visualização gráfica com PyQt6; inclui comparação entre a versão respondida na prova e a versão completa/corrigida |

## Como executar os projetos

Cada pasta de aula contém seu próprio `README.md` com instruções específicas de execução (`Como executar`). Em geral, os scripts são feitos em Python 3 e podem ser executados diretamente com:

```bash
python3 nome_do_arquivo.py
```
