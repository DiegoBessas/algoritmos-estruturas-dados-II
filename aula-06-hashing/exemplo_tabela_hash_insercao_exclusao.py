import hashlib

class TabelaHash:
    """
    Uma classe para demonstrar uma implementação simples de Tabela Hash com
    tratamento de colisão por encadeamento.
    """
    def __init__(self, tamanho):
        """
        Inicializa a tabela hash com um tamanho fixo.
        Cada compartimento é iniciado como uma lista vazia para tratar colisões.
        """
        self.tamanho = tamanho
        self.tabela = [[] for _ in range(self.tamanho)]

    def _funcao_hash(self, chave):
        """
        Função de hash que mapeia uma chave a um endereço na tabela.
        Usa o método da divisão, h(x) = x mod tamanho, como no exemplo do PDF.
        """
        # Se a chave representa um número (str numérica ou int), usa o valor
        # numérico diretamente em x mod tamanho -- isso reproduz de forma
        # determinística o exemplo do PDF (h(50)=1, h(23)=2, colisão com 51 etc.).
        # Para chaves não numéricas, usa o hash nativo do Python como alternativa
        # genérica (nesse caso o endereço não é determinístico entre execuções,
        # pois o Python randomiza o hash de strings por padrão).
        try:
            chave_numerica = int(chave)
        except (TypeError, ValueError):
            chave_numerica = hash(chave)
        return chave_numerica % self.tamanho

    def inserir(self, chave, valor):
        """
        Insere um par chave-valor na tabela hash.
        """
        endereco = self._funcao_hash(chave)
        compartimento = self.tabela[endereco]

        # Verifica se a chave já existe para evitar duplicatas e atualiza o valor.
        for i, (c, v) in enumerate(compartimento):
            if c == chave:
                compartimento[i] = (chave, valor)
                print(f"Chave '{chave}' atualizada com o valor '{valor}' no endereço {endereco}.")
                return

        # Se a chave não existe, adiciona o novo par chave-valor.
        # Isso demonstra como um compartimento pode armazenar múltiplos registros, tratando uma colisão [cite: 96].
        compartimento.append((chave, valor))
        print(f"Chave '{chave}' com valor '{valor}' inserida no endereço {endereco}.")

    def buscar(self, chave):
        """
        Busca um valor associado a uma chave na tabela.
        """
        endereco = self._funcao_hash(chave)
        compartimento = self.tabela[endereco]

        # Percorre a lista no compartimento para encontrar a chave.
        for c, v in compartimento:
            if c == chave:
                print(f"Valor para a chave '{chave}' encontrado: '{v}'.")
                return v
        
        print(f"Chave '{chave}' não encontrada.")
        return None

    def excluir(self, chave):
        """
        Exclui um par chave-valor da tabela com base na chave.
        """
        endereco = self._funcao_hash(chave)
        compartimento = self.tabela[endereco]

        # Percorre a lista no compartimento para encontrar e remover a chave.
        for i, (c, v) in enumerate(compartimento):
            if c == chave:
                del compartimento[i]
                print(f"Chave '{chave}' e seu valor '{v}' foram excluídos do endereço {endereco}.")
                return
        
        print(f"Não foi possível excluir. Chave '{chave}' não encontrada.")

    def exibir(self):
        """
        Exibe a estrutura atual da tabela hash.
        """
        print("\n--- Estrutura da Tabela Hash ---")
        for i, compartimento in enumerate(self.tabela):
            print(f"Endereço {i}: {compartimento}")
        print("---------------------------------\n")

# --- Demonstração de Uso ---

# Criando uma tabela com 7 compartimentos, similar ao exemplo do PDF[cite: 93].
tabela_hash = TabelaHash(7)

# Inserindo valores do exemplo do PDF para h(x) = x mod 7
# h(50) = 50 mod 7 = 1
tabela_hash.inserir("50", "Valor A")
# h(23) = 23 mod 7 = 2
tabela_hash.inserir("23", "Valor B")
# h(10) = 10 mod 7 = 3
tabela_hash.inserir("10", "Valor C")
# h(11) = 11 mod 7 = 4
tabela_hash.inserir("11", "Valor D")
# h(90) = 90 mod 7 = 6
tabela_hash.inserir("90", "Valor E")

# Exibindo a tabela
tabela_hash.exibir()

# Inserindo um valor que causa uma colisão [cite: 94, 95]
# h(51) = 51 mod 7 = 2, colide com a chave "23"
print("--- Testando Colisão ---")
tabela_hash.inserir("51", "Valor F (colisão)")
tabela_hash.exibir()

# Buscando valores
print("--- Testando Busca ---")
tabela_hash.buscar("10")
tabela_hash.buscar("51")
tabela_hash.buscar("99") # Chave inexistente

# Excluindo valores
print("\n--- Testando Exclusão ---")
tabela_hash.excluir("10")
tabela_hash.excluir("51") # Excluindo a chave que colidiu
tabela_hash.excluir("99") # Tentando excluir chave inexistente
tabela_hash.exibir()

