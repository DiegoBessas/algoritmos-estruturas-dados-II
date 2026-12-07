lista = [1,2,3,4,5,6,7,8,9,10]
def busca_binaria(lista, alvo):
    inicio = 0
    fim = len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == alvo:
            return True
        elif lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return False
print(busca_binaria(lista, 5))
#O(log n) logarítmico, pois o tempo de execução cresce logaritmicamente com o número de elementos,
# reduzindo pela metade a cada iteração.