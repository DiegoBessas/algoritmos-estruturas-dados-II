"""
Verificação da Questão 6 do Simulado de Revisão.

Código analisado na questão:
    def multiplicar_elementos(lista):
        resultado = 1
        for elemento in lista:
            resultado *= elemento
        return resultado

Objetivo: confirmar quantas vezes o laço "for" é executado para uma lista
de tamanho n, contando as iterações reais em tempo de execução.
"""


def multiplicar_elementos(lista):
    resultado = 1
    iteracoes = 0
    for elemento in lista:
        iteracoes += 1
        resultado *= elemento
    return resultado, iteracoes


if __name__ == "__main__":
    for n in (4, 10, 50):
        lista = list(range(1, n + 1))
        resultado, iteracoes = multiplicar_elementos(lista)
        print(f"n={n}: lista={lista} -> resultado={resultado}, "
              f"iteracoes do laço={iteracoes} (esperado: {n})")
