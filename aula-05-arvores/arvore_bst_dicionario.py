def criar_no(chave):
    return {'valor': chave, 'esquerda': None, 'direita': None}


def inserir(raiz, chave):
    if raiz is None:
        return criar_no(chave)
    if chave < raiz['valor']:
        raiz['esquerda'] = inserir(raiz['esquerda'], chave)
    else:
        raiz['direita'] = inserir(raiz['direita'], chave)
    return raiz


def buscar(raiz, chave):
    if raiz is None or raiz['valor'] == chave:
        return raiz
    if chave < raiz['valor']:
        return buscar(raiz['esquerda'], chave)
    return buscar(raiz['direita'], chave)


def ordenar(raiz):
    elementos = []
    if raiz:
        elementos += ordenar(raiz['esquerda'])
        elementos.append(raiz['valor'])
        elementos += ordenar(raiz['direita'])
    return elementos


def imprimir_arvore(raiz, nivel=0, prefixo="Raiz: "):
    if raiz is not None:
        print(" " * (nivel * 4) + prefixo + f"{raiz['valor']}")
        if raiz['esquerda'] is not None or raiz['direita'] is not None:
            if raiz['esquerda']:
                imprimir_arvore(raiz['esquerda'], nivel + 1, "E--- ")
            else:
                print(" " * ((nivel + 1) * 4) + "E--- None")
            if raiz['direita']:
                imprimir_arvore(raiz['direita'], nivel + 1, "D--- ")
            else:
                print(" " * ((nivel + 1) * 4) + "D--- None")


# Exemplo de uso
arvore = None
arvore = inserir(arvore, 50)
arvore = inserir(arvore, 30)
arvore = inserir(arvore, 20)
arvore = inserir(arvore, 40)
arvore = inserir(arvore, 70)
arvore = inserir(arvore, 60)
arvore = inserir(arvore, 80)

# Imprimir a árvore antes da ordenação
print("Árvore Binária de Busca:")
imprimir_arvore(arvore)

# Imprimir a ordenação
print("\nÁrvore em ordem: ", ordenar(arvore))

# Testar buscas
print("Busca por 60: ", buscar(arvore, 60) is not None)
print("Busca por 25: ", buscar(arvore, 25) is not None)
