class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

def imprimir_em_ordem(no):
    if no:
        imprimir_em_ordem(no.esquerda)
        print(no.valor, end=" ")
        imprimir_em_ordem(no.direita)

# Exemplo
if __name__ == "__main__":
    raiz = No(1)
    raiz.esquerda = No(2)
    raiz.direita = No(3)
    raiz.esquerda.esquerda = No(4)

    imprimir_em_ordem(raiz)  # saída: 4 2 1 3
