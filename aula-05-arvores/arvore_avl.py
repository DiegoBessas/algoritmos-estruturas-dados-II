class NoAVL:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None
        self.altura = 1

class AVLTree:
    def inserir(self, raiz, chave):
        if not raiz:
            return NoAVL(chave)
        elif chave < raiz.valor:
            raiz.esquerda = self.inserir(raiz.esquerda, chave)
        else:
            raiz.direita = self.inserir(raiz.direita, chave)

        raiz.altura = 1 + max(self.obter_altura(raiz.esquerda), 
                              self.obter_altura(raiz.direita))
        
        balanceamento = self.obter_balanceamento(raiz)
        
        # Casos de desbalanceamento
        # Rotação direita (LL)
        if balanceamento > 1 and chave < raiz.esquerda.valor:
            return self.rotacao_direita(raiz)
        
        # Rotação esquerda (RR)
        if balanceamento < -1 and chave > raiz.direita.valor:
            return self.rotacao_esquerda(raiz)
        
        # Rotação esquerda-direita (LR)
        if balanceamento > 1 and chave > raiz.esquerda.valor:
            raiz.esquerda = self.rotacao_esquerda(raiz.esquerda)
            return self.rotacao_direita(raiz)
        
        # Rotação direita-esquerda (RL)
        if balanceamento < -1 and chave < raiz.direita.valor:
            raiz.direita = self.rotacao_direita(raiz.direita)
            return self.rotacao_esquerda(raiz)
            
        return raiz

    def remover(self, raiz, chave):
        if not raiz:
            return raiz
            
        if chave < raiz.valor:
            raiz.esquerda = self.remover(raiz.esquerda, chave)
        elif chave > raiz.valor:
            raiz.direita = self.remover(raiz.direita, chave)
        else:
            if raiz.esquerda is None:
                temp = raiz.direita
                raiz = None
                return temp
            elif raiz.direita is None:
                temp = raiz.esquerda
                raiz = None
                return temp
                
            temp = self.encontrar_minimo(raiz.direita)
            raiz.valor = temp.valor
            raiz.direita = self.remover(raiz.direita, temp.valor)

        if raiz is None:
            return raiz

        raiz.altura = 1 + max(self.obter_altura(raiz.esquerda),
                              self.obter_altura(raiz.direita))
                              
        balanceamento = self.obter_balanceamento(raiz)
        
        # Casos de desbalanceamento após remoção
        # Rotação direita (LL)
        if balanceamento > 1 and self.obter_balanceamento(raiz.esquerda) >= 0:
            return self.rotacao_direita(raiz)
            
        # Rotação esquerda-direita (LR)
        if balanceamento > 1 and self.obter_balanceamento(raiz.esquerda) < 0:
            raiz.esquerda = self.rotacao_esquerda(raiz.esquerda)
            return self.rotacao_direita(raiz)
            
        # Rotação esquerda (RR)
        if balanceamento < -1 and self.obter_balanceamento(raiz.direita) <= 0:
            return self.rotacao_esquerda(raiz)
            
        # Rotação direita-esquerda (RL)
        if balanceamento < -1 and self.obter_balanceamento(raiz.direita) > 0:
            raiz.direita = self.rotacao_direita(raiz.direita)
            return self.rotacao_esquerda(raiz)
            
        return raiz

    def encontrar_minimo(self, raiz):
        if raiz is None or raiz.esquerda is None:
            return raiz
        return self.encontrar_minimo(raiz.esquerda)

    def obter_altura(self, raiz):
        if not raiz:
            return 0
        return raiz.altura

    def obter_balanceamento(self, raiz):
        if not raiz:
            return 0
        return self.obter_altura(raiz.esquerda) - self.obter_altura(raiz.direita)

    def rotacao_direita(self, z):
        y = z.esquerda
        T3 = y.direita
        
        y.direita = z
        z.esquerda = T3
        
        z.altura = 1 + max(self.obter_altura(z.esquerda), 
                           self.obter_altura(z.direita))
        y.altura = 1 + max(self.obter_altura(y.esquerda), 
                           self.obter_altura(y.direita))
                           
        return y

    def rotacao_esquerda(self, z):
        y = z.direita
        T2 = y.esquerda
        
        y.esquerda = z
        z.direita = T2
        
        z.altura = 1 + max(self.obter_altura(z.esquerda), 
                           self.obter_altura(z.direita))
        y.altura = 1 + max(self.obter_altura(y.esquerda), 
                           self.obter_altura(y.direita))
                           
        return y

    def pre_ordem(self, raiz):
        resultado = []
        if raiz:
            resultado.append(raiz.valor)
            resultado += self.pre_ordem(raiz.esquerda)
            resultado += self.pre_ordem(raiz.direita)
        return resultado

    def em_ordem(self, raiz):
        resultado = []
        if raiz:
            resultado = self.em_ordem(raiz.esquerda)
            resultado.append(raiz.valor)
            resultado += self.em_ordem(raiz.direita)
        return resultado

    def pos_ordem(self, raiz):
        resultado = []
        if raiz:
            resultado = self.pos_ordem(raiz.esquerda)
            resultado += self.pos_ordem(raiz.direita)
            resultado.append(raiz.valor)
        return resultado

    def imprimir_arvore(self, raiz, nivel=0, prefixo="Raiz: "):
        if raiz is not None:
            print(" " * (nivel * 4) + prefixo + f"{raiz.valor} (altura: {raiz.altura})")
            if raiz.esquerda is not None or raiz.direita is not None:
                if raiz.esquerda:
                    self.imprimir_arvore(raiz.esquerda, nivel + 1, "E--- ")
                else:
                    print(" " * ((nivel + 1) * 4) + "E--- None")
                if raiz.direita:
                    self.imprimir_arvore(raiz.direita, nivel + 1, "D--- ")
                else:
                    print(" " * ((nivel + 1) * 4) + "D--- None")

# Exemplo de uso
if __name__ == "__main__":
    avl = AVLTree()
    raiz = None
    
    # Inserindo valores
    valores = [10, 20, 30, 40, 50, 25]
    for val in valores:
        raiz = avl.inserir(raiz, val)
        print(f"Inserindo {val}: Em ordem = {avl.em_ordem(raiz)}")
    
    print("\nÁrvore AVL após inserções:")
    avl.imprimir_arvore(raiz)
    
    print("\nTravessias:")
    print("Pré-ordem:", avl.pre_ordem(raiz))
    print("Em ordem:", avl.em_ordem(raiz))
    print("Pós-ordem:", avl.pos_ordem(raiz))
    
    # Removendo um valor
    raiz = avl.remover(raiz, 10)
    print(f"\nApós remover 10: Em ordem = {avl.em_ordem(raiz)}")
    
    print("\nÁrvore AVL após remoção:")
    avl.imprimir_arvore(raiz)