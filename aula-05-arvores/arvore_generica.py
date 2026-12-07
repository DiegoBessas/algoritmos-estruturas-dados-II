class No:
    def __init__(self, valor):
        self.valor = valor
        self.filhos = []

    def adicionar_filho(self, filho):
        self.filhos.append(filho)

def imprimir(no, nivel=0):
    print("  " * nivel + str(no.valor))
    for filho in no.filhos:
        imprimir(filho, nivel + 1)

if __name__ == "__main__": #Garante a execução do arquivo, é um padrão para esse tipo de execução
    raiz = No("A")
    b = No("B")
    c = No("C")
    d = No("D")

    raiz.adicionar_filho(b)
    raiz.adicionar_filho(c)
    b.adicionar_filho(d)

    imprimir(raiz)
