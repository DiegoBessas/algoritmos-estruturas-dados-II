from getpass import getpass
import os


def carregar_usuarios(arquivo="usuarios.txt"):
    usuarios = {}
    if not os.path.exists(arquivo):
        # Informa que o arquivo não existe e retorna dicionário vazio
        print("Arquivo de usuários não encontrado. Não há usuários cadastrados.")
        return usuarios

    with open(arquivo, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            if ":" not in linha:
                continue
            user, senha = linha.split(":", 1)
            usuarios[user] = senha
    return usuarios


def main():
    usuarios = carregar_usuarios()

    escolha = input("Deseja fazer login? (S/N): ").strip().upper()
    if escolha != "S":
        print("OK. Até mais!")
        return

    # Se escolher fazer login, mas não há usuários, informar e encerrar
    if not usuarios:
        print("Não há usuários cadastrados para realizar login.")
        return

    usuario = input("Usuário: ").strip()
    senha = getpass("Senha: ")

    if usuario not in usuarios:
        print("Usuário não encontrado.")
    elif usuarios[usuario] == senha:
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta.")


if __name__ == "__main__":
    main()
