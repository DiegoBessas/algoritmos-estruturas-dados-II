# Aula 06 — Hashing

## Contexto

Sexta aula da disciplina de **Algoritmos e Estruturas de Dados II**. Introduz **hashing e tabelas hash** — uma estrutura de dados que permite acesso direto (sem percorrer a estrutura inteira) através de uma função que mapeia uma chave para um endereço — e o módulo `hashlib` do Python para gerar hashes criptográficos. A aula aplica esse conhecimento a um caso de uso muito comum: **armazenamento seguro de senhas**, evoluindo de texto puro até hash com salt através de 5 desafios práticos.

Os materiais originais estão preservados em [`material-apoio/`](material-apoio/): [`hashing.pdf`](material-apoio/hashing.pdf) (conceitos de tabela hash, colisões e princípio de funcionamento) e [`algoritmos-de-hash-hashlib.pdf`](material-apoio/algoritmos-de-hash-hashlib.pdf) (módulo `hashlib`, uso de salt e os enunciados dos 5 desafios).

## Conceitos teóricos abordados

### O que é uma tabela hash

Uma **tabela hash** é uma estrutura de dados eficiente que permite armazenar e recuperar informações rapidamente, baseada em uma **função de hash** que mapeia um valor para uma posição (endereço) na tabela — permitindo acesso direto, sem precisar percorrer toda a estrutura.

**Vantagens:**
- **Eficiência:** acesso rápido aos dados, independentemente do tamanho da tabela.
- **Menor uso de memória:** a função hash distribui os elementos de forma uniforme.
- **Flexibilidade:** armazena diferentes tipos de dados (números, strings, objetos).
- **Fácil implementação:** Python já possui bibliotecas nativas para isso.

**Casos de uso comuns:** armazenamento de senhas, cache, recuperação rápida de dados por chave (dicionários), assinaturas digitais, verificação de integridade de arquivos.

**Limitações:**
- **Ataques de colisão:** duas entradas diferentes podem produzir o mesmo hash.
- **Tamanho de entrada limitado:** a saída tem tamanho fixo, então entradas maiores que esse tamanho podem colidir.
- **Previsibilidade:** uma função de hash é determinística (mesma entrada → mesma saída) — o que é necessário para seu funcionamento, mas também pode ser explorado por um atacante que pré-computa hashes de entradas comuns (rainbow tables).

### Princípio de funcionamento

Se há `n` chaves a armazenar em uma tabela de `m` compartimentos (endereços possíveis: `[0, m-1]`), uma função hash `h` mapeia cada chave `x` para um endereço `h(x)`. Se dois valores diferentes `x` e `y` mapeiam para o mesmo endereço (`h(x) = h(y)`), ocorre uma **colisão** — diz-se que `x` e `y` são *sinônimos* em relação a `h`, e um tratamento de colisão é necessário (ex: encadeamento — guardar uma lista de pares no mesmo endereço).

**Exemplo do material:** com `h(x) = x mod 7`, a chave `51` colide com a chave `23` no endereço `2` (já que `51 mod 7 = 2` e `23 mod 7 = 2`).

**Características desejáveis de uma boa função hash:**
- **Baixo número de colisões** — difícil de garantir, pois depende da distribuição dos valores de chave.
- **Fácil de computar** — a mais simples das três condições de se garantir.
- **Uniforme** — idealmente, todos os compartimentos têm a mesma probabilidade de serem escolhidos (difícil de testar na prática).

### O módulo `hashlib`

O `hashlib` gera hashes criptográficos, transformando qualquer dado em uma sequência de caracteres de tamanho fixo, com algoritmos como **MD5**, **SHA-1**, **SHA-256** e **SHA-512**.

```python
import hashlib
texto = "minha_senha_supersecreta"
hash_obj = hashlib.sha256(texto.encode())  # Gerar um hash SHA-256
hash_hex = hash_obj.hexdigest()
print(hash_hex)
```

> Um detalhe de uso destacado no material: ao passar uma string diretamente para uma função do `hashlib`, é preciso primeiro identificá-la como um conjunto de bytes (prefixo `b"..."` ou, preferencialmente, o método `.encode()`) — o `hashlib` não aceita `str` diretamente.

**Usos típicos:** armazenar senhas com segurança (hash em vez de texto puro), verificar integridade de arquivos (comparando hashes antes/depois de uma transferência), assinaturas digitais, e evitar duplicações (comparar hashes em vez de arquivos inteiros).

### Uso de Salt

