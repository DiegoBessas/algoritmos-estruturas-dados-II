# Aula 07 — Criptografia de Senhas (Bcrypt, Argon2 e Scrypt)

## Contexto

Sétima aula da disciplina de **Algoritmos e Estruturas de Dados II**. Dá continuidade direta à Aula 06 (Hashing): se naquela aula o foco era entender o que é uma função hash e como aplicar salt manualmente, aqui a aula apresenta as **bibliotecas especializadas em hashing de senhas** usadas na prática pela indústria — Bcrypt, Scrypt e Argon2 — que já embutem salt automático e um "fator de lentidão" intencional, tornando ataques de força bruta e rainbow tables impraticáveis.

O PDF original da aula está preservado em [`material-apoio/bcrypt-argon2-scrypt.pdf`](material-apoio/bcrypt-argon2-scrypt.pdf).

## Conceitos teóricos abordados

### Hashing ≠ Criptografia

Hash é **unidirecional**: não é possível "desfazer" um hash para recuperar o valor original (diferente de criptografia simétrica/assimétrica, que é reversível com a chave certa).

**Por que não usar MD5 ou SHA-1/SHA-256 diretamente para senhas?** Esses algoritmos são **rápidos demais** — exatamente a característica que os torna excelentes para verificar integridade de arquivos, mas péssima para senhas: um atacante consegue testar bilhões de combinações por segundo (força bruta) ou usar tabelas pré-computadas (rainbow tables) para quebrar hashes rapidamente.

**Soluções modernas — Bcrypt, Scrypt e Argon2** resolvem isso introduzindo **lentidão intencional** e **salt automático** embutido no próprio algoritmo (o programador não precisa gerar e armazenar o salt manualmente, como na Aula 06 — a biblioteca cuida disso).

### Bcrypt

