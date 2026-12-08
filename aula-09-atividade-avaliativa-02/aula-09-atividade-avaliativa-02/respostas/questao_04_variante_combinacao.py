# Questão 4
def inserir_no(raiz, valor):
    if raiz is None:
        return {"valor": valor, "esquerda": None, "direita": None}
    if valor < raiz["valor"]:
        raiz["esquerda"] = inserir_no(raiz["esquerda"], valor)
    else:
        raiz["direita"] = inserir_no(raiz["direita"], valor)
    return raiz

def imprimir_arvore(no, nivel=0):
    if no is None:
        return
    prefixo = "Raiz: " if nivel == 0 else "    " * (nivel - 1) + "|-"
    print(prefixo + str(no["valor"]))
    imprimir_arvore(no["esquerda"], nivel + 1)
    imprimir_arvore(no["direita"], nivel + 1)

# Nova função: coleta todos os valores da árvore (pré-ordem)
def coletar_valores(no):
    if no is None:
        return []
    vals = [no["valor"]]
    vals += coletar_valores(no["esquerda"])
    vals += coletar_valores(no["direita"])
    return vals

# Nova função: combina a primeira árvore com a sequência da segunda árvore
def combinar_arvores(raiz_a, seq_b):
    if not seq_b:
        return raiz_a  # nada para combinar
    # primeiro valor da segunda sequência vira a nova raiz
    nova_raiz = inserir_no(None, seq_b[0])
    # inserir todos os valores da primeira árvore na nova raiz
    if raiz_a is not None:
        for v in coletar_valores(raiz_a):
            nova_raiz = inserir_no(nova_raiz, v)
    # inserir os demais valores da segunda sequência
    for v in seq_b[1:]:
        nova_raiz = inserir_no(nova_raiz, v)
    return nova_raiz

def main():
    entrada = input("Digite os valores da primeira sequência separados por espaços: ").strip()
    if not entrada:
        print("Nenhum valor informado.")
        return
    try:
        valores = list(map(int, entrada.split()))
    except ValueError:
        print("Entrada inválida. Use números inteiros separados por espaços.")
        return

    raiz = None
    for v in valores:
        raiz = inserir_no(raiz, v)

    # solicitar a segunda sequência
    entrada2 = input("Digite os valores da segunda sequência separados por espaços: ").strip()
    try:
        seq2 = list(map(int, entrada2.split())) if entrada2 else []
    except ValueError:
        print("Entrada inválida na segunda sequência. Use números inteiros separados por espaços.")
        return

    # combinar as árvores usando a função separada
    raiz_combinada = combinar_arvores(raiz, seq2)

    print("\nÁrvore combinada:")
    imprimir_arvore(raiz_combinada)

if __name__ == "__main__":
    main()