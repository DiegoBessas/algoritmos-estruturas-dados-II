# cad_usuario_salt.py
import os
import hashlib
from getpass import getpass

def gerar_salt(n=16) -> bytes:
    return os.urandom(n)

def hash_com_salt(salt: bytes, senha: str) -> str:
    return hashlib.sha256(salt + senha.encode()).hexdigest()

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

    salt = gerar_salt(16)
    hash_hex = hash_com_salt(salt, senha)
    salt_hex = salt.hex()

    with open(arquivo, "a", encoding="utf-8") as f:
        f.write(f"{usuario}:{salt_hex}:{hash_hex}\n")

    print("Usuário cadastrado com sucesso (com salt).")

if __name__ == "__main__":
    cadastrar_usuario()
