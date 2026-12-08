"""
Verificação da Questão 8 do Simulado de Revisão.

Código analisado na questão:
    def busca_linear(lista, alvo):
        for item in lista:
            if item == alvo:
                return True
        return False

Esta é uma BUSCA LINEAR (sequencial): o laço percorre os elementos
um a um, na ordem em que aparecem na lista, e NÃO divide a lista ao
meio em nenhum momento (isso é característica da busca BINÁRIA, um
algoritmo diferente, que exige lista ordenada).

Objetivo: contar, na prática, o número de comparações feitas pela
busca linear no pior caso (quando o alvo não está na lista, ou está
na última posição), para confirmar se o máximo é 1.000 ou 500
comparações em uma lista de 1.000 elementos.
"""


def busca_linear_contando(lista, alvo):
    comparacoes = 0
    for item in lista:
        comparacoes += 1
        if item == alvo:
            return True, comparacoes
    return False, comparacoes


if __name__ == "__main__":
    n = 1000
    lista = list(range(n))

    # Pior caso 1: elemento não está na lista
    encontrado, comparacoes = busca_linear_contando(lista, -1)
    print(f"Alvo ausente da lista de {n} elementos: "
          f"encontrado={encontrado}, comparações={comparacoes}")

    # Pior caso 2: elemento é o último da lista
    encontrado, comparacoes = busca_linear_contando(lista, lista[-1])
    print(f"Alvo é o último elemento da lista de {n} elementos: "
          f"encontrado={encontrado}, comparações={comparacoes}")
