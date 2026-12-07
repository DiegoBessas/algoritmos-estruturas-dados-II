lista = [8, 3, 5, 4, 6, 2, 7, 1]

def merge_sort(lista):
	if len(lista) <= 1:
		return lista
	meio = len(lista) // 2
	esquerda = merge_sort(lista[:meio])
	direita = merge_sort(lista[meio:])
	return merge(esquerda, direita)

def merge(esq, dir):
	resultado = []
	i = j = 0
	while i < len(esq) and j < len(dir):
		if esq[i] < dir[j]:
			resultado.append(esq[i])
			i += 1
		else:
			resultado.append(dir[j])
			j += 1
	resultado += esq[i:]
	resultado += dir[j:]
	return resultado

print(merge_sort(lista))
#O(n log n) lineariticamente logarítmico, pois o tempo de execução cresce proporcionalmente ao número de elementos na lista,
# mas com uma divisão e conquista que reduz o número de comparações necessárias.