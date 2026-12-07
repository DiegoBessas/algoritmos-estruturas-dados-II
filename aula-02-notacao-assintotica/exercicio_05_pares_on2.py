def imprimir_pares(lista):
    for i in range(len(lista)):
        for j in range(len(lista)):
            print(lista[i], lista[j])

imprimir_pares([1, 2, 3])
# O(n²) quadrático, pois o tempo de execução cresce proporcionalmente ao quadrado do número de elementos na lista.