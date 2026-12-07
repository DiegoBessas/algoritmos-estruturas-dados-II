# Definição do nó da árvore
class No:
    def __init__(self, chave, esquerda=None, direita=None):
        self.chave = chave
        self.esquerda = esquerda
        self.direita = direita

# Função para percorrer a árvore em ordem (esquerda → raiz → direita)
def em_ordem(no):
    if no:
        em_ordem(no.esquerda)
        print(no.chave, end=' ')
        em_ordem(no.direita)

# Construção da árvore completa (BST) com os produtos
raiz = No("Macarrão",
          esquerda=No("Feijão",
                      esquerda=No("Arroz"),
                      direita=No("Café")),
          direita=No("Leite",
                     direita=No("Açúcar")))

# Mostrar a árvore em ordem alfabética
print("Produtos em ordem (BST):", end=' ')
em_ordem(raiz)
