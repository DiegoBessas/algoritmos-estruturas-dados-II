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
- `PyQt6` (Aula 09 — visualização gráfica de árvores binárias; Trabalho Final — interface do ERP)
- `SQLAlchemy` e PostgreSQL (Trabalho Final — persistência de dados do ERP)

> Esta seção será atualizada conforme novas aulas introduzirem bibliotecas ou ferramentas adicionais.

## Estrutura do repositório

O Trabalho Final tem uma [seção própria](#trabalho-final--sgcfe-sistema-de-gestão-erp) mais abaixo. Cada aula possui sua própria pasta, contendo um `README.md` com o contexto teórico, os exercícios práticos resolvidos (quando houver) e instruções de execução.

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

## Trabalho Final — SGCFE: Sistema de Gestão ERP

O Trabalho Final da disciplina foi desenvolvido por **toda a turma**, organizada em grupos de três pessoas, em uma organização própria no GitHub. O resultado é um ERP desktop completo, publicado em **[SGCFE-ES2FANS/sistema-gestao-erp](https://github.com/SGCFE-ES2FANS/sistema-gestao-erp)**. Como o código pertence ao trabalho coletivo, ele não foi copiado para este repositório: aqui ficam a documentação do projeto e a descrição da contribuição do meu grupo.

### Visão geral

Sistema de gestão empresarial (ERP) com interface gráfica, voltado ao fluxo de uma pequena empresa comercial: cadastros, estoque, compras, vendas e financeiro, com dashboards gerenciais. O desenvolvimento foi iniciado em agosto de 2025 e a versão final unificada foi consolidada entre 30/11 e 01/12/2025.

### Funcionalidades

| Módulo | O que oferece |
|---|---|
| **Acesso** | Login de usuários com perfis (administrador, financeiro, vendas, compras, estoque e técnico). O perfil aparece no painel lateral e a área de **Administração** (cadastro de novos usuários) só é exibida para administradores. Ao sair, o sistema volta para a tela de login. |
| **Cadastros** | Pessoas (uma mesma entidade pode ser cliente, fornecedor, transportadora e/ou representante, com contatos e endereço), produtos, usuários e configurações. |
| **Comercial** | Tela de **venda** (PDV), tela de **compra**, histórico de vendas com busca e filtros avançados. *(módulo do meu grupo)* |
| **Estoque** | Cadastro e consulta de movimentações de entrada e saída, com estoque mínimo por produto. |
| **Financeiro** | Contas a receber e a pagar, geradas automaticamente a partir de vendas e compras, com status (aberta, paga, cancelada). |
| **Dashboards** | Painéis de vendas, compras, estoque, financeiro e produtos. |
| **Tabela de preços** | Consulta e manutenção dos preços praticados. |

### Arquitetura

O projeto separa modelo, telas e regras em camadas, com uma janela principal que reúne os módulos em um menu lateral (gestão e produtos, comercial e vendas, financeiro e estoque, administração):

```
sistema-gestao-erp/
├── main.py                  # laço principal: login -> sistema -> logout -> login
├── main_app.py              # janela principal, menu por perfil e tema visual
└── src/
    ├── Models/models.py     # entidades SQLAlchemy (12 tabelas) e conexão com o banco
    ├── Views/               # telas principais (listagens, dashboards, login; historico_vendas_view.py é do meu grupo)
    ├── Components/          # diálogos e telas por módulo
    │   ├── Cadastro/        # pessoas e produtos
    │   ├── Comercial/       # venda, compra e filtros de vendas   <- meu grupo
    │   ├── Estoque/
    │   └── Financeiro/
    └── Utils/               # conversão de valores e validações (validacoes_comercial.py é do meu grupo)
```

**Fluxo de integração entre módulos.** O diferencial do projeto é que uma operação comercial dispara efeitos nos outros módulos dentro de **uma única transação** (se qualquer etapa falha, nada é gravado):

1. **Venda finalizada:** grava o pedido e seus itens, **baixa o estoque**, registra a **movimentação de saída** e gera um lançamento financeiro a receber (já como *paga* para dinheiro, Pix e débito; *aberta* para as demais formas de pagamento).
2. **Compra registrada:** grava o pedido e seus itens, **aumenta o estoque**, atualiza o **custo unitário** do produto, registra a **movimentação de entrada** e gera uma conta a pagar.

### Tecnologias

- **Python 3** com **PyQt6** (interface gráfica desktop)
- **SQLAlchemy** (ORM) e **PostgreSQL** (banco de dados hospedado para uso da turma)
- Git/GitHub com organização compartilhada, ramo `develop` e *pull requests*

### Modelagem de dados

O grupo produziu, na fase de projeto, o diagrama abaixo, com as tabelas de cadastro de produto, tabela de preço, pedido de venda e pedido de compra (e seus itens):

![Diagrama inicial de modelagem do módulo comercial](trabalho-final/diagrama-modelagem-inicial.png)

Durante o desenvolvimento, o modelo evoluiu: produtos e tabela de preço foram unificados na tabela `itens`; clientes e fornecedores passaram a uma única tabela `entidade` (com `contato`); e foram acrescentadas `movimento_estoque` e `financeiro`, que fazem a integração entre vendas, compras, estoque e contas a pagar/receber.

### Minha contribuição

Meu grupo (três pessoas) ficou responsável por **tudo o que envolve o setor Comercial**: os componentes em `src/Components/Comercial/`, a tela de histórico de vendas e as validações comerciais. Esse módulo está publicado de forma independente, pronto para executar com dados de exemplo, em **[sgcfe-modulo-comercial](https://github.com/DiegoBessas/sgcfe-modulo-comercial)**.

O que o grupo desenvolveu:

- **Tela de venda** (`tela_venda.py`): seleção de cliente e data, inclusão de produtos com preenchimento automático do preço, tabela de itens com remoção, total em tempo real, escolha da forma de pagamento e finalização com a integração descrita acima.
- **Tela de compra** (`tela_compra.py`): seleção de fornecedor, nota fiscal e data, inclusão de itens, cálculo de total e finalização com entrada em estoque e conta a pagar.
- **Histórico de vendas** (`src/Views/historico_vendas_view.py`): listagem das vendas com busca por número do pedido ou por produto, filtros avançados e detalhamento do pedido com seus itens.
- **Filtros do histórico de vendas** (`filtros_vendas_dialog.py`): filtro por período, status e faixa de valor, usado pela tela de histórico de vendas.
- **Validações comerciais** (`src/Utils/validacoes_comercial.py`): classe `ValidadorComercial`, com validação de cliente, vendedor, limite de crédito, preço mínimo, validade de produtos, estoque e dados obrigatórios da venda.
- Modelagem inicial das tabelas de pedidos de venda e de compra (diagrama acima).

### Pontos de evolução identificados

Ao revisar o módulo Comercial depois da entrega, testei as telas de venda e compra em um banco local de teste (SQLite, sem acessar o banco da turma) e registrei melhorias possíveis:

- **Validação de estoque na venda:** hoje é possível vender mais do que há em estoque (o saldo fica negativo). A classe `ValidadorComercial` (`validacoes_comercial.py`), escrita pelo grupo, já implementa essa validação (além de cliente, preço mínimo e limite de crédito), mas ainda não foi ligada à tela de venda.
- **Vendedor da venda:** o campo `vendedor_id` do pedido não é preenchido, pois a tela não recebe o usuário logado.
- **Padronização de status:** a venda é gravada com o status `"FINALIZADO"`, enquanto o histórico e seus filtros esperam `F`, `P` e `C`; com isso, o filtro "Finalizada" não encontra as vendas.
- **Itens de compra:** a tabela de itens de compra não guarda qual produto foi comprado, nem o pedido guarda o fornecedor (essa informação só aparece no lançamento financeiro).
- **Segurança e configuração:** mover as credenciais de acesso ao banco para variáveis de ambiente (arquivo `.env`) e armazenar as senhas dos usuários com hash (por exemplo, Bcrypt ou Argon2, vistos na Aula 07) em vez de texto puro.

### Como executar

1. Clonar o repositório do projeto e instalar as dependências: `pip install -r requirements.txt` e `pip install psycopg2-binary` (necessário para o PostgreSQL e não listado no `requirements.txt` original).
2. Configurar o acesso ao banco PostgreSQL da turma, conforme combinado com o grupo.
3. Executar `python3 main.py`.

## Como executar os projetos

Cada pasta de aula contém seu próprio `README.md` com instruções específicas de execução (`Como executar`). Em geral, os scripts são feitos em Python 3 e podem ser executados diretamente com:

```bash
python3 nome_do_arquivo.py
```
