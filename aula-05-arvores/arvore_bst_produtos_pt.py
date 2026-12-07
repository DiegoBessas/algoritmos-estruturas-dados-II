class No:
    def __init__(self, chave):
        self.chave = chave
        self.esquerda = None
        self.direita = None

class ArvoreBST:
    def __init__(self):
        self.raiz = None

    def inserir(self, chave):
        if not self.raiz:
            self.raiz = No(chave)
        else:
            self._inserir(self.raiz, chave)

    def _inserir(self, no, chave):
        if chave < no.chave:
            if no.esquerda:
                self._inserir(no.esquerda, chave)
            else:
                no.esquerda = No(chave)
        else:
            if no.direita:
                self._inserir(no.direita, chave)
            else:
                no.direita = No(chave)

    def buscar(self, chave):
        found = self._buscar(self.raiz, chave)
        if found:
            return f"{chave} está na lista"
        else:
            return f"{chave} não está na lista"

    def _buscar(self, no, chave):
        if not no:
            return False
        if chave == no.chave:
            return True
        elif chave < no.chave:
            return self._buscar(no.esquerda, chave)
        else:
            return self._buscar(no.direita, chave)

    def em_ordem(self, no):
        if no:
            self.em_ordem(no.esquerda)
            print(no.chave, end=' ')
            self.em_ordem(no.direita)

arvore_produtos = ArvoreBST()
for produto in ["Arroz", "Feijão", "Macarrão", "Leite", "Açúcar", "Café"]:
    arvore_produtos.inserir(produto)

print(arvore_produtos.buscar("Leite"))  
print(arvore_produtos.buscar("Pão"))   

print("Produtos em ordem: ", end='') # o end='' com as aspas simples faz com que as informações sejam impressas na mesma linha
arvore_produtos.em_ordem(arvore_produtos.raiz)
