def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    
n = int(input("Informe um valor: "))
print(fibonacci(n-1))

# O(2^n) exponencial, pois o tempo de execução cresce exponencialmente com o número de elementos na lista,
# devido à recursão que gera duas chamadas para cada elemento, resultando em uma árvore
# de chamadas que cresce exponencialmente. 