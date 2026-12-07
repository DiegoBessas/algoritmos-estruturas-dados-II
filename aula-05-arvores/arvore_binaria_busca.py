class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

class ArvoreBuscaBinaria:
    def __init__(self):
        self.raiz = None

    def inserir(self, valor):
        if self.raiz is None:
            self.raiz = No(valor)
        else:
            self._inserir(self.raiz, valor)

    def _inserir(self, no, valor):
        if valor < no.valor:
            if no.esquerda is None:
                no.esquerda = No(valor)
            else:
                self._inserir(no.esquerda, valor)
        elif valor > no.valor:
            if no.direita is None:
                no.direita = No(valor)
            else:
                self._inserir(no.direita, valor)        

    def buscar(self, valor):
        return self._buscar(self.raiz, valor)

    def _buscar(self, no, valor):
        if no is None:
            return False
        if valor == no.valor:
            return True
        elif valor < no.valor:
            return self._buscar(no.esquerda, valor)
        else:
            return self._buscar(no.direita, valor)

    def em_ordem(self):
        return self._em_ordem(self.raiz)

    def _em_ordem(self, no):
        resultado = []
        if no:
            resultado = self._em_ordem(no.esquerda)
            resultado.append(no.valor)
            resultado += self._em_ordem(no.direita)
        return resultado

arvore = ArvoreBuscaBinaria()
arvore.inserir(50)
arvore.inserir(30)
arvore.inserir(70)
arvore.inserir(20)
arvore.inserir(40)
arvore.inserir(60)
arvore.inserir(80)

print("Busca por 40:", arvore.buscar(40))   # True
print("Busca por 25:", arvore.buscar(25))   # False
print("Elementos em ordem:", arvore.em_ordem())  # [20, 30, 40, 50, 60, 70, 80]
