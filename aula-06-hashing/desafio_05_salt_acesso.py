# acesso_usuario_salt.py
import hashlib
from getpass import getpass
import os

def hash_com_salt(salt: bytes, senha: str) -> str:
    return hashlib.sha256(salt + senha.encode()).hexdigest()

def carregar_usuarios_salt(arquivo="usuarios.txt"):
    usuarios = {}
    if not os.path.exists(arquivo):
        print("Arquivo de usuários não encontrado. Não há usuários cadastrados.")
        return usuarios

    with open(arquivo, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            if not linha:
                continue
            parts = linha.split(":")
            # formato esperado: usuario:salt_hex:hash_hex
            if len(parts) != 3:
                continue
            user, salt_hex, hash_hex = parts
            usuarios[user] = (salt_hex, hash_hex)
    return usuarios

def main():
    usuarios = carregar_usuarios_salt()
    if not usuarios:
        return

    escolha = input("Deseja fazer login? (S/N): ").strip().upper()
    if escolha != "S":
        print("OK. Até mais!")
        return

    usuario = input("Usuário: ").strip()
    senha = getpass("Senha: ")

    if usuario not in usuarios:
        print("Usuário não encontrado.")
        return

    salt_hex, hash_stored = usuarios[usuario]
    salt = bytes.fromhex(salt_hex)
    hash_input = hash_com_salt(salt, senha)

    if hash_input == hash_stored:
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta.")

if __name__ == "__main__":
    main()
