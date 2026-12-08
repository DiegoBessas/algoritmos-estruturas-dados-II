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



def altura(no):
    if no is None:
        return -1  
    esquerda = altura(no["esquerda"])
    direita = altura(no["direita"])
    return 1 + max(esquerda, direita)


def nivel_valor(no, valor, nivel=0):
    if no is None:
        return -1  
    if no["valor"] == valor:
        return nivel
    elif valor < no["valor"]:
        return nivel_valor(no["esquerda"], valor, nivel + 1)
    else:
        return nivel_valor(no["direita"], valor, nivel + 1)


def combinar_arvores(arv1, arv2):
    """
    Insere todos os nós da primeira árvore (arv1)
    dentro da segunda (arv2) e retorna a nova raiz.
    """
    if arv1 is None:
        return arv2
    arv2 = inserir(arv2, arv1["valor"])
    arv2 = combinar_arvores(arv1["esquerda"], arv2)
    arv2 = combinar_arvores(arv1["direita"], arv2)
    return arv2


entrada = input("Digite os valores separados por espaço: ")
valores = [int(x) for x in entrada.split()]

raiz = None
for v in valores:
    raiz = inserir(raiz, v)

print("\nÁrvore 1:")
arvore(raiz)

print("\nAltura da árvore:", altura(raiz))

busca = int(input("\nDigite um valor para descobrir o nível na árvore: "))
nivel = nivel_valor(raiz, busca)
if nivel != -1:
    print(f"O valor {busca} está no nível {nivel}.")
else:
    print("Valor não encontrado na árvore.")

entrada2 = input("\nDigite a segunda sequência de valores separados por espaço: ")
valores2 = [int(x) for x in entrada2.split()]

raiz2 = None
for v in valores2:
    raiz2 = inserir(raiz2, v)

print("\nÁrvore 2:")
arvore(raiz2)

nova_arvore = combinar_arvores(raiz, raiz2)

print("\nÁrvore combinada:")
arvore(nova_arvore)

print("\nAltura da árvore combinada:", altura(nova_arvore))
