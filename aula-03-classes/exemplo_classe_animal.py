class Animal:
    def __init__(self, nome, raca):
        self.nome = nome
        self.raca = raca

    def exibir_informacoes(self):
        print(f"Nome: {self.nome}, Raça: {self.raca}")


# Criando uma instância da classe Animal (instanciando a classe)
meu_animal = Animal("Rex", "Cachorro")
meu_animal.exibir_informacoes()  # Saída: Nome: Rex, Raça: Cachorro
