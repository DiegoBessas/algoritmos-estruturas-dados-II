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

# Retorna a altura da árvore: número de arestas no caminho mais longo
# até uma folha. Árvore vazia tem altura -1, uma folha tem altura 0
# (convenção padronizada com as demais questões desta atividade).
def altura_arvore(no):
    if no is None:
        return -1
    altura_esq = altura_arvore(no["esquerda"])
    altura_dir = altura_arvore(no["direita"])
    return 1 + max(altura_esq, altura_dir)

# Busca o nó por valor e retorna o NÍVEL em que ele se encontra, ou seja,
# a distância (em número de arestas) até a raiz — com a raiz no nível 0,
# como pedido no enunciado. Retorna None se o valor não estiver na árvore.
#
# Observação: a versão original desta função calculava a altura da
# subárvore iniciada no valor buscado (distância até a folha mais funda
# abaixo dele) em vez do nível do valor (distância até a raiz, acima
# dele) — os dois conceitos são opostos. Esta versão corrige isso.
def nivel_do_valor(raiz, valor):
    nivel_atual = 0
    no_atual = raiz
    while no_atual is not None:
        if valor == no_atual["valor"]:
            return nivel_atual
        elif valor < no_atual["valor"]:
            no_atual = no_atual["esquerda"]
        else:
            no_atual = no_atual["direita"]
        nivel_atual += 1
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

    valor_consulta = input("Digite um valor para consultar o nível na árvore (ou 'sair' para encerrar): ").strip()
    while valor_consulta != "sair":
        if not valor_consulta.isdigit():
            print("Valor inválido. Digite um número inteiro ou 'sair' para encerrar.")
        else:
            nivel = nivel_do_valor(raiz, int(valor_consulta))
            if nivel is not None:
                print(f"O valor {valor_consulta} está no nível {nivel}.")
            else:
                print(f"O valor {valor_consulta} não está na árvore.")
        valor_consulta = input("Digite um valor para consultar o nível na árvore (ou 'sair' para encerrar): ").strip()

if __name__ == "__main__":
    main()