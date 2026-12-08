import getpass
import sys
import os
import hashlib
import binascii


def gerar_hash(senha: str, salt: bytes = None, iterations: int = 100_000) -> str:
	"""
	Gera um salt (se não fornecido) e deriva um hash seguro usando PBKDF2-HMAC-SHA256.
	Retorna uma string no formato: salt_hex$hash_hex
	"""
	if salt is None:
		salt = os.urandom(16)
	dk = hashlib.pbkdf2_hmac('sha256', senha.encode('utf-8'), salt, iterations)
	return f"{salt.hex()}${dk.hex()}"

def cadastrar_usuario(path="usuarios.txt"):
    try:
        usuario = input("Digite o nome de usuário: ").strip()
        if not usuario:
            print("Nome de usuário não pode ser vazio.")
            return 1

        # Usamos getpass para não mostrar a senha na entrada
        senha = getpass.getpass("Digite a senha: ")
        senha_conf = getpass.getpass("Confirme a senha: ")

        if senha != senha_conf:
            print("Erro: as senhas não coincidem. Cadastro cancelado.")
            return 1

        # Criptografa a senha antes de gravar
        senha_hash = gerar_hash(senha)

        # Cria diretório do arquivo caso não exista
        dir_name = os.path.dirname(os.path.abspath(path))
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name, exist_ok=True)

        # Abre em modo append (a) para não sobrescrever usuários existentes
        with open(path, "a", encoding="utf-8") as f:
            # Formato: usuario:salt_hex$hash_hex
            f.write(f"{usuario}:{senha_hash}\n")

        print("Usuário cadastrado com sucesso.")
        return 0

    except KeyboardInterrupt:
        print("\nCadastro abortado pelo usuário.")
        return 1
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return 1


if __name__ == "__main__":
    # Salva o arquivo usuarios.txt no mesmo diretório do script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    arquivo_usuarios = os.path.join(script_dir, "usuarios.txt")
    sys.exit(cadastrar_usuario(arquivo_usuarios))
