# Prova.py

# Insere um valor na árvore e retorna a raiz atualizada.
def inserir_no(raiz, valor):
    if raiz is None:
        return {"valor": valor, "esquerda": None, "direita": None}
    if valor < raiz["valor"]:
        raiz["esquerda"] = inserir_no(raiz["esquerda"], valor)
    else:
        raiz["direita"] = inserir_no(raiz["direita"], valor)
    return raiz

# Imprime a árvore em pré-ordem com indentação conforme nível.
def imprimir_arvore(no, nivel=0):
    if no is None:
        return
    prefixo = "Raiz: " if nivel == 0 else "    " * (nivel - 1) + "|-"
    print(prefixo + str(no["valor"]))
    imprimir_arvore(no["esquerda"], nivel + 1)
    imprimir_arvore(no["direita"], nivel + 1)

# Calcula a altura da árvore: número de arestas no caminho mais longo
# até uma folha. Árvore vazia tem altura -1, uma folha tem altura 0
# (convenção padronizada com as demais questões desta atividade).
def altura_arvore(no):
    if no is None:
        return -1
    altura_esq = altura_arvore(no["esquerda"])
    altura_dir = altura_arvore(no["direita"])
    return 1 + max(altura_esq, altura_dir)

# Retorna o NÍVEL em que o valor se encontra (distância, em arestas, até
# a raiz — raiz no nível 0, como pedido no enunciado) ou None se não
# encontrado.
#
# Observação: a versão original desta função retornava a altura da
# subárvore iniciada no valor buscado (distância até a folha mais funda
# abaixo dele) em vez do nível do valor (distância até a raiz, acima
# dele) — os dois conceitos são opostos. Esta versão corrige isso.
def nivel_do_valor(raiz, valor, nivel=0):
    if raiz is None:
        return None
    if raiz["valor"] == valor:
        return nivel
    if valor < raiz["valor"]:
        return nivel_do_valor(raiz["esquerda"], valor, nivel + 1)
    return nivel_do_valor(raiz["direita"], valor, nivel + 1)

# Coleta todos os valores da árvore em pré-ordem e retorna lista.
def coletar_valores(no):
    if no is None:
        return []
    vals = [no["valor"]]
    vals += coletar_valores(no["esquerda"])
    vals += coletar_valores(no["direita"])
    return vals

# Combina a árvore A com a sequência B. Se B vazia retorna A; senão cria nova árvore começando pelo primeiro elemento de B,
# insere todos os valores de A e depois os demais valores de B (preservando ordem dada).
def combinar_arvores(raiz_a, seq_b):
    if not seq_b:
        return raiz_a
    nova_raiz = inserir_no(None, seq_b[0])
    if raiz_a is not None:
        for v in coletar_valores(raiz_a):
            nova_raiz = inserir_no(nova_raiz, v)
    for v in seq_b[1:]:
        nova_raiz = inserir_no(nova_raiz, v)
    return nova_raiz

# Função auxiliar para ler uma sequência de inteiros a partir de uma linha.
def ler_sequencia(prompt):
    linha = input(prompt).strip()
    if not linha:
        return []
    try:
        return list(map(int, linha.split()))
    except ValueError:
        print("Entrada inválida. Use números inteiros separados por espaços.")
        return None

def main():
    # Ler primeira sequência e construir árvore
    valores = ler_sequencia("Digite os valores da primeira sequência separados por espaços: ")
    if valores is None:
        return
    if not valores:
        print("Nenhum valor informado na primeira sequência.")
        return

    raiz = None
    for v in valores:
        raiz = inserir_no(raiz, v)

    print("\nÁrvore construída:")
    imprimir_arvore(raiz)
    print("\nAltura da árvore:", altura_arvore(raiz))

    # Consulta de nível de um valor
    entrada_valor = input("\nDigite o valor do nó para descobrir o nível (ou Enter para pular): ").strip()
    if entrada_valor:
        try:
            valor_consulta = int(entrada_valor)
            nivel = nivel_do_valor(raiz, valor_consulta)
            if nivel is None:
                print("Nó não encontrado.")
            else:
                print(f"O valor {valor_consulta} está no nível {nivel}.")
        except ValueError:
            print("Entrada inválida. Use um número inteiro.")

    # Combinar com segunda sequência
    seq2 = ler_sequencia("\nDigite os valores da segunda sequência separados por espaços (ou Enter para pular): ")
    if seq2 is None:
        return
    if seq2:
        raiz_combinada = combinar_arvores(raiz, seq2)
        print("\nÁrvore combinada:")
        imprimir_arvore(raiz_combinada)
        print("\nAltura da árvore combinada:", altura_arvore(raiz_combinada))
    else:
        print("\nNenhuma segunda sequência informada. Finalizando.")

if __name__ == "__main__":
    main()