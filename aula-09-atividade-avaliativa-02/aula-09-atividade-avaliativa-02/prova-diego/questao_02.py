# Questão 2

# Insere um valor na ABB.
def inserir_no(raiz, valor):
    if raiz is None:
        return {"valor": valor, "esquerda": None, "direita": None}
    if valor < raiz["valor"]:
        raiz["esquerda"] = inserir_no(raiz["esquerda"], valor)
    else:
        raiz["direita"] = inserir_no(raiz["direita"], valor)
    return raiz

# Imprime a árvore com indicação de nível.
def imprimir_arvore(no, nivel=0):
    if no is None:
        return
    prefixo = "Raiz: " if nivel == 0 else "    " * (nivel - 1) + "|-"
    print(prefixo + str(no["valor"]))
    imprimir_arvore(no["esquerda"], nivel + 1)
    imprimir_arvore(no["direita"], nivel + 1)

# Retorna a altura da árvore: número de arestas no caminho mais longo
# até uma folha. Árvore vazia tem altura -1, uma folha tem altura 0
# (convenção padronizada com as demais questões desta atividade).
def altura_arvore(no):
    if no is None:
        return -1
    altura_esq = altura_arvore(no["esquerda"])
    altura_dir = altura_arvore(no["direita"])
    return 1 + max(altura_esq, altura_dir)

# Lê entrada, monta a árvore, imprime e mostra a altura.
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
    print("Altura da árvore:", altura_arvore(raiz))

if __name__ == "__main__":
    main()