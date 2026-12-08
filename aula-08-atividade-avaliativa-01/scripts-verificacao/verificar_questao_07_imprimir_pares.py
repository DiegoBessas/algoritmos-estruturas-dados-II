"""
Verificação da Questão 7 do Simulado de Revisão.

Código analisado na questão:
    def imprimir_pares(lista):
        for i in lista:
            for j in lista:
                print(i, j)

Objetivo: confirmar quantas vezes o "print" seria executado para uma
lista de 50 elementos, contando as execuções reais (sem de fato
imprimir, para não gerar 2.500 linhas de saída).
"""


def contar_execucoes_imprimir_pares(lista):
    execucoes = 0
    for i in lista:
        for j in lista:
            execucoes += 1  # equivale a uma chamada de print(i, j)
    return execucoes


if __name__ == "__main__":
    for n in (5, 50):
        lista = list(range(n))
        total = contar_execucoes_imprimir_pares(lista)
        print(f"n={n}: execuções de print = {total} (esperado: {n**2})")
