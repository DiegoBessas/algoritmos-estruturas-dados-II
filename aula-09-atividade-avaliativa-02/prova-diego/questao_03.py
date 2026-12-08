# Questão 3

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

# Retorna a altura da subárvore.
def altura_arvore(no):
    if no is None:
        return 0
    altura_esq = altura_arvore(no["esquerda"])
    altura_dir = altura_arvore(no["direita"])
    return 1 + max(altura_esq, altura_dir)

# Busca o nó por valor e retorna a altura da subárvore (ou None).
def altura_do_no_por_valor(raiz, valor):
    no_atual = raiz
    while no_atual is not None:
        if valor == no_atual["valor"]:
            return altura_arvore(no_atual)
        elif valor < no_atual["valor"]:
            no_atual = no_atual["esquerda"]
        else:
            no_atual = no_atual["direita"]
    return None

# Lê entrada, monta a árvore, imprime, mostra altura geral e permite consulta por nó.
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

    altura_total = altura_arvore(raiz)
    print(f"Altura da árvore: {altura_total}")

    valor_consulta = input("Digite um valor para consultar a altura da subárvore (ou 'sair' para encerrar): ").strip()
    while valor_consulta != "sair":
        if not valor_consulta.isdigit():
            print("Valor inválido. Digite um número inteiro ou 'sair' para encerrar.")
        else:
            altura_subarvore = altura_do_no_por_valor(raiz, int(valor_consulta))
            if altura_subarvore is not None:
                print(f"Altura da subárvore com raiz em {valor_consulta}: {altura_subarvore}")
            else:
                print(f"O valor {valor_consulta} não está na árvore.")
        valor_consulta = input("Digite um valor para consultar a altura da subárvore (ou 'sair' para encerrar): ").strip()

if __name__ == "__main__":
    main()