O **salt** ("sal" ou "tempero") é um valor aleatório adicionado à senha antes de gerar o hash.

- **Sem salt:** se duas pessoas têm a mesma senha, o hash gerado é idêntico — um atacante pode usar tabelas de hashes pré-computados (rainbow tables) para descobrir senhas comuns rapidamente.
- **Com salt:** mesmo senhas iguais geram hashes diferentes (pois o salt de cada usuário é único), tornando rainbow tables inúteis.

Na prática:
```python
import os, hashlib
salt = os.urandom(16)                          # 16 bytes aleatórios
senha = "minha_senha_supersecreta"
hash_senha = hashlib.sha256(salt + senha.encode()).hexdigest()
# Guardar no arquivo: usuario:salt_em_hex:hash_em_hex
```

## Atividades práticas

A lista de exercícios pede a evolução de um sistema simples de cadastro/login de usuários, partindo de senhas em texto puro (Desafios 1 e 2) até chegar a hash com salt (Desafio 5).

### Desafio 1 — `desafio_01_cadastro_usuario.py`
Cadastra um usuário pedindo nome, senha e confirmação (via `getpass`, que oculta a digitação no terminal), gravando `usuario:senha` em `usuarios.txt` no modo `"a"` (append, para não apagar cadastros anteriores).

> **Observação (corrigida):** o arquivo original continha, na prática, **duas versões sobrepostas** do mesmo desafio. A primeira (mais robusta: trata exceções, cria o diretório de destino se necessário, e sempre grava `usuarios.txt` na mesma pasta do script, independentemente de onde o `python3` for executado) era seguida por `sys.exit(...)` dentro do seu próprio bloco `if __name__ == "__main__":`. Como `sys.exit()` encerra o processo imediatamente, uma **segunda versão** mais simples do mesmo `cadastrar_usuario` (com outro `import` e outro bloco `if __name__ == "__main__":`), colada logo depois no mesmo arquivo, nunca chegava a ser executada — era código morto. O trecho morto foi **removido**; o arquivo agora contém apenas a versão robusta, que é a que de fato roda.

Testado com usuário `testuser` / senha `senha123`:
```
Usuário cadastrado com sucesso.
```
Conteúdo gravado em `usuarios.txt`: `testuser:senha123` (texto puro, como o desafio pede nesta etapa).

### Desafio 2 — `desafio_02_login_usuario.py`
Carrega `usuarios.txt` (relativo ao diretório onde o script é executado) em um dicionário `{usuario: senha}`, pergunta se o usuário deseja fazer login e, em caso afirmativo, verifica usuário e senha por comparação direta de texto.

> **Observação:** diferente do Desafio 1 (que sempre grava `usuarios.txt` na mesma pasta do script), este desafio lê `usuarios.txt` relativo ao diretório **de onde o comando é executado** (CWD). Isso funciona normalmente se você rodar ambos os scripts a partir da mesma pasta, mas pode causar confusão ("usuário não encontrado") se você executar os scripts de locais diferentes.

Testado com o `usuarios.txt` gerado pelo Desafio 1 — login com senha correta (`Login realizado com sucesso!`) e com senha incorreta (`Senha incorreta.`).

### Desafio 3 — `desafio_03_cad_usuario_hash.py`
Cópia do Desafio 1, adicionando uma função `gerar_hash()` que criptografa a senha antes de gravá-la. A implementação vai além do pedido básico do enunciado (que só pedia "gerar a criptografia da senha com o hashlib"): usa **PBKDF2-HMAC-SHA256** com um salt aleatório de 16 bytes e **100.000 iterações** — um algoritmo de derivação de chave propositalmente lento e com salt embutido, mais robusto contra ataques de força bruta do que um hash simples. O resultado é gravado no formato `usuario:salt_hex$hash_hex`.

Testado: `usuarios.txt` passa a conter, por exemplo, `testuser:811451af...$86436276...` em vez de texto puro.

### Desafio 4 — `desafio_04_acesso_usuario_hash.py`
Cópia do Desafio 2, com a função `verificar_senha()` que recalcula o hash da senha digitada (usando o mesmo salt armazenado) e compara com `hmac.compare_digest()` — uma comparação resistente a *timing attacks* (ataques que medem o tempo de resposta para inferir informação sobre o segredo comparado). Também mantém compatibilidade com entradas antigas em texto puro (sem `$` no valor armazenado).

Testado com senha correta e incorreta, ambos os casos funcionando como esperado.

