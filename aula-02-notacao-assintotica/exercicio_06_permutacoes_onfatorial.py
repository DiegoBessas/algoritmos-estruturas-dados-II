def permutacoes(lista, atual=[]):
    if not lista:
        print(atual)
        return
    for i in range(len(lista)):
        permutacoes(lista[:i] + lista[i+1:], atual + [lista[i]])

permutacoes([1, 2, 3])
# O(n!) fatorial, pois o tempo de execução cresce fatorialmente com o número de elementos na lista,
# gerando todas as permutações possíveis.