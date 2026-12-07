def ler_lista():
    entrada = input("Digite uma lista de números inteiros separados por espaço ou vírgula: ")
    # Substitui vírgulas por espaços e divide
    partes = entrada.replace(',', ' ').split()
    # Converte para inteiros
    return [int(x) for x in partes]

def pesquisa_linear(lista, numero):
    passos = 0
    for i, item in enumerate(lista):
        passos += 1
        if item == numero:
            return i, passos
    return -1, passos

def main():
    lista = ler_lista()
    print(f"Lista atual: {lista}")

    operacao = input("Deseja inserir ou remover um número da lista? (inserir/remover): ").strip().lower()
    while operacao not in ['inserir', 'remover']:
        operacao = input("Por favor, digite 'inserir' ou 'remover': ").strip().lower()

    try:
        numero = int(input("Digite o número que deseja inserir ou remover: "))
    except ValueError:
        print("Número inválido.")
        return

    passos = 0

    if operacao == 'inserir':
        idx, passos = pesquisa_linear(lista, numero)
        if idx == -1:
            lista.append(numero)
            passos += 1  # Passo adicional para inserção
            print(f"Número {numero} inserido na lista.")
        else:
            print(f"O número {numero} já existe na lista. Nenhuma inserção realizada.")
    elif operacao == 'remover':
        idx, passos = pesquisa_linear(lista, numero)
        if idx != -1:
            lista.pop(idx)
            print(f"Número {numero} removido da lista.")
        else:
            print(f"O número {numero} não foi encontrado na lista. Nenhuma remoção realizada.")

    print(f"Nova lista: {lista}")
    print(f"Total de passos realizados: {passos}")

if __name__ == "__main__":
    main()