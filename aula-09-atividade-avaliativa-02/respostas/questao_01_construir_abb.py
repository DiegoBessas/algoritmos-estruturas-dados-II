def criar_no(valor):
    return {"valor": valor, "esquerda": None, "direita": None}

def inserir(no, valor):    
    if no is None:
        return criar_no(valor)
    
    if valor < no["valor"]:
        no["esquerda"] = inserir(no["esquerda"], valor)
    
    elif valor > no["valor"]:
        no["direita"] = inserir(no["direita"], valor)

    return no

def arvore(no, nivel=0, prefixo="Raiz: "):
    if no is not None:
        if nivel == 0:
            print(prefixo + str(no["valor"]))
            print()
        else:
            print(" " * (nivel - 1) * 4 + "├ " + str(no["valor"]))
        if no["esquerda"] is not None or no["direita"] is not None:
            arvore(no["esquerda"], nivel + 1)
            arvore(no["direita"], nivel + 1)


entrada = input("Digite os valores separados por espaço: ")
valores = [int(x) for x in entrada.split()]

raiz = None
for v in valores:
    raiz = inserir(raiz, v)

arvore(raiz)