Criado em 1999, baseado na cifra Blowfish. Embute o salt diretamente no hash gerado e expõe um parâmetro de custo (**cost**/**rounds**) que define o tempo necessário para gerar o hash.

Formato do hash gerado: `$2b$12$saltsaltsaltsalt$hashhashhashhashhash`

| Parâmetro | Significado |
|---|---|
| `cost` (fator de custo) | Define o tempo necessário para gerar o hash. `12` é um valor comum; `14+` é considerado mais seguro (mais lento) |

**Pontos fortes:** testado e amplamente suportado havia décadas; boa resistência a força bruta.
**Limitações:** baseado em custo de CPU apenas — não é otimizado contra ataques com GPUs modernas (diferente do Scrypt/Argon2, que também consomem memória).

### Scrypt

Criado em 2009, especificamente para ser resistente a ataques com hardware especializado (ASICs e GPUs) — além de custo de tempo, adiciona **custo de memória**.

| Parâmetro | Significado |
|---|---|
| `N` | Fator de custo (potência de 2, ex: `2¹⁴`) — quanto maior, mais lento e mais seguro |
| `r` | Ajusta o uso de memória (aumentar `r` aumenta memória e segurança) |
| `p` | Define quantos hashes paralelos o algoritmo tenta processar simultaneamente (paralelismo) — permite mais threads, mas aumenta o custo total |

```python
import hashlib, os
senha = b"minha_senha_forte"
salt = os.urandom(16)
hash_senha = hashlib.scrypt(senha, salt=salt, n=2**14, r=8, p=1)
```

### Argon2

Vencedor da *Password Hashing Competition* (2015) e padrão moderno recomendado (RFC 9106). Três variantes:

| Variante | Característica |
|---|---|
| `Argon2d` | Resistente a ataques com GPU |
| `Argon2i` | Resistente a ataques de *timing* |
| `Argon2id` | Híbrido — recomendado na maioria dos casos |

| Parâmetro | Significado |
|---|---|
| `time_cost` | Tempo de iteração |
| `memory_cost` | Memória usada (em kB) |
| `parallelism` | Quantidade de threads a usar |

**Pontos fortes:** flexível, moderno, seguro, ajustável conforme o hardware disponível.
**Desvantagem:** requer uma dependência externa (biblioteca `argon2-cffi`), diferente do Scrypt, que já vem embutido no `hashlib` nativo do Python.

## Atividades práticas

A aula traz um exemplo completo de sistema de cadastro/login usando Bcrypt, e propõe como desafio adaptar esse mesmo sistema para Scrypt e Argon2.

### `exemploBcrypt.py`
Sistema de cadastro/login completo usando a biblioteca `bcrypt`. `salvar_usuario()` gera o salt e o hash com `bcrypt.gensalt(rounds=12)` + `bcrypt.hashpw()`, gravando `usuario:hash:data_hora_iso` em `usuarios.txt`. `fazer_login()` usa `bcrypt.checkpw()` para verificar a senha contra o hash salvo (o salt já está embutido no próprio hash, não precisa ser armazenado separadamente). Testado: cadastro e login bem-sucedidos.

> **Observação:** há um pequeno erro de digitação no texto de boas-vindas após o login, reproduzido fielmente do material da aula: `'Bem-vindo ao sistema! (Usuário Logadocom sucesso).'` — falta um espaço entre "Logado" e "com". Não corrigi, já que é só uma mensagem de saída (não afeta a lógica) e está assim no próprio PDF da aula — mas me avise se quiser que eu ajuste.

### `exemploScrypt.py` (Desafio)
Adapta o exemplo do Bcrypt para usar `hashlib.scrypt()` (`N=2**14, r=8, p=1`). Como o `hashlib.scrypt` não embute o salt no resultado (diferente do Bcrypt), o salt é gerado manualmente com `os.urandom(16)` e armazenado junto ao hash, ambos codificados em base64 e separados por `$` (`usuario:salt_b64$hash_b64:data_hora`). A verificação usa `secrets.compare_digest()` para uma comparação segura contra *timing attacks*.

> **Observação (corrigida):** o arquivo recebido continha uma série de caracteres de escape indevidos — toda aspa tripla de docstring (`"""`) e toda sequência `\n` dentro de strings apareciam com uma barra invertida extra na frente (ex: `\"\"\"` em vez de `"""`, e `'\\n=== Cadastro'` em vez de `'\n=== Cadastro'`), um artefato comum de quando um código é processado por uma camada de *escaping* (como JSON) e não é "desescapado" de volta antes de ser salvo como `.py`. O arquivo original **não era um Python válido** (`SyntaxError: unexpected character after line continuation character` já na segunda linha). Apliquei a correção (removendo a barra invertida indevida de cada ocorrência de `\"` e `\\`) e testei o resultado: cadastro e login funcionam corretamente.

### `exemploArgon2.py` (Desafio)
Adapta o exemplo do Bcrypt para usar a biblioteca `argon2-cffi` (`PasswordHasher(time_cost=2, memory_cost=102400, parallelism=8)`). `PH.hash()` já embute salt e todos os parâmetros no próprio hash retornado (formato `$argon2id$v=19$m=102400,t=2,p=8$...`), e `PH.verify()` faz a verificação. Inclui também uma lógica opcional de **rehash automático**: se os parâmetros de custo do Argon2 mudarem no futuro (`PH.check_needs_rehash()`), o hash do usuário é recalculado e reescrito no arquivo no momento do próximo login bem-sucedido — uma boa prática para manter senhas antigas atualizadas aos padrões de segurança mais recentes, sem forçar todos os usuários a trocar de senha manualmente.

> **Observação (corrigida):** este arquivo apresentava exatamente o mesmo problema de escaping indevido do `exemploScrypt.py` (também não era um Python válido como recebido). Corrigido da mesma forma, e testado com sucesso (cadastro e login funcionando).

### `usuarios_exemploBcrypt.txt`
Arquivo de exemplo gerado durante os testes do `exemploBcrypt.py` originais da aula, demonstrando o formato de uma linha gravada (`usuario:hash_bcrypt:timestamp`).

## Como executar

Requer as bibliotecas `bcrypt` e `argon2-cffi` (o Scrypt já vem no `hashlib` nativo):

```bash
pip install bcrypt argon2-cffi
```

```bash
python3 exemploBcrypt.py
python3 exemploScrypt.py
python3 exemploArgon2.py
```

Todos pedem interativamente se deseja cadastrar um usuário e, em seguida, se deseja fazer login.

## Referência

Material de aula "Criptografia de Senhas (Bcrypt, Argon2 e Scrypt)" — disciplina de Algoritmos e Estruturas de Dados II, FANS, 2º período.
