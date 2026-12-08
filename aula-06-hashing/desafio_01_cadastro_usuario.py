import getpass
import sys
import os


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

        # Cria diretório do arquivo caso não exista
        dir_name = os.path.dirname(os.path.abspath(path))
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name, exist_ok=True)

        # Abre em modo append (a) para não sobrescrever usuários existentes
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{usuario}:{senha}\n")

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
# cad_usuario.py
from getpass import getpass

def cadastrar_usuario(arquivo="usuarios.txt"):
    usuario = input("Nome de usuário: ").strip()
    if not usuario:
        print("Usuário inválido.")
        return

    senha = getpass("Senha: ")
    confirma = getpass("Confirme a senha: ")

    if senha != confirma:
        print("Erro: as senhas não coincidem. Cadastro cancelado.")
        return

    with open(arquivo, "a", encoding="utf-8") as f:
        f.write(f"{usuario}:{senha}\n")

    print("Usuário cadastrado com sucesso.")

if __name__ == "__main__":
    cadastrar_usuario()