### Desafio 5 — `desafio_05_salt_cadastro.py` e `desafio_05_salt_acesso.py`
Implementa o salt da forma mais simples e literal descrita no PDF: gera um salt de 16 bytes, concatena com a senha e aplica **um único SHA-256** (sem iterações), gravando `usuario:salt_hex:hash_hex` (com dois-pontos separando os três campos, diferente do formato `$` do Desafio 3/4). O script de acesso recalcula o hash com o salt armazenado e compara diretamente as strings hexadecimais.

> **Observação:** o Desafio 5 pede explicitamente para "adicionar o salt" — mas o Desafio 3 **já havia implementado isso** (e de forma mais robusta, com PBKDF2 e 100.000 iterações) dois desafios antes. Isso sugere que o Desafio 3 foi resolvido adiantando o conceito que o Desafio 5 pretendia introduzir separadamente. Funcionalmente, os dois pares de arquivos (3+4 e 5) resolvem o mesmo problema com técnicas diferentes — o par 3+4 é criptograficamente mais forte.

Testado: cadastro e login funcionando corretamente com o salt simples.

### Exemplo do professor — `exemplo_tabela_hash_insercao_exclusao.py`
Implementação de uma tabela hash com tratamento de colisão por encadeamento (`TabelaHash`), com métodos `inserir`, `buscar`, `excluir` e `exibir`. Os comentários do próprio arquivo afirmam reproduzir o exemplo do PDF com `h(x) = x mod 7` (ex: `h(50) = 50 mod 7 = 1`, colisão entre `51` e `23` no endereço `2`).

> **Observação (corrigida):** a função `_funcao_hash` original usava `hash(chave) % self.tamanho` — e como as chaves são passadas como **strings** (`"50"`, `"23"` etc.), isso usava o hash nativo do Python para strings, que **não é `int(chave) % 7`** como os comentários do código sugeriam. Mais relevante: por padrão, o Python randomiza o hash de strings a cada novo processo (proteção de segurança contra ataques de "hash flooding", controlada pela variável de ambiente `PYTHONHASHSEED`) — executando o script três vezes seguidas, os endereços gerados para as mesmas chaves saíam **diferentes em cada execução**, e a colisão entre `"51"` e `"23"` no endereço `2` (citada nos comentários) não ocorria de forma confiável.
>
> **Correção aplicada:** `_funcao_hash` agora tenta converter a chave para `int` antes do módulo (`int(chave) % self.tamanho`), reproduzindo fielmente e de forma determinística o exemplo do PDF — testado em 3 execuções seguidas, sempre com os mesmos endereços (`h(50)=1, h(23)=2, h(10)=3, h(11)=4, h(90)=6`) e a colisão correta entre `51` e `23` no endereço `2`. Para chaves que não representam um número (ex: strings arbitrárias), a função cai de volta no `hash()` nativo do Python como alternativa genérica — preservando a capacidade original de usar qualquer tipo de chave, com a ressalva de que, nesse caso específico, o endereço ainda não é determinístico entre execuções (comportamento inerente ao hash de objetos arbitrários em Python, não um bug).

### `usuarios_exemplo.txt`
Arquivo `usuarios.txt` gerado durante os testes desta documentação (renomeado para `usuarios_exemplo.txt` para deixar claro que é apenas um exemplo de saída, não dado sensível) — contém algumas entradas de teste com senhas numéricas simples em texto puro e uma entrada já com hash+salt, demonstrando os diferentes formatos gravados pelos desafios ao longo da aula.

## Como executar

Todos os scripts desta aula pedem entrada interativa via terminal (nome de usuário e senha). Para testar o fluxo completo de um par cadastro/login, renomeie `usuarios_exemplo.txt` para `usuarios.txt` (ou apague-o para começar do zero) antes de rodar:

```bash
python3 desafio_01_cadastro_usuario.py   # cadastra em texto puro
python3 desafio_02_login_usuario.py      # faz login comparando texto puro

python3 desafio_03_cad_usuario_hash.py   # cadastra com hash (PBKDF2 + salt)
python3 desafio_04_acesso_usuario_hash.py # faz login verificando o hash

python3 desafio_05_salt_cadastro.py      # cadastra com hash simples + salt
python3 desafio_05_salt_acesso.py        # faz login verificando hash + salt
```

```bash
python3 exemplo_tabela_hash_insercao_exclusao.py
```

## Referência

Materiais de aula "Hashing, Tabelas Hash" e "Algoritmos de hash Hashlib" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
