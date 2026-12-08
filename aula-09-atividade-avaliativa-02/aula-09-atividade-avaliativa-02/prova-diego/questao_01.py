# Questão 1.py

# Insere um valor na ABB.
def inserir_no(raiz, valor):
    if raiz is None:
        return {"valor": valor, "esquerda": None, "direita": None}
    if valor < raiz["valor"]:
        raiz["esquerda"] = inserir_no(raiz["esquerda"], valor)
    else:
        raiz["direita"] = inserir_no(raiz["direita"], valor)
    return raiz

# Imprime a árvore (pré-ordem) com níveis.
def imprimir_arvore(no, nivel=0):
    if no is None:
        return
    prefixo = "Raiz: " if nivel == 0 else "    " * (nivel - 1) + "|-"
    print(prefixo + str(no["valor"]))
    imprimir_arvore(no["esquerda"], nivel + 1)
    imprimir_arvore(no["direita"], nivel + 1)

# Lê entrada, constrói a árvore e a imprime.
def main():
    entrada = input("Digite os valores separados por espaços: ").strip()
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

    imprimir_arvore(raiz)

if __name__ == "__main__":
    main()