from getpass import getpass
import os
import hashlib
import hmac
import binascii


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


def verificar_senha(stored: str, provided: str, iterations: int = 100_000) -> bool:
    """
    Verifica a senha fornecida contra o valor armazenado.
    Espera stored no formato 'salt_hex$hash_hex' (PBKDF2-HMAC-SHA256).
    Se stored não tiver esse formato, faz comparação direta (compatibilidade legada).
    """
    if not stored:
        return False
    if "$" in stored:
        try:
            salt_hex, hash_hex = stored.split("$", 1)
            salt = bytes.fromhex(salt_hex)
            expected = bytes.fromhex(hash_hex)
            dk = hashlib.pbkdf2_hmac("sha256", provided.encode("utf-8"), salt, iterations)
            return hmac.compare_digest(dk, expected)
        except (ValueError, TypeError, binascii.Error):
            return False
    else:
        # Compatibilidade com senhas armazenadas em texto simples
        return hmac.compare_digest(stored, provided)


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
    elif verificar_senha(usuarios[usuario], senha):
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta.")


if __name__ == "__main__":
    main()
