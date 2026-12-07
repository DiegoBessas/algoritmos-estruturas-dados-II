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

def ordenar_lista(lista):
    passos = 0
    n = len(lista)
    # Selection Sort: cada passada do laço externo (busca do menor elemento
    # restante + troca, se necessário) conta como 1 passo de ordenação.
    # A última posição não precisa de passada própria (só sobra 1 elemento).
    for i in range(n - 1):
        passos += 1  # 1 passo por passada
        min_idx = i
        for j in range(i+1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
        if min_idx != i:
            lista[i], lista[min_idx] = lista[min_idx], lista[i]
    return passos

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

    passos_ordenacao = ordenar_lista(lista)
    passos_totais = passos + passos_ordenacao

    print(f"Lista ordenada: {lista}")
    print(f"Passos totais (pesquisa + ordenação): {passos_totais}")

if __name__ == "__main__":
    main()